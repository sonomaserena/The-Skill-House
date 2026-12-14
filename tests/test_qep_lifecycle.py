import json
import sqlite3
import subprocess
import tempfile
import unittest
from pathlib import Path
import test_qep_engine as m2
from qualification.engine import storage as assessment
from qualification.lifecycle import service as l
from scripts import qep_development_events as detector

NOW=m2.NOW
LATER=m2.LATER
FUTURE="2026-12-14T13:00:00Z"
EXPIRED="2026-12-14T14:00:00Z"

class LifecycleTests(unittest.TestCase):
    def setUp(self):
        self.f=m2.QualificationTests()
        self.f.setUp()
        self.db=self.f.db
        l.install(self.db)
    def tearDown(self):
        self.db.close()
    def event(self, key="new"):
        return dict(source_namespace="synthetic",scope="test",source_id="s",edition="house",release_key=key,
                    profile="standalone_skill",version_label="same",observed_at=LATER,source_ref="synthetic")
    def status(self,now=LATER,key="hash"):
        return l.read_status(self.db,namespace="synthetic",scope="test",source_id="s",edition="house",release_key=key,now=now)
    def finish(self,value=5,critical=False):
        plan=self.f.begin()
        for ev in self.f.observations(plan,fail="permissions" if critical else None):
            assessment.add_evidence(self.db,ev)
        if critical:
            assessment.add_finding(self.db,dict(kind="finding",id="f",created_at=LATER,case_id=plan["case_id"],criterion="security_permission_boundaries",severity="critical",description="fixture",evidence_ids=["permissions"]))
        return self.f.finish(self.f.ratings(plan,value))
    def decision(self,case,typ,expiry=None,id="d",time=LATER):
        return dict(kind="decision",id=id,created_at=time,case_id=case["id"],decision_type=typ,approver_id="fixture-owner",
                    reason="synthetic only",scope=case["release_id"],review_trigger=None,expires_at=expiry,evidence_ids=[])
    def save(self,case,typ,**kw):
        d=self.decision(case,typ,**kw)
        rev,_=assessment.current(self.db,case["release_id"])
        l.record_decision(self.db,d,authenticated_owner="fixture-owner",case_revision=rev,release_id=case["release_id"])
    def test_event_intake_and_checkpoint(self):
        self.assertEqual(l.intake(self.db,self.event()),1)
        self.assertEqual(l.intake(self.db,self.event()),0)
        self.assertEqual(self.db.execute("SELECT count(*) FROM sentinel_checkpoint").fetchone()[0],0)
        self.assertEqual(self.status(key="new")["qualification"],"blocked")
        self.assertEqual(self.db.execute("SELECT current_release_key FROM sentinel_artifact WHERE id='a'").fetchone()[0],"hash")
    def test_qualification_not_release_approval(self):
        c=self.finish()
        self.assertFalse(self.status()["release_allowed"])
        self.save(c,"release_approval")
        self.assertTrue(self.status()["release_allowed"])
        self.save(c,"withdraw",id="withdraw",time=FUTURE)
        self.assertFalse(self.status(now=FUTURE)["release_allowed"])
    def test_override_expiry(self):
        c=self.finish(4)
        with self.assertRaises(ValueError):
            self.save(c,"override")
        self.save(c,"override",expiry=FUTURE)
        self.assertEqual(self.status()["qualification"],"owner_exception")
        self.assertTrue(self.status()["release_allowed"])
        self.assertFalse(self.status(now=EXPIRED)["release_allowed"])
        self.assertEqual(assessment.current(self.db,"release")[1]["state"],"deficient")
    def test_critical_and_missing_evidence_veto(self):
        c=self.finish(5,critical=True)
        with self.assertRaises(sqlite3.IntegrityError):
            self.save(c,"override",expiry=FUTURE)
        self.assertFalse(self.status()["release_allowed"])
    def test_unknown_and_wrong_owner(self):
        self.assertEqual(self.status(key="absent")["qualification"],"unknown")
        c=self.finish()
        with self.assertRaises(ValueError):
            l.record_decision(self.db,self.decision(c,"release_approval"),authenticated_owner="other",case_revision=4,release_id="release")
    def test_missing_evidence_cannot_override(self):
        self.f.begin()
        c=self.f.finish({})
        with self.assertRaises(sqlite3.IntegrityError):
            self.save(c,"override",expiry=FUTURE)
    def test_current_release_gate(self):
        c=self.finish()
        self.save(c,"release_approval")
        self.db.execute("UPDATE sentinel_artifact SET current_release_key='other' WHERE id='a'")
        self.assertFalse(self.status()["release_allowed"])
    def test_detector_real_git_tree(self):
        import os
        prior=os.getcwd()
        with tempfile.TemporaryDirectory() as td:
            try:
                os.chdir(td)
                subprocess.run(["git","init","-q"],check=True)
                subprocess.run(["git","config","user.email","fixture@example.test"],check=True)
                subprocess.run(["git","config","user.name","Fixture"],check=True)
                Path("registry").mkdir()
                Path("skills/sample").mkdir(parents=True)
                Path("registry/inventory.json").write_text(json.dumps({"entries":[{"id":"sample","owner":"founder","kind":"skill","path":"skills/sample","version":"1"}]}))
                Path("skills/sample/SKILL.md").write_text("old")
                def commit():
                    subprocess.run(["git","add","."],check=True)
                    subprocess.run(["git","commit","-qm","fixture"],check=True)
                    return detector.git("rev-parse","HEAD")
                base=commit()
                Path("skills/sample/SKILL.md").write_text("new")
                head=commit()
                rows,removed=detector.changes(base,head)
                self.assertEqual(len(rows),1)
                self.assertEqual(rows[0]["source_namespace"],"skill-house")
                self.assertEqual(rows[0]["release_key"],"git-tree:"+detector.tree(head,"skills/sample"))
                self.assertEqual(detector.changes(head,head),([],[]))
            finally:
                os.chdir(prior)

    def test_structural_gate_and_read_projection(self):
        c=self.finish()
        self.save(c,"release_approval")
        result=self.status()
        self.assertTrue(l.require_release(result,preflight_static_verdict="STATIC PASS")["release_allowed"])
        with self.assertRaises(PermissionError):
            l.require_release(result,preflight_static_verdict="CONDITIONAL PASS")
        with self.assertRaises(PermissionError):
            l.require_release(self.status(key="missing"),preflight_static_verdict="STATIC PASS")
        self.assertFalse(l.project_status([],release_key="missing",now=LATER)["release_allowed"])

    def test_d1_mapping_status_projection(self):
        c=self.finish()
        self.save(c,"release_approval")
        st=l.status_statement(namespace="synthetic",scope="test",source_id="s",edition="house",release_key="hash")
        cursor=self.db.execute(st["sql"],st["params"])
        row=dict(zip([col[0] for col in cursor.description],cursor.fetchone()))
        self.assertTrue(l.project_status([row],release_key="hash",now=LATER)["release_allowed"])
