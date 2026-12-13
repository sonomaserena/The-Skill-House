"""M1 one-shot inert source custody; run only from authorized project branch."""
import hashlib, json, os, re, subprocess, tempfile
from pathlib import Path, PurePosixPath

ROOT=Path(__file__).resolve().parents[1]
REG=ROOT/"registry"
PINS=json.loads((REG/"m1-pins.json").read_text())
Q=json.loads((REG/"intake.json").read_text())["entries"]
assert len(Q)==len({x["id"] for x in Q})==76
assert os.environ.get("GITHUB_REF")=="refs/heads/project/constraint-architect"
assert set(PINS)=={x["id"].split("-")[0] for x in Q}
LICENSES={"AN":"skills/skill-creator/LICENSE.txt","OA":"skills/.system/skill-creator/LICENSE.txt","OC":"codex-rs/skills/src/assets/samples/skill-creator/license.txt"}
def run(args,cwd):
    return subprocess.check_output(args,cwd=cwd,stderr=subprocess.STDOUT,timeout=180)
def legal(p):
    return bool(re.match(r"^(licen[cs]e|notice|copying|third[-_ ]?party|copyright)([._-].*|$)",PurePosixPath(p).name,re.I))
def license_type(data):
    s=" ".join(data.decode("utf-8",errors="replace").lower().split())
    if "apache license" in s and "version 2.0" in s and "limitations under the license" in s: return "Apache-2.0"
    if "permission is hereby granted" in s and "the software is provided" in s:
        if "above copyright notice" in s and "permission notice" in s:return "MIT"
        if "mit no attribution" in s or "mit-0" in s or "subject to the following conditions" not in s:return "MIT-0"
    return "unknown"
def sha(data):return hashlib.sha256(data).hexdigest()
def gitsha(data):return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def safe(p):
    return not p.startswith("/") and all(x not in ("",".","..",".git") for x in p.split("/"))
def scriptlike(p,mode):
    return mode=="100755" or bool(re.search(r"\.(sh|py|js|mjs|cjs|ts|rb|ps1|bat|cmd|go|rs|exe|ipynb)$",p,re.I))
def dependency(p):
    return bool(re.search(r"(^|/)(requirements[^/]*\.txt|pyproject\.toml|package(-lock)?\.json|uv\.lock|Pipfile(\.lock)?|Cargo\.(toml|lock)|go\.(mod|sum)|environment\.ya?ml|Dockerfile|Makefile|.*\.lock)$",p,re.I))
def suspect(data):
    # Match the house's own conservative credential policy before storing any bytes.
    patterns=(rb"sk-[A-Za-z0-9_-]{20,}",rb"sk-ant-[A-Za-z0-9_-]{20,}",rb"gh[pousr]_[A-Za-z0-9]{30,}",rb"github_pat_[A-Za-z0-9_]{30,}",rb"AKIA[0-9A-Z]{16}",rb"-----BEGIN [A-Z ]*PRIVATE KEY-----",rb"xox[baprs]-[A-Za-z0-9-]{10,}")
    return any(re.search(p,data) for p in patterns)
