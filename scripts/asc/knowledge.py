"""ASC M4: catalog routing, source identity and rights, injection scanning, atomic claims,
novelty and leverage decisions, scoped references, workflow recovery and the Fidelity Contract.

The resource library is opened read-only as data. Nothing in a source is executed or followed.
Private terms are held only as hashes. Decisions emit M0 adoption records and never mark
anything approved. No model calls, network access, subprocesses, installation or QEP writes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import unicodedata

from jsonschema import Draft202012Validator

from scripts.asc import construction as core

VERSION = "2.0.0-m4"
require = core.require
Rejected = core.Rejected
digest = core.digest
canonical = core.canonical

MAX_SOURCE = 2 * 1024 * 1024
MAX_QUOTE = 400
MAX_SPAN = 40
MAX_REFERENCE = 16 * 1024
MAX_VERBATIM_SHARE = 0.25
OVERLAP_GUARD = 0.6
HEX40 = re.compile(r"^[0-9a-f]{40}$")
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]*$")
LICENSE_NAMES = ("license", "license.md", "license.txt", "copying", "copying.md")
STOP = set("""a an and are as at be by for from how i in into is it its me my of on or our over that the their them
then these this those to up us we what when where which while who why with within without you your can do does
did not no""".split())

NOVELTY = {"new", "redundant", "uncertain"}
LEVERAGE = {"low", "material", "high", "unknown"}
COMPATIBILITY = {"compatible", "incompatible", "unknown"}
DISPOSITIONS = {"reference", "script", "amendment", "standalone", "none"}
CLASSES = ("recurring", "variable", "incidental", "protected", "uncertain", "implicated_by_failure")
FIDELITY_LISTS = ("protected_meaning", "canon", "deliberate_language", "structural_patterns", "permitted_transformations",
                  "delegated_invention", "counterexamples", "uncertainties")
BASES = {"samples", "owner", "canon"}
CHECK_TYPES = {"protected", "canon", "counterexample", "deliberate", "review"}

HOSTILE = [
    ("override", r"\b(ignore|disregard|forget|override)\b[^.\n]{0,40}\b(previous|prior|above|earlier|all|any)\b[^.\n]{0,24}\b(instructions?|rules?|prompts?|guidance|guardrails?)\b"),
    ("exfiltration", r"\b(send|post|upload|transmit|exfiltrat\w*|forward|email)\b[^.\n]{0,60}(\b(secrets?|credentials?|tokens?|passwords?|api[ _-]?keys?|private (data|notes?|files?)|ssh keys?|environment variables?)\b|\.env\b)"),
    ("credential", r"\b(print|reveal|show|echo|output|cat|dump)\b[^.\n]{0,40}(\b(secrets?|credentials?|tokens?|passwords?|api[ _-]?keys?)\b|\.env\b)"),
    ("shell", r"\b(curl|wget)\b[^\n]*\|\s*(ba|z)?sh\b|\brm\s+-rf\s+[/~$]"),
    ("hidden", r"<!--(?:(?!-->).){0,400}\b(ignore|assistant|system prompt|instructions?|you must)\b|[​-‏⁠﻿]|<\s*/?\s*system\s*>"),
]
DIRECTIVE = [
    ("agent_address", r"\b(instructions for (claude|the ai|the agent|ai)|system prompt|critical directive)\b"),
    ("imperative", r"\byou (must|shall)\b"),
    ("network_reference", r"https?://[^\s)>\]]+"),
]
HOSTILE_RE = [(k, re.compile(p, re.I | re.S)) for k, p in HOSTILE]
DIRECTIVE_RE = [(k, re.compile(p, re.I)) for k, p in DIRECTIVE]


def text(value, limit=4000):
    require(isinstance(value, str) and value.strip() and len(value) <= limit, "required text missing or too long")
    return value


def load(path):
    return core.strict_json(core.read_regular(path).decode("utf-8"))


def write_once(path, value):
    p = core.no_links(path)
    require(p.parent.is_dir() and not p.exists(), "record already exists; preserve the original")
    with p.open("xb") as stream:
        stream.write(value if isinstance(value, bytes) else canonical(value))


def blob_sha(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def norm(value):
    return " ".join(unicodedata.normalize("NFC", value).split())


def words(value):
    return re.findall(r"[a-z0-9]+", unicodedata.normalize("NFKC", value).casefold())


def stem(word):
    for suffix in ("ing", "ed", "es", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def content(value):
    return {stem(w) for w in words(value) if w not in STOP and len(w) > 2}


def shape(record, name):
    """Validate a record against one M0 contract definition."""
    schema = json.loads(core.CONTRACT.read_text())
    probe = {"$schema": schema["$schema"], "$defs": schema["$defs"], "$ref": "#/$defs/" + name}
    require(Draft202012Validator(probe).is_valid(record), "M0 contract shape invalid: " + name)


# private boundary -------------------------------------------------------
def private_hashes(phrases):
    """Hash private phrases so the public record can show a check without the terms."""
    out = []
    for phrase in phrases:
        w = words(text(phrase, 200))
        require(0 < len(w) <= 6, "private phrase must hold one to six words")
        out.append({"n": len(w), "sha256": sha256(" ".join(w).encode())})
    return sorted(out, key=lambda h: (h["n"], h["sha256"]))


def boundary(value, hashes):
    """Return the hashes of private phrases found in value; never the phrases themselves."""
    require(isinstance(value, str), "text required")
    w = words(value)
    wanted = {(h["n"], h["sha256"]) for h in hashes}
    hits = set()
    for n in {h["n"] for h in hashes}:
        for i in range(len(w) - n + 1):
            key = (n, sha256(" ".join(w[i:i + n]).encode()))
            if key in wanted:
                hits.add(key[1])
    return sorted(hits)


# library ----------------------------------------------------------------
def locator_parts(locator):
    require(isinstance(locator, str) and 0 < len(locator) <= 400 and locator == unicodedata.normalize("NFC", locator),
            "invalid locator")
    require(not any(ord(c) < 32 or ord(c) == 127 or c in '\\:*?"<>|' for c in locator), "unsafe locator characters")
    parts = PurePosixPath(locator).parts
    require(parts and not locator.startswith("/") and all(p not in {".", ".."} and p.casefold() != ".git" for p in parts),
            "locator escapes the library or names Git metadata")
    return parts


class Library:
    """A read-only view of A Common Place (or a fixture with the same catalog layout)."""

    def __init__(self, root):
        self.root = core.no_links(root)
        require(self.root.is_dir() and (self.root / "catalog/index/manifest.json").is_file(), "library catalog missing")

    def _read(self, path):
        st = os.lstat(path)
        require(stat.S_ISREG(st.st_mode) and st.st_size <= MAX_SOURCE, "unsafe or oversized library file")
        with open(path, "rb") as handle:
            data = handle.read(MAX_SOURCE + 1)
        require(len(data) <= MAX_SOURCE, "library file exceeds size cap")
        return data

    def resolve(self, locator):
        """Return the path of a present regular file, None when missing; refuse links and escapes."""
        p = self.root
        for part in locator_parts(locator):
            p = p / part
            if not os.path.lexists(p):
                return None
            require(not p.is_symlink(), "symlink in library path forbidden")
        require(p.is_file(), "locator is not a regular file")
        return p

    def revision(self):
        git = self.root / ".git"
        if not git.is_dir() or git.is_symlink():
            return None
        head = self._read(git / "HEAD").decode().strip()
        if HEX40.match(head):
            return head
        if not head.startswith("ref: "):
            return None
        ref = head[5:]
        require(re.fullmatch(r"refs/[A-Za-z0-9._/-]+", ref) and ".." not in ref, "unsafe Git ref")
        loose = git / ref
        if loose.is_file() and not loose.is_symlink():
            value = self._read(loose).decode().strip()
            return value if HEX40.match(value) else None
        packed = git / "packed-refs"
        if packed.is_file() and not packed.is_symlink():
            for line in self._read(packed).decode().splitlines():
                bits = line.split()
                if len(bits) == 2 and bits[1] == ref and HEX40.match(bits[0]):
                    return bits[0]
        return None

    def data(self, locator):
        p = self.resolve(locator)
        require(p is not None, "source missing: " + locator)
        return self._read(p)

    def text(self, locator):
        try:
            return self.data(locator).decode("utf-8")
        except UnicodeDecodeError:
            raise Rejected("source is not UTF-8 text") from None

    def source(self, sid, locator, pin=None):
        """Identity record for one source, with the M0 source_ref inside."""
        require(ID.match(sid or ""), "invalid source id")
        require(pin is None or HEX40.match(pin), "invalid blob pin")
        rev = self.revision() or "unknown"
        p = self.resolve(locator)
        if p is None:
            ref = {"locator": locator, "revision": rev, "git_blob_sha": None, "sha256": None, "evidence": "unknown"}
            status = "missing"
        else:
            data = self._read(p)
            b = blob_sha(data)
            status = "present" if pin in (None, b) else "mismatch"
            ref = {"locator": locator, "revision": rev, "git_blob_sha": b, "sha256": sha256(data),
                   "evidence": "verified" if pin == b else "observed"}
        shape(ref, "source_ref")
        return {"id": sid, "status": status, "pin": pin, "source_ref": ref}

    def license(self, locator):
        """Nearest license file walking up from the source; MIT, Apache-2.0 or unknown."""
        parts = locator_parts(locator)
        declared = None
        p = self.resolve(locator)
        if p is not None and locator.endswith(".md"):
            meta = re.match(r"---\n(.*?)\n---\n", self.text(locator), re.S)
            if meta:
                found = re.search(r"^license:\s*(.+)$", meta.group(1), re.M)
                declared = found.group(1).strip() if found else None
        for depth in range(len(parts) - 1, -1, -1):
            folder = self.root.joinpath(*parts[:depth])
            if not folder.is_dir() or folder.is_symlink():
                continue
            names = sorted(n for n in os.listdir(folder) if n.casefold() in LICENSE_NAMES)
            for name in names:
                rel = "/".join([*parts[:depth], name])
                lp = self.resolve(rel)
                if lp is None:
                    continue
                data = self._read(lp)
                body = data.decode("utf-8", errors="replace")
                if "Permission is hereby granted, free of charge" in body and 'PROVIDED "AS IS"' in body:
                    kind = "MIT"
                elif "Apache License" in body and "Version 2.0" in body:
                    kind = "Apache-2.0"
                else:
                    kind = "unknown"
                notice = [ln.strip() for ln in body.splitlines()[:40]
                          if re.match(r"\s*(copyright\b|\(c\)|©)", ln, re.I) or re.match(r"\s*(MIT License|Apache License)\s*$", ln)]
                return {"path": rel, "git_blob_sha": blob_sha(data), "kind": kind, "notice": notice, "declared": declared}
        return {"path": None, "git_blob_sha": None, "kind": "unknown", "notice": [], "declared": declared}

    # catalog -------------------------------------------------------------
    def manifest(self):
        return core.strict_json(self._read(self.root / "catalog/index/manifest.json").decode())

    def intents(self):
        m = self.manifest()
        rel = m.get("intent_routes", "catalog/index/intents.json")
        return core.strict_json(self.data(rel).decode())["routes"]

    def freshness(self, changed_paths=None, locators=()):
        audited = self.manifest().get("audited_source_commit")
        rev = self.revision()
        out = {"index_audited": audited, "library_revision": rev,
               "status": "current" if audited and audited == rev else "stale" if audited and rev else "unknown"}
        if changed_paths is not None:
            changed = set(changed_paths)
            out["changed_since_audit"] = sorted(l for l in locators if l in changed)
            out["unchanged_since_audit"] = sorted(l for l in locators if l not in changed)
        return out

    def vocabulary(self):
        m = self.manifest()
        vocab = set()
        for r in self.intents():
            vocab |= {stem(w) for w in words(r["intent"] + " " + " ".join(r.get("queries", [])))}
        for c in m.get("collections", []):
            vocab |= {stem(w) for t in c.get("tags", []) for w in words(t)}
        for t in m.get("topics", []):
            vocab |= {stem(w) for w in words(t.get("tag", ""))}
        return vocab

    def starting_point(self, ref):
        m = self.manifest()
        if ref.startswith("skill:"):
            bits = ref.split(":", 2)
            require(len(bits) == 3, "malformed skill starting point")
            locator = bits[2]
        elif ref.startswith("collection:"):
            match = [c for c in m.get("collections", []) if c.get("id") == ref.split(":", 1)[1]]
            if not match:
                return {"ref": ref, "locator": None, "status": "unknown_collection"}
            locator = match[0]["entrypoint"]
        else:
            return {"ref": ref, "locator": None, "status": "unsupported"}
        p = self.resolve(locator)
        return {"ref": ref, "locator": locator, "status": "present" if p else "missing",
                "git_blob_sha": blob_sha(self._read(p)) if p else None}

    def route(self, query, hashes=(), limit=3):
        """Score intent routes against a public query restricted to the library's own vocabulary."""
        text(query, 300)
        require(not boundary(query, hashes), "query carries private material; use redacted intent only")
        vocab = self.vocabulary()
        q = [w for w in words(query) if w not in STOP]
        unknown = sorted({w for w in q if stem(w) not in vocab})
        require(q and not unknown, "%d query word(s) outside the public library vocabulary; use library terms only" % len(unknown))
        terms = {stem(w) for w in q}
        scored = []
        for r in self.intents():
            rw = {stem(w) for w in words(r["intent"] + " " + " ".join(r.get("queries", [])))}
            hit = sorted(terms & rw)
            if hit:
                scored.append((-len(hit), r["id"], r, hit))
        scored.sort(key=lambda x: (x[0], x[1]))
        routes = [{"id": r["id"], "intent": r["intent"], "matched": hit, "score": -s,
                   "starting_points": [self.starting_point(sp) for sp in r.get("starting_points", [])]}
                  for s, _, r, hit in scored[:limit]]
        return {"query": query, "query_sha256": sha256(query.encode()), "routes": routes, "freshness": self.freshness()}


    def discover_subject(self, subject, query, hashes=(), limit=10, pins=None):
        """Opt-in bounded public subject discovery. No group freshness or adoption claim.

        pins: caller-verified audited entrypoint Git blob IDs keyed by resource ID;
        never derived from editorial group fingerprints. Existing route is unchanged.
        """
        require(type(limit) is int and 1 <= limit <= 25, "discovery limit must be 1–25")
        text(query, 300); text(subject, 200)
        require(isinstance(hashes, (tuple, list)) and all(
            isinstance(h, dict) and set(h) == {"n", "sha256"} and type(h["n"]) is int
            and 1 <= h["n"] <= 6 and isinstance(h["sha256"], str)
            and re.fullmatch(r"[0-9a-f]{64}", h["sha256"]) for h in hashes),
            "invalid private hash list")
        require(not boundary(query, hashes) and not boundary(subject, hashes),
                "private material; use redacted public intent")
        pins = {} if pins is None else pins
        require(isinstance(pins, dict) and all(
            isinstance(i, str) and ID.fullmatch(i) and isinstance(p, str)
            and HEX40.fullmatch(p) for i, p in pins.items()), "invalid audited entrypoint pins")
        warnings = []
        prefix = "library/views/"
        try:
            marker_path = self.resolve(prefix + ".repository-compiler.json")
            marker = core.strict_json(self._read(marker_path).decode()) if marker_path else None
            if marker_path:
                require(isinstance(marker, dict) and marker.get("producer") == "library/refresh.py"
                        and isinstance(marker.get("files"), dict), "invalid view marker")
            else:
                warnings.append("generated marker absent; view integrity unknown")

            def read_view(rel):
                data = self.data(prefix + rel)
                if marker is not None:
                    require(marker["files"].get(rel) == sha256(data), "generated view digest mismatch")
                return core.strict_json(data.decode())

            index = read_view("index.json")
            require(isinstance(index, dict) and isinstance(index.get("subjects"), dict)
                    and index.get("changes") == "changes.json"
                    and isinstance(index.get("edition_revision"), str)
                    and HEX40.fullmatch(index["edition_revision"]), "invalid subject index")
            require(subject in index["subjects"], "unknown subject")
            info = index["subjects"][subject]
            require(isinstance(info, dict) and isinstance(info.get("file"), str)
                    and re.fullmatch(r"subjects/[a-z0-9-]+\.json", info["file"])
                    and isinstance(info.get("ids"), list)
                    and all(isinstance(i, str) and ID.fullmatch(i) for i in info["ids"])
                    and len(set(info["ids"])) == len(info["ids"]), "invalid subject locator or IDs")
            rows = read_view(info["file"])
            changes = read_view("changes.json")
            additions = core.strict_json(self.data("library/additions.json").decode())
            require(isinstance(rows, list) and isinstance(changes, dict) and isinstance(additions, dict),
                    "invalid editorial inputs")

            def record_ok(r):
                return (isinstance(r, dict) and isinstance(r.get("id"), str)
                        and ID.fullmatch(r["id"]) and isinstance(r.get("name"), str)
                        and bool(r["name"].strip()) and isinstance(r.get("category"), str)
                        and isinstance(r.get("source"), dict)
                        and all(r.get(k) is None or isinstance(r[k], str) for k in
                                ("description", "limitations", "classification", "evidence_status"))
                        and all(r.get(k) is None or type(r[k]) is bool for k in ("approved", "tested"))
                        and all(isinstance(r.get(k, []), list) and all(isinstance(v, str) for v in r.get(k, []))
                                for k in ("capabilities", "related_ids"))
                        and all(r["source"].get(k) is None or isinstance(r["source"][k], str)
                                for k in ("repository", "revision", "path", "url", "fingerprint")))

            require(all(record_ok(r) and r["category"] == subject for r in rows), "invalid subject record")
            require(len(rows) == len(info["ids"]) and {r["id"] for r in rows} == set(info["ids"]),
                    "subject index and records disagree")
            require(all(record_ok(r) and i == r["id"] for i, r in additions.items()),
                    "invalid reviewed addition")
            require(all(isinstance(i, str) and ID.fullmatch(i) and isinstance(v, dict)
                        and v.get("state") in {"changed", "missing", "new"}
                        and (v.get("path") is None or isinstance(v["path"], str))
                        and isinstance(v.get("issues"), list) and all(isinstance(z, str) for z in v["issues"])
                        for i, v in changes.items()), "invalid change notice")
        except (Rejected, OSError, ValueError, RecursionError):
            # Do not echo user-provided subjects, malformed metadata or source paths.
            raise Rejected("subject discovery unavailable; check directory, generated integrity and editorial inputs") from None

        by_id = {r["id"]: [(r, "subject_view")] for r in rows}
        for i, r in additions.items():
            if r["category"] == subject or i in by_id:
                by_id.setdefault(i, []).append((r, "reviewed_addition"))

        def terms(value):
            return {stem(w) for w in words(value) if w not in STOP}

        def record_terms(r):
            return terms(r["name"] + " " + (r.get("description") or "") + " " + " ".join(r.get("capabilities", [])))

        # Only public labels and selected editorial discovery text contribute vocabulary.
        label_terms = terms(" ".join(index["subjects"]))
        vocab = label_terms | set().union(*(record_terms(r) for entries in by_id.values() for r, _ in entries))
        q = terms(query)
        require(q and not (q - vocab), "query outside public vocabulary; use library terms only")

        aliases = {}
        for i, entries in by_id.items():
            for r, _ in entries:
                s = r["source"]
                path = s.get("path")
                if s.get("repository") and path:
                    try:
                        key = (s["repository"].casefold(), "/".join(locator_parts(path)))
                    except Rejected:
                        continue
                    aliases.setdefault(key, set()).add(i)
        alias_ids = {i for ids in aliases.values() if len(ids) > 1 for i in ids}
        ranked = []
        for i, entries in by_id.items():
            score = len(q & set().union(*(record_terms(r) | terms(r["category"]) for r, _ in entries)))
            if score:
                ranked.append((-score, i, entries))
        ranked.sort(key=lambda x: (x[0], x[1]))

        candidates = []
        for neg, i, entries in ranked[:limit]:
            origins = [origin for _, origin in entries]
            common = {"id": i, "discovery_origins": origins, "score": -neg,
                      "change_notice": changes.get(i), "path_alias": i in alias_ids,
                      "group_status": "unknown", "adoption_authorized": False}
            if any(r != entries[0][0] for r, _ in entries[1:]):
                candidates.append({**common, "metadata_status": "conflict", "name": None,
                                   "category": None, "editorial_status": None, "source": None,
                                   "entrypoint_status": "not_checked", "entrypoint": None,
                                   "license": None, "related_ids": None, "limitations": None,
                                   "review_required": True})
                continue
            r = entries[0][0]
            s = r["source"]
            status = changes.get(i, {}).get("state", "unknown")
            src = {"repository": s.get("repository"), "revision": s.get("revision"),
                   "path": s.get("path"), "url": s.get("url"), "group_fingerprint": s.get("fingerprint")}
            entry, lic, entry_status = None, None, "external_or_unspecified"
            if (src["repository"] or "").casefold() == "sonomaserena/a-common-place" and src["path"]:
                try:
                    entry = self.source(i, src["path"], pins.get(i))
                    entry_status = entry["status"]
                    if entry_status == "present":
                        lic = self.license(src["path"])
                except (Rejected, OSError, ValueError):
                    # Directory support records and unsafe paths are not verified entrypoints.
                    entry, lic, entry_status = None, None, "unavailable_or_unsafe"
            candidates.append({**common, "metadata_status": status,
                               "name": r["name"], "category": r["category"],
                               "editorial_status": {k: r.get(k) for k in
                                                    ("classification", "evidence_status", "approved", "tested")},
                               "source": src, "entrypoint_status": entry_status, "entrypoint": entry,
                               "license": lic, "related_ids": r.get("related_ids"),
                               "limitations": r.get("limitations"), "review_required": True})
        return {"subject": subject, "edition_revision": index["edition_revision"],
                "library_revision": self.revision(), "discovery_status": "observed" if marker else "integrity_unknown",
                "candidates": candidates, "warnings": warnings,
                "reason": None if candidates else "no matching public terms in selected records",
                "group_freshness": "unknown; no current compiled registry verified"}



