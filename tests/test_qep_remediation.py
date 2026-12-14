import json
import sqlite3
import unittest
import test_qep_engine as m2
from qualification.engine import storage as assessment
from qualification.remediation import service as r

NOW=m2.NOW
LATER=m2.LATER
NEW="2026-12-14T12:02:00Z"

class RemediationTests(unittest.TestCase):
    def setUp(self):
        self.f=m2.QualificationTests()
        self.f.setUp()
        self.db=self.f.db
        r.install(self.db)
    def tearDown(self):
        self.db.close()
    def deficient(self, finding=True, critical=False, unsupported=False):
        plan=self.f.begin()
        for ev in self.f.observations(plan,fail="permissions" if critical else "core"):
            if unsupported and ev["check_id"]=="core":
                ev["outcome"]="pass"
            assessment.add_evidence(self.db,ev)
        if finding:
            assessment.add_finding(self.db,dict(kind="finding",id="finding-1",created_at=LATER,case_id=plan["case_id"],
                criterion="security_permission_boundaries" if critical else "functional_effectiveness",
                severity="critical" if critical else "medium",description="Synthetic defect",
                evidence_ids=["permissions" if critical else "core"]))
        case=self.f.finish(self.f.ratings(plan,5 if critical else 4))
        rev,_=assessment.current(self.db,"release")
        return plan,case,r.load_dossier(self.db,case["id"],rev)
    def decision(self,dossier):
        return dict(kind="decision",id="approval-1",created_at=LATER,case_id=dossier["case_id"],
            decision_type="repair_approval",approver_id="fixture-owner",reason="Synthetic approved change",
            scope=dossier["id"],review_trigger=None,expires_at=None,evidence_ids=[])
    def scope(self,d):
        return r.freeze_scope(self.db,d,root_cause="Synthetic traced root cause",target_paths=["SKILL.md"],
                              preserve=["Approved identity"],acceptance_checks=["Reproduce core task"],
                              rollback="Restore old release",affected_criteria=["functional_effectiveness"])
    def successor(self, same=True):
        a="a"
        if not same:
            a="other"
            self.db.execute("INSERT INTO sentinel_artifact(id,source_namespace,scope,source_id,edition,profile,first_seen,last_seen,first_seen_run_id,current_release_key) VALUES(?,?,?,?,?,?,?,?,?,?)",(a,"synthetic","test","other","house","standalone_skill",NOW,NOW,"r","hash"))
        self.db.execute("INSERT INTO sentinel_release(id,artifact_id,immutable_release_id,observed_at,source_snapshot_ref) VALUES(?,?,?,?,?)",("successor",a,"new-hash",NEW,"fixture"))
        self.db.execute("INSERT INTO sentinel_intake(release_id,created_at) VALUES(?,?)",("successor",NEW))
        self.db.commit()
        return assessment.current(self.db,"successor")[1]
    def test_automatic_dossier(self):
        _,case,d=self.deficient()
        self.assertEqual((case["state"],d["status"],d["route"]),("deficient","proposed","targeted_patch"))
        self.assertEqual(len(d["resource_prescription"]),1)
        source=d["resource_prescription"][0]["source"]
        self.assertEqual(source["license"],"MIT")
        self.assertIn("systematic-debugging/SKILL.md",source["path"])
        self.assertEqual(d["implementation_directive"]["state"],"draft_only")
        self.assertEqual(r.registry_record(d)["kind"],"remediation")
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE qep_dossier SET record=record")
    def test_missing_evidence_never_prescribes(self):
        self.f.begin()
        case=self.f.finish({})
        rev,_=assessment.current(self.db,"release")
        d=r.load_dossier(self.db,case["id"],rev)
        self.assertEqual((d["status"],d["route"],d["resource_prescription"]),("evidence_required","evidence_acquisition",[]))
    def test_unsupported_finding_blocks(self):
        _,_,d=self.deficient(unsupported=True)
        self.assertEqual(d["status"],"diagnosis_required")
        self.assertEqual(d["resource_prescription"],[])
        with self.assertRaises(sqlite3.IntegrityError):
            r.approve(self.db,d,self.decision(d),authenticated_owner="fixture-owner")
    def test_critical_overrides_score(self):
        _,case,d=self.deficient(critical=True)
        self.assertEqual((case["score"],case["state"],d["route"],d["status"]),(100,"blocked","critical_containment","proposed"))
        self.assertEqual(d["resource_prescription"][0]["source"]["criterion"],"security_permission_boundaries")
    def test_qualified_not_routed(self):
        plan=self.f.begin()
        for ev in self.f.observations(plan):
            assessment.add_evidence(self.db,ev)
        case=self.f.finish(self.f.ratings(plan))
        rev,_=assessment.current(self.db,"release")
        self.assertIsNone(r.load_dossier(self.db,case["id"],rev))
    def test_no_private_query(self):
        self.assertEqual(set(r.public_query("functional_effectiveness")),{"mode","criterion","request"})
        with self.assertRaises(ValueError):
            r.public_query("private case with a secret")
    def test_approval_and_targeted_plan(self):
        plan,_,d=self.deficient()
        with self.assertRaises(ValueError):
            r.approve(self.db,d,self.decision(d),authenticated_owner="other")
        with self.assertRaises(sqlite3.IntegrityError):
            r.approve(self.db,d,self.decision(d),authenticated_owner="fixture-owner")
        self.scope(d)
        new=self.successor()
        proof=dict(label="verified",old_release="release",new_release="successor",evidence_ref="private:proof",
            reason="unchanged documentation scope",prior_evidence_id="provenance")
        proposal=r.reassessment_plan(plan,new,["functional_effectiveness"],{"provenance":proof,"permissions":proof})
        self.assertIn("core",proposal["retest"])
        self.assertIn("permissions",proposal["retest"])
        self.assertEqual([c["check"] for c in proposal["carry_candidates"]],["provenance"])
        self.assertIsNone(proposal["score"])
        with self.assertRaises(sqlite3.IntegrityError):
            r.link_successor(self.db,d,new,proposal)
        # The release was observed after the explicit decision timestamp.
        r.approve(self.db,d,self.decision(d),authenticated_owner="fixture-owner")
        record=r.link_successor(self.db,d,new,proposal)
        self.assertEqual(record["successor_release_id"],"successor")
        self.assertIsNone(assessment.current(self.db,"successor")[1]["score"])
        with self.assertRaises(sqlite3.IntegrityError):
            r.link_successor(self.db,d,new,proposal)
    def test_cross_artifact_rejected(self):
        plan,_,d=self.deficient()
        self.scope(d)
        r.approve(self.db,d,self.decision(d),authenticated_owner="fixture-owner")
        new=self.successor(same=False)
        proposal=r.reassessment_plan(plan,new,["functional_effectiveness"],{})
        with self.assertRaises(sqlite3.IntegrityError):
            r.link_successor(self.db,d,new,proposal)

    def test_frozen_scope_rejects_path_escape_and_mutation(self):
        _,_,d=self.deficient()
        with self.assertRaises(ValueError):
            r.freeze_scope(self.db,d,root_cause="fixture",target_paths=["../outside"],preserve=["identity"],
                acceptance_checks=["test"],rollback="restore",affected_criteria=["functional_effectiveness"])
        self.scope(d)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE qep_directive_scope SET record=record")
