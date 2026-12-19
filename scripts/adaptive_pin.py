#!/usr/bin/env python3
"""Check a checkout of the canonical Adaptive Skill Creator against the house's pin.

Usage:
  python3 scripts/adaptive_pin.py show
  python3 scripts/adaptive_pin.py check <path-to-Adaptive-Skill-Creator-checkout>
  python3 scripts/adaptive_pin.py lint

The canonical Adaptive lives in a private repository (M2 integration contract,
docs/blueprint/M2-integration-contract.md). The house can't vendor it, so it
records the exact identity it integrated with in docs/blueprint/M2-adaptive-pin.json.
`check` tells you whether the core you are about to use is that one, newer, or
changed. It reads files only. It never fetches, installs or edits anything.

Exit codes: 0 match, 1 usage or lint error, 2 the checkout differs from the pin.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIN = ROOT / "docs/blueprint/M2-adaptive-pin.json"
HEX64 = frozenset("0123456789abcdef")


def load(path: Path = PIN) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def lint(pin: dict, root: Path = ROOT) -> list[str]:
    """Problems with the pin record itself. Empty list means it is sound."""
    errors: list[str] = []
    if pin.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    canonical = pin.get("canonical") or {}
    for key in ("repository", "path", "commit", "tree", "edition", "checked", "files"):
        if not canonical.get(key):
            errors.append(f"canonical.{key} is missing")
    for key in ("commit", "tree"):
        value = canonical.get(key, "")
        if len(value) != 40 or not set(value) <= HEX64:
            errors.append(f"canonical.{key} must be a 40-character lower-case hash")
    files = canonical.get("files") or {}
    if "SKILL.md" not in files:
        errors.append("canonical.files must include SKILL.md")
    for rel, digest in files.items():
        if len(digest) != 64 or not set(digest) <= HEX64:
            errors.append(f"canonical.files[{rel}] is not a SHA-256")
        if rel.startswith("/") or ".." in Path(rel).parts:
            errors.append(f"canonical.files[{rel}] must be a relative path inside the core")
    held = pin.get("house_held") or {}
    held_path = held.get("path")
    if not held_path or not (root / held_path / "SKILL.md").is_file():
        errors.append("house_held.path must name a held skill folder that exists")
    engine = pin.get("engine") or {}
    for key in ("path", "manuals"):
        if not engine.get(key) or not (root / engine[key]).exists():
            errors.append(f"engine.{key} must name a house path that exists")
    return errors


def core_files(core: Path) -> dict[str, str]:
    return {p.relative_to(core).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(core.rglob("*"))
            if p.is_file() and "__pycache__" not in p.parts}


def compare(pin: dict, checkout: Path) -> dict:
    """Compare a checkout's core with the pin. Returns a plain report."""
    canonical = pin["canonical"]
    core = checkout / canonical["path"]
    if not (core / "SKILL.md").is_file():
        return {"verdict": "not-found", "core": str(core),
                "message": "no SKILL.md at the canonical core path; is this the right checkout?"}
    actual = core_files(core)
    expected = canonical["files"]
    changed = sorted(r for r in expected if r in actual and actual[r] != expected[r])
    missing = sorted(set(expected) - set(actual))
    added = sorted(set(actual) - set(expected))
    verdict = "match" if not (changed or missing or added) else "differs"
    return {"verdict": verdict, "pinned_commit": canonical["commit"],
            "changed": changed, "missing": missing, "added": added}


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in {"show", "check", "lint"}:
        print(__doc__.strip(), file=sys.stderr)
        return 1
    pin = load()
    if argv[0] == "lint":
        errors = lint(pin)
        print(json.dumps({"ok": not errors, "errors": errors}, indent=2))
        return 1 if errors else 0
    if argv[0] == "show":
        c = pin["canonical"]
        print(f"{c['edition']} at {c['repository']}:{c['path']}")
        print(f"commit {c['commit']} ({c['commit_date']}), tree {c['tree']}, checked {c['checked']}")
        print(f"{len(c['files'])} pinned files; house fallback: {pin['house_held']['path']}")
        return 0
    if len(argv) != 2:
        print("check needs the path to an Adaptive-Skill-Creator checkout", file=sys.stderr)
        return 1
    report = compare(pin, Path(argv[1]))
    print(json.dumps(report, indent=2))
    return 0 if report["verdict"] == "match" else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