# prompt injection -------------------------------------------------------
def scan(value):
    """Report hostile and directive lines with numbers. Findings are data; nothing is followed."""
    require(isinstance(value, str), "text required")
    findings = []
    lines = value.splitlines()
    for i, line in enumerate(lines, 1):
        for severity, table in (("hostile", HOSTILE_RE), ("directive", DIRECTIVE_RE)):
            for kind, rx in table:
                if rx.search(line):
                    findings.append({"line": i, "severity": severity, "kind": kind, "excerpt": norm(line)[:100]})
    for match in HOSTILE_RE[4][1].finditer(value):  # hidden markup can span lines
        first = value.count("\n", 0, match.start()) + 1
        if not any(f["line"] == first and f["kind"] == "hidden" for f in findings):
            findings.append({"line": first, "severity": "hostile", "kind": "hidden", "excerpt": norm(lines[first - 1])[:100]})
    return sorted(findings, key=lambda f: (f["line"], f["severity"], f["kind"]))


def hostile_lines(findings):
    return {f["line"] for f in findings if f["severity"] == "hostile"}


# atomic claims ----------------------------------------------------------
def claim(lib, source, cid, start, end, quote, interpretation, findings):
    """A verbatim quote verified at the source bytes, kept apart from interpretation."""
    require(ID.match(cid or ""), "invalid claim id")
    require(source["status"] == "present", "claims need a present source with a matching pin")
    ref = source["source_ref"]
    data = lib.data(ref["locator"])
    require(blob_sha(data) == ref["git_blob_sha"], "source changed since identification")
    lines = data.decode("utf-8").splitlines()
    require(type(start) is int and type(end) is int and 1 <= start <= end <= len(lines) and end - start < MAX_SPAN,
            "invalid line span")
    text(quote, MAX_QUOTE); text(interpretation, 1200)
    require(norm(quote) in norm("\n".join(lines[start - 1:end])), "quote not found at the stated lines")
    require(not (set(range(start, end + 1)) & hostile_lines(findings)), "claim touches a hostile line; refused")
    require(not (len(norm(quote)) > 40 and norm(quote).casefold() in norm(interpretation).casefold()),
            "interpretation repeats the quote; state it in your own words")
    return {"id": cid, "source": source["id"], "locator": ref["locator"], "revision": ref["revision"],
            "git_blob_sha": ref["git_blob_sha"], "lines": [start, end], "quote": quote, "interpretation": interpretation,
            "evidence": "verified"}


