"""struct-01: frontmatter, name/folder match, linked resources, script compiles."""
import pathlib, py_compile, re, sys, json
root = pathlib.Path(sys.argv[1]).resolve()
text = (root / "SKILL.md").read_text(encoding="utf-8")
m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
results = {}
try:
    import yaml
    meta = yaml.safe_load(m.group(1)); results["yaml_parser"] = "PyYAML"
except ImportError:
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines()); results["yaml_parser"] = "fallback"
results["name_matches_folder"] = meta.get("name") == root.name
results["name_kebab"] = bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", meta.get("name", "")))
desc = str(meta.get("description", "")).strip()
results["description_nonblank"] = bool(desc); results["description_chars"] = len(desc)
results["description_under_1024"] = len(desc) <= 1024
refs = set(re.findall(r"scripts/[\w.]+\.py", text))
results["referenced_resources"] = sorted(refs)
results["resources_exist"] = all((root / r).is_file() for r in refs)
results["body_lines"] = text.count("\n")
import tempfile
for r in refs: py_compile.compile(str(root / r), cfile=tempfile.mktemp(suffix=".pyc"), doraise=True)
results["scripts_compile"] = True
files = sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())
results["bundle_files"] = files
results["no_stray_files"] = all(f in ("SKILL.md", "scripts/cast_list.py") for f in files)
ok = all(v for k, v in results.items() if isinstance(v, bool))
results["pass"] = ok
print(json.dumps(results, indent=2)); sys.exit(0 if ok else 1)
