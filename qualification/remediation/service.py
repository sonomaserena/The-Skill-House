"""Private M3 dossier and targeted reassessment adapter; no execution or external writes."""
import json
from pathlib import Path
from qualification.engine.engine import validate, check_matrix

SQL=Path(__file__).with_name("registry.sql")
def install(db):
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(SQL.read_text())

def public_query(criterion):
    # No private fields or arbitrary user text may cross this boundary.
    if criterion not in check_matrix("mcp_enabled_plugin","high").values():
        raise ValueError("unknown public taxonomy")
    return {"mode":"FIND","criterion":criterion,"request":"Find reviewed public methods for this generic quality criterion; inspect source and license."}

def load_dossier(db, case_id, revision):
    row=db.execute("SELECT record FROM qep_dossier WHERE case_id=? AND case_revision=?",(case_id,revision)).fetchone()
    if not row:
        return None
    d=json.loads(row[0])
    validate(d["assessment_report"])
    return d

def registry_record(dossier, approval=None, successor=None):
    d=dossier
    return validate(dict(kind="remediation",id=d["id"],created_at=d["assessment_report"]["updated_at"],case_id=d["case_id"],
        assessment_report_ref=d["id"]+"#assessment_report",resource_prescription_ref=d["id"]+"#resource_prescription",
        implementation_directive_ref=d["id"]+"#implementation_directive",
        requalification_record_ref=d["id"]+"#requalification_record" if successor else None,
        approval_decision_id=approval["id"] if approval else None,
        successor_case_id=successor["id"] if successor else None))

def freeze_scope(db, dossier, *, root_cause, target_paths, preserve, acceptance_checks, rollback, affected_criteria):
    """Private directive refinement; no execution implied."""
    if dossier["status"]!="proposed" or not isinstance(root_cause,str) or not root_cause.strip() or not isinstance(rollback,str) or not rollback.strip():
        raise ValueError("diagnosis and rollback required")
    def strings(values):
        return isinstance(values,list) and bool(values) and all(isinstance(x,str) and x.strip() for x in values) and len(set(values))==len(values)
    if not all(strings(v) for v in (target_paths,preserve,acceptance_checks,affected_criteria)):
        raise ValueError("explicit target, preserve, acceptance and impact scope required")
    if any(x.startswith("/") or chr(92) in x or ":" in x or any(p in {"",".",".."} for p in x.split("/")) for x in target_paths):
        raise ValueError("target paths must be bounded repository-relative paths")
    required={r["source"]["criterion"] for r in dossier["resource_prescription"]}
    if not required<=set(affected_criteria) or not set(affected_criteria)<=set(check_matrix("mcp_enabled_plugin","high").values()):
        raise ValueError("affected criteria must cover all prescribed findings")
    record=dict(dossier_id=dossier["id"],release_id=dossier["release_id"],root_cause=root_cause,target_paths=target_paths,
                preserve=preserve,acceptance_checks=acceptance_checks,rollback=rollback,affected_criteria=affected_criteria)
    with db:
        db.execute("INSERT INTO qep_directive_scope VALUES(?,?,?)",(dossier["id"],dossier["release_id"],json.dumps(record)))
    return record

def approve(db, dossier, decision, *, authenticated_owner):
    validate(decision)
    if not authenticated_owner or decision["approver_id"]!=authenticated_owner or decision["case_id"]!=dossier["case_id"] or decision["scope"]!=dossier["id"] or decision["decision_type"]!="repair_approval":
        raise ValueError("explicit authenticated owner approval required")
    with db:
        db.execute("INSERT INTO qep_repair_approval VALUES(?,?,?)",(dossier["id"],decision["id"],json.dumps(decision)))

def reassessment_plan(prior_plan, successor, affected, unchanged_proofs):
    """Plan selective retests; never copy a rating, score or unverified observation."""
    validate(successor)
    if successor["state"]!="blocked" or successor["score"] is not None or successor["release_id"]==prior_plan["release_id"]:
        raise ValueError("new blocked release required")
    matrix=check_matrix(successor["profile"],prior_plan["risk"])
    if not affected or not set(affected)<=set(matrix.values()):
        raise ValueError("affected criteria must be explicit")
    prior_checks={c["id"]:c for c in prior_plan["checks"]}
    required={"structure","manifest","core","failure","comparison","artifact_run","baseline_run","permissions","denied","untrusted_input","safe_retry","regression","recovery","install_rollback"}
    retest=[]; carry=[]
    for check,criterion in matrix.items():
        proof=unchanged_proofs.get(check)
        if (check in required or criterion in affected or check not in prior_checks or prior_checks[check]["criterion"]!=criterion
            or not isinstance(proof,dict) or proof.get("label")!="verified" or proof.get("old_release")!=prior_plan["release_id"]
            or proof.get("new_release")!=successor["release_id"] or not proof.get("evidence_ref") or not proof.get("reason")
            or not proof.get("prior_evidence_id")):
            retest.append(check)
        else:
            carry.append(dict(check=check,**proof))
    return {"successor_case_id":successor["id"],"successor_release_id":successor["release_id"],
            "prior_case_id":prior_plan["case_id"],"affected_criteria":sorted(set(affected)),"retest":retest,"carry_candidates":carry,
            "score":None,"status":"pending_independent_reassessment"}

def link_successor(db, dossier, successor, plan):
    validate(successor)
    scope=db.execute("SELECT record FROM qep_directive_scope WHERE dossier_id=?",(dossier["id"],)).fetchone()
    if not scope or set(json.loads(scope[0])["affected_criteria"])!=set(plan.get("affected_criteria",[])):
        raise ValueError("successor plan must cover frozen approved impact scope")
    if plan["successor_case_id"]!=successor["id"] or plan["successor_release_id"]!=successor["release_id"] or plan["prior_case_id"]!=dossier["case_id"] or plan["score"] is not None:
        raise ValueError("unbound successor plan")
    rec=dict(plan,dossier_id=dossier["id"])
    with db:
        db.execute("INSERT INTO qep_requalification VALUES(?,?,?,?)",(dossier["id"],successor["id"],successor["release_id"],json.dumps(rec)))
    return rec
