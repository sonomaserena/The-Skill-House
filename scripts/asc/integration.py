"""ASC M7: private pending handoff and strictly isolated QEP contract exercise.

No live transport, authentication, release, production registry or native install.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sqlite3
import sys

from scripts.asc import construction as c
from scripts.asc import compiler
from scripts.asc import laboratory as lab
from qualification.engine import engine, storage
from qualification.lifecycle import service as lifecycle
from qualification.remediation import service as remediation

VERSION = "2.0.0-m7"
STANDARD = "1.0"
PROFILE = "standalone_skill"
FIXTURE_ROLE = "synthetic-test-operator"
FIXTURE_NAMESPACE = "synthetic"
FIXTURE_SCOPE = "asc-m7-fixture"
NOW = "2026-12-15T00:00:00Z"
LATER = "2026-12-15T00:01:00Z"
AFTER = "2026-12-15T00:02:00Z"
LIMITATIONS = [
    "Verified local compiler output and builder structural evidence only.",
    "Workshop content identity; not a registered Git tree or native release ID.",
    "Native execution, independent assessment and production Preflight unverified.",
    "QEP operational suspension: live intake, reassessment and release blocked.",
]
ROLE_ACTIONS = {
    "steward": {"prepare_pending", "inspect_pending"},
    "synthetic-test-operator": {"exercise_fixture"},
}


def authorize(role, action):
    if action not in ROLE_ACTIONS.get(role, set()):
        raise PermissionError("ASC M7 action denied; no live QEP authority")
    return True


def read(path):
    return lab.load(path)


def ref(name, data):
    c.safe_rel(name)
    return {"path": name, "sha256": c.digest(data)}


def request_key(identity, release):
    return c.digest(c.canonical({
        "namespace": identity["namespace"], "scope": identity["scope"],
        "artifact_id": identity["artifact_id"], "edition": identity["edition"],
        "release": release, "standard_version": STANDARD,
    }))


def snapshot(envelope, target, resources, compiled):
    """Reverify M5 exact artifacts; never infer capability from packaging."""
    root = c.no_links(compiled)
    report = compiler.verify(envelope, target, resources, root)
    c.require(report["status"] != "blocked" and report["archive"], "blocked target cannot enter handoff")
    manifest = read(root / "workspace/candidate-manifest.json")
    c.contract(manifest, "candidate_manifest")
    ir = envelope["contract"]
    c.require(manifest["artifact_id"] == ir["artifact_id"] and manifest["target"] == target and
              manifest["content_hash"] == report["content_hash"], "compiler manifest identity mismatch")
    data = {
        "canonical.json": c.read_regular(root / "canonical.json"),
        "compiler-report.json": c.read_regular(root / "compiler-report.json"),
        "candidate-manifest.json": c.read_regular(root / "workspace/candidate-manifest.json"),
    }
    archive = c.no_links(root / report["archive"])
    c.require(archive.stat().st_nlink == 1, "hardlinked archive refused")
    package = archive.read_bytes()
    c.require(c.digest(package) == report["archive_sha256"], "archive changed after verification")
    data["package" + c.TARGETS[target]] = package
    return report, manifest, data


def proposal(envelope, target, resources, compiled, rollback):
    lab.text(rollback)
    report, manifest, data = snapshot(envelope, target, resources, compiled)
    ir = envelope["contract"]
    c.require(rollback == ir["release_ref"] if ir["release_ref"] is not None else
              rollback == "none:new-candidate", "rollback must bind canonical parent or explicit new candidate")
    identity = {"namespace": "asc-workshop-candidate-proposed", "scope": "founder",
                "artifact_id": ir["artifact_id"], "edition": target}
    release = "sha256:" + report["content_hash"]
    handoff = {"schema_version": 1, "kind": "release_handoff",
               "artifact_id": ir["artifact_id"], "exact_release": release,
               "content_hash": report["content_hash"],
               "evidence_refs": [ref(k, v) for k, v in sorted(data.items())],
               "profile": PROFILE, "limitations": LIMITATIONS.copy() +
               ["Feature loss: " + x["reason"] for x in report["feature_losses"]],
               "independent_assessment_requested": True, "rollback_ref": rollback,
               "delivery": "pending"}
    c.contract(handoff, "release_handoff")
    record = {"schema_version": 1, "kind": "asc_pending_handoff", "adapter_version": VERSION,
              "identity": identity, "standard_version": STANDARD,
              "request_key": request_key(identity, release),
              "archive_sha256": report["archive_sha256"],
              "version_label": ir["version"], "scope": manifest["change_scope"],
              "provenance": ir["provenance"],
              "handoff": handoff, "live_intake": "blocked",
              "qualification": "unassessed", "release_allowed": False,
              "limitations": ["Proposed namespace requires reconciliation by QEP.",
                              "The local request key is not a QEP case ID."]}
    return record, data


def prepare(envelope, target, resources, compiled, rollback, output, role="steward"):
    authorize(role, "prepare_pending")
    record, files = proposal(envelope, target, resources, compiled, rollback)
    root = c.new_destination(output, c.ROOT, resources, compiled)
    root.mkdir(mode=0o700)
    try:
        for path, data in files.items():
            with (root / path).open("xb") as f:
                f.write(data)
            (root / path).chmod(0o600)
        lab.write(root / "handoff.json", record)
        (root / "handoff.json").chmod(0o600)
    except BaseException:
        shutil.rmtree(root)
        raise
    return record


def verify(envelope, target, resources, compiled, rollback, output, role="steward"):
    authorize(role, "inspect_pending")
    root = c.no_links(output)
    c.require(root.is_dir() and not root.is_relative_to(c.ROOT) and root.stat().st_mode & 0o077 == 0,
              "handoff must be external and owner-only")
    expected, data = proposal(envelope, target, resources, compiled, rollback)
    c.require({p.name for p in root.iterdir()} == set(data) | {"handoff.json"}, "unexpected handoff files")
    handoff_path = c.no_links(root / "handoff.json")
    c.require(handoff_path.stat().st_mode & 0o077 == 0 and
              c.read_regular(handoff_path) == c.canonical(expected), "handoff identity, scope or permissions changed")
    for path, content in data.items():
        p = c.no_links(root / path)
        # Archive size may exceed the generic single-file reader limit.
        c.require(p.is_file() and p.stat().st_nlink == 1 and p.stat().st_mode & 0o077 == 0 and
                  p.stat().st_size == len(content) and p.read_bytes() == content,
                  "handoff evidence bytes or private permissions changed")
    return expected


def fixture_event(record, time):
    """Map a verified candidate to a synthetic test identity, never to the live namespace."""
    h = record["handoff"]
    c.contract(h, "release_handoff")
    c.require(record["kind"] == "asc_pending_handoff" and h["delivery"] == "pending" and
              record["live_intake"] == "blocked" and record["release_allowed"] is False and
              record["standard_version"] == STANDARD and h["exact_release"] == "sha256:" + h["content_hash"],
              "invalid pending handoff")
    return {"source_namespace": FIXTURE_NAMESPACE, "scope": FIXTURE_SCOPE,
            "source_id": "fixture-" + record["identity"]["artifact_id"],
            "edition": record["identity"]["edition"], "release_key": h["exact_release"],
            "profile": PROFILE, "version_label": record["version_label"],
            "observed_at": time, "source_ref": "synthetic:asc-m7"}


def memory_registry():
    """Always create a new in-memory test registry using QEP's own schema."""
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript((c.ROOT / "qualification/sentinel/registry.sql").read_text())
    storage.install(db)
    remediation.install(db)
    lifecycle.install(db)
    return db