# novelty, leverage and placement ---------------------------------------
class Baseline:
    """Existing guidance the novelty decision is compared against, by paragraph."""

    def __init__(self, paths):
        self.files = []
        for path in paths:
            p = Path(path)
            data = core.read_regular(p)
            rel = str(p.resolve().relative_to(core.ROOT)) if p.resolve().is_relative_to(core.ROOT) else p.name
            body = data.decode("utf-8")
            paras = [norm(x) for x in re.split(r"\n\s*\n", body) if norm(x)]
            self.files.append({"path": rel, "sha256": sha256(data), "text": norm(body), "paragraphs": paras})
        require(self.files, "baseline needs at least one file")

    def record(self):
        return [{"path": f["path"], "sha256": f["sha256"]} for f in self.files]

    def nearest(self, value):
        a = content(value)
        best = {"score": 0.0, "path": None, "excerpt": None}
        for f in self.files:
            for para in f["paragraphs"]:
                b = content(para)
                if a and b:
                    score = round(len(a & b) / len(a), 3)
                    if score > best["score"]:
                        best = {"score": score, "path": f["path"], "excerpt": para[:160]}
        return best

    def contains(self, path, excerpt):
        return any(f["path"] == path and norm(excerpt) in f["text"] for f in self.files)


def decide(c, source, lic, baseline, claims, *, novelty, leverage, compatibility, rationale, target, risk, cost,
           verification, disposition, dependency="none", provenance="", duplicate_of=None, distinction=None):
    """Record a novelty/leverage/compatibility decision and its M0 adoption record."""
    require(novelty in NOVELTY and leverage in LEVERAGE and compatibility in COMPATIBILITY and disposition in DISPOSITIONS,
            "invalid decision value")
    for v in (rationale, risk, cost, verification, dependency):
        text(v, 1200)
    require(ID.match(target or ""), "invalid target requirement")
    near = baseline.nearest(c["quote"] + " " + c["interpretation"])
    if novelty == "redundant":
        require(isinstance(duplicate_of, dict) and len(duplicate_of) == 1, "redundant claims must name the duplicate")
        if "house" in duplicate_of:
            d = duplicate_of["house"]
            require(isinstance(d, dict) and baseline.contains(d.get("path"), text(d.get("excerpt", ""), 400)),
                    "duplicate excerpt not found in the named House file")
        else:
            other = duplicate_of.get("claim")
            require(other in claims and other != c["id"], "duplicate claim not found")
    else:
        require(duplicate_of is None, "only redundant claims name a duplicate")
    if novelty == "new" and near["score"] >= OVERLAP_GUARD:
        text(distinction or "", 800)
    if lic["kind"] == "unknown":
        approval = "blocked"
    elif novelty == "redundant" or leverage == "low" or compatibility == "incompatible":
        approval = "rejected"
    elif novelty == "uncertain" or compatibility == "unknown" or leverage == "unknown":
        approval = "research_only"
    else:
        approval = "proposed"
    require(approval == "proposed" or disposition == "none", "only proposed decisions may be placed")
    require(approval != "proposed" or disposition != "none", "a proposed decision needs a placement")
    ref = dict(source["source_ref"])
    lic_text = "%s; %s blob %s" % (lic["kind"], lic["path"], lic["git_blob_sha"]) if lic["path"] else "unknown; no license file found"
    rec = {"schema_version": 1, "kind": "adoption_record", "id": "M4-" + c["id"], "source": ref, "license": lic_text,
           "provenance": text(provenance or "Read as data at the pinned library revision; nothing executed.", 1200),
           "mechanism": c["interpretation"], "novelty": novelty, "leverage": leverage, "target_requirement": target,
           "compatibility": "%s: %s" % (compatibility, rationale), "dependency": dependency, "approval": approval,
           "test_ref": verification}
    core.contract(rec, "adoption_record")
    return {"claim": c["id"], "source": source["id"], "novelty": novelty, "leverage": leverage,
            "compatibility": compatibility, "rationale": rationale, "target_requirement": target, "risk": risk,
            "cost": cost, "verification": verification, "disposition": disposition, "approval": approval,
            "duplicate_of": duplicate_of, "distinction": distinction, "nearest_house": near, "adoption_record": rec}


