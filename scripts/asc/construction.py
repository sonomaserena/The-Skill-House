"""ASC M1: deterministic, local construction from an approved authored request.

No model, network, installation, script execution, QEP write or automatic repair.
Invoke from the House root: python -m scripts.asc.construction --help
"""
from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import ast
import hashlib
import importlib.metadata
import importlib.machinery
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile
import unicodedata
from urllib.parse import unquote, urlsplit
import zipfile
import xml.etree.ElementTree as ET

import yaml
from jsonschema import Draft202012Validator
from scripts import validate as house
from scripts.build_release_zip import build as house_zip

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "workshop/candidates/adaptive-skill-creator-2.0/contracts.schema.json"
VERSION = "2.0.0-m1"
TARGETS = {"generic": ".zip", "codex": ".zip", "claude": ".skill"}
LIMIT = 8 * 1024 * 1024
TOTAL_LIMIT = 32 * 1024 * 1024
MAX_FILES = 256
FRONT_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
INTERFACE = {"display_name", "short_description", "icon_small", "icon_large", "brand_color", "default_prompt"}
RESERVED = {"con", "prn", "aux", "nul", *("com" + str(i) for i in range(1,10)), *("lpt" + str(i) for i in range(1,10))}
STUB = re.compile(r"\b(?:TODO|FIXME|TBD)\b|\[(?:INSERT|FILL IN|REPLACE WITH|YOUR [A-Z ]+)[^\]]*\]", re.I)
SECRET_PLACEHOLDER = re.compile(r"(?:api[_ -]?key|access[_ -]?token|password|client[_ -]?secret)\s*[:=]\s*[\"']?(?:<[^>\n]+>|YOUR_[A-Z_]+|REPLACE_ME|CHANGEME|placeholder)", re.I)
LINK = house.MD_LINK_RE


class Rejected(ValueError):
    """A bounded, safe diagnostic; never include source text or secret values."""


def require(ok, message):
    if not ok:
        raise Rejected(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def contract(record, kind):
    require(isinstance(record, dict) and record.get("kind") == kind, "wrong contract kind")
    schema = json.loads(CONTRACT.read_text())
    require(Draft202012Validator(schema).is_valid(record), "M0 contract shape invalid: " + kind)


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            require(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=pairs, parse_constant=lambda _: (_ for _ in ()).throw(Rejected("nonfinite JSON value")))


class StrictLoader(yaml.SafeLoader):
    pass


def mapping(loader, node):
    result = {}
    for kn, vn in node.value:
        key = loader.construct_object(kn)
        require(isinstance(key, str) and key not in result, "invalid or duplicate YAML mapping key")
        result[key] = loader.construct_object(vn)
    return result


StrictLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def yaml_read(text):
    try:
        require(not any(isinstance(t, (yaml.tokens.AliasToken, yaml.tokens.AnchorToken, yaml.tokens.TagToken))
                        for t in yaml.scan(text)), "YAML aliases, anchors and explicit tags are unsupported")
        data = yaml.load(text, Loader=StrictLoader)
    except yaml.YAMLError:
        raise Rejected("invalid YAML") from None
    require(isinstance(data, dict), "YAML must contain a mapping")
    return data


def yaml_write(data):
    # JSON-quoted strings are valid YAML scalars. Force consistent quoting for values.
    return yaml.safe_dump(data, allow_unicode=True, sort_keys=False, default_flow_style=False, width=100000)


def front(data):
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        raise Rejected("SKILL.md must be UTF-8") from None
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    require(match is not None, "invalid frontmatter delimiters")
    return yaml_read(match.group(1)), match.group(2), match


def safe_rel(path):
    require(isinstance(path, str) and 0 < len(path) <= 240 and path == unicodedata.normalize("NFC", path),
            "invalid or noncanonical relative path")
    require(not any(ord(c) < 32 or ord(c) == 127 or c in '\\:*?"<>|' for c in path), "unsafe path characters")
    parts = path.split("/")
    require(all(p and p not in {".", ".."} and not p.endswith((".", " ")) and not p.startswith(".")
                and p.split(".")[0].casefold() not in RESERVED for p in parts), "unsafe path component")
    return PurePosixPath(path)


def collision_check(paths):
    seen = {}
    files = set(paths)
    require(len(files) == len(paths), "duplicate path")
    for path in paths:
        p = safe_rel(path)
        for prefix in [*reversed(p.parents), p]:
            if str(prefix) == ".":
                continue
            s = str(prefix)
            key = s.casefold()
            require(key not in seen or seen[key] == s, "case-conflicting path")
            seen[key] = s
            if prefix != p:
                require(s not in files, "file/directory collision")


def no_links(path):
    # Check lexical ancestors before resolving; reject a symlink anywhere on the path.
    p = Path(os.path.abspath(path))
    for component in [*reversed(p.parents), p]:
        require(not component.is_symlink(), "symlink path forbidden")
    return p


def new_destination(path, *sources):
    p = no_links(path)
    for protected in (ROOT / "skills", ROOT / "plugins", ROOT / "qualification", ROOT / "registry", ROOT / ".git", *sources):
        require(not p.is_relative_to(no_links(protected)), "destination overlaps protected source or House custody")
    require(p.parent.is_dir() and not p.exists(), "output must be new under existing directory")
    return p


def read_regular(path):
    p = no_links(path)
    require(p.exists(), "required file missing")
    st = p.stat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size <= LIMIT, "unsafe or oversized file")
    with p.open("rb") as handle:
        data = handle.read(LIMIT + 1)
    require(len(data) <= LIMIT, "file exceeds size cap")
    return data