def case_for(db, event):
    row = db.execute("""SELECT r.id FROM sentinel_release r JOIN sentinel_artifact a ON r.artifact_id=a.id
        WHERE a.source_namespace=? AND a.scope=? AND a.source_id=? AND a.edition=? AND r.immutable_release_id=?""",
        [event[k] for k in ("source_namespace", "scope", "source_id", "edition", "release_key")]).fetchone()
    c.require(row is not None, "fixture readback missing")
    revision, case = storage.current(db, row[0])
    return row[0], revision, case


def status_for(db, event):
    return lifecycle.read_status(db, namespace=event["source_namespace"], scope=event["scope"],
        source_id=event["source_id"], edition=event["edition"], release_key=event["release_key"], now=AFTER)


def changed_paths(parent_files, successor_files):
    """Exact file-hash comparison; changes outside authorized paths fail closed."""
    def mapping(items):
        result = {}
        for item in items:
            path = str(c.safe_rel(item["path"]))
            c.require(path not in result, "duplicate manifest member")
            result[path] = lab.hash_value(item["sha256"])
        c.collision_check(list(result))
        return result
    a, b = mapping(parent_files), mapping(successor_files)
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


def successor_scope(parent, successor, parent_manifest, successor_manifest, scope):
    """Prepare bounded successor proposal; no approval or score follows from it."""
    ph, sh = parent["handoff"], successor["handoff"]
    c.require(parent["identity"] == successor["identity"] and
              parent["standard_version"] == successor["standard_version"] == STANDARD,
              "cross-artifact, edition or standard successor")
    c.require(ph["exact_release"] != sh["exact_release"] and
              ph["content_hash"] != sh["content_hash"] and sh["rollback_ref"] == ph["exact_release"],
              "successor must bind distinct exact content and parent rollback")
    for record, manifest in ((parent, parent_manifest), (successor, successor_manifest)):
        h = record["handoff"]
        c.contract(h, "release_handoff")
        c.contract(manifest, "candidate_manifest")
        hashes = manifest["file_hashes"]
        # Validate the manifest's canonical file list independently, including
        # collisions, then bind its serialized bytes to the handoff evidence.
        changed_paths(hashes, hashes)
        c.require(hashes == sorted(hashes, key=lambda x: x["path"]) and
                  c.digest(c.canonical(hashes)) == manifest["content_hash"],
                  "manifest content digest mismatch")
        refs = [r for r in h["evidence_refs"] if r["path"] == "candidate-manifest.json"]
        c.require(refs == [ref("candidate-manifest.json", c.canonical(manifest))] and
                  h["artifact_id"] == record["identity"]["artifact_id"] == manifest["artifact_id"] and
                  manifest["content_hash"] == h["content_hash"] and
                  manifest["target"] == record["identity"]["edition"] and
                  record["request_key"] == request_key(record["identity"], h["exact_release"]) and
                  h["exact_release"] == "sha256:" + h["content_hash"] and
                  h["delivery"] == "pending" and record["release_allowed"] is False and
                  record["live_intake"] == "blocked" and record["qualification"] == "unassessed",
                  "manifest or pending handoff binding mismatch")
    c.require(set(scope) == {"parent_release", "target_paths", "preserve", "acceptance_checks",
                            "protected_checks", "affected_criteria", "rollback"},
              "invalid scoped directive")
    c.require(scope["parent_release"] == ph["exact_release"] and scope["rollback"] == ph["exact_release"],
              "scope not bound to exact parent")
    for key in ("target_paths", "preserve", "acceptance_checks", "protected_checks", "affected_criteria"):
        values = scope[key]
        c.require(isinstance(values, list) and values and all(isinstance(v, str) and v.strip() for v in values)
                  and len(set(values)) == len(values), "explicit bounded scope and retests required")
    allowed = {str(c.safe_rel(x)) for x in scope["target_paths"]}
    protected = {str(c.safe_rel(x)) for x in scope["preserve"]}
    changed = changed_paths(parent_manifest["file_hashes"], successor_manifest["file_hashes"])
    c.require(changed and set(changed) <= allowed and not set(changed) & protected, "successor exceeds frozen scope")
    c.require(set(scope["affected_criteria"]) <= set(engine.check_matrix(PROFILE, "high").values()),
              "unknown affected criterion")
    return {"kind": "asc_successor_proposal", "parent_release": ph["exact_release"],
            "successor_release": sh["exact_release"], "changed_paths": changed,
            "scope": scope, "scope_hash": c.digest(c.canonical(scope)), "score": None,
            "qualification": "unassessed", "delivery": "pending", "release_allowed": False}


