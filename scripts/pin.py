#!/usr/bin/env python3
"""Re-pin the file hashes of one registry entry after a deliberate change.

Usage: python3 scripts/pin.py <id> [<id> ...]

Pinning says "these exact bytes are what the registry describes." Record why
the package changed (CHANGELOG.md, and the entry's version or notes) before
you pin it, so the history shows a decision rather than a silent overwrite.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import ROOT, package_files, sha256  # noqa: E402


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 1
    path = ROOT / "registry/inventory.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in data["entries"]}
    for ident in argv:
        entry = by_id.get(ident)
        if entry is None or not entry.get("path"):
            print(f"{ident}: no held package with that id", file=sys.stderr)
            return 1
        files = package_files(ROOT / entry["path"])
        entry["files"] = {rel: sha256(p) for rel, p in files.items()}
        print(f"{ident}: pinned {len(files)} files")
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
