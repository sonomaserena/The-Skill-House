"""Create private preview and baseline rollback ZIPs from fixed repository paths."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import zipfile

root = Path("projects/constraint-architect")
candidate = root / "candidates/integrated-0.2.0/package"
baseline = root / "baseline/package"
preview = root / "releases/private-preview-1.1.0-alpha.3/package"
out = Path("/tmp/ca-preview-release")
out.mkdir(parents=True, exist_ok=True)

def tree(p):
    return subprocess.check_output(["git", "rev-parse", f"HEAD:{p}"], text=True).strip()

assert tree(candidate) == "96f40b4afb37e6e29b18c3d1dd43ce900d09053e"
assert tree(baseline) == "2fba37c3225ff00899741ceb6c29384e112007fd"
assert tree(Path("plugins/constraint-architect")) == tree(baseline)

def files(p):
    result = {}
    for x in sorted(p.rglob("*")):
        assert not x.is_symlink(), x
        if x.is_file():
            result[x.relative_to(p).as_posix()] = x.read_bytes()
    return result

c, b, p = files(candidate), files(baseline), files(preview)
assert len(c) == len(p) == 32 and len(b) == 21
old, new = "skills/constraint-architecture/", "skills/constraint-architecture-preview/"
mapped = {k.replace(old, new, 1) if k.startswith(old) else k: v for k, v in c.items()}
assert set(mapped) == set(p)
allowed = {"plugin.json", ".codex-plugin/plugin.json", "README.md", new+"SKILL.md", new+"agents/openai.yaml", new+"references/Plugin_Authority_and_Consultation_Map.md"}
assert {k for k in p if p[k] != mapped[k]} == allowed
for path in ("plugin.json", ".codex-plugin/plugin.json"):
    m = json.loads(p[path])
    assert m["name"] == "constraint-architect-preview" and m["version"] == "1.1.0-alpha.3"
assert b"name: constraint-architecture-preview\n" in p[new+"SKILL.md"]
assert b"allow_implicit_invocation: false" in p[new+"agents/openai.yaml"]
assert b"--- EXECUTION UNDER REPAIRED CONSTRAINT SYSTEM ---" in p[new+"SKILL.md"]
assert not any(k.endswith("mcp.json") or k.endswith(".py") for k in p)
refs = re.findall(r"\]\((references/[^)#]+)\)", p[new+"SKILL.md"].decode())
assert len(refs) == 22
for ref in refs:
    assert new+ref in p or any(k.startswith(new+ref) for k in p)
def archive(name, data):
    path = out / name
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for k, v in sorted(data.items()):
            info = zipfile.ZipInfo(k, (2026, 12, 13, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, v)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and set(z.namelist()) == set(data)
        assert all(z.read(k) == v for k, v in data.items())
    return {"file":name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size,"members":len(data)}
report = {"preview_tree":tree(preview),"candidate_tree":tree(candidate),"baseline_tree":tree(baseline),"modified_packaging_files":sorted(allowed),"archives":[archive("Constraint_Architect_Preview_1.1.0-alpha.3.zip",p),archive("Constraint_Architect_1.0.0_Rollback.zip",b)],"scope":"private preview, structural packaging verification only"}
(out/"manifest.json").write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps(report,indent=2))