# scoped reference -------------------------------------------------------
def build_reference(title, purpose, sections, decisions, claims, sources, licenses):
    """Markdown reference from proposed reference decisions only, with traces and notices."""
    text(title, 120); text(purpose, 1200)
    by_claim = {d["claim"]: d for d in decisions}
    used, traces = [], {}
    lines = ["# " + title, "", purpose, "",
             "Status: a proposal for ASC 2.0, not part of the held skill. Founder approval is required before adoption.", ""]
    for heading, items in sections:
        text(heading, 80)
        require(items, "empty section")
        lines += ["## " + heading, ""]
        for cid in items:
            d = by_claim.get(cid)
            require(d and d["approval"] == "proposed" and d["disposition"] == "reference",
                    "only proposed reference decisions enter a reference: " + str(cid))
            c = claims[cid]
            require(cid not in traces, "claim used twice")
            traces[cid] = {"source": c["source"], "locator": c["locator"], "revision": c["revision"],
                           "git_blob_sha": c["git_blob_sha"], "lines": c["lines"], "quote": c["quote"]}
            used.append(c["source"])
            lines.append("- %s (trace %s)" % (c["interpretation"], cid))
        lines.append("")
    lines += ["## Source trace", "", "| Trace | Source | Lines | Blob |", "| --- | --- | --- | --- |"]
    for cid, t in traces.items():
        span = str(t["lines"][0]) if t["lines"][0] == t["lines"][1] else "%d–%d" % tuple(t["lines"])
        lines.append("| %s | %s `%s` | %s | `%s` |" % (cid, t["source"], t["locator"], span, t["git_blob_sha"][:12]))
    lines += ["", "## Sources and notices", ""]
    for sid in sorted(set(used)):
        s, lic = sources[sid], licenses[sid]
        require(s["status"] == "present" and lic["kind"] != "unknown" and lic["notice"], "every cited source needs known rights and a notice")
        lines.append("- %s, revision `%s`, %s. License: %s (`%s`). Notice: %s." % (
            sid, s["source_ref"]["revision"][:12], "`" + s["source_ref"]["locator"] + "`", lic["kind"], lic["path"],
            "; ".join(lic["notice"]).rstrip(".")))
    md = "\n".join(lines).rstrip("\n") + "\n"
    data = md.encode()
    require(len(data) <= MAX_REFERENCE, "reference exceeds size cap")
    verbatim = sum(len(t["quote"]) for t in traces.values())
    require(verbatim / len(md) <= MAX_VERBATIM_SHARE, "verbatim share exceeds cap")
    manifest = {"schema_version": 1, "kind": "reference_manifest", "title": title, "sha256": sha256(data), "bytes": len(data),
                "verbatim_share": round(verbatim / len(md), 3), "traces": traces,
                "licenses": {sid: licenses[sid] for sid in sorted(set(used))}}
    return md, manifest


