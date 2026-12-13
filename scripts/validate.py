#!/usr/bin/env python3
"""Structural checks for The Skill House.

Checks the repository's shape, the registry, every held skill package, the
research register, the agent roles and their generated Claude Code copies,
and any evaluation evidence records. It never grades a skill's quality.

Usage:
    python3 scripts/validate.py            # check everything
    python3 scripts/validate.py --strict   # treat advisories as errors

Exit 0: no errors. Exit 1: at least one error.
Requires PyYAML and jsonschema (see requirements-dev.txt).
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_ROOT_FILES = [
    "README.md", "AGENTS.md", "CLAUDE.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "LICENSE.md", "docs/HANDOFF.md", "docs/decisions.md", "docs/architecture.md",
    "docs/evidence.md", "registry/inventory.json", "registry/inventory.schema.json",
    "workshop/research-register.json", "workshop/research-register.schema.json",
]

# Agent Skills specification, agentskills/agentskills@83021e2 (docs/specification.mdx).
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX, DESC_MAX, COMPAT_MAX = 64, 1024, 500
SKILL_LINES_ADVISORY = 500

# Statuses at which a skill must meet the house standard without exception.
STRICT_STATUSES = {"approved", "released"}

IGNORED_NAMES = {".DS_Store", "__pycache__", ".in_use"}

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
]

# CA M1: exact public-source false positives only, branch-local.
# Split the reviewed URL spelling so the scanner does not flag its own rule.
_NIST_RMF = "https://www.nist.gov/itl/ai-ri" + "sk-" + "management-framework"
_NIST_PROFILE = ("https://www.nist.gov/publications/artificial-intelligence-ri"
                 + "sk-" + "management-framework-generative-artificial-intelligence")
CA_M1_REVIEWED_URLS = {
    "projects/constraint-architect/upstream/KS/scenario-planning/examples/enterprise-ai-adoption-under-capex-and-chip-fog-2024-2026.md": ("06adbcd686fb95a8a2aa0f748be9be376d192f185107f8290ac0049477412a38", 36, _NIST_RMF),
    "projects/constraint-architect/upstream/KS/scenario-planning/references/sources.md": ("4e8f97d4667fb49392610cc3f8bae5dc8b69ce4f4152fc96f9cb5c086411176f", 13, _NIST_RMF),
    "projects/constraint-architect/upstream/RA/skills/hypothesis-generation/assets/source_ledger.csv": ("185f563d213a2254d3f9280bb12f7d1ff332c5e7e77f15b4839ca5f9a9d7740c", 22, _NIST_PROFILE),
}


def is_reviewed_ca_m1_match(path: Path, text: str, pattern, match) -> bool:
    """Only the reviewed match in the original, byte-identical source is allowed."""
    record = CA_M1_REVIEWED_URLS.get(path.relative_to(ROOT).as_posix())
    if record is None or pattern is not SECRET_PATTERNS[0] or path.is_symlink():
        return False
    expected_hash, expected_line, url = record
    if sha256(path) != expected_hash:
        return False
    if text.count(url) != 1 or text.count("\n", 0, match.start()) + 1 != expected_line:
        return False
    start = text.index(url)
    expected = pattern.search(url)
    return (expected is not None
            and match.span() == (start + expected.start(), start + expected.end()))

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.advisories: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def advise(self, msg: str) -> None:
        self.advisories.append(msg)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def package_files(directory: Path) -> dict[str, Path]:
    """Every file in a skill package, keyed by POSIX path relative to it."""
    found = {}
    for path in sorted(directory.rglob("*")):
        rel = path.relative_to(directory)
        if any(part in IGNORED_NAMES for part in rel.parts):
            continue
        if path.is_file() or path.is_symlink():
            found[rel.as_posix()] = path
    return found


def parse_frontmatter(text: str) -> tuple[dict | None, str]:
    if not text.startswith("---"):
        return None, "no YAML frontmatter"
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        return None, "frontmatter is not closed"
    try:
        data = yaml.safe_load(parts[0][3:])
    except yaml.YAMLError as exc:
        return None, f"frontmatter is not valid YAML ({exc.__class__.__name__})"
    if not isinstance(data, dict):
        return None, "frontmatter is not a mapping"
    return data, ""


def check_relative_links(md_path: Path, base: Path, report: Report, label: str,
                         as_error: bool) -> None:
    text = md_path.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"```.*?```", "", text, flags=re.S)  # ignore fenced code
    text = re.sub(r"`[^`\n]*`", "", text)  # and inline code
    for target in MD_LINK_RE.findall(text):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        file_part = target.split("#", 1)[0]
        if not file_part:
            continue
        resolved = (md_path.parent / file_part).resolve()
        msg = f"{label}: broken link '{target}' in {md_path.relative_to(ROOT)}"
        if not resolved.exists():
            (report.error if as_error else report.advise)(msg)
        elif not resolved.is_relative_to(base):
            (report.error if as_error else report.advise)(
                f"{label}: link '{target}' leaves its package")


def check_pins(entry: dict, directory: Path, report: Report) -> None:
    ident = entry["id"]
    files = package_files(directory)
    for rel, path in files.items():
        if path.is_symlink():
            report.error(f"{ident}: symlink not allowed ({rel})")
    pinned = entry.get("files")
    actual = {rel: sha256(p) for rel, p in files.items() if not p.is_symlink()}
    if not isinstance(pinned, dict):
        report.error(f"{ident}: no pinned file hashes; run scripts/pin.py {ident}")
        return
    for rel in sorted(set(pinned) - set(actual)):
        report.error(f"{ident}: pinned file missing: {rel}")
    for rel in sorted(set(actual) - set(pinned)):
        report.error(f"{ident}: unpinned file present: {rel}")
    for rel in sorted(set(actual) & set(pinned)):
        if actual[rel] != pinned[rel]:
            report.error(f"{ident}: {rel} changed since it was pinned; "
                         f"record the change, then run scripts/pin.py {ident}")


def check_skill_md(label: str, directory: Path, base: Path, report: Report,
                   strict: bool) -> None:
    """Agent Skills rules for one skill folder; links may not leave `base`."""
    flag = report.error if strict else report.advise
    skill_md = directory / "SKILL.md"
    if not skill_md.is_file():
        report.error(f"{label}: SKILL.md missing")
        return
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    meta, problem = parse_frontmatter(text)
    if meta is None:
        report.error(f"{label}: {problem}")
        return
    name, desc = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or not name.strip():
        report.error(f"{label}: frontmatter name is missing")
    else:
        if name != directory.name:
            report.error(f"{label}: name '{name}' does not match folder '{directory.name}'")
        if len(name) > NAME_MAX or not NAME_RE.match(name):
            report.error(f"{label}: name '{name}' breaks the Agent Skills naming rule")
    if not isinstance(desc, str) or not desc.strip():
        report.error(f"{label}: frontmatter description is missing")
    elif len(desc) > DESC_MAX:
        report.error(f"{label}: description is {len(desc)} characters (max {DESC_MAX})")
    compat = meta.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or not 0 < len(compat) <= COMPAT_MAX):
        report.error(f"{label}: compatibility must be 1-{COMPAT_MAX} characters")
    md_meta = meta.get("metadata")
    if md_meta is not None and not (isinstance(md_meta, dict) and all(
            isinstance(k, str) and isinstance(v, str) for k, v in md_meta.items())):
        report.error(f"{label}: metadata must map strings to strings")

    lines = text.count("\n") + 1
    if lines > SKILL_LINES_ADVISORY:
        flag(f"{label}: SKILL.md is {lines} lines (spec recommends under "
             f"{SKILL_LINES_ADVISORY}; move detail into references/)")
    for md in sorted(directory.rglob("*.md")):
        check_relative_links(md, base, report, label, as_error=strict)


def check_skill(entry: dict, report: Report) -> None:
    directory = ROOT / entry["path"]
    if not directory.is_dir():
        report.error(f"{entry['id']}: path {entry['path']} does not exist")
        return
    check_pins(entry, directory, report)
    check_skill_md(entry["id"], directory, directory, report,
                   entry["status"] in STRICT_STATUSES)


PLUGIN_MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json")


def check_plugin(entry: dict, report: Report) -> None:
    ident = entry["id"]
    directory = ROOT / entry["path"]
    if not directory.is_dir():
        report.error(f"{ident}: path {entry['path']} does not exist")
        return
    check_pins(entry, directory, report)
    manifests = [directory / m for m in PLUGIN_MANIFESTS if (directory / m).is_file()]
    if not manifests:
        report.error(f"{ident}: no plugin manifest ({', '.join(PLUGIN_MANIFESTS)})")
    for manifest in manifests:
        try:
            json.loads(manifest.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError):
            report.error(f"{ident}: {manifest.relative_to(directory)} is not valid JSON")
    skills_dir = directory / "skills"
    found = sorted(d.name for d in skills_dir.iterdir() if d.is_dir()) if skills_dir.is_dir() else []
    if sorted(entry.get("contains", [])) != found:
        report.error(f"{ident}: 'contains' lists {sorted(entry.get('contains', []))} "
                     f"but skills/ holds {found}")
    strict = entry["status"] in STRICT_STATUSES
    for name in found:
        check_skill_md(f"{ident}/{name}", skills_dir / name, directory, report, strict)


def check_inventory(report: Report) -> dict:
    path = ROOT / "registry/inventory.json"
    schema = json.loads((ROOT / "registry/inventory.schema.json").read_text())
    data = json.loads(path.read_text(encoding="utf-8"))
    for err in sorted(Draft202012Validator(schema).iter_errors(data), key=str):
        loc = "/".join(str(p) for p in err.absolute_path)
        report.error(f"inventory: {loc or '(root)'}: {err.message}")
    if report.errors:
        return data

    entries = data["entries"]
    ids = [e["id"] for e in entries]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        report.error(f"inventory: duplicate id {dup}")
    known = set(ids)
    held_paths = set()
    for entry in entries:
        for dep in entry.get("depends_on", []):
            if dep not in known:
                report.error(f"{entry['id']}: depends on unknown id {dep}")
        path = entry.get("path")
        if path:
            held_paths.add(path)
            if path.startswith("plugins/") != (entry["kind"] == "plugin"):
                report.error(f"{entry['id']}: kind {entry['kind']} does not belong in {path}")
            elif entry["kind"] == "plugin":
                check_plugin(entry, report)
            else:
                check_skill(entry, report)
        elif entry["status"] not in {"discovered", "deprecated"}:
            report.error(f"{entry['id']}: status {entry['status']} needs held files")

    for top in ("skills", "plugins"):
        folder = ROOT / top
        for directory in sorted(folder.iterdir()) if folder.is_dir() else []:
            if directory.is_dir() and f"{top}/{directory.name}" not in held_paths:
                report.error(f"{top}/{directory.name} has no registry entry")

    return data


def check_register(report: Report) -> None:
    schema = json.loads((ROOT / "workshop/research-register.schema.json").read_text())
    data = json.loads((ROOT / "workshop/research-register.json").read_text(encoding="utf-8"))
    for err in sorted(Draft202012Validator(schema).iter_errors(data), key=str):
        loc = "/".join(str(p) for p in err.absolute_path)
        report.error(f"research register: {loc or '(root)'}: {err.message}")
    ids = [c.get("id") for c in data.get("candidates", [])]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        report.error(f"research register: duplicate id {dup}")


def check_agents(report: Report) -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sync_agents

    sync_agents.ROOT = ROOT
    sync_agents.SOURCE = ROOT / "agents"
    sync_agents.TARGET = ROOT / ".claude" / "agents"
    out = io.StringIO()
    with redirect_stdout(out):
        code = sync_agents.main(["--check"])
    if code != 0:
        for line in out.getvalue().strip().splitlines():
            report.error(f"agents: {line}")


def check_evidence_records(report: Report) -> None:
    checker = ROOT / "skills/adaptive-skill-creator/scripts/check_evidence.py"
    for record in sorted((ROOT / "evaluations").rglob("evidence.json")):
        if "templates" in record.parts:
            continue
        result = subprocess.run([sys.executable, "-I", str(checker), str(record)],
                                capture_output=True, text=True)
        rel = record.relative_to(ROOT)
        if result.returncode == 1:
            report.error(f"evaluation record {rel} is malformed: {result.stdout.strip()}")
        elif result.returncode == 2:
            report.advise(f"evaluation record {rel} has failed, pending or blocked cases")


def check_secrets(report: Report) -> None:
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file() or path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern in SECRET_PATTERNS:
            if any(not is_reviewed_ca_m1_match(path, text, pattern, match)
                   for match in pattern.finditer(text)):
                report.error(f"possible credential in {path.relative_to(ROOT)} "
                             f"(pattern {pattern.pattern[:18]}...)")
                break


def check_house_docs(report: Report) -> None:
    for rel in REQUIRED_ROOT_FILES:
        if not (ROOT / rel).is_file():
            report.error(f"required file missing: {rel}")
    house_md = [ROOT / p for p in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md")]
    for folder in ("docs", "agents", "workshop", "evaluations", "registry"):
        house_md += sorted((ROOT / folder).rglob("*.md"))
    for md in house_md:
        if md.is_file():
            check_relative_links(md, ROOT, report, "house docs", as_error=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--strict", action="store_true", help="treat advisories as errors")
    args = parser.parse_args(argv)

    report = Report()
    check_house_docs(report)
    if not report.errors:
        data = check_inventory(report)
        check_register(report)
        check_agents(report)
        check_evidence_records(report)
        check_secrets(report)
    else:
        data = {"entries": []}

    for msg in report.advisories:
        print(f"advisory: {msg}")
    for msg in report.errors:
        print(f"ERROR: {msg}")
    failed = bool(report.errors) or (args.strict and bool(report.advisories))
    held = sum(1 for e in data.get("entries", []) if e.get("path"))
    print(json.dumps({"ok": not failed, "errors": len(report.errors),
                      "advisories": len(report.advisories),
                      "entries": len(data.get("entries", [])), "held_packages": held}))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
