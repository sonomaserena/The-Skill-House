#!/usr/bin/env python3
"""structure-01: frontmatter, name/folder match, description length, script present and compiling."""
import py_compile, re, sys, yaml
from pathlib import Path
skill = Path(__file__).resolve().parent.parent / "cast-list"
text = (skill / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
checks = []
meta = yaml.safe_load(m.group(1)) if m else {}
checks.append(("frontmatter parses", bool(m) and isinstance(meta, dict)))
checks.append(("name == folder", meta.get("name") == skill.name))
checks.append(("name is kebab-case", bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(meta.get("name"))))))
d = str(meta.get("description") or "")
checks.append((f"description nonblank, {len(d)} < 1024 chars", 0 < len(d.strip()) < 1024))
for ref in sorted(set(re.findall(r"scripts/[\w.]+\.py", text))):
    p = skill / ref
    ok = p.is_file()
    if ok:
        py_compile.compile(str(p), doraise=True)
    checks.append((f"{ref} exists and compiles", ok))
checks.append((f"SKILL.md lines {text.count(chr(10))} < 500", text.count("\n") < 500))
files = sorted(str(p.relative_to(skill)) for p in skill.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
for name, ok in checks:
    print(f"[{'x' if ok else ' '}] {name}")
print("bundle files:", ", ".join(files))
print("verdict:", "PASS" if all(ok for _, ok in checks) else "FAIL")
sys.exit(0 if all(ok for _, ok in checks) else 1)
