"""Validated append-only SQLite service; SQL is shared with the private D1 backend."""
import json
from pathlib import Path
from .engine import validate, freeze_plan, assess

SQL = Path(__file__).with_name("registry.sql")

def install(db):
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(SQL.read_text())

def current(db, release):
    row=db.execute("SELECT revision,record FROM qep_current_case WHERE release_id=?", (release,)).fetchone()
    return (row[0],validate(json.loads(row[1]))) if row else None

def append_case(db, revision, record):
    validate(record)
    db.execute("INSERT INTO qep_case_event(case_id,revision,release_id,record) VALUES(?,?,?,?)",
               (record["id"],revision,record["release_id"],json.dumps(record)))

def resolve_profile(db, release, profile, timestamp):
    if profile not in {"standalone_skill","skills_only_plugin","mcp_enabled_plugin"}:
        raise ValueError("unresolved profile")
    with db:
        row=db.execute("SELECT profile FROM qep_gate WHERE release_id=?", (release,)).fetchone()
        if not row or (row[0] is not None and row[0]!=profile):
            raise ValueError("missing gate or conflicting profile")
        existing=current(db,release)
        if existing:
            return existing[1]
        record=dict(kind="case",id="qep:"+release,created_at=timestamp,release_id=release,standard_version="1.0",
                    sequence=1,prior_case_id=None,profile=profile,state="blocked",ratings=None,score=None,
                    classification=None,critical_failure=False,missing_evidence=["frozen_plan","preflight","behavioral_checks","matched_baseline","independent_assessment"],
                    assessor_id=None,independent_assessment=False,finding_ids=[],disposition="blocked",updated_at=timestamp)
        append_case(db,1,record)
        db.execute("UPDATE qep_gate SET profile=?,reason='frozen_plan_and_assessment_evidence_required' WHERE release_id=?", (profile,release))
        return record

def start(db, release, **plan_args):
    with db:
        rev,case=current(db,release)
        plan=freeze_plan(case,**plan_args)
        append_case(db,rev+1,dict(case,state="pending",disposition="pending",updated_at=plan["frozen_at"]))
        db.execute("INSERT INTO qep_plan VALUES(?,?,?)",(case["id"],release,json.dumps(plan)))
        append_case(db,rev+2,dict(case,state="assessing",disposition="pending",updated_at=plan["frozen_at"]))
        return plan

def add_evidence(db, e):
    validate(e)
    if e["kind"]!="evidence":
        raise ValueError("expected evidence")
    with db:
        db.execute("INSERT INTO qep_evidence VALUES(?,?,?,?)",(e["id"],e["case_id"],e["release_id"],json.dumps(e)))

def add_finding(db, f):
    validate(f)
    if f["kind"]!="finding":
        raise ValueError("expected finding")
    with db:
        db.execute("INSERT INTO qep_finding VALUES(?,?,?)",(f["id"],f["case_id"],json.dumps(f)))

def finalize(db, release, ratings, **kwargs):
    with db:
        rev,case=current(db,release)
        plan=json.loads(db.execute("SELECT record FROM qep_plan WHERE case_id=?",(case["id"],)).fetchone()[0])
        evidence=[json.loads(r[0]) for r in db.execute("SELECT record FROM qep_evidence WHERE case_id=?",(case["id"],))]
        findings=[json.loads(r[0]) for r in db.execute("SELECT record FROM qep_finding WHERE case_id=?",(case["id"],))]
        result=assess(case,plan,evidence,findings,ratings,**kwargs)
        append_case(db,rev+1,result)
        return result

def resume(db, release, timestamp):
    """Resume a blocked assessment with its original frozen checks; preserve negative evidence."""
    with db:
        rev,case=current(db,release)
        if case["state"]!="blocked" or case["critical_failure"]:
            raise ValueError("only noncritical blocked cases can resume")
        row=db.execute("SELECT record FROM qep_plan WHERE case_id=?",(case["id"],)).fetchone()
        if not row:
            raise ValueError("start a frozen plan first")
        append_case(db,rev+1,dict(case,state="pending",disposition="pending",updated_at=timestamp))
        append_case(db,rev+2,dict(case,state="assessing",disposition="pending",updated_at=timestamp))
        return json.loads(row[0])