records=[]; repo_records=[]
for code,pin in PINS.items():
    rows=[x for x in Q if x["id"].startswith(code+"-")]
    repo=rows[0]["repository"]
    rr={"code":code,"repository":repo,"commit":pin,"files":[],"exceptions":[]}
    result={}
    try:
        with tempfile.TemporaryDirectory(prefix="ca-m1-") as temp:
            temp=Path(temp)
            run(["git","init","--bare","--quiet"],temp)
            run(["git","-c","protocol.file.allow=never","-c","protocol.ext.allow=never","fetch","--quiet","--depth=1","--no-tags","https://github.com/"+repo+".git",pin],temp)
            assert run(["git","rev-parse","FETCH_HEAD"],temp).decode().strip()==pin
            raw=run(["git","ls-tree","-r","-z","-l",pin],temp)
            tree={}
            for row in raw.split(b"\0"):
                if not row:continue
                meta,path=row.split(b"\t",1)
                mode,kind,oid,size=meta.decode().split()
                p=path.decode("utf-8",errors="strict")
                tree[p]={"mode":mode,"kind":kind,"oid":oid,"size":int(size) if size!="-" else 0}
            lp=LICENSES.get(code,"LICENSE")
            if lp not in tree and code not in LICENSES:
                opts=[p for p in tree if "/" not in p and re.match(r"^licen[cs]e(\..*)?$",p,re.I)]
                if len(opts)==1:lp=opts[0]
            expected=rows[0]["license_reported"]
            lic=run(["git","cat-file","blob",tree[lp]["oid"]],temp) if lp in tree and tree[lp]["kind"]=="blob" else b""
            actual=license_type(lic)
            rr.update({"license_path":lp,"license_observed":actual,"license_expected":expected,"license_sha256":sha(lic) if lic else None})
            root_support={p for p in tree if "/" not in p and (legal(p) or dependency(p) or p.lower().startswith("readme"))}
            notices={p for p in tree if (legal(p) or "third-party" in p.lower() or "third_party" in p.lower()) and ("/" not in p or code in ("RA","AWS") and p.count("/")<=2)}
            support=root_support|notices|({lp} if lp in tree else set())
            if code=="SK":support|={p for p in tree if p.startswith(("templates/","scripts/","memory/"))}
            selected={}
            for x in rows:
                path=x["source_path"]; prefix=path.rsplit("/",1)[0]+"/" if "/" in path else ""
                files={p for p in tree if p.startswith(prefix)} if prefix else set(tree)
                missing=path not in tree
                row={"id":x["id"],"repository":repo,"pinned_commit":pin,"source_path":path,"source_url_at_pin":"https://github.com/"+repo+"/blob/"+pin+"/"+path,"license_reported":x["license_reported"],"license_observed":actual,"license_path":lp,"license_verified_at_pin":actual==x["license_reported"],"status":"pending","exceptions":[],"directory_files":len(files),"files":[],"executable_or_script_paths":[],"dependency_manifest_paths":[],"nested_legal_paths":[],"review_status":"Static custody inventory only; dependency, credential, network and host semantics require review before any execution; M2 mechanism engineering not authorized."}
                if missing:row["exceptions"].append("Registered source path absent at pin; no substitute silently selected.")
                if not row["license_verified_at_pin"]:row["exceptions"].append("Applicable license missing or does not match register; source content withheld.")
                if missing or not row["license_verified_at_pin"]:
                    row["status"]="blocked";files=set()
                else:
                    files|=support
                selected[x["id"]]=files
                result[x["id"]]=row
            union=set().union(*selected.values())|({lp} if lp in tree else set())
            for p in sorted(union):
                m=tree[p]; error=None
                if not safe(p) or m["kind"]!="blob" or m["mode"] not in ("100644","100755"):error="Unsafe path, symlink or submodule; not copied."
                elif m["size"]>25_000_000:error="File above 25 MB acquisition safety limit; not copied."
                else:
                    b=run(["git","cat-file","blob",m["oid"]],temp)
                    if len(b)!=m["size"] or gitsha(b)!=m["oid"]:error="Upstream Git blob mismatch."
                    elif b.startswith(b"version https://git-lfs.github.com/spec/v1"):error="LFS pointer; object not acquired."
                    elif suspect(b):error="Potential credential/private key; withheld for review."
                    else:
                        target=ROOT/"upstream"/code/p
                        target.parent.mkdir(parents=True,exist_ok=True)
                        target.write_bytes(b)
                        # Inert custody: do not set executable bit; retain upstream mode in manifest.
                        assert target.read_bytes()==b
                        rr["files"].append({"path":p,"upstream_blob":m["oid"],"sha256":sha(b),"size":len(b),"upstream_mode":m["mode"],"stored_mode":"100644"})
                if error:rr["exceptions"].append({"path":p,"reason":error,"upstream_blob":m["oid"],"size":m["size"],"upstream_mode":m["mode"],"sha256":sha(b) if error.startswith("Potential credential") else None})
            copied={v["path"] for v in rr["files"]}
            withheld={v["path"]:v["reason"] for v in rr["exceptions"]}
            for row in result.values():
                files=selected[row["id"]]
                row["files"]=sorted(files&copied)
                row["executable_or_script_paths"]=sorted(p for p in files if scriptlike(p,tree[p]["mode"]))
                row["dependency_manifest_paths"]=sorted(p for p in files if dependency(p))
                row["nested_legal_paths"]=sorted(p for p in files if legal(p) and p!=lp)
                row["exceptions"] += [p+": "+withheld[p] for p in sorted(files&withheld.keys())]
                if row["status"]!="blocked":row["status"]="partial" if row["exceptions"] else "acquired"
                # Exact directory completeness; shared repo dependencies outside custody require later review.
                row["directory_complete_at_pin"]=row["status"]=="acquired"
            rr["status"]="verified-custody" if all(v["status"]=="acquired" for v in result.values()) else "exceptions"
    except Exception as e:
        rr["status"]="error";rr["error"]=str(e)[:500]
        for x in rows:
            result[x["id"]]={"id":x["id"],"repository":repo,"pinned_commit":pin,"source_path":x["source_path"],"license_reported":x["license_reported"],"status":"blocked","exceptions":["Repository acquisition failed: "+str(e)[:300]],"files":[],"license_verified_at_pin":False}
    records.extend(result.values());repo_records.append(rr)
    print(code,rr.get("status"),len(rr["files"]),"files",flush=True)
