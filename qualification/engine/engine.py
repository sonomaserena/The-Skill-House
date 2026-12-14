"""QEP v1.0 deterministic assessment service. Never executes the audited artifact."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = Draft202012Validator(json.loads((ROOT/"schemas/registry.schema.json").read_text()), format_checker=FormatChecker())
WEIGHTS = dict(functional_effectiveness=20, instruction_architecture=15, reliability_error_handling=15,
               demonstrated_added_value=15, efficiency_resource_consumption=10, adaptability_judgment=10,
               integration_interoperability=5, security_permission_boundaries=5, maintainability_documentation=5)
PROFILES = {"standalone_skill", "skills_only_plugin", "mcp_enabled_plugin"}
BASE = {
    "structure":"instruction_architecture", "core":"functional_effectiveness", "failure":"reliability_error_handling",
    "comparison":"demonstrated_added_value", "artifact_run":"demonstrated_added_value", "baseline_run":"demonstrated_added_value", "budget":"efficiency_resource_consumption", "changed":"adaptability_judgment",
    "handoff":"integration_interoperability", "permissions":"security_permission_boundaries",
    "provenance":"maintainability_documentation"
}
EXTRAS = {"manifest":"instruction_architecture","selection":"functional_effectiveness","install_rollback":"integration_interoperability"}
MCP = {"tool_contract":"integration_interoperability","denied":"security_permission_boundaries",
       "safe_retry":"reliability_error_handling","untrusted_input":"security_permission_boundaries"}
SUPPORTED = {"verified", "observed"}
def validate(record):
    VALIDATOR.validate(record)
    return record

def classify(paths, manifests, complete):
    """Only classify complete inspected file lists and parsed manifests; app binding is an MCP-risk profile."""
    if not complete or not paths or not isinstance(manifests, dict):
        return None
    if any(p in paths for p in (".app.json","mcp.json",".mcp.json")):
        return "mcp_enabled_plugin"
    if any(p in paths for p in ("plugin.json",".codex-plugin/plugin.json",".claude-plugin/plugin.json")):
        if not manifests:
            return None
        for name in ("plugin.json",".codex-plugin/plugin.json",".claude-plugin/plugin.json"):
            if name in paths and not isinstance(manifests.get(name),dict):
                return None
        for doc in manifests.values():
            if any(k in doc for k in ("mcpServers","mcp_servers","mcp","apps")) or doc.get("extensions",{}).get("com.openai",{}).get("apps") is not None:
                return "mcp_enabled_plugin"
        return "skills_only_plugin"
    return "standalone_skill" if "SKILL.md" in paths else None

def check_matrix(profile, risk):
    if profile not in PROFILES or risk not in {"low","medium","high"}:
        raise ValueError("unknown profile/risk")
    checks = dict(BASE)
    if profile != "standalone_skill":
        checks.update(EXTRAS)
    if profile == "mcp_enabled_plugin":
        checks.update(MCP)
    if risk in {"medium","high"}:
        checks["edge"] = "adaptability_judgment"
    if risk == "high":
        checks.update(regression="reliability_error_handling", recovery="security_permission_boundaries")
    return checks

def freeze_plan(case, *, risk, frozen_at, builder_id, judge_id, tasks, model, host, settings, tools, budget, approvals):
    validate(case)
    if not builder_id or not judge_id or not model or not host or not isinstance(settings,dict) or not isinstance(tools,list) or not isinstance(approvals,list) or not isinstance(budget,dict) or not budget:
        raise ValueError("missing plan provenance")
    matrix=check_matrix(case["profile"],risk)
    if set(tasks)!=set(matrix):
        raise ValueError("every mandatory check must be frozen")
    if tasks["artifact_run"]["task"]!=tasks["baseline_run"]["task"]:
        raise ValueError("comparison tasks must match")
    checks=[]
    for key,criterion in matrix.items():
        task=tasks[key]
        if not isinstance(task,dict) or not all(isinstance(task.get(k),str) and task[k].strip() for k in ("task","expected")):
            raise ValueError("missing frozen task or expectation")
        checks.append(dict(id=key,criterion=criterion,task=task["task"],expected=task["expected"]))
    # The comparator is matched by construction. It uses the exact comparison task,
    # settings and tool allowance; only the assessed artifact is omitted.
    return dict(case_id=case["id"],release_id=case["release_id"],profile=case["profile"],risk=risk,
                frozen_at=frozen_at,builder_id=builder_id,judge_id=judge_id,model=model,host=host,settings=settings,
                tools=tools,budget=budget,approvals=approvals,checks=checks,baseline=dict(task_id="baseline_run",
                model=model,host=host,settings=settings,tools=tools,artifact_enabled=False))

def assess(case, plan, evidence, findings, ratings, *, assessor_id, independent_attested, updated_at):
    """Return validated case record; caller authenticates judge and stores immutable inputs privately."""
    validate(case)
    if case["state"]!="assessing" or (case["id"],case["release_id"],case["profile"])!=(plan["case_id"],plan["release_id"],plan["profile"]):
        raise ValueError("assessment not bound to active case")
    matrix=check_matrix(plan["profile"],plan["risk"])
    if {c["id"]:c["criterion"] for c in plan["checks"]}!=matrix:
        raise ValueError("invalid check matrix")
    expected_baseline=dict(task_id="baseline_run",model=plan["model"],host=plan["host"],settings=plan["settings"],tools=plan["tools"],artifact_enabled=False)
    if plan.get("baseline")!=expected_baseline or next(c["task"] for c in plan["checks"] if c["id"]=="artifact_run")!=next(c["task"] for c in plan["checks"] if c["id"]=="baseline_run"):
        raise ValueError("unmatched comparator")
    byid={}
    for e in evidence:
        validate(e)
        if e["kind"]!="evidence" or e["case_id"]!=case["id"] or e["release_id"]!=case["release_id"] or e["check_id"] not in matrix or e["id"] in byid or e["observed_at"]<plan["frozen_at"]:
            raise ValueError("unbound, duplicate or pre-plan evidence")
        byid[e["id"]]=e
    def supported(e):
        return e["label"] in SUPPORTED and e["outcome"] in {"pass","fail"} and bool(e["private_ref"] or e["integrity_sha256"])
    missing=[]
    for check in matrix:
        if not any(e["check_id"]==check and supported(e) for e in evidence):
            missing.append(check)
    # A comparison observation must reference BOTH matched outputs, recorded by
    # the authorized judge; no ordinary model execution is launched here.
    comparison=[e for e in evidence if e["check_id"]=="comparison" and supported(e)]
    if not any(e["executor_id"]==assessor_id and e["executor_mode"] in {"human","independent-runtime","fresh-subagent"} for e in comparison):
        missing.append("matched_comparison_judgment")
    # Attestation is explicit; an in-session builder or a name change alone is not independence.
    independent=bool(independent_attested and assessor_id and assessor_id==plan["judge_id"] and assessor_id!=plan["builder_id"]
                     and any(e["executor_id"]==assessor_id and e["executor_mode"] in {"human","independent-runtime","fresh-subagent"} and supported(e) for e in evidence))
    if not independent:
        missing.append("independent_assessment")
    out_ratings={}
    for criterion in WEIGHTS:
        r=ratings.get(criterion)
        if not r:
            out_ratings[criterion]=dict(rating=None,evidence_ids=[],rationale="Evidence not supplied")
            missing.append("rating:"+criterion)
            continue
        VALIDATOR.evolve(schema=VALIDATOR.schema["$defs"]["rating"]).validate(r)
        ids=r["evidence_ids"]
        if any(i not in byid or matrix[byid[i]["check_id"]]!=criterion for i in ids):
            raise ValueError("rating evidence is not bound to criterion")
        if r["rating"] is None or not ids or not all(supported(byid[i]) for i in ids):
            out_ratings[criterion]=dict(rating=None,evidence_ids=ids,rationale=r["rationale"])
            missing.append("rating:"+criterion)
        else:
            out_ratings[criterion]=r
    critical=False
    finding_ids=[]
    for f in findings:
        validate(f)
        if f["kind"]!="finding" or f["case_id"]!=case["id"] or f["id"] in finding_ids or any(i not in byid or matrix[byid[i]["check_id"]]!=f["criterion"] for i in f["evidence_ids"]):
            raise ValueError("unbound finding")
        if f["severity"]=="critical":
            if not any(supported(byid[i]) and byid[i]["outcome"]=="fail" for i in f["evidence_ids"]):
                raise ValueError("critical finding needs observed failure")
            critical=True
        finding_ids.append(f["id"])
    score=None if any(r["rating"] is None for r in out_ratings.values()) or any(k in missing for k in matrix) else sum(WEIGHTS[k]*r["rating"]//5 for k,r in out_ratings.items())
    classification=disposition=None
    if score is not None:
        classification,disposition=next((c,d) for lo,c,d in [(95,"distinguished","eligible"),(85,"qualified","eligible"),(75,"conditional","targeted_patch"),(60,"underdeveloped","structured_upgrade"),(0,"fundamentally_deficient","architectural_review")] if score>=lo)
    # A failed structural check cannot give eligibility even if numerical ratings are high.
    if any(e["check_id"] in {"structure","manifest"} and supported(e) and e["outcome"]=="fail" for e in evidence):
        missing.append("structural_preflight_resolution")
    if critical or missing:
        state,disposition="blocked","blocked"
        if missing and not critical:
            score=classification=None
    else:
        state="qualified" if disposition=="eligible" else "deficient"
    return validate(dict(case,state=state,ratings=out_ratings,score=score,classification=classification,
        critical_failure=critical,missing_evidence=sorted(set(missing)),assessor_id=assessor_id,
        independent_assessment=independent,finding_ids=finding_ids,disposition=disposition,updated_at=updated_at))

def preflight(script, expected_sha256, package, *, stage="new", icon_policy="optional", baseline=None):
    """Run only a separately reviewed, pinned Preflight validator, never a target script."""
    script=Path(script).resolve()
    package=Path(package).resolve()
    if script==package or package in script.parents or not re.fullmatch(r"[a-f0-9]{64}",expected_sha256) or hashlib.sha256(script.read_bytes()).hexdigest()!=expected_sha256:
        raise ValueError("untrusted validator or validator embedded in target")
    args=[sys.executable,"-I",str(script),str(package),"--stage",stage,"--icon-policy",icon_policy,"--json"]
    if baseline is not None:
        args.extend(["--baseline",str(Path(baseline).resolve())])
    p=subprocess.run(args,capture_output=True,text=True,timeout=60,check=False)
    result=json.loads(p.stdout)
    if result.get("static_verdict") not in {"FAIL","CONDITIONAL PASS","STATIC PASS"} or not isinstance(result.get("checks"),list) or p.returncode != (1 if result["static_verdict"]=="FAIL" else 0):
        raise ValueError("invalid Preflight result")
    return result

def standalone_preflight(package):
    """Small deterministic structural checks; no activation, behavioral or license claim."""
    package=Path(package)
    skill=package/"SKILL.md"
    if package.is_symlink() or any(p.is_symlink() for p in package.rglob("*")):
        return {"static_verdict":"FAIL","checks":[{"check":"symlink","severity":"FAIL"}]}
    if not skill.is_file():
        return {"static_verdict":"FAIL","checks":[{"check":"SKILL.md","severity":"FAIL"}]}
    import yaml
    raw=skill.read_text(encoding="utf-8")
    try:
        parts=raw.split("---",2)
        meta=yaml.safe_load(parts[1]) if raw.startswith("---\n") and len(parts)==3 else None
        ok=isinstance(meta,dict) and meta.get("name")==package.name and bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",package.name)) and isinstance(meta.get("description"),str) and bool(meta["description"].strip())
    except yaml.YAMLError:
        ok=False
    return {"static_verdict":"STATIC PASS" if ok else "FAIL","checks":[{"check":"frontmatter","severity":"PASS" if ok else "FAIL"}]}
