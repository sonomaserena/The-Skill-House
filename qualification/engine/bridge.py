"""Credential-free D1 bridge: use an already authorized parameterized query/batch transport."""
import json
from .engine import validate, freeze_plan, assess

def statement(sql, *params):
    return dict(sql=sql,params=list(params))

def case_statement(revision, record):
    validate(record)
    return statement("INSERT INTO qep_case_event(case_id,revision,release_id,record) VALUES(?,?,?,?)",
                     record["id"],revision,record["release_id"],json.dumps(record))

def start_batch(revision, case, **plan_args):
    if case["state"]!="blocked" or case["critical_failure"]:
        raise ValueError("expected noncritical blocked case")
    plan=freeze_plan(case,**plan_args)
    timestamp=plan["frozen_at"]
    return plan,[
        case_statement(revision+1,dict(case,state="pending",disposition="pending",updated_at=timestamp)),
        statement("INSERT INTO qep_plan(case_id,release_id,record) VALUES(?,?,?)",case["id"],case["release_id"],json.dumps(plan)),
        case_statement(revision+2,dict(case,state="assessing",disposition="pending",updated_at=timestamp))
    ]

def evidence_statement(record):
    validate(record)
    if record["kind"]!="evidence":
        raise ValueError("expected evidence")
    return statement("INSERT INTO qep_evidence(id,case_id,release_id,record) VALUES(?,?,?,?)",
                     record["id"],record["case_id"],record["release_id"],json.dumps(record))

def finding_statement(record):
    validate(record)
    if record["kind"]!="finding":
        raise ValueError("expected finding")
    return statement("INSERT INTO qep_finding(id,case_id,record) VALUES(?,?,?)",
                     record["id"],record["case_id"],json.dumps(record))

def final_statement(revision, case, plan, evidence, findings, ratings, **kwargs):
    result=assess(case,plan,evidence,findings,ratings,**kwargs)
    # The write succeeds only if the evidence/finding snapshot is still current.
    # The revision trigger rejects any concurrent case update.
    sql="""INSERT INTO qep_case_event(case_id,revision,release_id,record)
    SELECT ?,?,?,? WHERE (SELECT count(*) FROM qep_evidence WHERE case_id=?)=?
    AND (SELECT count(*) FROM qep_finding WHERE case_id=?)=?"""
    return result,statement(sql,result["id"],revision+1,result["release_id"],json.dumps(result),
                            result["id"],len(evidence),result["id"],len(findings))
