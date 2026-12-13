"""Run only native deterministic D01-D12; retain real results, no model calls."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

RUN=Path(__file__).resolve().parent
record_path=RUN/"evidence.json"
record=json.loads(record_path.read_text())
out=RUN/"outputs"
out.mkdir(exist_ok=True)
casefile=RUN/"cases/frozen-cases.json"
candidate=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
result=[]
for row in record["cases"]:
    if not row["id"].startswith("D"):
        continue
    if row["status"]!="pending":
        raise SystemExit("Existing evidence; do not overwrite. Freeze a new run.")
    p=subprocess.run([sys.executable,"-m","unittest","-v","test_foundation.Foundation.test_"+row["id"]],
                     cwd=RUN,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=30)
    output=out/(row["id"]+".txt")
    output.write_bytes(p.stdout)
    row.update(status="passed" if p.returncode==0 else "failed",method="native Python deterministic synthetic fixture",
               observation="Actual unittest exit "+str(p.returncode)+"; no LLM behavior inferred.",
               input=casefile.relative_to(RUN).as_posix(),output=output.relative_to(RUN).as_posix(),
               output_sha256=hashlib.sha256(p.stdout).hexdigest(),executor="GitHub Actions Python 3.12",
               condition="native-reference-only",candidate_commit=candidate)
    result.append({"id":row["id"],"exit":p.returncode})
    print(row["id"],p.returncode,flush=True)
record_path.write_text(json.dumps(record,indent=2)+"\n")
(RUN/"deterministic-summary.json").write_text(json.dumps({"candidate_commit":candidate,"results":result,
 "passed":sum(x["exit"]==0 for x in result),"failed":sum(x["exit"]!=0 for x in result),
 "limits":"Synthetic deterministic checks only. Model behavior, independent review, host activation and installation not tested."},indent=2)+"\n")
