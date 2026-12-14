"""M4 private event intake, exact-release status and fail-closed authorization."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from qualification.engine.engine import validate
SQL=Path(__file__).with_name("registry.sql")

def install(db):
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(SQL.read_text())

def event_statement(event):
    required=("source_namespace","scope","source_id","edition","release_key","profile","version_label","observed_at","source_ref")
    if set(event)!=set(required) or any(not isinstance(event[k],str) or not event[k].strip() for k in required if k not in ("profile","version_label")):
        raise ValueError("invalid event identity")
    if event["profile"] not in (None,"standalone_skill","skills_only_plugin","mcp_enabled_plugin"):
        raise ValueError("invalid profile")
    timestamp(event["observed_at"])
    identity=[event[k] for k in required[:5]]
    event_id="event:"+hashlib.sha256(json.dumps(identity,separators=(",",":")).encode()).hexdigest()
    return dict(sql="INSERT INTO qep_development_event(event_id,"+",".join(required)+") VALUES("+",".join("?" for _ in range(10))+") ON CONFLICT DO NOTHING",
                params=[event_id]+[event[k] for k in required])

def intake(db,event):
    s=event_statement(event)
    with db:
        return db.execute(s["sql"],s["params"]).rowcount

def timestamp(value):
    d=datetime.fromisoformat(value.replace("Z","+00:00"))
    if d.tzinfo is None:
        raise ValueError("timezone required")
    return d

def status_statement(*, namespace, scope, source_id, edition, release_key):
    """Single snapshot, suitable for read-only D1 or SQLite transport."""
    return dict(sql="""SELECT r.id AS release_id,r.observed_at AS observed_at,c.revision AS case_revision,c.record AS assessment,
      a.current_release_key AS current_release_key,EXISTS(SELECT 1 FROM qep_gate g WHERE g.release_id=r.id) AS has_gate,
      COALESCE((SELECT json_group_array(json(d.record)) FROM qep_release_decision d
      WHERE d.case_id=c.case_id AND d.case_revision=c.revision AND d.release_id=r.id),'[]') AS decisions
      FROM sentinel_artifact a JOIN sentinel_release r ON r.artifact_id=a.id
      LEFT JOIN qep_current_case c ON c.release_id=r.id
      WHERE a.source_namespace=? AND a.scope=? AND a.source_id=? AND a.edition=? AND r.immutable_release_id=?""",
      params=[namespace,scope,source_id,edition,release_key])

def read_status(db, *, namespace, scope, source_id, edition, release_key, now):
    """Mux read-only status; exact stable identity + immutable release, never name match."""
    st=status_statement(namespace=namespace,scope=scope,source_id=source_id,edition=edition,release_key=release_key)
    rows=db.execute(st["sql"],st["params"]).fetchall()
    return project_status(rows,release_key=release_key,now=now)

def project_status(rows, *, release_key, now):
    if len(rows)!=1:
        return dict(qualification="unknown",release_allowed=False,reason="exact release unavailable")
    row=rows[0]
    if isinstance(row,dict):
        row=tuple(row[k] for k in ("release_id","observed_at","case_revision","assessment","current_release_key","has_gate","decisions"))
    rid,observed,rev,raw,current,gate,decision_json=row
    if raw is None:
        return dict(qualification="blocked" if gate else "unassessed",release_allowed=False,reason="profile/evidence pending or historical baseline")
    case=validate(json.loads(raw))
    result=dict(qualification=case["state"],score=case["score"],release_allowed=False,
                reason="separate owner release approval required",observed_at=observed,case_revision=rev)
    if current!=release_key:
        result["reason"]="release is not current in verified inventory"
        return result
    if case["critical_failure"] or case["missing_evidence"] or not case["independent_assessment"] or case["score"] is None:
        result["reason"]="critical or unsupported qualification"
        return result
    decisions=[validate(x) for x in json.loads(decision_json)]
    if not decisions:
        return result
    latest=max(decisions,key=lambda d:(timestamp(d["created_at"]), d["decision_type"] in ("withdraw","reject"),d["id"]))
    if timestamp(latest["created_at"])>timestamp(now) or (latest["expires_at"] and timestamp(latest["expires_at"])<=timestamp(now)):
        result["reason"]="approval expired or not yet effective"
        return result
    if latest["review_trigger"]:
        result["reason"]="review trigger requires fresh explicit decision"
        return result
    if latest["decision_type"]=="release_approval" and case["state"]=="qualified":
        result.update(release_allowed=True,reason="exact qualified release approved")
    elif latest["decision_type"]=="override" and case["state"]=="deficient" and latest["expires_at"]:
        result.update(qualification="owner_exception",release_allowed=True,reason="time-bounded owner exception; underlying deficiency retained")
    else:
        result["reason"]="release rejected or approval withdrawn"
    return result

def record_decision(db, decision, *, authenticated_owner, case_revision, release_id):
    if not authenticated_owner or decision["approver_id"]!=authenticated_owner or decision["scope"]!=release_id or decision["decision_type"] not in ("release_approval","override","reject","withdraw"):
        raise ValueError("authenticated release-specific owner decision required")
    if decision["decision_type"]=="override" and (not decision["expires_at"] or timestamp(decision["expires_at"])<=timestamp(decision["created_at"])):
        raise ValueError("override requires future expiry")
    validate(decision)
    with db:
        db.execute("INSERT INTO qep_release_decision VALUES(?,?,?,?,?)",(decision["id"],decision["case_id"],case_revision,release_id,json.dumps(decision)))

def require_release(status, *, preflight_static_verdict):
    """Fail closed before a real release; structural pass and owner approval are separate."""
    if preflight_static_verdict!="STATIC PASS":
        raise PermissionError("structural preflight has not passed")
    if status.get("release_allowed") is not True:
        raise PermissionError("QEP release blocked: "+status.get("reason","unverified"))
    return status
