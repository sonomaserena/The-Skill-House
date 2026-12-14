#!/usr/bin/env python3
"""Build a reproducible, install-shaped ZIP of a held skill or plugin.

    python3 scripts/build_release_zip.py skill  skills/intent-refinery  OUT.zip
    python3 scripts/build_release_zip.py plugin plugins/intent-refinery OUT.zip

A skill ZIP holds the skill's folder at its root (intent-refinery/SKILL.md),
which is what Claude's skill upload expects. A plugin ZIP holds the plugin's
contents at its root (plugin.json, .codex-plugin/, skills/, assets/).

Files are added in sorted order with a fixed timestamp and fixed permissions,
so the same committed files always give the same ZIP and the same SHA-256.
Symlinks and cache files are refused or skipped. Prints the file count,
unpacked and zipped sizes and the hash.
"""
from __future__ import annotations

import hashlib
import sys
import zipfile
from pathlib import Path

FIXED_TIME = (2026, 1, 1, 0, 0, 0)
SKIP = {".DS_Store", "__pycache__", ".in_use"}


def build(kind: str, source: Path, out: Path) -> None:
    if kind not in {"skill", "plugin"}:
        raise SystemExit("kind must be 'skill' or 'plugin'")
    if not source.is_dir():
        raise SystemExit(f"{source} is not a folder")
    prefix = f"{source.name}/" if kind == "skill" else ""
    files = []
    for path in sorted(source.rglob("*")):
        if any(part in SKIP for part in path.relative_to(source).parts):
            continue
        if path.is_symlink():
            raise SystemExit(f"refusing symlink {path}")
        if path.is_file():
            files.append(path)
    unpacked = 0
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in files:
            info = zipfile.ZipInfo(prefix + path.relative_to(source).as_posix(), FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            data = path.read_bytes()
            unpacked += len(data)
            zf.writestr(info, data, compresslevel=9)
    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    print(f"{out.name}: {len(files)} files, {unpacked:,} bytes unpacked, "
          f"{out.stat().st_size:,} zipped, sha256 {digest}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    build(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))