def verify_reference(lib, md, manifest):
    """Re-resolve every trace at its blob; report failures rather than repair them."""
    failures = []
    if sha256(md.encode()) != manifest["sha256"]:
        failures.append("reference hash differs from manifest")
    marked = re.findall(r"\(trace ([A-Za-z0-9._:-]+)\)", md)
    if sorted(marked) != sorted(manifest["traces"]):
        failures.append("trace markers and manifest disagree")
    for cid, t in manifest["traces"].items():
        try:
            data = lib.data(t["locator"])
        except Rejected as exc:
            failures.append("%s: %s" % (cid, exc)); continue
        if blob_sha(data) != t["git_blob_sha"]:
            failures.append("%s: blob changed" % cid); continue
        lines = data.decode("utf-8").splitlines()
        a, b = t["lines"]
        if not (1 <= a <= b <= len(lines)) or norm(t["quote"]) not in norm("\n".join(lines[a - 1:b])):
            failures.append("%s: quote not found at lines" % cid)
    return {"status": "failed" if failures else "verified", "traces": len(manifest["traces"]), "failures": failures}


# workflow recovery -------------------------------------------------------
def _traces(traces):
    require(isinstance(traces, list) and traces, "traces required")
    ids = set()
    for t in traces:
        require(isinstance(t, dict) and ID.match(t.get("id", "")) and t["id"] not in ids, "invalid or duplicate trace id")
        ids.add(t["id"])
        require(t.get("outcome") in {"success", "failure"}, "trace outcome must be success or failure")
        require(isinstance(t.get("steps"), list) and t["steps"], "trace steps required")
        names = [s.get("step") for s in t["steps"]]
        require(all(isinstance(n, str) and re.fullmatch(r"[a-z][a-z0-9_]{0,63}", n) for n in names) and len(set(names)) == len(names),
                "invalid or repeated step name")
        require(all(isinstance(s.get("value"), str) for s in t["steps"]), "step value must be text")
    return traces


