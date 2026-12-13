"""Adaptive Intelligent Folder Organizer — deterministic engine (v0.4).

Separation of reasoning from execution (Team 4, ADR-04):

* ``survey``  — safely inventories a ZIP and extracts bounded text evidence
  (plain text, Markdown, DOCX, ODT, PPTX, XLSX, PDF, RTF, HTML) so a reasoning
  layer (Claude, in the chat) can read the project and decide its structure.
* ``plan``    — turns those decisions (a small JSON file) into a frozen,
  fingerprinted change plan. The engine validates every path, protects
  dependency-sensitive files, resolves collisions without overwriting, and
  marks anything consequential for review. With no decisions file it falls
  back to conservative heuristics.
* ``apply``   — writes a NEW ZIP from the untouched original bytes, embeds the
  portable manifest + guide, then re-opens the output and verifies every file's
  SHA-256 before declaring success. The source ZIP is never modified.

Python standard library only (pypdf is used for PDF excerpts when present).
Never extracts to disk, never executes archive content, makes no network calls.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import html
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import unicodedata
import uuid
import zipfile

ENGINE_VERSION = "0.4.0"
SCHEMA = "0.3.0"
MAX_ZIP_BYTES = 200 * 1024 * 1024
MAX_TOTAL_BYTES = 600 * 1024 * 1024
MAX_MEMBER_BYTES = 150 * 1024 * 1024
MAX_ENTRIES = 6000
MAX_DEPTH = 25
MAX_RATIO = 150
SAMPLE_BYTES = 8192
METADATA_DIR = ".organizer/"
GENERATED = {".organizer/project_manifest.json", ".organizer/organization_guide.md", ".organizer/change_plan.json"}
# Memory lives in .organizer/ at the ZIP root, or one level down inside a single
# wrapper folder ("My Novel/.organizer/") so it travels with the project folder.
META_RE = re.compile(r"^(?:[^/]+/)?\.organizer/")
GENERATED_RE = re.compile(r"^((?:[^/]+/)?)\.organizer/(project_manifest\.json|organization_guide\.md|change_plan\.json)$")


def is_meta(path: str) -> bool:
    return bool(META_RE.match(path))

TEXT_EXT = {".md", ".markdown", ".txt", ".rst", ".csv", ".tsv", ".json", ".yaml", ".yml", ".org", ".fountain", ".tex", ".bib"}
CODE_EXT = {".py", ".js", ".ts", ".tsx", ".jsx", ".go", ".rs", ".java", ".rb", ".php", ".c", ".h", ".cpp", ".css", ".scss", ".sh", ".sql", ".ipynb", ".swift", ".kt"}
DOC_EXT = {".md", ".txt", ".rst", ".pdf", ".docx", ".doc", ".odt", ".rtf", ".pages", ".epub"}
DATA_EXT = {".csv", ".tsv", ".jsonl", ".parquet", ".xlsx", ".xls", ".numbers", ".sqlite", ".db"}
MEDIA_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".tiff", ".tif", ".bmp", ".heic", ".mp4", ".mov", ".m4a", ".mp3", ".wav", ".aiff"}
LINKING_EXT = {".md", ".markdown", ".txt", ".json", ".yaml", ".yml", ".html", ".htm", ".css", ".py", ".js", ".ts", ".tex", ".bib"}
SOURCE_KEYS = {"package.json", "pyproject.toml", "cargo.toml", "go.mod", "requirements.txt", "setup.py", "pom.xml", "makefile",
               "dockerfile", "webpack.config.js", "tsconfig.json", "gemfile", "composer.json"}
PROTECTED_COMPONENTS = {"node_modules", ".git", ".venv", "venv", "vendor", "dist", "build", "target", "__pycache__", ".github", ".obsidian", ".vscode", ".idea"}
SYSTEM_JUNK_NAMES = {".ds_store", "thumbs.db", "desktop.ini", ".localized", "icon\r"}
JUNK_FOLDERS = {"misc", "miscellaneous", "unsorted", "new folder", "untitled folder", "to sort", "inbox", "stuff", "random", "downloads", "temp", "tmp"}
RESERVED = {"CON", "PRN", "AUX", "NUL", *(f"COM{i}" for i in range(1, 10)), *(f"LPT{i}" for i in range(1, 10))}

# Fallback heuristics only — used when no reasoning layer supplies decisions.
CATEGORIES = {
    "fiction": [("Characters", ("character", "characters", "profile", "family", "relationship", "cast")),
                ("Worldbuilding", ("world", "worldbuilding", "lore", "magic", "location", "geography", "culture", "history", "language", "setting", "map")),
                ("Manuscript", ("chapter", "manuscript", "draft", "scene", "prologue", "epilogue")),
                ("Planning", ("plot", "outline", "synopsis", "arc", "beat", "timeline", "structure")),
                ("Research", ("research", "source", "citation", "bibliography", "reference"))],
    "research": [("Sources", ("source", "citation", "study", "paper", "bibliography", "journal", "article")),
                 ("Analysis", ("analysis", "finding", "result", "method", "report", "survey")),
                 ("Notes", ("note", "notes", "annotation", "summary", "memo")),
                 ("Drafts", ("draft", "manuscript", "chapter", "outline"))],
    "writing": [("Drafts", ("draft", "article", "opinion", "essay", "column", "manuscript", "piece")),
                ("Pitches", ("pitch", "pitches", "query", "proposal")),
                ("Research", ("research", "source", "interview", "transcript", "quote", "fact", "citation")),
                ("Editorial", ("edit", "edits", "revision", "review", "feedback", "brief", "invoice", "contract"))],
    "software": [("Documentation", ("readme", "docs", "guide", "architecture", "design", "spec")),
                 ("Tests", ("test", "fixture"))],
    "general": [("Notes", ("note", "notes", "memo", "idea")),
                ("Research", ("research", "source", "reference")),
                ("Drafts", ("draft", "outline", "working"))],
}


class OrganizerError(Exception):
    def __init__(self, code: str, detail: str):
        super().__init__(detail)
        self.code = code


# ---------------------------------------------------------------- utilities

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def now_utc() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def read_json(data: bytes, field: str):
    try:
        return json.loads(data.decode("utf-8-sig"))
    except (UnicodeDecodeError, ValueError) as exc:
        raise OrganizerError("INVALID_JSON", f"Invalid {field}: {exc}") from exc


def safe_path(path: str) -> bool:
    if not path or "\\" in path or "\x00" in path or path.startswith("/") or re.match(r"^[a-zA-Z]:", path):
        return False
    pieces = path.rstrip("/").split("/")
    if len(pieces) > MAX_DEPTH or any(x in ("", ".", "..") for x in pieces):
        return False
    if any(re.search(r"[\x00-\x1f\x7f]", p) for p in pieces):
        return False
    return len(path.encode("utf-8")) <= 1024


def ensure_safe_output(path: str):
    if not safe_path(path) or ".organizer" in path.split("/"):
        raise OrganizerError("INVALID_DESTINATION", f"Disallowed destination path: {path!r}")
    for part in path.split("/"):
        if part.upper().split(".")[0] in RESERVED:
            raise OrganizerError("INVALID_DESTINATION", f"Reserved name: {path!r}")
        if re.search(r'[<>:"|?*]', part) or part != part.rstrip(" ."):
            raise OrganizerError("INVALID_DESTINATION", f"Name not portable across Mac/Windows/cloud drives: {part!r}")


def clean_component(part: str) -> str:
    """Make one path component portable without changing its meaning."""
    part = unicodedata.normalize("NFC", part)
    part = re.sub(r"[\x00-\x1f\x7f]", "", part)
    part = part.replace(":", " - ").replace("|", "-")
    part = re.sub(r'[<>"?*]', "", part)
    part = re.sub(r"\s+", " ", part).strip().rstrip(". ").strip()
    if len(part.encode("utf-8")) > 180:
        stem, suf = os.path.splitext(part)
        part = stem.encode("utf-8")[: 180 - len(suf.encode("utf-8"))].decode("utf-8", "ignore").rstrip(" .") + suf
    return part


def clean_dest(path: str) -> str:
    raw = path.replace("\\", "/").strip()
    if raw.startswith("/") or re.match(r"^[a-zA-Z]:", raw):
        raise OrganizerError("INVALID_DESTINATION", f"Destination must be a relative path inside the project: {path!r}")
    parts = [p for p in raw.strip("/").split("/") if p.strip()]
    if any(p.strip() in (".", "..") for p in parts):
        raise OrganizerError("INVALID_DESTINATION", f"Destination may not climb out of the project: {path!r}")
    cleaned = [clean_component(p) for p in parts]
    if not cleaned or any(not c for c in cleaned):
        raise OrganizerError("INVALID_DESTINATION", f"Destination has an empty name after cleaning: {path!r}")
    return "/".join(cleaned)


def bytes_entry(z: zipfile.ZipFile, zi: zipfile.ZipInfo) -> bytes:
    with z.open(zi, "r") as handle:
        return handle.read(MAX_MEMBER_BYTES + 1)


def _is_symlink(zi: zipfile.ZipInfo) -> bool:
    return zi.create_system == 3 and stat.S_ISLNK((zi.external_attr >> 16) & 0xFFFF)


def is_system_junk(path: str) -> bool:
    parts = PurePosixPath(path).parts
    name = parts[-1].lower() if parts else ""
    return (bool(parts) and parts[0] == "__MACOSX") or name in SYSTEM_JUNK_NAMES or name.startswith("._") or name.startswith("~$")


def norm_token(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKC", name).lower()).strip()


VERSION_NOISE = re.compile(
    r"\(\d+\)|\bcopy( of)?\b|\bv(er(sion)?)?\s?\d+(\.\d+)*\b|\bfinal(\s?final)*\b|\bdraft\s?\d*\b|\brev(ision)?\s?\d*\b|"
    r"\bedit(ed|s)?\b|\bold\b|\bnew\b|\bbackup\b|\b\d{4}[-_. ]?\d{2}[-_. ]?\d{2}\b|\b\d{1,2}[-_.]\d{1,2}[-_.]\d{2,4}\b|\bupdated?\b|\blatest\b",
    re.I)


def family_key(path: str) -> str:
    stem = Path(PurePosixPath(path).name).stem
    stem = VERSION_NOISE.sub(" ", stem)
    return norm_token(stem)


# ---------------------------------------------------------- text extraction

def _xml_text(xml: bytes, para_tag: str) -> str:
    s = xml.decode("utf-8", "replace")
    s = re.sub(rf"</{para_tag}>", "\n", s)
    s = re.sub(r"<w:tab/>|<text:tab/>", "\t", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def _inner_zip(data: bytes):
    z = zipfile.ZipFile(io.BytesIO(data))
    if len(z.infolist()) > 3000:
        raise ValueError("too many inner members")
    return z


def _inner_read(z: zipfile.ZipFile, name: str, cap=6 * 1024 * 1024) -> bytes:
    zi = z.getinfo(name)
    if zi.file_size > cap:
        with z.open(zi) as h:
            return h.read(cap)
    return z.read(zi)


def extract_text(path: str, data: bytes, limit: int = 4000) -> str:
    """Bounded, best-effort, non-executing text excerpt. Returns '' on failure."""
    ext = Path(path).suffix.lower()
    try:
        if ext in TEXT_EXT or ext in CODE_EXT:
            raw = data[: limit * 4]
            if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
                return raw.decode("utf-16", "replace")[:limit]
            return raw.decode("utf-8", "replace")[:limit]
        if ext in (".html", ".htm"):
            s = data[: limit * 8].decode("utf-8", "replace")
            s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
            return html.unescape(re.sub(r"<[^>]+>", " ", s))[:limit]
        if ext in (".docx", ".docm", ".dotx"):
            z = _inner_zip(data)
            return _xml_text(_inner_read(z, "word/document.xml"), "w:p")[:limit]
        if ext in (".odt", ".ott"):
            z = _inner_zip(data)
            return _xml_text(_inner_read(z, "content.xml"), "text:p")[:limit]
        if ext == ".pptx":
            z = _inner_zip(data)
            slides = sorted((n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)),
                            key=lambda n: int(re.findall(r"\d+", n)[-1]))[:8]
            return "\n".join(f"[slide {i+1}] " + _xml_text(_inner_read(z, n), "a:p").replace("\n", " ") for i, n in enumerate(slides))[:limit]
        if ext == ".xlsx":
            z = _inner_zip(data)
            out = []
            if "xl/workbook.xml" in z.namelist():
                out.append("Sheets: " + ", ".join(re.findall(r'<sheet[^>]*name="([^"]+)"', _inner_read(z, "xl/workbook.xml").decode("utf-8", "replace"))))
            if "xl/sharedStrings.xml" in z.namelist():
                strings = re.findall(r"<t[^>]*>([^<]*)</t>", _inner_read(z, "xl/sharedStrings.xml", 2_000_000).decode("utf-8", "replace"))
                out.append("Cells: " + " | ".join(html.unescape(s) for s in strings[:200]))
            sheets = sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml$", n))
            if sheets and len(out) < 2:  # inline strings / numbers live in the sheet itself
                xml = _inner_read(z, sheets[0], 2_000_000).decode("utf-8", "replace")
                cells = re.findall(r"<(?:t|v)[^>]*>([^<]*)</(?:t|v)>", xml)
                out.append("Cells: " + " | ".join(html.unescape(c) for c in cells[:200]))
            return "\n".join(out)[:limit]
        if ext == ".rtf":
            s = data[: limit * 10].decode("latin-1", "replace")
            s = re.sub(r"\\par[d]?", "\n", s)
            s = re.sub(r"\{\\\*[^{}]*\}|\\[a-z]+-?\d* ?|[{}]", "", s)
            return s[:limit]
        if ext == ".pdf":
            try:
                import pypdf  # optional
            except ImportError:
                return ""
            reader = pypdf.PdfReader(io.BytesIO(data))
            if reader.is_encrypted:
                return "[encrypted PDF]"
            text = []
            for page in reader.pages[:3]:
                text.append(page.extract_text() or "")
                if sum(map(len, text)) > limit:
                    break
            return "\n".join(text)[:limit]
    except Exception:  # parsers are best-effort; the file itself is always preserved
        return ""
    return ""


def tidy_excerpt(text: str, chars: int) -> str:
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text).strip()
    return text[:chars] + ("…" if len(text) > chars else "")


# ---------------------------------------------------------------- inventory

def load_inventory(zip_path: Path, *, keep_bytes: bool = False):
    if not zip_path.is_file():
        raise OrganizerError("INPUT_NOT_FOUND", f"ZIP does not exist: {zip_path}")
    if zip_path.stat().st_size > MAX_ZIP_BYTES:
        raise OrganizerError("ARCHIVE_TOO_LARGE", "ZIP exceeds configured input size limit")
    if not zipfile.is_zipfile(zip_path):
        raise OrganizerError("INVALID_ZIP", "Input is not a valid ZIP")
    with zipfile.ZipFile(zip_path) as z:
        infos = z.infolist()
        if len(infos) > MAX_ENTRIES:
            raise OrganizerError("ENTRY_LIMIT", "Archive contains too many entries")
        running = 0
        items, man, meta_prefix = [], None, ""
        for ix, zi in enumerate(infos):
            path = zi.filename
            if not safe_path(path):
                raise OrganizerError("UNSAFE_PATH", f"Unsafe ZIP member {ix}: {path!r}")
            if _is_symlink(zi):
                raise OrganizerError("UNSAFE_SYMLINK", f"Symlink blocked: {path}")
            if zi.flag_bits & 1:
                raise OrganizerError("ENCRYPTED_FILE", f"Encrypted member unsupported: {path}")
            if zi.file_size > MAX_MEMBER_BYTES or (zi.compress_size and zi.file_size > max(1, zi.compress_size) * MAX_RATIO and zi.file_size > 1_000_000):
                raise OrganizerError("UNSAFE_COMPRESSION", f"ZIP expansion threshold exceeded: {path}")
            running += zi.file_size
            if running > MAX_TOTAL_BYTES:
                raise OrganizerError("EXPANSION_LIMIT", "Uncompressed ZIP limit exceeded")
            if zi.is_dir():
                items.append({"index": ix, "path": path, "directory": True, "size": 0, "sha256": None, "sample": ""})
                continue
            try:
                data = bytes_entry(z, zi)
            except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, NotImplementedError) as exc:
                raise OrganizerError("UNREADABLE_ENTRY", f"Unable to read ZIP member {ix} ({path}): {exc}") from exc
            if len(data) != zi.file_size:
                raise OrganizerError("INTEGRITY_MISMATCH", f"Mismatched size for {path}")
            gm = GENERATED_RE.match(path)
            if gm and gm.group(2) == "project_manifest.json":
                if man is not None:
                    raise OrganizerError("DUPLICATE_MANIFEST", "Multiple manifest entries")
                man = read_json(data, "project manifest")
                meta_prefix = gm.group(1)
                continue
            if gm:
                continue
            sample = ""
            if Path(path).suffix.lower() in TEXT_EXT | LINKING_EXT:
                sample = data[:SAMPLE_BYTES].decode("utf-8", errors="replace")
            item = {"index": ix, "path": path, "directory": False, "size": zi.file_size, "sha256": digest(data),
                    "sample": sample, "modified": "%04d-%02d-%02d" % zi.date_time[:3]}
            if keep_bytes:
                item["_data"] = data
            items.append(item)
        if man is not None:
            validate_manifest(man)
            man = _absolutize(man, meta_prefix)
        return items, man


def _absolutize(man: dict, prefix: str) -> dict:
    """Manifest paths are stored relative to the folder holding .organizer/."""
    man = json.loads(json.dumps(man))
    man["_meta_prefix"] = prefix
    if prefix:
        for r in man.get("file_records", []):
            for k in ("current_path", "source_path"):
                if isinstance(r.get(k), str) and not r[k].startswith(prefix):
                    r[k] = prefix + r[k]
        ap = man.get("approved_policy", {})
        ap["protected_paths"] = [prefix + x for x in ap.get("protected_paths", []) if isinstance(x, str)]
        for f in ap.get("folder_rules", []):
            if isinstance(f, dict) and isinstance(f.get("path"), str):
                f["path"] = prefix + f["path"]
    return man


def _portable(man: dict, prefix: str) -> dict:
    man = json.loads(json.dumps(man))
    man.pop("_meta_prefix", None)
    if prefix:
        strip = lambda x: x[len(prefix):] if isinstance(x, str) and x.startswith(prefix) else x
        for r in man.get("file_records", []):
            for k in ("current_path", "source_path"):
                r[k] = strip(r.get(k))
        ap = man.get("approved_policy", {})
        ap["protected_paths"] = [strip(x) for x in ap.get("protected_paths", [])]
        for f in ap.get("folder_rules", []):
            if isinstance(f, dict):
                f["path"] = strip(f.get("path"))
        man["structure"] = [strip(x) for x in man.get("structure", [])]
    return man


def validate_manifest(m):
    if not isinstance(m, dict):
        raise OrganizerError("INVALID_MANIFEST", "Manifest must be a JSON object")
    required = ("schema_version", "project_id", "project_label", "organization_policy_version", "approved_policy", "inferred_policy", "structure", "file_records")
    if any(k not in m for k in required):
        raise OrganizerError("INVALID_MANIFEST", "Required manifest fields absent")
    try:
        v = str(m["schema_version"]).split(".")
        if int(v[0]) > int(SCHEMA.split(".")[0]):
            raise OrganizerError("SCHEMA_UNSUPPORTED", "Newer major manifest schema unsupported")
        uuid.UUID(m["project_id"])
    except (ValueError, TypeError, AttributeError, IndexError) as exc:
        raise OrganizerError("INVALID_MANIFEST", "Malformed manifest version or project ID") from exc
    if not isinstance(m["file_records"], list) or len(m["file_records"]) > MAX_ENTRIES * 2:
        raise OrganizerError("INVALID_MANIFEST", "Invalid file_records")
    if not isinstance(m["approved_policy"], dict) or not isinstance(m["inferred_policy"], dict):
        raise OrganizerError("INVALID_MANIFEST", "Invalid policy sections")
    for r in m["file_records"]:
        if not isinstance(r, dict) or (r.get("current_path") and not safe_path(r["current_path"])):
            raise OrganizerError("INVALID_MANIFEST", "Unsafe or malformed file record")
    return m


# --------------------------------------------------------------- heuristics

def guess_project_type(items):
    files = [x for x in items if not x["directory"] and not is_meta(x["path"]) and not is_system_junk(x["path"])]
    text = " ".join(norm_token(x["path"]) + " " + norm_token(x.get("sample", "")[:1000]) for x in files[:200])
    names = {PurePosixPath(x["path"]).name.lower() for x in files}
    code_count = sum(Path(x["path"]).suffix.lower() in CODE_EXT for x in files)

    def hits(words):
        return sum(len(re.findall(r"\b" + re.escape(k) + r"\b", text)) for k in words)
    points = {
        "software": code_count * 3 + sum(10 for p in names if p in SOURCE_KEYS),
        "fiction": hits(("character", "characters", "worldbuilding", "lore", "chapter", "magic", "fiction", "novel", "scene", "plot", "manuscript")),
        "research": hits(("research", "study", "citation", "bibliography", "data", "methodology", "sources", "analysis")),
        "writing": hits(("essay", "editor", "pitch", "article", "publication", "byline", "interview", "freelance", "column", "invoice")),
    }
    kind = max(points, key=points.get)
    return kind if points[kind] >= 3 else "general"


def build_reference_index(files):
    """Names that other text files appear to reference (links, imports, mentions)."""
    tokens, blob_parts, size = set(), [], 0
    for f in files:
        if Path(f["path"]).suffix.lower() not in LINKING_EXT or not f.get("sample"):
            continue
        s = f["sample"]
        for t in re.findall(r"[^\s/\\()\[\]<>\"'`|,;]+\.[A-Za-z0-9]{1,6}", s):
            tokens.add(t.lower())
        for link in re.findall(r"\]\(([^)]+)\)|(?:src|href)=[\"']([^\"']+)", s):
            for part in link:
                if part:
                    tokens.add(PurePosixPath(part.split("#")[0]).name.lower())
        if size < 4_000_000:
            blob_parts.append(s.lower()); size += len(s)
    return tokens, "\n".join(blob_parts)


def dependency_reason(item, ref_index, kind):
    path = item["path"]
    parts = PurePosixPath(path).parts
    name = parts[-1]
    if any(p.startswith(".") for p in parts):
        return "hidden file or folder (app/config data)"
    if name.lower() in SOURCE_KEYS:
        return "project build/config file"
    if any(p in PROTECTED_COMPONENTS for p in parts):
        return "inside an application/dependency folder"
    if kind == "software" and (len(parts) > 1 or Path(name).suffix.lower() in CODE_EXT):
        return "part of a code tree whose imports depend on paths"
    sample = item.get("sample") or ""
    if Path(name).suffix.lower() in LINKING_EXT and sample:
        for a, b in re.findall(r"\]\(([^)]+)\)|(?:src|href)=[\"']([^\"']+)", sample):
            link = (a or b).strip()
            link = link.strip("<>") if link.startswith("<") else link.split(" ")[0]
            if link and not re.match(r"^(https?:|mailto:|#|/)", link):
                return "contains relative links to other files (moving it could break them)"
    tokens, blob = ref_index
    if len(name) > 3 and (name.lower() in tokens or (" " in name and name.lower() in blob)):
        return "referenced by name from another file (moving it could break a link)"
    return None


def infer_group(item, kind):
    p = PurePosixPath(item["path"])
    tokens = norm_token(Path(p.name).stem + " " + " ".join(p.parts[:-1]) + " " + item.get("sample", "")[:250])
    stem = norm_token(Path(p.name).stem)
    score = []
    for label, keys in CATEGORIES.get(kind, CATEGORIES["general"]):
        value = sum(3 if re.search(r"\b" + re.escape(k) + r"\b", stem) else 1 for k in keys if re.search(r"\b" + re.escape(k) + r"\b", tokens))
        if value:
            score.append((value, label))
    if score:
        return sorted(score, key=lambda x: (-x[0], x[1]))[0][1], "medium"
    ext = p.suffix.lower()
    if ext in MEDIA_EXT:
        return "Media", "high"
    if ext in DATA_EXT:
        return "Data", "high"
    if ext in DOC_EXT:
        return "Documents", "low"
    return "Other", "low"


def infer_naming(items, previous=None):
    old = previous or {}
    if isinstance(old, dict) and old.get("separator") in ("underscore", "hyphen", "space"):
        return dict(old)
    names = [Path(PurePosixPath(x["path"]).name).stem for x in items if not x["directory"]]
    style = {"underscore": sum("_" in n for n in names), "hyphen": sum("-" in n for n in names), "space": sum(" " in n for n in names)}
    separator = max(style, key=style.get) if max(style.values(), default=0) >= 2 else "space"
    return {"separator": separator, "case": "preserve", "applies_to": "safe_standalone_documents_only", "source": "heuristic"}


def standard_name(name, naming):
    p = Path(name)
    stem = unicodedata.normalize("NFC", p.stem).strip()
    sep = {"underscore": "_", "hyphen": "-", "space": " "}.get(naming.get("separator", "space"), " ")
    stem = re.sub(r"[\s_]+", sep, stem).strip("_- ")
    stem = re.sub(r'[<>:"|?*]', "", stem)
    return (stem or "file") + p.suffix


def heuristic_decisions(items, kind, mode, existing, naming):
    """Fallback reasoning: produce the same decisions shape Claude would write."""
    files = [x for x in items if not x["directory"]]
    existing_paths = {x["path"] for x in files}
    by_path = {r.get("current_path"): r for r in existing.get("file_records", [])} if existing else {}
    by_hash = collections.defaultdict(list)
    if existing:
        for r in existing.get("file_records", []):
            by_hash[r.get("content_fingerprint")].append(r)
    moves = []
    for item in files:
        src = item["path"]
        parts = PurePosixPath(src).parts
        if is_meta(src) or is_system_junk(src):
            continue
        known = by_path.get(src)
        cands = by_hash.get(item["sha256"], [])
        if mode == "maintain" and not known and len(cands) == 1 and cands[0].get("current_path") not in existing_paths \
                and cands[0].get("current_path") and safe_path(cands[0]["current_path"]):
            moves.append({"index": item["index"], "from": src, "to": cands[0]["current_path"], "reason": "Restored known file to its approved location", "confidence": "high"})
            continue
        if mode == "maintain" and known:
            continue
        group, confidence = infer_group(item, kind)
        if confidence == "low" and group in ("Documents", "Other"):
            continue
        parent = parts[:-1]
        folder = str(PurePosixPath(*parent)) if parent else ""
        if folder and folder.casefold() not in JUNK_FOLDERS:
            dest = str(PurePosixPath(folder, standard_name(parts[-1], naming)))
        else:
            dest = str(PurePosixPath(group, standard_name(parts[-1], naming)))
        if dest != src:
            moves.append({"index": item["index"], "from": src, "to": dest, "reason": f"Project-specific {kind} grouping: {group}", "confidence": confidence})
    return {"moves": moves}


# ------------------------------------------------------------------ survey

def survey(zip_path: str, excerpt_chars: int = 900):
    """Inventory + evidence for the reasoning layer. Read-only."""
    path = Path(zip_path)
    items, existing = load_inventory(path, keep_bytes=True)
    files = [x for x in items if not x["directory"]]
    kind = guess_project_type(items)
    ref_index = build_reference_index(files)
    by_hash = collections.defaultdict(list)
    families = collections.defaultdict(list)
    prior_path = {r.get("current_path"): r for r in existing.get("file_records", [])} if existing else {}
    prior_hash = collections.defaultdict(list)
    if existing:
        for r in existing.get("file_records", []):
            prior_hash[r.get("content_fingerprint")].append(r)
    present_paths = {f["path"] for f in files}
    records = []
    for f in files:
        by_hash[f["sha256"]].append(f["path"])
        if not is_system_junk(f["path"]):
            families[family_key(f["path"])].append(f["path"])
        data = f.pop("_data")
        excerpt = "" if is_system_junk(f["path"]) else tidy_excerpt(extract_text(f["path"], data), excerpt_chars)
        status = None
        if existing:
            rec = prior_path.get(f["path"])
            if rec and rec.get("content_fingerprint") == f["sha256"]:
                status = "UNCHANGED"
            elif rec:
                status = "MODIFIED"
            else:
                c = prior_hash.get(f["sha256"], [])
                if len(c) == 1:
                    status = "MOVED_OR_RENAMED"
                elif len(c) > 1:
                    status = "AMBIGUOUS_MATCH"
                else:
                    status = "NEW"
        rec = {"index": f["index"], "path": f["path"], "size": f["size"], "modified": f["modified"],
               "ext": Path(f["path"]).suffix.lower(), "excerpt": excerpt,
               "system_junk": is_system_junk(f["path"]),
               "protected_reason": None if is_system_junk(f["path"]) else dependency_reason(f, ref_index, kind)}
        if status:
            rec["memory_status"] = status
            if status == "MOVED_OR_RENAMED":
                old = prior_hash[f["sha256"]][0].get("current_path")
                rec["previous_location"] = old
                rec["previous_location_now_free"] = old not in present_paths
        records.append(rec)
    names = collections.Counter(f["path"] for f in files)
    duplicate_names = sorted(p for p, n in names.items() if n > 1)
    dup_content = [v for v in by_hash.values() if len(v) > 1]
    fam = {k: v for k, v in families.items() if len(v) > 1 and k}
    absent = []
    if existing:
        present_hashes = {f["sha256"] for f in files}
        absent = [r.get("current_path") for r in existing.get("file_records", [])
                  if r.get("current_path") not in present_paths and r.get("content_fingerprint") not in present_hashes]
    memory = None
    if existing:
        memory = {"project_id": existing["project_id"], "project_label": existing.get("project_label"),
                  "project_type": existing.get("project_type"), "policy_version": existing.get("organization_policy_version"),
                  "approved_policy": existing.get("approved_policy"), "structure": existing.get("structure"),
                  "last_successful_organization": existing.get("last_successful_organization"),
                  "absent_this_upload": absent[:200]}
    top = collections.Counter(PurePosixPath(f["path"]).parts[0] if len(PurePosixPath(f["path"]).parts) > 1 else "(root)" for f in files)
    wrapper = None
    real = [f for f in files if not is_system_junk(f["path"])]
    roots = {PurePosixPath(f["path"]).parts[0] for f in real if len(PurePosixPath(f["path"]).parts) > 1}
    if len(roots) == 1 and all(len(PurePosixPath(f["path"]).parts) > 1 for f in real):
        wrapper = next(iter(roots))
    return {
        "engine_version": ENGINE_VERSION,
        "zip": path.name,
        "input_sha256": digest(path.read_bytes()),
        "mode": "maintain" if existing else "initial",
        "guessed_project_type": kind,
        "file_count": len(files),
        "total_bytes": sum(f["size"] for f in files),
        "wrapper_folder": wrapper,
        "top_level": dict(top.most_common()),
        "extensions": dict(collections.Counter(Path(f["path"]).suffix.lower() or "(none)" for f in files).most_common()),
        "existing_memory": memory,
        "duplicate_entry_names": duplicate_names,
        "identical_content_groups": dup_content[:100],
        "version_families": dict(list(fam.items())[:150]),
        "system_junk": [r["path"] for r in records if r["system_junk"]],
        "protected": {r["path"]: r["protected_reason"] for r in records if r["protected_reason"]},
        "files": records,
    }


def render_survey_md(s: dict, compact: bool = False) -> str:
    L = [f"# Survey — {s['zip']}", "",
         f"- Mode: **{s['mode']}** · files: {s['file_count']} · size: {s['total_bytes']:,} bytes · engine guess: {s['guessed_project_type']}"]
    if s["wrapper_folder"]:
        L.append(f"- Everything sits inside one wrapper folder: `{s['wrapper_folder']}/`")
    L.append("- Top level: " + ", ".join(f"`{k}` ({v})" for k, v in s["top_level"].items()))
    L.append("- Types: " + ", ".join(f"{k} ({v})" for k, v in s["extensions"].items()))
    m = s["existing_memory"]
    if m:
        L += ["", "## Organizational memory found in this ZIP",
              f"- Project: **{m['project_label']}** (`{m['project_id']}`) · type: {m['project_type']} · policy v{m['policy_version']}",
              f"- Last organized: {m['last_successful_organization']}"]
        ap = m.get("approved_policy") or {}
        for fr in ap.get("folder_rules", []):
            if isinstance(fr, dict):
                L.append(f"  - `{fr.get('path')}/` — {fr.get('purpose', '')}")
        for nr in ap.get("naming_rules", []):
            L.append(f"  - Naming: {json.dumps(nr, ensure_ascii=False)}")
        if ap.get("protected_paths"):
            L.append("  - Protected: " + ", ".join(f"`{p}`" for p in ap["protected_paths"]))
        if m["absent_this_upload"]:
            L.append(f"- Not in this upload (history kept, nothing deleted): {len(m['absent_this_upload'])} file(s)")
    if s["system_junk"]:
        L += ["", f"## System clutter ({len(s['system_junk'])})", "Mac/Windows/Office leftovers. Kept unless the owner agrees to drop them."]
    if s["protected"]:
        L += ["", "## Dependency-sensitive (engine will flag any move)"] + [f"- `{p}` — {r}" for p, r in list(s["protected"].items())[:80]]
    if s["identical_content_groups"]:
        L += ["", "## Byte-identical copies (never auto-deleted)"] + ["- " + " = ".join(f"`{p}`" for p in g) for g in s["identical_content_groups"][:40]]
    if s["version_families"]:
        L += ["", "## Likely version families"] + ["- " + ", ".join(f"`{p}`" for p in v) for v in list(s["version_families"].values())[:60]]
    if s["duplicate_entry_names"]:
        L += ["", "## Same path appears twice in the ZIP (use `index` in decisions)"] + [f"- `{p}`" for p in s["duplicate_entry_names"]]
    settled = [r for r in s["files"] if r.get("memory_status") == "UNCHANGED"]
    if settled:
        L += ["", f"## Already in place under the approved layout ({len(settled)})", "Unchanged since last time; no need to re-read."]
        L += [f"- [{r['index']}] `{r['path']}`" for r in settled]
    L += ["", "## Files to decide" if settled else "## Files", ""]
    for r in s["files"]:
        if r.get("memory_status") == "UNCHANGED":
            continue
        if compact:
            first = (r["excerpt"].split("\n")[0] if r["excerpt"] else "")[:140]
            tag = " ⚑" if r["protected_reason"] else (" ·junk" if r["system_junk"] else "")
            ms = f" {r['memory_status']}" if r.get("memory_status") else ""
            L.append(f"- [{r['index']}] `{r['path']}`{tag}{ms} — {first}")
            continue
        flags = []
        if r.get("memory_status"):
            flags.append(r["memory_status"])
        if r.get("previous_location"):
            flags.append(f"was at `{r['previous_location']}`")
        if r["protected_reason"]:
            flags.append("PROTECTED")
        if r["system_junk"]:
            flags.append("system clutter")
        L.append(f"### [{r['index']}] `{r['path']}`")
        L.append(f"{r['size']:,} bytes · modified {r['modified']}" + (" · " + " · ".join(flags) if flags else ""))
        if r["excerpt"]:
            L.append("> " + r["excerpt"].replace("\n", "\n> "))
        L.append("")
    return "\n".join(L)


# -------------------------------------------------------------------- plan

def _action_for(src: str, dest: str) -> str:
    s, d = PurePosixPath(src), PurePosixPath(dest)
    if s.parent != d.parent and s.name != d.name:
        return "move_and_rename"
    if s.parent != d.parent:
        return "move"
    if s.name != d.name:
        return "rename"
    return "keep"


def _collision_name(path: str, n: int, naming: dict) -> str:
    p = PurePosixPath(path)
    stem, suf = Path(p.name).stem, Path(p.name).suffix
    sep = naming.get("separator", "space")
    tail = f" ({n})" if sep in ("space", " ") else f"_{n}"
    return str(p.with_name(f"{stem}{tail}{suf}"))


def plan(zip_path: str, project_label: str | None = None, mode: str = "auto", protected_paths: list[str] | None = None,
         decisions: dict | None = None):
    path = Path(zip_path)
    items, existing = load_inventory(path)
    if mode not in ("auto", "initial", "maintain"):
        raise OrganizerError("INVALID_MODE", "Mode must be auto, initial or maintain")
    if mode == "maintain" and existing is None:
        raise OrganizerError("MANIFEST_REQUIRED", "Maintenance requires an embedded project manifest")
    mode = "maintain" if existing and mode == "auto" else ("initial" if mode == "auto" else mode)
    if existing and mode == "initial":
        raise OrganizerError("PROJECT_ALREADY_ORGANIZED", "Existing manifest found. Use maintenance mode.")

    files = [x for x in items if not x["directory"]]
    kind = existing.get("project_type", "general") if existing else guess_project_type(items)
    ref_index = build_reference_index(files)
    prev_naming = (existing.get("approved_policy", {}).get("naming_rules") or existing.get("inferred_policy", {}).get("naming_rules") or [None])[0] if existing else None
    source = "reasoned" if decisions is not None else "heuristic"
    if decisions is None:
        naming = infer_naming(items, prev_naming)
        decisions = heuristic_decisions(items, kind, mode, existing, naming)
    else:
        if not isinstance(decisions, dict):
            raise OrganizerError("INVALID_DECISIONS", "Decisions must be a JSON object")
        naming = decisions.get("naming_policy") or prev_naming or infer_naming(items)
        if decisions.get("project_type"):
            kind = str(decisions["project_type"])[:80]
    label = (decisions.get("project_label") if source == "reasoned" else None) or (existing.get("project_label") if existing else None) or project_label or path.stem
    folders = decisions.get("folders") or (existing.get("approved_policy", {}).get("folder_rules", []) if existing else [])
    folders = [f for f in folders if isinstance(f, dict) and f.get("path")]

    blocked = set(protected_paths or []) | set(decisions.get("protect", []) or [])
    if existing:
        blocked.update(existing.get("approved_policy", {}).get("protected_paths", []))
    blocked = {b for b in blocked if isinstance(b, str) and b}

    # Index decisions by source path (or ZIP index for duplicate names).
    by_src, by_index = {}, {}
    name_counts = collections.Counter(x["path"] for x in files)
    known_paths = {x["path"] for x in files}
    unknown = []
    for mv in decisions.get("moves", []) or []:
        if not isinstance(mv, dict) or not mv.get("to"):
            raise OrganizerError("INVALID_DECISIONS", f"Each move needs 'from' (or 'index') and 'to': {mv!r}")
        if "index" in mv:
            by_index[int(mv["index"])] = mv
        elif mv.get("from") in known_paths:
            if name_counts[mv["from"]] > 1:
                raise OrganizerError("AMBIGUOUS_SOURCE", f"Two ZIP entries share the path {mv['from']!r}; use 'index' instead")
            by_src[mv["from"]] = mv
        else:
            unknown.append(mv.get("from"))
    if unknown:
        raise OrganizerError("UNKNOWN_SOURCE", "These 'from' paths are not in the ZIP: " + json.dumps(unknown[:20], ensure_ascii=False))
    drop_junk = bool(decisions.get("drop_system_files"))

    prior_by_path = {r.get("current_path"): r for r in existing.get("file_records", [])} if existing else {}
    mappings = []
    for item in items:
        src = item["path"]
        if item["directory"]:
            mappings.append({"index": item["index"], "source_path": src, "proposed_path": src, "action": "keep", "reason": "Folder entry",
                             "confidence": "high", "risk": "low", "approval_needed": False, "sha256": None, "directory": True})
            continue
        mv = by_index.get(item["index"]) or by_src.get(src)
        in_blocked = any(src == b or src.startswith(b.rstrip("/") + "/") for b in blocked)
        dep = dependency_reason(item, ref_index, kind)
        entry = {"index": item["index"], "source_path": src, "proposed_path": src, "action": "keep", "reason": "Left in place",
                 "confidence": "high", "risk": "low", "approval_needed": False, "sha256": item["sha256"], "directory": False}
        if is_meta(src):
            entry["reason"] = "Organizer metadata"
        elif is_system_junk(src):
            if drop_junk:
                entry.update(action="drop", proposed_path=None, reason="System clutter (Mac/Windows/Office leftover), dropped with owner approval",
                             risk="low", approval_needed=True)
            else:
                entry["reason"] = "System clutter kept (owner has not approved dropping it)"
        elif mv:
            to_folder = str(mv["to"]).rstrip().endswith("/")
            dest = clean_dest(str(mv["to"]))
            if to_folder or (not PurePosixPath(dest).suffix and PurePosixPath(src).suffix):
                # 'to' named a folder: keep the file name
                dest = str(PurePosixPath(dest, clean_component(PurePosixPath(src).name)))
            if Path(dest).suffix.casefold() != Path(src).suffix.casefold():
                raise OrganizerError("EXTENSION_CHANGE", f"Renaming must keep the file type: {src!r} -> {dest!r}")
            if Path(dest).suffix != Path(src).suffix:  # only case differs; keep original extension bytes
                dest = dest[: -len(Path(dest).suffix)] + Path(src).suffix
            ensure_safe_output(dest)
            conf = str(mv.get("confidence", "medium")).lower()
            conf = conf if conf in ("high", "medium", "low") else "medium"
            entry.update(proposed_path=dest, action=_action_for(src, dest), confidence=conf,
                         reason=str(mv.get("reason") or "Reorganized")[:400])
            needs, risk = [], "low"
            if in_blocked:
                needs.append("path is on the protected list"); risk = "high"
            if dep:
                needs.append(dep); risk = "high"
            if mode == "maintain" and src in prior_by_path and entry["action"] != "keep":
                needs.append("moves a file that was placed under last time's approved layout"); risk = "medium" if risk == "low" else risk
            if conf == "low":
                needs.append("low-confidence placement")
            if needs:
                entry["approval_needed"] = True
                entry["risk"] = risk if risk != "low" else "medium"
                entry["reason"] += " — REVIEW: " + "; ".join(needs)
        elif dep or in_blocked:
            entry["reason"] = "Protected: " + (dep or "on the protected list")
        mappings.append(entry)

    # Collision resolution: unchanged paths win, then moves in ZIP order. Never overwrite.
    taken = set()
    for phase in ("keep", "change"):
        for m in mappings:
            if m["directory"] or m["action"] == "drop" or (m["action"] == "keep") != (phase == "keep"):
                continue
            dest = m["proposed_path"]
            candidate, n = dest, 2
            while candidate.casefold() in taken:
                candidate = _collision_name(dest, n, naming if isinstance(naming, dict) else {}); n += 1
                if n > 5000:
                    raise OrganizerError("COLLISION_LIMIT", f"Unable to resolve collision at {dest}")
            taken.add(candidate.casefold())
            if candidate != dest:
                m["proposed_path"] = candidate
                m["reason"] += "; name collision resolved without overwriting"
                m["risk"] = "medium"
                m["approval_needed"] = True
                m["action"] = _action_for(m["source_path"], candidate)
    file_targets = {m["proposed_path"].casefold() for m in mappings if not m["directory"] and m["proposed_path"]}
    for m in mappings:
        if m["directory"] or not m["proposed_path"]:
            continue
        comps = m["proposed_path"].split("/")
        for i in range(1, len(comps)):
            if "/".join(comps[:i]).casefold() in file_targets:
                raise OrganizerError("FILE_PARENT_COLLISION", "A proposed file is the parent of another file: " + m["proposed_path"])

    # Folder entries: keep originally-empty folders; absorb folders emptied only by our moves.
    src_files = [m["source_path"] for m in mappings if not m["directory"]]
    for m in mappings:
        if not m["directory"]:
            continue
        d = m["source_path"].rstrip("/") + "/"
        if d.rstrip("/").casefold() in file_targets:
            raise OrganizerError("DIR_FILE_COLLISION", "Folder collides with a file: " + d)
        had = any(s.startswith(d) for s in src_files)
        has = any(t.startswith(d.casefold()) for t in file_targets)
        if had and not has:
            m.update(action="absorb", proposed_path=None, reason="Folder emptied by this reorganization; not recreated")

    counts = collections.Counter(m["action"] for m in mappings if not m["directory"])
    project_id = (existing.get("project_id") if existing else None) or str(uuid.uuid4())
    no_op = bool(existing) and all(m["action"] == "keep" for m in mappings)
    plan_obj = {"plan_schema_version": "0.2.0", "engine_version": ENGINE_VERSION, "operation_mode": mode, "decision_source": source,
                "project_id": project_id, "project_label": label, "project_type": kind,
                "input_sha256": digest(path.read_bytes()),
                "policy_version": existing.get("organization_policy_version", "1.0.0") if existing else "1.0.0",
                "naming_policy": naming, "folders": folders, "protected_paths": sorted(blocked),
                "actions": mappings, "summary": dict(counts), "source_file_count": len(files), "no_op": no_op,
                "requires_review": any(x["approval_needed"] for x in mappings)}
    plan_obj["plan_sha256"] = digest(canonical(plan_obj))
    return plan_obj


def render_plan_md(p: dict) -> str:
    acts = [a for a in p["actions"] if not a["directory"]]
    changed = [a for a in acts if a["action"] not in ("keep",)]
    L = [f"# Proposed organization — {p['project_label']}", "",
         f"Mode: **{p['operation_mode']}** · decisions: {p['decision_source']} · files: {p['source_file_count']} · " +
         ", ".join(f"{k}: {v}" for k, v in sorted(p["summary"].items()))]
    if p["no_op"]:
        L += ["", "**Nothing to change.** This project already matches its approved layout."]
        return "\n".join(L)
    if p.get("folders"):
        L += ["", "## Folder scheme"] + [f"- `{f['path']}/` — {f.get('purpose', '')}" for f in p["folders"]]
    nr = p.get("naming_policy") or {}
    if nr:
        L += ["", "## Naming convention", "- " + "; ".join(f"{k}: {v}" for k, v in nr.items() if k != "source")]
    review = [a for a in acts if a["approval_needed"]]
    if review:
        L += ["", f"## Needs your OK ({len(review)})"] + [
            f"- `{a['source_path']}` → `{a['proposed_path'] or '(removed)'}` — {a['reason']}" for a in review]
    groups = collections.defaultdict(list)
    for a in changed:
        if a["approval_needed"]:
            continue
        groups[str(PurePosixPath(a["proposed_path"]).parent) if a["proposed_path"] else "(removed)"].append(a)
    if groups:
        L += ["", "## Changes"]
        for folder in sorted(groups):
            L.append(f"\n**{folder}/**")
            for a in sorted(groups[folder], key=lambda x: x["proposed_path"].casefold()):
                old = a["source_path"]
                L.append(f"- {PurePosixPath(a['proposed_path']).name}  ← `{old}`")
    kept = [a for a in acts if a["action"] == "keep" and not is_meta(a["source_path"])]
    if kept:
        L += ["", f"## Left exactly where they are ({len(kept)})"] + [f"- `{a['source_path']}` — {a['reason']}" for a in kept[:60]]
        if len(kept) > 60:
            L.append(f"- …and {len(kept) - 60} more")
    return "\n".join(L)


# ------------------------------------------------------------------- apply

def _policy_changed(old: dict, folders, naming, protected) -> bool:
    return (old.get("folder_rules", []) != folders or (old.get("naming_rules") or [None])[0] != naming
            or sorted(old.get("protected_paths", [])) != sorted(protected))


def _bump(version: str) -> str:
    try:
        major, minor, *_ = (int(x) for x in version.split("."))
        return f"{major}.{minor + 1}.0"
    except ValueError:
        return "1.1.0"


def render_guide(manifest: dict, run_summary: dict) -> str:
    ap = manifest["approved_policy"]
    L = [f"# {manifest['project_label']} — Organization Guide", "",
         f"Project type: **{manifest['project_type']}** · policy v{manifest['organization_policy_version']} · last organized {manifest['last_successful_organization']}", "",
         "This folder carries its own organizational memory in `.organizer/project_manifest.json`. "
         "To tidy it again later, zip the whole project (including the hidden `.organizer` folder) and hand it back to Claude: "
         "it will recognize the project, keep this layout, and slot new files in under the same rules.", ""]
    if ap.get("folder_rules"):
        L += ["## Where things live", ""] + [f"- **{f['path']}/** — {f.get('purpose', '')}" for f in ap["folder_rules"]] + [""]
    if ap.get("naming_rules"):
        nr = ap["naming_rules"][0] or {}
        L += ["## How files are named", ""] + [f"- {k.replace('_', ' ').capitalize()}: {v}" for k, v in nr.items() if k != "source"] + [""]
    if ap.get("protected_paths"):
        L += ["## Never moved", ""] + [f"- `{p}`" for p in ap["protected_paths"]] + [""]
    L += ["## Last run", "", f"- Files: {run_summary['input_file_count']} in, {run_summary['written_file_count']} out "
          f"({run_summary.get('dropped', 0)} system-clutter files dropped with approval)",
          "- Every kept file's bytes were verified identical (SHA-256) before this ZIP was released.", ""]
    return "\n".join(L)


def apply(zip_path: str, plan_path: str, output_zip: str, *, approve_review: bool = False):
    original, output = Path(zip_path), Path(output_zip)
    proposal = read_json(Path(plan_path).read_bytes(), "change plan")
    expected = proposal.get("plan_sha256", "")
    body = dict(proposal); body.pop("plan_sha256", None)
    if expected != digest(canonical(body)):
        raise OrganizerError("PLAN_TAMPERED", "Plan fingerprint mismatch")
    if proposal.get("input_sha256") != digest(original.read_bytes()):
        raise OrganizerError("SOURCE_CHANGED", "Source archive differs from previewed archive")
    if any(m.get("approval_needed") for m in proposal["actions"]) and not approve_review:
        raise OrganizerError("APPROVAL_REQUIRED", "Plan contains review-required changes; explicitly approve or revise")
    inventory, old = load_inventory(original)
    by_index = {x["index"]: x for x in inventory}
    if len(proposal["actions"]) != len(inventory) or len({a["index"] for a in proposal["actions"]}) != len(inventory):
        raise OrganizerError("PLAN_INCOMPLETE", "Plan does not account for every source member")
    seen = set()
    for a in proposal["actions"]:
        info = by_index.get(a.get("index"))
        if not info or info["path"] != a.get("source_path") or info["sha256"] != a.get("sha256") or info["directory"] != a.get("directory"):
            raise OrganizerError("PLAN_STALE", "File mapping does not match inventory")
        if a["action"] == "drop":
            if a["directory"] or not is_system_junk(a["source_path"]):
                raise OrganizerError("INVALID_DROP", "Only system clutter may be dropped: " + a["source_path"])
            continue
        if a["action"] == "absorb":
            if not a["directory"]:
                raise OrganizerError("INVALID_ABSORB", "Only folder entries may be absorbed")
            continue
        if a["directory"]:
            if a["source_path"] != a["proposed_path"]:
                raise OrganizerError("INVALID_DIRECTORY_MOVE", "Directory entry must remain unchanged")
            continue
        if is_meta(a["proposed_path"]):
            if a["proposed_path"] != a["source_path"] or GENERATED_RE.match(a["proposed_path"]):
                raise OrganizerError("INVALID_DESTINATION", "Cannot write to organizer metadata area")
        elif a["proposed_path"] != a["source_path"]:
            ensure_safe_output(a["proposed_path"])
        key = a["proposed_path"].casefold()
        if key in seen:
            raise OrganizerError("OUTPUT_COLLISION", "Duplicate destination paths")
        seen.add(key)
    if output.resolve() == original.resolve():
        raise OrganizerError("OVERWRITE_BLOCKED", "Output must not overwrite source")
    if output.exists():
        raise OrganizerError("OUTPUT_EXISTS", "Output already exists; choose a new file")
    output.parent.mkdir(parents=True, exist_ok=True)
    work = output.with_name(output.name + ".incomplete")
    if work.exists():
        raise OrganizerError("OUTPUT_EXISTS", "An incomplete output file exists")

    written = [a for a in proposal["actions"] if a["action"] not in ("drop", "absorb")]
    dropped = [a for a in proposal["actions"] if a["action"] == "drop"]
    unchanged = proposal.get("no_op") or (all(a["action"] == "keep" for a in proposal["actions"]) and old is not None)

    prior_by_hash = collections.defaultdict(list)
    prior_by_path = {}
    if old:
        for r in old.get("file_records", []):
            prior_by_hash[r.get("content_fingerprint")].append(r)
            prior_by_path[r.get("current_path")] = r
    run_id = "run_" + uuid.uuid4().hex[:12]
    file_records, used_ids = [], set()
    for a in written:
        if a["directory"] or is_meta(a["source_path"]):
            continue
        prev = prior_by_path.get(a["source_path"])
        if not prev:
            matches = [m for m in prior_by_hash.get(a["sha256"], []) if m.get("file_id") not in used_ids]
            prev = matches[0] if len(matches) == 1 else {}
        fid = prev.get("file_id") if prev.get("file_id") not in used_ids else None
        fid = fid or str(uuid.uuid4())
        used_ids.add(fid)
        same = prev and prev.get("current_path") == a["proposed_path"] and prev.get("content_fingerprint") == a["sha256"]
        file_records.append({"file_id": fid, "source_path": prev.get("source_path", a["source_path"]) if prev else a["source_path"],
                             "current_path": a["proposed_path"], "content_fingerprint": a["sha256"],
                             "action_history_reference": prev.get("action_history_reference") if same else (None if unchanged else run_id),
                             "observation_status": "PRESENT"})
    present_hashes = {a["sha256"] for a in written}
    if old:
        for r in old.get("file_records", []):
            if r.get("file_id") in used_ids or r.get("content_fingerprint") in present_hashes:
                continue
            keep = dict(r); keep["observation_status"] = "ABSENT_THIS_UPLOAD"
            file_records.append(keep)

    old_ap = old.get("approved_policy", {}) if old else {}
    folders, naming, protected = proposal.get("folders", []), proposal.get("naming_policy"), proposal.get("protected_paths", [])
    policy_changed = (not old) or _policy_changed(old_ap, folders, naming, protected)
    policy_version = proposal["policy_version"] if not old or not policy_changed else _bump(proposal["policy_version"])
    decisions_log = list(old_ap.get("approved_decisions", []))
    if policy_changed:
        decisions_log.append({"decision_id": run_id, "source": "owner_approved_in_chat", "status": "approved", "at": now_utc(),
                              "summary": f"Approved folder scheme ({len(folders)} folders) and naming policy, policy v{policy_version}"})
    content = [a["proposed_path"] for a in written if not a["directory"] and not is_meta(a["source_path"])]
    roots = {PurePosixPath(c).parts[0] for c in content}
    out_prefix = (next(iter(roots)) + "/") if len(roots) == 1 and content and all(len(PurePosixPath(c).parts) > 1 for c in content) else ""
    meta_dir = out_prefix + ".organizer/"
    existing_rev = old.get("manifest_revision", 1) if old else 0
    manifest_rev = existing_rev if unchanged else existing_rev + 1
    ts = old.get("last_successful_organization") if (unchanged and old) else now_utc()
    manifest = {
        "schema_version": SCHEMA, "engine_version": ENGINE_VERSION,
        "project_id": proposal["project_id"], "project_label": proposal["project_label"], "project_type": proposal["project_type"],
        "organization_policy_version": policy_version,
        "approved_policy": {"folder_rules": folders, "naming_rules": [naming] if naming else [], "protected_paths": protected,
                            "approved_decisions": decisions_log[-50:]},
        "inferred_policy": {"folder_rules": [], "naming_rules": [], "pending_decisions": []},
        "structure": sorted({out_prefix + PurePosixPath(c[len(out_prefix):]).parts[0] for c in content
                             if len(PurePosixPath(c[len(out_prefix):]).parts) > 1}),
        "file_records": file_records,
        "manifest_revision": manifest_rev,
        "identity": {"branch_id": (old.get("identity", {}) or {}).get("branch_id") or old.get("branch_id", "main") if old else "main",
                     "lineage_status": "MAINTAINED" if old else "INITIAL"},
        "last_successful_organization": ts,
        "optional_memory_store_reference": None,
    }
    if unchanged and old:
        manifest = old  # semantic no-op: carry the manifest forward unchanged
    manifest = _portable(manifest, out_prefix)
    summary = {"input_file_count": sum(not x["directory"] for x in inventory), "written_file_count": sum(not a["directory"] for a in written),
               "dropped": len(dropped), "actions": proposal["summary"], "manifest_revision": manifest.get("manifest_revision"),
               "policy_version": manifest["organization_policy_version"]}
    guide = render_guide(manifest, summary)
    try:
        with zipfile.ZipFile(original, "r") as src, zipfile.ZipFile(work, "w", compression=zipfile.ZIP_DEFLATED, allowZip64=True) as dst:
            infos = src.infolist()
            for a in written:
                zi = infos[a["index"]]
                data = b"" if a["directory"] else bytes_entry(src, zi)
                zo = zipfile.ZipInfo(a["proposed_path"], date_time=zi.date_time)
                zo.compress_type = zipfile.ZIP_STORED if a["directory"] else zipfile.ZIP_DEFLATED
                zo.external_attr = zi.external_attr
                zo.comment = zi.comment
                dst.writestr(zo, data)
            dst.writestr(meta_dir + "project_manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False).encode("utf-8"))
            dst.writestr(meta_dir + "organization_guide.md", guide.encode("utf-8"))
            report = {"project_id": proposal["project_id"], "run_id": run_id, "at": now_utc(), "summary": summary,
                      "actions": [{k: v for k, v in a.items() if k != "sha256"} for a in proposal["actions"]]}
            dst.writestr(meta_dir + "change_plan.json", json.dumps(report, indent=2, ensure_ascii=False).encode("utf-8"))
        with zipfile.ZipFile(work) as check:
            result = check.infolist()
            if len(result) != len(written) + 3:
                raise OrganizerError("VERIFICATION_FAILED", "Output member count mismatch")
            for ix, a in enumerate(written):
                if result[ix].filename != a["proposed_path"]:
                    raise OrganizerError("VERIFICATION_FAILED", f"Unexpected member order at {a['proposed_path']}")
                if a["directory"]:
                    continue
                if digest(check.read(result[ix])) != a["sha256"]:
                    raise OrganizerError("VERIFICATION_FAILED", f"Changed source bytes: {a['source_path']}")
            if check.testzip() is not None:
                raise OrganizerError("VERIFICATION_FAILED", "Output ZIP failed CRC check")
            validate_manifest(read_json(check.read(meta_dir + "project_manifest.json"), "output manifest"))
        os.replace(work, output)
    except Exception:
        if work.exists():
            work.unlink()
        raise
    return {"status": "verified", "output_zip": str(output), "memory_location": meta_dir, "project_id": manifest["project_id"], "manifest_revision": manifest.get("manifest_revision"),
            "policy_version": manifest["organization_policy_version"], "summary": summary, "mode": proposal["operation_mode"],
            "no_op": bool(unchanged), "remote_memory": "not_configured"}


def read_manifest(zip_path: str):
    items, man = load_inventory(Path(zip_path))
    return {"has_manifest": man is not None, "manifest": man, "entries": len(items)}


# --------------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(description="Organize ZIP archives without altering their source")
    sub = ap.add_subparsers(dest="command", required=True)
    sv = sub.add_parser("survey", help="Inventory + readable evidence (read-only)")
    sv.add_argument("zip"); sv.add_argument("--out-dir", required=True); sv.add_argument("--excerpt-chars", type=int, default=900)
    sv.add_argument("--compact", action="store_true", help="One line per file (for large archives)")
    pp = sub.add_parser("plan", help="Build a frozen, validated plan")
    pp.add_argument("zip"); pp.add_argument("--output-plan", required=True); pp.add_argument("--decisions")
    pp.add_argument("--project-label"); pp.add_argument("--mode", choices=["auto", "initial", "maintain"], default="auto")
    aa = sub.add_parser("apply", help="Write a new verified ZIP from an approved plan")
    aa.add_argument("zip"); aa.add_argument("--plan", required=True); aa.add_argument("--output-zip", required=True); aa.add_argument("--approve-review", action="store_true")
    ii = sub.add_parser("inspect"); ii.add_argument("zip")
    args = ap.parse_args(argv)
    try:
        if args.command == "survey":
            s = survey(args.zip, args.excerpt_chars)
            out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
            (out / "survey.json").write_text(json.dumps(s, indent=2, ensure_ascii=False), encoding="utf-8")
            compact = args.compact or s["file_count"] > 250
            (out / "survey.md").write_text(render_survey_md(s, compact), encoding="utf-8")
            res = {"status": "surveyed", "mode": s["mode"], "files": s["file_count"], "survey_md": str(out / "survey.md"),
                   "survey_json": str(out / "survey.json"), "existing_project": (s["existing_memory"] or {}).get("project_label"),
                   "protected": len(s["protected"]), "system_junk": len(s["system_junk"]),
                   "compact": compact, "survey_md_chars": (out / "survey.md").stat().st_size}
        elif args.command == "plan":
            decisions = read_json(Path(args.decisions).read_bytes(), "decisions") if args.decisions else None
            result = plan(args.zip, args.project_label, args.mode, decisions=decisions)
            Path(args.output_plan).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            md = Path(args.output_plan).with_suffix(".md")
            md.write_text(render_plan_md(result), encoding="utf-8")
            res = {"status": "preview", "plan_path": args.output_plan, "preview_md": str(md), "project_id": result["project_id"],
                   "project_type": result["project_type"], "summary": result["summary"], "requires_review": result["requires_review"],
                   "review_items": sum(a["approval_needed"] for a in result["actions"]), "no_op": result["no_op"]}
        elif args.command == "apply":
            res = apply(args.zip, args.plan, args.output_zip, approve_review=args.approve_review)
        else:
            res = read_manifest(args.zip)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    except OrganizerError as e:
        print(json.dumps({"status": "error", "code": e.code, "message": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