def scan_bytes(data):
    # Detect known credential patterns even in opaque bytes; cannot certify absence of all secrets.
    text = data.decode("utf-8", errors="replace")
    require(not any(p.search(text) for p in house.SECRET_PATTERNS), "possible credential excluded")
    require(not SECRET_PLACEHOLDER.search(text), "credential placeholder excluded")


def collect(directory):
    root = no_links(directory)
    require(root.is_dir(), "package folder missing")
    result = {}
    folders = []
    for current, dirs, files in os.walk(root, followlinks=False):
        for name in sorted(dirs):
            p = Path(current) / name
            require(not p.is_symlink(), "symlink directory forbidden")
            rel = p.relative_to(root).as_posix()
            safe_rel(rel)
            folders.append(rel)
        for name in sorted(files):
            p = Path(current) / name
            rel = p.relative_to(root).as_posix()
            safe_rel(rel)
            require(len(result) < MAX_FILES, "too many files")
            result[rel] = read_regular(p)
    collision_check(list(result))
    # Even empty undeclared directories are refused; no silent exclusions.
    require(all(any(f.startswith(d + "/") for f in result) for d in folders), "empty resource directory")
    require(sum(map(len, result.values())) <= TOTAL_LIMIT, "package exceeds size cap")
    return result


def metadata(request):
    name = request["name"]
    interface = request.get("interface")
    if request["target"] != "codex":
        require(interface is None, "OpenAI metadata only supported for codex target in M1")
        return None
    require(isinstance(interface, dict) and set(interface) <= INTERFACE, "unknown interface field")
    require(set(("display_name", "short_description")) <= set(interface), "missing interface fields")
    require(all(isinstance(v, str) and v.strip() for v in interface.values()), "invalid interface value")
    require(25 <= len(interface["short_description"]) <= 64, "short_description must be 25–64 characters")
    if "default_prompt" in interface:
        require(re.search(r"(?<![\w-])\$" + re.escape(name) + r"(?![\w-])", interface["default_prompt"]), "default prompt lacks exact skill invocation")
    if "brand_color" in interface:
        require(re.fullmatch(r"#[0-9a-fA-F]{6}", interface["brand_color"]), "invalid brand color")
    # Explicit key order; all interface string values double quoted.
    return ("interface:\n" + "".join("  " + k + ": " + json.dumps(interface[k], ensure_ascii=False) + "\n"
                for k in sorted(interface))).encode()