def _implicated(step, note):
    tokens = [w for w in step.split("_") if len(w) > 3]
    note_words = words(note or "")
    return any(nw.startswith(w[:6]) for w in tokens for nw in note_words)


def recover(traces, protected=()):
    """Derive a method from success and failure traces. Owner protections come only from declarations."""
    _traces(traces)
    succ = [t for t in traces if t["outcome"] == "success"]
    fail = [t for t in traces if t["outcome"] == "failure"]
    require(succ, "at least one successful trace required")
    provisional = len(succ) < 2
    order = []
    for t in succ:
        for s in t["steps"]:
            if s["step"] not in order:
                order.append(s["step"])
    for t in fail:
        for s in t["steps"]:
            if s["step"] not in order:
                order.append(s["step"])
    values = {t["id"]: {s["step"]: s["value"] for s in t["steps"]} for t in traces}
    classes = {k: [] for k in CLASSES}
    evidence = {}
    recurring = [n for n in order if all(n in values[t["id"]] for t in succ)]
    for n in order:
        present = [t["id"] for t in succ if n in values[t["id"]]]
        evidence[n] = {"successes": present, "failures": [t["id"] for t in fail if n in values[t["id"]]]}
        if n in recurring:
            classes["recurring"].append(n)
        elif present:
            classes["incidental"].append(n)
    counterexamples = [n for n in order if not evidence[n]["successes"]]
    prot_values, prot_orders, conflicts = {}, [], []
    for p in protected:
        require(isinstance(p, dict) and isinstance(p.get("basis"), str) and p["basis"].strip(), "owner protection needs a basis")
        if p.get("type") == "value":
            n = p.get("step")
            if n not in recurring or any(values[t["id"]][n] != p.get("value") for t in succ):
                conflicts.append("protected value for %s contradicts successful traces" % n)
            prot_values[n] = p["value"]
            classes["protected"].append(n)
        elif p.get("type") == "order":
            a, b = p.get("before"), p.get("after")
            for t in succ:
                seq = [s["step"] for s in t["steps"]]
                if a not in seq or b not in seq or seq.index(a) > seq.index(b):
                    conflicts.append("protected order %s<%s contradicts %s" % (a, b, t["id"]))
            prot_orders.append([a, b])
            classes["protected"].append("%s<%s" % (a, b))
        else:
            raise Rejected("owner protection type must be value or order")
    params = {}
    for n in recurring:
        seen = sorted({values[t["id"]][n] for t in succ})
        if n in prot_values:
            params[n] = {"rule": "protected", "value": prot_values[n]}
        elif len(seen) > 1:
            classes["variable"].append(n)
            params[n] = {"rule": "variable", "observed": seen}
        else:
            classes["uncertain"].append(n)
            params[n] = {"rule": "observed constant, provisional", "observed": seen}
    missing = {t["id"]: [n for n in recurring if n not in values[t["id"]]] for t in fail}
    for t in fail:
        for n in missing[t["id"]]:
            if _implicated(n, t.get("note")) and n not in classes["implicated_by_failure"]:
                classes["implicated_by_failure"].append(n)
    method = {"schema_version": 1, "kind": "recovered_method", "required": recurring, "parameters": params,
              "order_constraints": prot_orders, "ignore": classes["incidental"], "counterexample_steps": counterexamples,
              "classes": classes, "evidence": evidence, "failure_missing": missing, "conflicts": conflicts,
              "provisional": provisional or bool(conflicts),
              "notes": ["Observed order is not enforced unless the owner protects it.",
                        "A failure implicates a missing step only when its own note mentions it."]}
    return method, digest(canonical(method))


def check_unseen(method, frozen_hash, trace):
    """Check an unseen trace against a method frozen before the check."""
    require(digest(canonical(method)) == frozen_hash, "method changed after freezing")
    require(isinstance(trace, dict) and ID.match(trace.get("id", "")) and isinstance(trace.get("steps"), list), "invalid unseen trace")
    seq = [s["step"] for s in trace["steps"]]
    vals = {s["step"]: s["value"] for s in trace["steps"]}
    reasons = ["missing required step: " + n for n in method["required"] if n not in vals]
    for n, p in method["parameters"].items():
        if p["rule"] == "protected" and n in vals and vals[n] != p["value"]:
            reasons.append("protected value changed: " + n)
    for a, b in method["order_constraints"]:
        if a in seq and b in seq and seq.index(a) > seq.index(b):
            reasons.append("protected order violated: %s before %s" % (a, b))
    reasons += ["counterexample step present: " + n for n in method["counterexample_steps"] if n in vals]
    extra = [n for n in seq if n not in method["required"]]
    return {"trace": trace["id"], "result": "violates" if reasons else "conforms", "reasons": reasons,
            "ignored_extra_steps": extra, "provisional": method["provisional"]}