def exercise_fixture(parent, successor, parent_manifest, successor_manifest, scope, *,
                     role, synthetic, destination="memory"):
    """End-to-end isolated test; no caller database or transport can be supplied."""
    authorize(role, "exercise_fixture")
    if synthetic is not True or destination != "memory":
        raise PermissionError("only explicit in-memory synthetic fixtures are permitted")
    c.require(parent["identity"]["artifact_id"].startswith("m7-fixture-") and
              successor["identity"]["artifact_id"].startswith("m7-fixture-"),
              "synthetic exercise requires designated fixture identity")
    successor_request = successor_scope(parent, successor, parent_manifest, successor_manifest, scope)
    db = memory_registry()
    try:
        p, n = fixture_event(parent, NOW), fixture_event(successor, AFTER)
        inserted = lifecycle.intake(db, p)
        replay = lifecycle.intake(db, p)
        prior_id, rev, prior = case_for(db, p)
        prior_status = status_for(db, p)
        # Exercise the existing assessment/remediation machinery on synthetic
        # observations only. No rating from this fixture can leave this DB.
        matrix = engine.check_matrix(PROFILE, "high")
        tasks = {k: {"task": "matched fixture" if k in ("artifact_run", "baseline_run") else k,
                     "expected": "fixture check"} for k in matrix}
        plan = storage.start(db, prior_id, risk="high", frozen_at=NOW, builder_id="fixture-builder",
                             judge_id="fixture-judge", tasks=tasks, model="fixture", host="fixture",
                             settings={}, tools=[], budget={"calls": 0}, approvals=[])
        for check in plan["checks"]:
            k = check["id"]
            storage.add_evidence(db, {"kind": "evidence", "id": "fixture-" + k, "created_at": LATER,
                "case_id": prior["id"], "release_id": prior_id, "label": "observed",
                "executor_mode": "human", "executor_id": "fixture-judge", "check_id": k,
                "outcome": "fail" if k == "core" else "pass", "private_ref": "synthetic:" + k,
                "integrity_sha256": None, "observed_at": LATER, "limitations": ["synthetic fixture"]})
        storage.add_finding(db, {"kind": "finding", "id": "fixture-finding", "created_at": LATER,
             "case_id": prior["id"], "criterion": "functional_effectiveness", "severity": "medium",
             "description": "Synthetic core failure", "evidence_ids": ["fixture-core"]})
        ratings = {k: {"rating": 4, "evidence_ids": ["fixture-" + x["id"] for x in plan["checks"] if x["criterion"] == k],
                        "rationale": "synthetic fixture"} for k in engine.WEIGHTS}
        result = storage.finalize(db, prior_id, ratings, assessor_id="fixture-judge",
                                  independent_attested=True, updated_at=LATER)
        rev, _ = storage.current(db, prior_id)
        dossier = remediation.load_dossier(db, prior["id"], rev)
        c.require(result["state"] == "deficient" and dossier["status"] == "proposed",
                  "synthetic deficiency did not produce dossier")
        remediation.freeze_scope(db, dossier, root_cause="synthetic core failure",
            target_paths=scope["target_paths"], preserve=scope["preserve"],
            acceptance_checks=scope["acceptance_checks"] + scope["protected_checks"],
            rollback=scope["rollback"], affected_criteria=scope["affected_criteria"])
        approval = {"kind": "decision", "id": "fixture-approval", "created_at": LATER,
                    "case_id": prior["id"], "decision_type": "repair_approval", "approver_id": "fixture-owner",
                    "reason": "synthetic test only", "scope": dossier["id"], "review_trigger": None,
                    "expires_at": None, "evidence_ids": []}
        wrong_owner_denied = False
        try:
            remediation.approve(db, dossier, approval, authenticated_owner="wrong-fixture-owner")
        except ValueError:
            wrong_owner_denied = True
        remediation.approve(db, dossier, approval, authenticated_owner="fixture-owner")
        successor_inserted = lifecycle.intake(db, n)
        successor_replay = lifecycle.intake(db, n)
        new_id, new_rev, new_case = case_for(db, n)
        reassess = remediation.reassessment_plan(plan, new_case, scope["affected_criteria"], {})
        remediation.link_successor(db, dossier, new_case, reassess)
        checkpoints = db.execute("SELECT count(*) FROM sentinel_checkpoint").fetchone()[0]
        events = db.execute("SELECT count(*) FROM qep_development_event").fetchone()[0]
        cases = db.execute("SELECT count(*) FROM qep_current_case").fetchone()[0]
        final_status = status_for(db, n)
        preserved = storage.current(db, prior_id)[1] == result
        c.require(inserted == successor_inserted == 1 and replay == successor_replay == 0 and
                  prior_id != new_id and events == cases == 2 and checkpoints == 0 and
                  prior_status["qualification"] == final_status["qualification"] == "blocked" and
                  final_status["release_allowed"] is False and new_case["score"] is None and
                  reassess["score"] is None and preserved and wrong_owner_denied,
                  "synthetic integration acceptance failed")
        return {"kind": "asc_m7_synthetic_observation", "mode": "synthetic", "events": events, "cases": cases,
                "replays_inserted": replay + successor_replay, "checkpoints_changed": checkpoints,
                "parent_preserved": preserved, "distinct_successor": prior_id != new_id,
                "successor_score": new_case["score"], "successor_status": final_status["qualification"],
                "wrong_owner_denied": wrong_owner_denied, "retest_count": len(reassess["retest"]),
                "carry_count": len(reassess["carry_candidates"]), "changed_paths": successor_request["changed_paths"],
                "live_writes": 0, "release_allowed": False}
    finally:
        db.close()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="op", required=True)
    for op in ("prepare", "verify"):
        a = sub.add_parser(op)
        a.add_argument("canonical", type=Path); a.add_argument("target", choices=compiler.PROFILES)
        a.add_argument("resources", type=Path); a.add_argument("compiled", type=Path)
        a.add_argument("rollback"); a.add_argument("output", type=Path)
    sub.add_parser("probe")
    args = p.parse_args(argv)
    try:
        if args.op == "probe":
            result = {"version": VERSION, "live_intake": "blocked", "release_allowed": False,
                      "operations": ["prepare", "verify"], "synthetic_test": "in-memory only"}
        else:
            fn = prepare if args.op == "prepare" else verify
            result = fn(read(args.canonical), args.target, args.resources, args.compiled, args.rollback, args.output)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