def validate_request(request, repair=False):
    require(isinstance(request, dict), "request must be mapping")
    required = {"intent", "name", "version", "target", "description", "body", "resources", "dependencies", "license_notices"}
    require(required <= set(request) <= required | {"interface", "frontmatter", "parent_release"}, "missing or unknown request field")
    contract(request["intent"], "intent_contract")
    intent = request["intent"]
    require(intent["intervention"] == ("scoped_repair" if repair else "create"), "operation outside intent scope")
    require(not intent["unresolved_essentials"], "unresolved essential input")
    require(isinstance(request["name"], str) and house.NAME_RE.fullmatch(request["name"]) and len(request["name"]) <= house.NAME_MAX, "invalid skill slug")
    require(request["target"] in TARGETS, "unsupported construction target")
    require(isinstance(request["version"], str) and bool(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.-]+)?", request["version"])), "invalid candidate version")
    require(isinstance(request["description"], str) and isinstance(request["body"], str), "authored description/body required")
    require(isinstance(request["resources"], list) and len(request["resources"]) <= MAX_FILES, "invalid resource plan")
    require(isinstance(request["license_notices"], list) and all(isinstance(x, str) and x.strip() for x in request["license_notices"]), "invalid license notice list")
    require(isinstance(request["dependencies"], dict) and set(request["dependencies"]) == {"python", "executables"}, "explicit dependency declaration required")
    for key in ("python", "executables"):
        require(isinstance(request["dependencies"][key], dict), "invalid dependency declaration")
    require(not repair or request.get("parent_release"), "repair requires exact parent release")
    if not repair:
        require(request.get("parent_release") is None, "new build cannot claim parent")
    metadata(request)


def resource_map(request):
    result = {}
    for item in request["resources"]:
        require(isinstance(item, dict) and set(item) == {"path", "sha256", "role", "load_when", "source", "license", "notice_paths"}, "invalid resource record")
        p = str(safe_rel(item["path"]))
        require(p not in result, "duplicate resource")
        parts = PurePosixPath(p).parts
        require((len(parts) >= 2 and parts[0] in {"references", "scripts", "assets"}) or
                (len(parts) == 1 and re.fullmatch(r"(?:LICENSE|NOTICE)(?:[.-][A-Za-z0-9.-]+)?", p)), "resource path outside allowed scope")
        require(PurePosixPath(p).name.casefold() != "skill.md", "nested skill not allowed")
        require(all(isinstance(item[k], str) and item[k].strip() for k in ("role", "load_when", "source", "license")), "resource justification/provenance missing")
        require(isinstance(item["sha256"], str) and re.fullmatch("[0-9a-f]{64}", item["sha256"]), "invalid resource digest")
        require(isinstance(item["notice_paths"], list) and all(isinstance(x, str) for x in item["notice_paths"]), "invalid notice paths")
        if item["license"] not in {"first-party", "founder-owned"}:
            require(item["notice_paths"], "third-party resource requires license/notice path")
        result[p] = item
    collision_check(list(result))
    for item in result.values():
        for p in item["notice_paths"]:
            require(p in result and re.fullmatch(r"(?:LICENSE|NOTICE)(?:[.-][A-Za-z0-9.-]+)?", p), "license/notice resource missing")
            require(p in request["license_notices"], "notice absent from manifest declaration")
    for p in request["license_notices"]:
        require(p in result and re.fullmatch(r"(?:LICENSE|NOTICE)(?:[.-][A-Za-z0-9.-]+)?", p), "declared notice missing")
    return result


def skill_bytes(request):
    extra = request.get("frontmatter", {})
    require(isinstance(extra, dict) and set(extra) <= FRONT_KEYS - {"name", "description"}, "unknown frontmatter field")
    meta = {"name": request["name"], "description": request["description"], **extra}
    return ("---\n" + yaml_write(meta) + "---\n\n" + request["body"].strip("\n") + "\n").encode()


def resolve_link(path, target, files):
    # Relative resource links only. Remote HTTPS is a reference, not downloaded.
    u = urlsplit(target)
    if u.scheme or u.netloc:
        require(u.scheme in {"http", "https"} and bool(u.netloc) and not u.username and not u.password,
                "unsupported or unsafe external link")
        return None
    if not u.path:
        return None
    decoded = unquote(u.path)
    require(not decoded.startswith("/") and "\\" not in decoded and "%" not in decoded, "unsafe link")
    parts = list(PurePosixPath(path).parent.parts)
    for part in decoded.split("/"):
        if part in {"", "."}:
            continue
        if part == "..":
            require(parts, "link leaves package")
            parts.pop()
        else:
            parts.append(part)
    dest = "/".join(parts)
    safe_rel(dest)
    require(dest in files, "unresolved local resource link")
    return dest