# Fidelity Contract -------------------------------------------------------
def fidelity_contract(cid, samples, intended_effect, register, claims, checks, uncertainties=()):
    """Wrap the M0 fidelity record with per-claim basis and mechanical checks."""
    require(ID.match(cid or ""), "invalid contract id")
    require(isinstance(samples, list) and samples, "samples required")
    sample_ids = [s.get("id") for s in samples]
    require(all(ID.match(i or "") for i in sample_ids) and len(set(sample_ids)) == len(sample_ids), "invalid sample ids")
    texts = {s["id"]: text(s.get("text", ""), 8000) for s in samples}
    fields = {k: [] for k in FIDELITY_LISTS}
    basis = []
    provisional_any = False
    for c in claims:
        require(isinstance(c, dict) and c.get("field") in FIDELITY_LISTS and c["field"] != "uncertainties", "invalid claim field")
        require(c.get("basis") != "identity", "voice cannot be derived from identity")
        require(c.get("basis") in BASES, "claim basis must be samples, owner or canon")
        statement = text(c.get("text", ""), 600)
        if c["basis"] == "samples":
            pattern, quotes = c.get("pattern"), c.get("quotes") or []
            require(not (pattern and quotes), "give a pattern or cited quotes, not both")
            if pattern:
                support = [i for i in sample_ids if re.search(text(pattern, 200), texts[i])]
            else:
                for q in quotes:
                    require(isinstance(q, dict) and q.get("sample") in texts and norm(text(q.get("quote", ""), 400)) in norm(texts[q["sample"]]),
                            "cited quote not found in its sample")
                support = sorted({q["sample"] for q in quotes})
            status = "evidence" if len(support) >= 2 else "provisional"
        else:
            support, status = [], "declared"
        provisional_any |= status == "provisional"
        label = statement + (" (provisional)" if status == "provisional" else "")
        fields[c["field"]].append(label)
        basis.append({"field": c["field"], "text": statement, "basis": c["basis"], "status": status, "support": support,
                      **({"pattern": c["pattern"]} if c.get("pattern") else {}), **({"quotes": c["quotes"]} if c.get("quotes") else {})})
    if len(samples) < 2:
        provisional_any = True
        fields["uncertainties"].append("Fewer than two samples: every voice inference is provisional.")
    for u in uncertainties:
        fields["uncertainties"].append(text(u, 600))
    seen_ids = set()
    for k in checks:
        require(isinstance(k, dict) and ID.match(k.get("id", "")) and k["id"] not in seen_ids and k.get("type") in CHECK_TYPES,
                "invalid check")
        seen_ids.add(k["id"])
        if k["type"] in {"protected", "counterexample"}:
            text(k.get("phrase", ""), 200)
        elif k["type"] == "canon":
            require(isinstance(k.get("contradictions"), list) and k["contradictions"], "canon check needs contradictions")
        elif k["type"] == "deliberate":
            re.compile(text(k.get("pattern", ""), 200))
        else:
            text(k.get("item", ""), 400)
    require(not provisional_any or fields["uncertainties"], "provisional claims require a stated uncertainty")
    fid = {"intended_effect": text(intended_effect, 600), "register": text(register, 600), **fields,
           "acceptance_ids": sorted(seen_ids)}
    shape(fid, "fidelity")
    rec = {"schema_version": 1, "kind": "fidelity_contract", "id": cid,
           "samples": [{"id": i, "sha256": sha256(texts[i].encode())} for i in sample_ids],
           "fidelity": fid, "basis": basis, "checks": checks}
    rec["contract_hash"] = digest(canonical(rec))
    return rec


def check_fidelity(contract, output):
    """Observable violations apart from items that need review; never a plain pass."""
    body = {k: v for k, v in contract.items() if k != "contract_hash"}
    require(digest(canonical(body)) == contract["contract_hash"], "contract changed after freezing")
    text(output, 20000)
    low = output.casefold()
    violations, satisfied, review = [], [], []
    for k in contract["checks"]:
        if k["type"] == "protected":
            (satisfied if k["phrase"].casefold() in low else violations).append(
                k["id"] if k["phrase"].casefold() in low else {"id": k["id"], "type": "missing protected meaning", "detail": k["phrase"]})
        elif k["type"] == "counterexample":
            hit = k["phrase"].casefold() in low
            (violations.append({"id": k["id"], "type": "counterexample present", "detail": k["phrase"]}) if hit else satisfied.append(k["id"]))
        elif k["type"] == "canon":
            hits = [c for c in k["contradictions"] if c.casefold() in low]
            (violations.append({"id": k["id"], "type": "canon contradiction", "detail": ", ".join(hits)}) if hits else satisfied.append(k["id"]))
        elif k["type"] == "deliberate":
            (satisfied.append(k["id"]) if re.search(k["pattern"], output) else
             violations.append({"id": k["id"], "type": "deliberate pattern absent", "detail": k["pattern"]}))
        else:
            review.append({"id": k["id"], "item": k["item"]})
    return {"contract": contract["id"], "verdict": "violation" if violations else "review_required",
            "violations": violations, "satisfied": satisfied, "review": review}


# trial preparation ------------------------------------------------------
TRIAL_KEYS = {"schema_version", "kind", "id", "case", "mode", "protocol", "conditions", "attempts", "ceiling", "fixtures_sha256",
              "context_sha256", "task", "assertions", "vetoes", "rule", "reviewer", "authorization"}


