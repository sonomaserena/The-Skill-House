"""M2 static custody inspection: never import or execute archived source."""
import ast
import hashlib
import json
import re
import tomllib
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
M1 = json.loads((ROOT / "registry/m1-acquisition.json").read_text())
M2 = json.loads((ROOT / "registry/m2-dispositions.json").read_text())
PATTERNS = {
    "network": r"https?://|urllib|requests\b|httpx\b|fetch\s*\(|curl\b|wget\b|socket\b|api\.|websocket",
    "credentials": r"api[_ -]?key|access[_ -]?token|authorization\b|credential|os\.environ|os\.getenv|process\.env|\bsecret\b",
    "process": r"subprocess\b|os\.system\b|Popen\b|shell\s*=\s*True|child_process\b|execFile\b|\bbash\b|\bsh\b|powershell\b",
    "filesystem_write": r"write_text|write_bytes|shutil\.(?:copy|move|rmtree)|\bunlink\b|\bmkdir\b|open\s*\([^)\n]*['\"][wax+]|fs\.(?:write|rm|unlink)",
    "dynamic_execution": r"\beval\s*\(|\bexec\s*\(|\bcompile\s*\(|importlib\b|__import__\s*\(",
    "host_or_delegation": r"\bsubagent\b|agent runtime|worktree|Claude Code|Codex|MCP\b|heartbeat|/loop\b|background agent",
    "installation": r"\bpip install\b|\buv (?:add|sync|pip)\b|\bnpm install\b|\bnpx\b|\bcargo install\b|\bbrew install\b",
    "authority_surface": r"\bconstitution\b|system prompt|must use|mandatory|approval|permission|override|self.modif",
}
RX={k:re.compile(v,re.I) for k,v in PATTERNS.items()}
def signals(text):
    out={}
    for key, rx in RX.items():
        hits=[i for i,line in enumerate(text.splitlines(),1) if rx.search(line)]
        if hits: out[key]={"count":len(hits),"first_lines":hits[:24]}
    return out
def dotted(node):
    if isinstance(node,ast.Name): return node.id
    if isinstance(node,ast.Attribute):
        prefix=dotted(node.value)
        return prefix+"."+node.attr if prefix else node.attr
    return ""
def python_inspect(text):
    try: tree=ast.parse(text)
    except (SyntaxError,ValueError) as e: return {"parse":"failed","line":getattr(e,"lineno",None)}
    imports=set(); calls=set()
    for n in ast.walk(tree):
        if isinstance(n,ast.Import): imports.update(x.name for x in n.names)
        if isinstance(n,ast.ImportFrom): imports.add(n.module or "(relative)")
        if isinstance(n,ast.Call):
            name=dotted(n.func)
            if name and (name.startswith(("os.","subprocess.","shutil.","requests.","urllib.","httpx.","socket.","pathlib.","importlib.")) or name in ("open","exec","eval","compile","__import__")): calls.add((name,n.lineno))
    return {"parse":"ok","imports":sorted(imports),"sensitive_call_names_and_lines":[list(x) for x in sorted(calls)]}
def dependency_names(path,text):
    name=PurePosixPath(path).name.lower()
    try:
        if name=="pyproject.toml":
            d=tomllib.loads(text)
            return {"format":"pyproject","declared":d.get("project",{}).get("dependencies",[]),"optional":d.get("project",{}).get("optional-dependencies",{}),"build":d.get("build-system",{}).get("requires",[])}
        if name=="package.json":
            d=json.loads(text)
            return {"format":"npm","dependency_names":sorted(set(d.get("dependencies",{}))|set(d.get("devDependencies",{}))|set(d.get("optionalDependencies",{})))}
        if name=="cargo.toml":
            d=tomllib.loads(text)
            return {"format":"cargo","dependency_names":sorted(set(d.get("dependencies",{}))|set(d.get("dev-dependencies",{})))}
        if re.match(r"requirements.*\.txt$",name):
            return {"format":"requirements","package_names":sorted(set(re.findall(r"(?m)^\s*([A-Za-z0-9_.-]+)(?=\s*[<>=!~\[]|\s*$)",text)))}
        if name in ("uv.lock","cargo.lock","package-lock.json","pipfile.lock","go.sum","go.mod","pipfile"):
            return {"format":"lock_or_module","review":"present; transitive terms and resolution not cleared"}
    except (ValueError,TypeError) as e: return {"parse":"failed","kind":type(e).__name__}
    return None
records=[]; indexed={}
for repo in M1["repositories"]:
    code=repo["code"]
    for f in repo["files"]:
        rel=code+"/"+f["path"]
        p=ROOT/"upstream"/rel
        assert p.is_file() and not p.is_symlink()
        raw=p.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==f["sha256"]
        assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==f["upstream_blob"]
        row={"path":rel,"bytes":len(raw),"sha256":f["sha256"],"upstream_blob":f["upstream_blob"],"mode":f["upstream_mode"]}
        try:
            s=raw.decode("utf-8")
            if "\0" in s: raise UnicodeError("NUL")
            row["kind"]="text";row["lines"]=len(s.splitlines());row["signals"]=signals(s)
            if p.suffix.lower()==".py":row["python_ast"]=python_inspect(s)
            dep=dependency_names(f["path"],s)
            if dep:row["dependency_declaration"]=dep
            if p.suffix.lower() in (".md",".markdown"):row["heading_lines"]=[i for i,l in enumerate(s.splitlines(),1) if re.match(r"^#{1,6}\s",l)][:50]
        except UnicodeError:row["kind"]="binary";row["review"]="byte/hash inspection only; no execution or format rendering"
        records.append(row);indexed[rel]=row
assert len(records)==539
per=[]
for e in M2["entries"]:
    code=e["id"].split("-")[0]
    files=[indexed[code+"/"+path] for path in e["supporting_inventory"]["files"]]
    observed=Counter()
    for file in files:observed.update(file.get("signals",{}).keys())
    per.append({"id":e["id"],"primary":e["source"]["custody_path"],"files_inspected":len(files),"text_files":sum(x["kind"]=="text" for x in files),"binary_files":sum(x["kind"]=="binary" for x in files),"python_files":sum("python_ast" in x for x in files),"signal_file_counts":dict(observed),"dependency_files":[x["path"] for x in files if "dependency_declaration" in x],"license_files":e["supporting_inventory"]["nested_legal_paths"],"review_status":"Static inspection and primary mechanism analysis; signal presence is not proof of execution, network use, a credential, or license clearance. Any proposed code reuse requires focused semantic, dependency, security and host review before execution."})
assert len(per)==76 and len({v["id"] for v in per})==76
result={"scope":"Static byte-by-byte inspection; no archived source executed, imported or installed. Text signals and Python syntax tree are indicators only; no claim of exhaustive semantic or security audit.","source_commit":M2["source_commit"],"summary":{"files":len(records),"text":sum(x["kind"]=="text" for x in records),"binary":sum(x["kind"]=="binary" for x in records),"python_ast":sum("python_ast" in x for x in records),"python_parse_failures":sum(x.get("python_ast",{}).get("parse")=="failed" for x in records),"dependency_declarations":sum("dependency_declaration" in x for x in records),"entry_count":len(per)},"entries":per,"files":records}
(ROOT/"registry"/"m2-static-inspection.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
print(json.dumps(result["summary"]))
