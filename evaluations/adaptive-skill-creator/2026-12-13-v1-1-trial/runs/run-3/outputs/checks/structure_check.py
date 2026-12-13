#!/usr/bin/env python3
"""Structural checks for the revised naming-room SKILL.md. Bookkeeping only; says nothing about routing quality."""
import json, re, sys
from pathlib import Path

orig, new = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:3])

def split(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit("FAIL: no frontmatter")
    return m.group(1), text[m.end():]

def fields(fm):
    out = {}
    for line in fm.splitlines():
        k, _, v = line.partition(":")
        v = v.strip()
        out[k.strip()] = json.loads(v) if v.startswith('"') else v
    return out

ofm, obody = split(orig)
nfm, nbody = split(new)
o, n = fields(ofm), fields(nfm)
checks = {
    "frontmatter keys unchanged (name, description)": set(o) == set(n) == {"name", "description"},
    "name unchanged": o["name"] == n["name"],
    "name is lowercase kebab-case": bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n["name"])),
    "description nonblank": bool(n["description"].strip()),
    "description <= 1024 chars": len(n["description"]) <= 1024,
    "description has no angle brackets": "<" not in n["description"] and ">" not in n["description"],
    "body byte-identical to input": obody == nbody,
    "only the description line differs": [l for l in orig.splitlines() if l not in new.splitlines()] == [l for l in orig.splitlines() if l.startswith("description:")],
}
for k, v in checks.items():
    print(("PASS " if v else "FAIL ") + k)
print(f"description length: {len(n['description'])} chars (was {len(o['description'])})")
print("note: folder-name match is checked at install; here the files sit in input/ and outputs/, not the-naming-room/")
sys.exit(0 if all(checks.values()) else 1)