def check_deps(request, files):
    python = request["dependencies"]["python"]
    executables = request["dependencies"]["executables"]
    for mod, decl in python.items():
        require(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", mod) and isinstance(decl, dict) and set(decl) == {"distribution", "version"}, "invalid Python dependency")
        require(all(isinstance(v, str) and v.strip() for v in decl.values()), "missing Python dependency pin")
        try:
            actual = importlib.metadata.version(decl["distribution"])
        except importlib.metadata.PackageNotFoundError:
            raise Rejected("declared Python dependency missing") from None
        require(actual == decl["version"] and importlib.machinery.PathFinder.find_spec(mod) is not None, "declared Python dependency unavailable or wrong version")
        require(decl["distribution"].lower().replace("-", "_") in
                {d.lower().replace("-", "_") for d in importlib.metadata.packages_distributions().get(mod, [])},
                "module/distribution mapping unverified")
    for executable, reason in executables.items():
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", executable) and isinstance(reason, str) and reason.strip(), "invalid executable dependency")
        require(shutil.which(executable) is not None, "declared executable unavailable")
    for path, data in files.items():
        if not path.startswith("scripts/"):
            continue
        require(path.endswith(".py"), "M1 only supports inspected Python script resources")
        try:
            tree = ast.parse(data.decode("utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            raise Rejected("invalid Python script") from None
        for node in ast.walk(tree):
            mods = []
            if isinstance(node, ast.Import):
                mods = [x.name.split(".")[0] for x in node.names]
            elif isinstance(node, ast.ImportFrom):
                require(node.level == 0 and node.module, "relative imports unsupported in M1")
                mods = [node.module.split(".")[0]]
            elif isinstance(node, ast.Call):
                # Static dependency coverage is intentionally bounded; reject common dynamic import forms.
                func = node.func
                require(not ((isinstance(func, ast.Name) and func.id in {"__import__", "eval", "exec"}) or
                    (isinstance(func, ast.Attribute) and func.attr in {"import_module", "exec_module"})), "dynamic import/execution unsupported")
            for mod in mods:
                require(mod in sys.stdlib_module_names or mod in python, "undeclared Python import")


def validate_files(request, files, repair=False):
    validate_request(request, repair)
    declared = resource_map(request)
    expected = {"SKILL.md", *declared}
    if request["target"] == "codex":
        expected.add("agents/openai.yaml")
    require(set(files) == expected, "missing or out-of-scope package files")
    collision_check(list(files))
    require(len(files) <= MAX_FILES and sum(map(len, files.values())) <= TOTAL_LIMIT, "package limit exceeded")
    for path, data in files.items():
        require(isinstance(data, bytes) and 0 < len(data) <= LIMIT, "empty or oversized resource")
        scan_bytes(data)
        if path in declared:
            require(digest(data) == declared[path]["sha256"], "resource hash mismatch")
            suffix = PurePosixPath(path).suffix.lower()
            require(suffix not in {".zip", ".skill", ".tar", ".gz", ".7z", ".rar", ".exe", ".dll", ".so", ".pyc"},
                    "nested archive or executable binary unsupported")
            if suffix == ".py":
                require(path.startswith("scripts/"), "Python code must be in scripts/")
                require(not STUB.search(data.decode("utf-8", errors="replace")), "unfinished script placeholder")
            if suffix == ".svg":
                require(b"<!DOCTYPE" not in data.upper() and b"<!ENTITY" not in data.upper(), "unsafe SVG declaration")
                try:
                    image = ET.fromstring(data)
                except ET.ParseError:
                    raise Rejected("invalid SVG") from None
                require(image.tag.rsplit("}", 1)[-1] == "svg", "SVG root missing")
                for element in image.iter():
                    require(element.tag.rsplit("}", 1)[-1].lower() not in {"script", "foreignobject", "iframe", "style", "animate", "set", "animatetransform", "animatemotion"}, "active SVG content unsupported")
                    for key, value in element.attrib.items():
                        key = key.rsplit("}", 1)[-1].lower()
                        require(not key.startswith("on") and (key not in {"href", "src"} or value.startswith("#")) and
                                all(ref.strip().strip("'\"").startswith("#") for ref in re.findall(r"url\(([^)]*)\)", value, re.I)), "active or external SVG reference")
    meta, body, _ = front(files["SKILL.md"])
    require(set(meta) <= FRONT_KEYS and meta.get("name") == request["name"], "frontmatter identity/keys invalid")
    require(meta.get("description") == request["description"] and isinstance(meta["description"], str) and
            0 < len(meta["description"].strip()) <= house.DESC_MAX and not any(c in meta["description"] for c in "<>"), "invalid description")
    require(len(meta["description"]) <= house.DESC_MAX, "description exceeds maximum")
    for key, value in request.get("frontmatter", {}).items():
        require(meta.get(key) == value, "frontmatter differs from approved input")
    require(set(meta) == {"name", "description", *request.get("frontmatter", {})}, "undeclared frontmatter")
    if "compatibility" in meta:
        require(isinstance(meta["compatibility"], str) and 0 < len(meta["compatibility"]) <= house.COMPAT_MAX, "invalid compatibility")
    if "license" in meta:
        require(isinstance(meta["license"], str) and meta["license"].strip(), "invalid license")
    if "allowed-tools" in meta:
        # Package metadata cannot grant authority; M1 doesn't generate tool permissions.
        raise Rejected("allowed-tools outside M1 supported profile")
    if "metadata" in meta:
        require(isinstance(meta["metadata"], dict) and all(isinstance(v, str) for v in meta["metadata"].values()), "metadata values must be strings")
    require(body.strip() and body.strip("\n") == request["body"].strip("\n") and len(files["SKILL.md"].splitlines()) <= house.SKILL_LINES_ADVISORY, "body missing, changed or too long")
    require(not STUB.search(meta["description"]) and not STUB.search(body), "unfinished instruction placeholder")
    direct_links = set()
    for path, data in files.items():
        if not path.endswith(".md"):
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            raise Rejected("Markdown resource is not UTF-8") from None
        require(not STUB.search(text), "unfinished Markdown placeholder")
        text = re.sub(r"(?ms)^ *(\x60{3,}|~{3,}).*?^ *\1[ \t]*$", "", text)
        # Reject ambiguous reference-style and raw HTML links rather than silently skip.
        require(not re.search(r"(?im)^\s*\[[^\]]+\]:\s+\S|<\s*(?:a|img)\b|\[[^\]]+\]\[[^\]]*\]", text), "unsupported Markdown link syntax")
        for target in LINK.findall(text):
            dest = resolve_link(path, target, files)
            if path == "SKILL.md" and dest:
                direct_links.add(dest)
    for p, item in declared.items():
        if p.startswith("references/"):
            require(p in direct_links, "reference not directly linked from SKILL.md")
    if request["target"] == "codex":
        expected_yaml = metadata(request)
        actual = files["agents/openai.yaml"]
        require(yaml_read(actual.decode("utf-8")) == yaml_read(expected_yaml.decode("utf-8")), "target metadata differs from approved input")
        for key in ("icon_small", "icon_large"):
            if key in request["interface"]:
                icon = request["interface"][key].removeprefix("./")
                require(str(safe_rel(icon)) in files and icon.startswith("assets/"), "icon resource missing")
    check_deps(request, files)


def make_manifest(request, files):
    hashes = [{"path": p, "sha256": digest(data)} for p, data in sorted(files.items())]
    record = {"schema_version": 1, "kind": "candidate_manifest", "artifact_id": request["intent"]["id"],
              "version": request["version"], "content_hash": digest(canonical(hashes)),
              "parent_release": request.get("parent_release"), "file_hashes": hashes,
              "contract_version": "1", "target": request["target"], "generator_version": VERSION,
              "change_scope": request["intent"]["scope"], "license_notices": sorted(request["license_notices"])}
    contract(record, "candidate_manifest")
    return record


def write_tree(root, files):
    for path, data in sorted(files.items()):
        p = root.joinpath(*safe_rel(path).parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("xb") as f:
            f.write(data)


def publish_workspace(output, request, files):
    out = new_destination(output)
    # Exclusive root creation; no modification of a pre-existing package.
    out.mkdir()
    try:
        skill = out / request["name"]
        skill.mkdir()
        write_tree(skill, files)
        (out / "candidate-manifest.json").write_bytes(canonical(make_manifest(request, files)))
    except BaseException:
        shutil.rmtree(out)
        raise
    return out


def build(request, resource_root, output):
    validate_request(request)
    plans = resource_map(request)
    source = no_links(resource_root)
    require(source.is_dir(), "resource root missing")
    output = new_destination(output, source)
    files = {"SKILL.md": skill_bytes(request)}
    for path in plans:
        files[path] = read_regular(source.joinpath(*safe_rel(path).parts))
    if request["target"] == "codex":
        files["agents/openai.yaml"] = metadata(request)
    validate_files(request, files)
    return publish_workspace(output, request, files)


def repair_description(request, original, output):
    """Narrow M1 preservation helper. No behavioral optimization or full repair engine."""
    validate_request(request, True)
    require(request["intent"]["allowed_changes"] == ["description"], "only description repair supported")
    original = no_links(original)
    require(original.name == request["name"], "original folder identity mismatch")
    output = new_destination(output, original)
    files = collect(original)
    old = make_manifest({**request, "parent_release": None}, files)["content_hash"]
    require(request["parent_release"] == old, "original content hash mismatch")
    meta, body, match = front(files["SKILL.md"])
    require(meta.get("name") == request["name"], "original identity mismatch")
    require(body.strip("\n") == request["body"].strip("\n"), "repair would change protected body")
    node = yaml.compose(match.group(1), Loader=yaml.SafeLoader)
    values = [v for k, v in node.value if k.value == "description"]
    require(len(values) == 1 and isinstance(values[0], yaml.ScalarNode), "description is not scalar")
    v = values[0]
    start, end = match.start(1) + v.start_mark.index, match.start(1) + v.end_mark.index
    text = files["SKILL.md"].decode()
    suffix = "\n" if text[start:end].endswith("\n") else ""
    revised = text[:start] + json.dumps(request["description"], ensure_ascii=False) + suffix + text[end:]
    candidate = {**files, "SKILL.md": revised.encode()}
    new_meta, new_body, _ = front(candidate["SKILL.md"])
    require(new_body == body and {k: v for k, v in new_meta.items() if k != "description"} ==
            {k: v for k, v in meta.items() if k != "description"}, "protected content changed")
    validate_files(request, candidate, True)
    return publish_workspace(output, request, candidate)


def verify_workspace(request, workspace):
    w = no_links(workspace)
    require(w.is_dir() and {p.name for p in w.iterdir()} == {request["name"], "candidate-manifest.json"}, "unexpected workspace members")
    files = collect(w / request["name"])
    repair = request["intent"]["intervention"] == "scoped_repair"
    validate_files(request, files, repair)
    record = strict_json(read_regular(w / "candidate-manifest.json").decode())
    contract(record, "candidate_manifest")
    require(record == make_manifest(request, files), "candidate manifest mismatch")
    return files, record


def verify_archive(path, name, files):
    p = no_links(path)
    require(p.is_file() and p.stat().st_size <= TOTAL_LIMIT + 1024 * 1024, "archive missing or too large")
    with zipfile.ZipFile(p) as z:
        entries = z.infolist()
        paths = [i.filename for i in entries]
        collision_check(paths)
        require(set(paths) == {name + "/" + p for p in files}, "unsafe or unexpected archive membership")
        for i in entries:
            mode = i.external_attr >> 16
            require(not i.is_dir() and stat.S_IFMT(mode) in {0, stat.S_IFREG} and not i.flag_bits & 1, "unsafe archive entry")
            expected = files[i.filename[len(name)+1:]]
            require(i.file_size == len(expected) and i.file_size <= LIMIT, "archive member size mismatch")
            require(z.read(i) == expected, "archive member content mismatch")
    return digest(p.read_bytes())


def package(request, workspace, output):
    files, record = verify_workspace(request, workspace)
    out = new_destination(output, workspace)
    safe_rel(out.name)
    require(out.suffix == TARGETS[request["target"]], "invalid archive suffix")
    # Package an isolated verified byte snapshot; reuse House reproducible ZIP writer.
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp) / request["name"]
        stage.mkdir()
        write_tree(stage, files)
        archive = Path(temp) / "candidate.zip"
        with redirect_stdout(sys.stderr):
            house_zip("skill", stage, archive)
        result = verify_archive(archive, request["name"], files)
        with out.open("xb") as f:
            try:
                f.write(archive.read_bytes())
            except BaseException:
                f.close()
                out.unlink()
                raise
    return {"archive_sha256": result, "content_hash": record["content_hash"], "members": len(files),
            "target": request["target"], "structure_only": True, "installed": False}


def capabilities(target):
    require(target in TARGETS, "unsupported target")
    record = {"schema_version": 1, "kind": "adapter_capabilities", "target": target,
              "adapter_version": VERSION, "operations": ["probe", "build", "validate", "package"],
              "permission_scope": ["local explicit inputs", "new local output only"],
              "required_dependencies": ["Python 3.12", "PyYAML", "jsonschema"],
              "limitations": ["structural checks only", "native install/activation unverified", "no model execution"],
              "install_publish_separately_gated": True}
    contract(record, "adapter_capabilities")
    return record


def adapter_result(target, operation, status, artifacts, observations, limitations, error_code=None):
    record = {"schema_version": 1, "kind": "adapter_result", "target": target,
              "adapter_version": VERSION, "operation": operation, "status": status,
              "method": "deterministic local construction", "artifact_refs": artifacts, "observations": observations,
              "limitations": limitations, "error_code": error_code}
    contract(record, "adapter_result")
    return record


def unsupported(target, operation):
    record = {"schema_version": 1, "kind": "adapter_result", "target": target,
              "adapter_version": VERSION, "operation": operation, "status": "unsupported",
              "method": "local capability boundary", "artifact_refs": [], "observations": [],
              "limitations": ["M1 has no model runner or host observation"], "error_code": "NO_RUNTIME"}
    contract(record, "adapter_result")
    return record


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("build", "repair-description", "validate", "package"):
        cmd = sub.add_parser(name)
        cmd.add_argument("request", type=Path)
        cmd.add_argument("source", type=Path)
        if name != "validate":
            cmd.add_argument("output", type=Path)
    for name in ("probe", "execute_case", "observe_activation"):
        cmd = sub.add_parser(name)
        cmd.add_argument("target", choices=sorted(TARGETS))
    args = p.parse_args(argv)
    try:
        if args.command == "probe":
            result = capabilities(args.target)
        elif args.command in {"execute_case", "observe_activation"}:
            print(canonical(unsupported(args.target, args.command)).decode(), end="")
            return 2
        else:
            request = strict_json(read_regular(args.request).decode())
            if args.command == "build":
                build(request, args.source, args.output)
                result = adapter_result(request["target"], "build", "success",
                    [{"path": "candidate-manifest.json", "sha256": digest((args.output / "candidate-manifest.json").read_bytes())}],
                    ["Authored candidate built"], ["structure only; no installation or behavioral evaluation"])
            elif args.command == "repair-description":
                repair_description(request, args.source, args.output)
                result = adapter_result(request["target"], "build", "success",
                    [{"path": "candidate-manifest.json", "sha256": digest((args.output / "candidate-manifest.json").read_bytes())}],
                    ["Description-only copy; original unchanged"], ["structure only; no installation or behavioral evaluation"])
            elif args.command == "validate":
                _, manifest = verify_workspace(request, args.source)
                result = adapter_result(request["target"], "validate", "success",
                    [{"path": "candidate-manifest.json", "sha256": digest((args.source / "candidate-manifest.json").read_bytes())}],
                    ["content hash: " + manifest["content_hash"]], ["structural validity only"])
            else:
                packaged = package(request, args.source, args.output)
                result = adapter_result(request["target"], "package", "success",
                    [{"path": str(safe_rel(args.output.name)), "sha256": packaged["archive_sha256"]}],
                    ["content hash: " + packaged["content_hash"], "archive membership verified"],
                    ["target structure only; not installed"])
        print(canonical(result).decode(), end="")
        return 0
    except (Rejected, OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile) as exc:
        print("ASC rejected: " + (str(exc) if isinstance(exc, Rejected) else type(exc).__name__), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
