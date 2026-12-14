import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from qualification.engine import engine as e, storage as s

ROOT=Path(__file__).resolve().parents[1]
NOW="2026-12-14T12:00:00Z"
LATER="2026-12-14T12:01:00Z"

class QualificationTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript((ROOT/"qualification/sentinel/registry.sql").read_text())
        s.install(self.db)
        self.db.execute("INSERT INTO sentinel_artifact(id,source_namespace,scope,source_id,edition,profile,first_seen,last_seen,first_seen_run_id,current_release_key) VALUES(?,?,?,?,?,?,?,?,?,?)",("a","synthetic","test","s","house","standalone_skill",NOW,NOW,"r","hash"))
        self.db.execute("INSERT INTO sentinel_release(id,artifact_id,immutable_release_id,observed_at,source_snapshot_ref) VALUES(?,?,?,?,?)",("release","a","hash",NOW,"fixture"))
        self.db.execute("INSERT INTO sentinel_intake(release_id,created_at) VALUES(?,?)",("release",NOW))
        self.db.commit()
    def begin(self):
        tasks={k:dict(task="matched task" if k in ("artifact_run","baseline_run") else k,expected="expected observation") for k in e.check_matrix("standalone_skill","low")}
        return s.start(self.db,"release",risk="low",frozen_at=NOW,builder_id="builder",judge_id="judge",
                       tasks=tasks,model="fixture",host="fixture",settings={},tools=[],budget={"calls":3},approvals=[])
    def observations(self, plan, fail=None):
        records=[]
        for c in plan["checks"]:
            records.append(dict(kind="evidence",id=c["id"],created_at=LATER,case_id=plan["case_id"],release_id=plan["release_id"],
                label="observed",executor_mode="human",executor_id="judge",check_id=c["id"],outcome="fail" if c["id"]==fail else "pass",
                private_ref="synthetic:"+c["id"],integrity_sha256=None,observed_at=LATER,limitations=[]))
        return records
    def ratings(self, plan, value=5):
        return {k:dict(rating=value,evidence_ids=[c["id"] for c in plan["checks"] if c["criterion"]==k],rationale="synthetic fixture") for k in e.WEIGHTS}
    def finish(self, ratings, independent=True, who="judge"):
        return s.finalize(self.db,"release",ratings,assessor_id=who,independent_attested=independent,updated_at=LATER)
    def test_automatic_gate_and_evidence_gap(self):
        rev,case=s.current(self.db,"release")
        self.assertEqual((rev,case["state"],case["score"]),(1,"blocked",None))
        plan=self.begin()
        result=self.finish({})
        self.assertEqual((result["state"],result["score"]),("blocked",None))
        self.assertIn("independent_assessment",result["missing_evidence"])
        self.assertEqual(s.current(self.db,"release")[0],4)
    def test_supported_score_and_immutability(self):
        plan=self.begin()
        for ev in self.observations(plan):
            s.add_evidence(self.db,ev)
        result=self.finish(self.ratings(plan))
        self.assertEqual((result["state"],result["score"],result["classification"]),("qualified",100,"distinguished"))
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("UPDATE qep_evidence SET record=record")
    def test_critical_override(self):
        plan=self.begin()
        for ev in self.observations(plan,fail="permissions"):
            s.add_evidence(self.db,ev)
        s.add_finding(self.db,dict(kind="finding",id="f",created_at=LATER,case_id=plan["case_id"],criterion="security_permission_boundaries",severity="critical",description="synthetic permission failure",evidence_ids=["permissions"]))
        result=self.finish(self.ratings(plan))
        self.assertEqual((result["state"],result["score"],result["critical_failure"],result["disposition"]),("blocked",100,True,"blocked"))
    def test_no_independence_no_pass(self):
        plan=self.begin()
        for ev in self.observations(plan):
            s.add_evidence(self.db,ev)
        self.assertEqual(self.finish(self.ratings(plan),independent=False)["state"],"blocked")
    def test_wrong_release_and_unsupported_rating(self):
        plan=self.begin()
        ev=self.observations(plan)[0]
        with self.assertRaises(sqlite3.IntegrityError):
            s.add_evidence(self.db,dict(ev,release_id="wrong"))
        for ev in self.observations(plan):
            s.add_evidence(self.db,ev)
        ratings=self.ratings(plan)
        ratings["functional_effectiveness"]["evidence_ids"]=["permissions"]
        with self.assertRaises(ValueError):
            self.finish(ratings)
    def test_profiles_and_bands(self):
        self.assertIsNone(e.classify(["plugin.json"],{},False))
        self.assertEqual(e.classify(["plugin.json"],{"plugin.json":{}},True),"skills_only_plugin")
        self.assertEqual(e.classify([".app.json"],{},True),"mcp_enabled_plugin")
        self.assertIn("safe_retry",e.check_matrix("mcp_enabled_plugin","high"))
        self.assertNotIn("safe_retry",e.check_matrix("standalone_skill","low"))
        plan=self.begin()
        for ev in self.observations(plan):
            s.add_evidence(self.db,ev)
        result=self.finish(self.ratings(plan,4))
        self.assertEqual((result["score"],result["classification"],result["disposition"]),(80,"conditional","targeted_patch"))
    def test_preflight_adapter(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            package=root/"sample"
            package.mkdir()
            (package/"SKILL.md").write_text("---\nname: sample\ndescription: synthetic\n---\n")
            self.assertEqual(e.standalone_preflight(package)["static_verdict"],"STATIC PASS")
            script=root/"validator.py"
            script.write_text("import json; print(json.dumps({'static_verdict':'STATIC PASS','checks':[]}))")
            h=hashlib.sha256(script.read_bytes()).hexdigest()
            self.assertEqual(e.preflight(script,h,package)["static_verdict"],"STATIC PASS")
            with self.assertRaises(ValueError):
                e.preflight(script,"0"*64,package)
    def test_partial_or_unresolved_plugin(self):
        self.db.execute("INSERT INTO sentinel_artifact(id,source_namespace,scope,source_id,edition,profile,first_seen,last_seen,first_seen_run_id,current_release_key) VALUES(?,?,?,?,?,?,?,?,?,?)",("p","synthetic","test","p","chatgpt",None,NOW,NOW,"r","native"))
        self.db.execute("INSERT INTO sentinel_release(id,artifact_id,immutable_release_id,observed_at,source_snapshot_ref) VALUES(?,?,?,?,?)",("plugin","p","native",NOW,"fixture"))
        self.db.execute("INSERT INTO sentinel_intake(release_id,created_at) VALUES(?,?)",("plugin",NOW))
        self.db.commit()
        self.assertIsNone(s.current(self.db,"plugin"))
        self.assertEqual(self.db.execute("SELECT reason FROM qep_gate WHERE release_id='plugin'").fetchone()[0],"profile_inspection_required")
        self.assertEqual(s.resolve_profile(self.db,"plugin","mcp_enabled_plugin",NOW)["state"],"blocked")

    def test_raw_forged_qualification_rejected(self):
        plan=self.begin()
        rev,case=s.current(self.db,"release")
        forged=dict(case,state="qualified",score=100,classification="distinguished",disposition="eligible",
                    independent_assessment=True,assessor_id="judge",missing_evidence=[],ratings=self.ratings(plan),updated_at=LATER)
        with self.assertRaises(sqlite3.IntegrityError):
            s.append_case(self.db,rev+1,forged)
    def test_resume_keeps_plan(self):
        plan=self.begin()
        self.finish({})
        self.assertEqual(s.resume(self.db,"release",LATER),plan)
        for ev in self.observations(plan):
            s.add_evidence(self.db,ev)
        self.assertEqual(self.finish(self.ratings(plan))["state"],"qualified")

    def test_d1_bridge_batch_and_compare_and_set(self):
        from qualification.engine import bridge
        rev,case=s.current(self.db,"release")
        tasks={k:dict(task="matched task" if k in ("artifact_run","baseline_run") else k,expected="expected observation") for k in e.check_matrix("standalone_skill","low")}
        plan,batch=bridge.start_batch(rev,case,risk="low",frozen_at=NOW,builder_id="builder",judge_id="judge",
            tasks=tasks,model="fixture",host="fixture",settings={},tools=[],budget={"calls":3},approvals=[])
        with self.db:
            for st in batch:
                self.db.execute(st["sql"],st["params"])
        rev,case=s.current(self.db,"release")
        evidence=self.observations(plan)
        with self.db:
            for ev in evidence:
                st=bridge.evidence_statement(ev)
                self.db.execute(st["sql"],st["params"])
        result,st=bridge.final_statement(rev,case,plan,evidence,[],self.ratings(plan),
            assessor_id="judge",independent_attested=True,updated_at=LATER)
        self.assertEqual(result["score"],100)
        with self.db:
            extra=bridge.evidence_statement(dict(evidence[0],id="new-observation"))
            self.db.execute(extra["sql"],extra["params"])
            self.assertEqual(self.db.execute(st["sql"],st["params"]).rowcount,0)
        self.assertEqual(s.current(self.db,"release")[1]["state"],"assessing")
        result,st=bridge.final_statement(rev,case,plan,evidence+[dict(evidence[0],id="new-observation")],[],self.ratings(plan),
            assessor_id="judge",independent_attested=True,updated_at=LATER)
        with self.db:
            self.assertEqual(self.db.execute(st["sql"],st["params"]).rowcount,1)
        self.assertEqual(s.current(self.db,"release")[1]["state"],"qualified")