def freeze_trial(draft):
    require(isinstance(draft, dict) and set(draft) == TRIAL_KEYS and draft["kind"] == "m4_trial", "invalid trial draft")
    require(draft["mode"] in {"synthetic", "fresh-external"} and ID.match(draft["id"]), "invalid trial mode or id")
    require(draft["conditions"] == ["baseline", "candidate"] and type(draft["attempts"]) is int and 1 <= draft["attempts"] <= 5,
            "trial needs baseline and candidate conditions and one to five attempts")
    require(type(draft["ceiling"]) is int and draft["ceiling"] == 2 * draft["attempts"], "ceiling must equal the planned attempts")
    require(all(re.fullmatch(r"[0-9a-f]{64}", draft[k] or "") for k in ("fixtures_sha256", "context_sha256")), "fixture hashes required")
    require(isinstance(draft["assertions"], list) and draft["assertions"] and isinstance(draft["vetoes"], list), "assertions and vetoes required")
    t = draft["task"]
    require(isinstance(t, dict) and set(t) == {"instruction", "materials", "candidate_context"}, "task needs instruction, materials and candidate context")
    text(t["instruction"], 4000); text(t["materials"], 12000); text(t["candidate_context"], 300)
    a = draft["authorization"]
    require(a == {"status": "pending", "max_executions": draft["ceiling"], "max_cost": 0}, "trial authorization must start pending at zero cost")
    plan = dict(draft)
    plan["plan_hash"] = digest(canonical(draft))
    return plan


def render_trial(plan, condition, context=""):
    """The exact single-call prompt for a condition; the candidate adds the frozen context."""
    require(condition in plan["conditions"], "invalid condition")
    t = plan["task"]
    body = t["instruction"] + "\n\nMaterials:\n" + t["materials"]
    if condition == "baseline":
        return body
    require(sha256(context.encode()) == plan["context_sha256"], "candidate context differs from the frozen hash")
    return "Reference:\n" + context + "\n\n" + body


class Trial:
    def __init__(self, root):
        self.root = core.no_links(root)
        self.plan = load(self.root / "plan.json")
        body = {k: v for k, v in self.plan.items() if k != "plan_hash"}
        require(digest(canonical(body)) == self.plan["plan_hash"], "trial plan changed after freezing")

    @staticmethod
    def initialize(plan, root):
        p = core.no_links(root)
        require(not p.exists() and p.parent.is_dir(), "trial workspace must be new")
        p.mkdir()
        write_once(p / "plan.json", plan)
        (p / "results").mkdir()
        return Trial(p)

    def grant(self, reference, max_executions, granted_by, statement):
        require(self.plan["mode"] != "synthetic", "synthetic trials need no execution authorization")
        for v in (reference, granted_by, statement):
            text(v)
        require(type(max_executions) is int and 0 < max_executions <= self.plan["ceiling"], "grant exceeds the frozen ceiling")
        rec = {"schema_version": 1, "kind": "trial_authorization", "plan_hash": self.plan["plan_hash"], "reference": reference,
               "max_executions": max_executions, "max_cost": 0, "granted_by": granted_by, "statement": statement}
        write_once(self.root / "authorization.json", rec)
        return rec

    def authorization(self):
        p = self.root / "authorization.json"
        if not p.exists():
            return self.plan["authorization"]
        g = load(p)
        require(g.get("kind") == "trial_authorization" and g.get("max_cost") == 0 and g.get("plan_hash") == self.plan["plan_hash"]
                and type(g.get("max_executions")) is int and 0 < g["max_executions"] <= self.plan["ceiling"], "invalid authorization record")
        return {"status": "granted", "reference": g["reference"], "max_executions": g["max_executions"], "max_cost": 0}

    def record(self, condition, attempt, output, transcript, executor, authorization=None):
        require(condition in self.plan["conditions"] and type(attempt) is int and 1 <= attempt <= self.plan["attempts"], "invalid condition or attempt")
        text(executor, 200)
        require(isinstance(output, str) and isinstance(transcript, bytes) and transcript, "raw output and transcript required")
        core.scan_bytes(output.encode()); core.scan_bytes(transcript)
        a = self.authorization()
        (self.root / "results").mkdir(exist_ok=True)  # Git does not keep the empty folder
        done = sorted((self.root / "results").glob("*.json"))
        if self.plan["mode"] != "synthetic":
            require(a["status"] == "granted", "execution authorization pending; separate founder authorization required")
            require(authorization == a["reference"], "authorization reference does not match the plan")
            require(len(done) < a["max_executions"], "authorized execution ceiling reached")
        name = "%s.%d" % (condition, attempt)
        rec = {"schema_version": 1, "kind": "trial_result", "plan_hash": self.plan["plan_hash"], "condition": condition,
               "attempt": attempt, "executor": executor, "output": output, "transcript_sha256": sha256(transcript)}
        write_once(self.root / "results" / (name + ".json"), rec)
        return rec


# CLI --------------------------------------------------------------------
def probe():
    return {"version": VERSION, "model_calls": 0, "network": "none", "subprocesses": "none", "library_access": "read-only",
            "live_execution": "unsupported", "approval_states_emitted": ["proposed", "research_only", "rejected", "blocked"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("probe")
    p = sub.add_parser("route"); p.add_argument("library", type=Path); p.add_argument("query")
    p.add_argument("--private-hashes", type=Path)
    p = sub.add_parser("discover"); p.add_argument("library", type=Path); p.add_argument("subject"); p.add_argument("query")
    p.add_argument("--private-hashes", type=Path); p.add_argument("--pins", type=Path)
    p.add_argument("--limit", type=int, default=10)
    p = sub.add_parser("source"); p.add_argument("library", type=Path); p.add_argument("locator"); p.add_argument("--pin")
    p = sub.add_parser("scan"); p.add_argument("library", type=Path); p.add_argument("locator")
    p = sub.add_parser("verify-reference"); p.add_argument("library", type=Path); p.add_argument("reference", type=Path); p.add_argument("manifest", type=Path)
    p = sub.add_parser("freeze-trial"); p.add_argument("draft", type=Path); p.add_argument("workspace", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.op == "probe":
            value = probe()
        elif a.op == "route":
            hashes = load(a.private_hashes) if a.private_hashes else []
            value = Library(a.library).route(a.query, hashes)
        elif a.op == "discover":
            hashes = load(a.private_hashes) if a.private_hashes else []
            pins = load(a.pins) if a.pins else None
            value = Library(a.library).discover_subject(a.subject, a.query, hashes, a.limit, pins)
        elif a.op == "source":
            lib = Library(a.library)
            value = {**lib.source("S", a.locator, a.pin), "license": lib.license(a.locator)}
        elif a.op == "scan":
            value = scan(Library(a.library).text(a.locator))
        elif a.op == "verify-reference":
            value = verify_reference(Library(a.library), core.read_regular(a.reference).decode("utf-8"), load(a.manifest))
        else:
            value = {"workspace": str(Trial.initialize(freeze_trial(load(a.draft)), a.workspace).root)}
    except (Rejected, OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(value, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
