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
            "prior_case_id":prior_plan["case_id"],"retest":retest,"carry_candidates":carry,
            "score":None,"status":"pending_independent_reassessment"}

def link_successor(db, dossier, successor, plan):
    validate(successor)
    if plan["successor_case_id"]!=successor["id"] or plan["successor_release_id"]!=successor["release_id"] or plan["prior_case_id"]!=dossier["case_id"] or plan["score"] is not None:
        raise ValueError("unbound successor plan")
    rec=dict(plan,dossier_id=dossier["id"])
    with db:
        db.execute("INSERT INTO qep_requalification VALUES(?,?,?,?)",(dossier["id"],successor["id"],successor["release_id"],json.dumps(rec)))
    return rec