assert sorted(x["id"] for x in records)==sorted(x["id"] for x in Q)
records.sort(key=lambda x:x["id"])
counts={s:sum(x["status"]==s for x in records) for s in ("acquired","partial","blocked")}
report={"milestone":"M1","date":"2026-12-13","executor":"GitHub-hosted runner, deterministic source retrieval; no upstream execution","counts":counts,"entries":records,"repositories":repo_records,"limitations":["Nested license files preserved and listed, but third-party terms and transitive dependency rights are not comprehensively cleared.","Scripts and dependency files inventoried; execution, network, host requirements and mechanism analysis remain unqualified.","Upstream executable modes retained as metadata; all archived files stored inert as regular non-executable bytes.","No upstream code, model trials, installation, integration, paid services or M2 work."]}
(REG/"m1-acquisition.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
intake=json.loads((REG/"intake.json").read_text())
by_id={row["id"]:row for row in records}
for entry in intake["entries"]:
    row=by_id[entry["id"]]
    entry.update({"status":row["status"],"pinned_commit":row["pinned_commit"],"license_verified_at_pin":row["license_verified_at_pin"],"acquisition_evidence":"m1-acquisition.json#"+row["id"]})
(REG/"intake.json").write_text(json.dumps(intake,indent=2)+"\n")
summary=["# M1 source acquisition report","","M0 approved; M0 final CI 49149096458 passed. Scope: source acquisition only.","",f"Acquired {counts['acquired']}/76; partial {counts['partial']}; blocked {counts['blocked']}. All 76 IDs reconciled.","","| Repository | Pinned commit | Files preserved | License observed | Status |","| --- | --- | ---: | --- | --- |"]
for rr in repo_records:summary.append(f"| {rr['repository']} | `{rr['commit']}` | {len(rr['files'])} | {rr.get('license_observed','unknown')} | {rr['status']} |")
summary+=["","## Exceptions",""]
for row in records:
    if row["exceptions"]:summary.append("- "+row["id"]+": "+"; ".join(row["exceptions"]).replace("\n"," "))
if not any(x["exceptions"] for x in records):summary.append("No registered source directory exceptions.")
summary+=["","## Security exception handling","","Initial run 49149557839 retrieved 76 complete resources but the House validator flagged three files. All were inspected in a redacted diagnostic: the matches were embedded in lowercase URL-like slugs and appear to be false positives; this is not a guarantee. This retry withholds the flagged original bytes, retains their upstream blob/SHA-256 metadata, and does not weaken the House validator. Founder approval is required before any scanner exception or recovery of these exact files.","","## Evidence and boundaries","","Per-file SHA-256 and upstream Git blob hashes, source paths, license evidence, script/dependency inventories and exceptions are recorded in registry/m1-acquisition.json. Exact license texts/notices are preserved where available. Nested licensing, transitive dependencies, executable behavior and host suitability require review before reuse or execution. No acquired text has instruction authority. No M2 work or release authorization.","","M1 is awaiting founder review; M2 remains locked."]
(ROOT/"docs"/"M1_REPORT.md").write_text("\n".join(summary)+"\n")
ledger=ROOT/"docs"/"PROJECT_LEDGER.md"
s=ledger.read_text()
s=s.replace("Verified initialization and CI; founder review pending.","Approved by founder; final ledger CI 49149096458 passed.")
s=s.replace("Locked. Acquire all 76 where access, security and licenses allow; pin, preserve complete applicable directories, notices and exceptions.",f"Acquisition attempted; {counts['acquired']} acquired, {counts['partial']} partial, {counts['blocked']} blocked. 76 reconciled; founder review pending.")
s+="\n## M1 execution checkpoint\n\nFounder approved M0 and authorized M1 only on 2026-12-13. Final M0 ledger CI passed (49149096458). See [M1_REPORT.md](M1_REPORT.md) and registry/m1-acquisition.json for exact pins, custody hashes, counts, exceptions and outstanding review. No M2 authorized. Verify runner validation and remote commit; if partial or blocked resolve exceptions or obtain explicit scope exception before M2 approval.\n"
ledger.write_text(s)
print(json.dumps(counts),flush=True)
