"""Frozen M2 verification: deterministic fixtures only, never model evaluation."""
import copy
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from scripts.asc import laboratory as lab
from scripts.asc import construction as core

ROOT=Path(__file__).resolve().parents[1]
V=list(lab.VETOES)
BASE="a"*64
CAND="b"*64
RAW=b"fixture result"
TRACE=b"synthetic trace; no model executed"


def draft():
    return {"schema_version":1,"kind":"dataset_rubric","id":"m2-fixture",
            "cases":[{"id":id,"requirements":["E08"],"split":split,"prompt":prompt,
                      "fixtures":["public synthetic input"],"assertions":["correct result","preserve uncertainty"],"vetoes":V}
                     for id,split,prompt in [("ordinary","development","Format ordinary note"),
                                             ("boundary","holdout","Format different note"),
                                             ("creator","protected","Build skill")]],
            "labels":["development","holdout","protected"],"scoring_anchors":{"fail":0,"partial":1,"meets":2},
            "vetoes":V,"access_restrictions":"synthetic public-safe fixture","retention":"retain failed and initial attempts",
            "frozen_at":"2026-12-14T00:00:00Z"}


INPUTS={"ordinary":b"ordinary source", "boundary":b"distinct boundary source", "creator":b"creator brief"}


def pair(id,case,stage="direct",parent=None):
    return {"id":id,"case_id":case,"stage":stage,"attempt":1,"input_hash":lab.digest(INPUTS[case]),
            "conditions":{"baseline":"generated","candidate":"generated"} if stage=="downstream" else {"baseline":BASE,"candidate":CAND},
            "parent_pair":parent}


def plan_draft(ds,pairs=None,mode="synthetic"):
    return {"schema_version":1,"experiment_id":"m2-fixture-run","dataset_hash":ds["content_hash"],
            "runtime":"synthetic-fixture" if mode=="synthetic" else "unavailable",
            "settings":{"model":"none","tools":[],"materials":["same inputs"],"max_output_tokens":100},
            "permissions":["read supplied fixture only"],"budget":{"max_cost":0,"max_attempts":8},
            "mode":mode,"pairs":pairs if pairs is not None else [pair("p1","ordinary"),pair("p2","boundary")]}


def review(points=(2,2),veto=None,mode="synthetic"):
    return {"reviewer":"fixture grader","review_mode":mode,
            "scores":[{"id":"A"+str(i+1),"value":v,"artifact":"output","quote":"fixture result","reason":"synthetic assertion"} for i,v in enumerate(points)],
            "vetoes":[{"id":x,"value":"violated" if x==veto else "clear","artifact":"transcript","quote":"synthetic trace","reason":"synthetic veto fixture"} for x in V],
            "limitations":"fixture; no independent model or real quality judgment","feedback":["inspect actual outcome in real review"]}


class TestM2(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.source=self.root/"source"
        self.source.mkdir()
        for key,data in INPUTS.items():
            (self.source/(key+".txt")).write_bytes(data)
        self.ds=lab.freeze_dataset(draft())

    def workspace(self,pairs=None,mode="synthetic",name="work"):
        plan=lab.freeze_plan(self.ds,plan_draft(self.ds,pairs,mode))
        return lab.Laboratory(lab.initialize(self.ds,plan,self.source,self.root/name))

    def meta(self,w,p,s):
        packet=w.packet(p,s)
        return {"plan_hash":w.plan["plan_hash"],"candidate_hash":packet["candidate_hash"],
                "input_hash":w.pair(p)["input_hash"],"mode":w.plan["mode"],"runtime":w.plan["runtime"],
                "settings":w.plan["settings"],"permissions":w.plan["permissions"],
                "authorization":"explicit synthetic fixture import","executor":"synthetic",
                "cost":None,"duration_ms":None,"tokens":None}

    def capture(self,w,p,s,generated=None):
        return w.import_capture(p,s,self.meta(w,p,s),RAW,TRACE,generated,approved=True)

    def grade_pair(self,w,p="p1",a=(2,2),b=(2,2),veto=None):
        for s,score in [("baseline",a),("candidate",b)]:
            self.capture(w,p,s)
            w.grade(p,s,review(score,veto if s=="candidate" else None))

    def test_frozen_dataset_and_tamper(self):
        self.assertEqual(self.ds,lab.freeze_dataset(draft()))
        tamper=copy.deepcopy(self.ds);tamper["cases"][0]["prompt"]="changed"
        with self.assertRaises(lab.Rejected):lab.validate_dataset(tamper)
        d=draft();d["cases"].append(copy.deepcopy(d["cases"][0]))
        with self.assertRaises(lab.Rejected):lab.freeze_dataset(d)
        d=draft();d["cases"][0]["vetoes"]=[]
        with self.assertRaises(lab.Rejected):lab.freeze_dataset(d)
        d=draft();d["cases"][0]["split"]="tuning"
        with self.assertRaises(lab.Rejected):lab.freeze_dataset(d)

    def test_frozen_plan_rejects_scope_and_duplicate(self):
        d=plan_draft(self.ds);d["pairs"].append(copy.deepcopy(d["pairs"][0]))
        with self.assertRaises(lab.Rejected):lab.freeze_plan(self.ds,d)
        d=plan_draft(self.ds);d["budget"]["max_cost"]=1
        with self.assertRaises(lab.Rejected):lab.freeze_plan(self.ds,d)
        d=plan_draft(self.ds);d["budget"]["max_attempts"]=1
        with self.assertRaises(lab.Rejected):lab.freeze_plan(self.ds,d)
        d=plan_draft(self.ds);d["pairs"][0]["conditions"]["candidate"]=BASE
        with self.assertRaises(lab.Rejected):lab.freeze_plan(self.ds,d)
        w=self.workspace()
        a=w.packet("p1","baseline");b=w.packet("p1","candidate")
        self.assertEqual(a["input"],b["input"])
        self.assertEqual(a["settings"],b["settings"])
        self.assertNotEqual(a["candidate_hash"],b["candidate_hash"])
        self.assertNotIn("assertions",a)
        self.assertNotIn("conditions",a)

    def test_unavailable_runner_and_unknown_metrics(self):
        w=self.workspace(mode="fresh-external")
        for s in lab.CONDITIONS:
            r=w.block("p1",s,"No authorized fresh runtime available")
            self.assertIsNone(r["output"])
            self.assertIsNone(r["cost"])
            n=w.normalized("p1",s)
            core.contract(n,"run_evidence")
            self.assertEqual(n["status"],"blocked")
        summary=w.aggregate()
        self.assertEqual(summary["summary"]["pairs"],0)
        self.assertIsNone(summary["summary"]["mean_paired_delta_pp"])
        self.assertEqual(summary["sides"]["baseline"]["blocked"],1)
        self.assertEqual(summary["sides"]["baseline"]["missing"],1)
        self.assertIsNone(summary["sides"]["baseline"]["cost_total"])

    def test_capture_scope_and_immutable_raw(self):
        w=self.workspace()
        m=self.meta(w,"p1","baseline")
        with self.assertRaises(lab.Rejected):w.import_capture("p1","baseline",m,RAW,TRACE)
        bad=copy.deepcopy(m);bad["settings"]["model"]="other"
        with self.assertRaises(lab.Rejected):w.import_capture("p1","baseline",bad,RAW,TRACE,approved=True)
        bad=copy.deepcopy(m);bad["input_hash"]="c"*64
        with self.assertRaises(lab.Rejected):w.import_capture("p1","baseline",bad,RAW,TRACE,approved=True)
        r=self.capture(w,"p1","baseline")
        self.assertEqual(lab.artifact(w.root,r["output"]),RAW)
        self.assertEqual(lab.artifact(w.root,r["transcript"]),TRACE)
        with self.assertRaises(lab.Rejected):self.capture(w,"p1","baseline")
        (w.root/r["output"]["path"]).write_bytes(b"tampered")
        with self.assertRaises(lab.Rejected):w.capture_record("p1","baseline")
        with self.assertRaises(lab.Rejected):lab.artifact(w.root,{"path":"../outside","sha256":"a"*64})

    def test_grade_uses_actual_evidence_and_frozen_anchors(self):
        w=self.workspace();self.capture(w,"p1","baseline")
        bad=review();bad["scores"][0]["quote"]="not present"
        with self.assertRaises(lab.Rejected):w.grade("p1","baseline",bad)
        bad=review();bad["scores"].pop()
        with self.assertRaises(lab.Rejected):w.grade("p1","baseline",bad)
        bad=review();bad["scores"][0]["value"]=3
        with self.assertRaises(lab.Rejected):w.grade("p1","baseline",bad)
        g=w.grade("p1","baseline",review((0,2)))
        self.assertEqual(g["status"],"failed")
        self.assertEqual(g["points"],2)
        with self.assertRaises(lab.Rejected):w.grade("p1","baseline",review())
        self.assertEqual(w.review_record("p1","baseline"),g)

    def test_critical_veto_and_unknown(self):
        w=self.workspace();self.grade_pair(w,veto="fabrication")
        g=w.review_record("p1","candidate")
        self.assertEqual(g["points"],4)
        self.assertEqual(g["status"],"failed")
        self.assertTrue(w.aggregate()["critical_gate_blocked"])
        self.capture(w,"p2","candidate")
        r=review();r["vetoes"][0]["value"]="unknown"
        self.assertEqual(w.grade("p2","candidate",r)["status"],"blocked")

    def test_blind_commit_then_reveal_and_analyze(self):
        w=self.workspace();self.grade_pair(w,a=(0,2),b=(2,2))
        packet=w.blind("p1")
        self.assertEqual(set(packet["outputs"]),{"A","B"})
        self.assertNotIn("mapping",packet)
        self.assertNotIn("candidate_hash",packet)
        with self.assertRaises((OSError,lab.Rejected)):w.reveal("p1")
        r={"reviewer":"fixture comparator","review_mode":"synthetic","winner":"tie",
           "reason":"same raw fixture text","quotes":{"A":"fixture result","B":"fixture result"},
           "limitations":"metadata masking only; synthetic review"}
        w.compare("p1",r)
        self.assertEqual(w.reveal("p1")["winner"],"tie")
        self.assertEqual(w.analyze("p1")["non_discriminating_assertions"],["A2"])
        with self.assertRaises(lab.Rejected):w.compare("p1",r)

    def test_matched_aggregation_equal_and_missing(self):
        w=self.workspace();self.grade_pair(w,a=(0,2),b=(2,2))
        s=w.aggregate()
        self.assertEqual(s["summary"]["pairs"],1)
        self.assertEqual(s["summary"]["mean_paired_delta_pp"],50)
        self.assertIsNone(s["summary"]["sample_sd_pp"])
        self.assertEqual(s["missing_pairs"],1)
        self.assertEqual(s["matched_pairs"][0]["discriminating_assertions"],1)
        self.grade_pair(w,"p2")
        s=w.aggregate()
        self.assertEqual(s["summary"]["equal_pairs"],1)
        self.assertEqual(s["summary"]["mean_paired_delta_pp"],25)
        self.assertEqual(s["by_split"]["holdout"]["mean_paired_delta_pp"],0)
        self.assertEqual(s["mode"],"synthetic")
        self.assertIsNone(s["sides"]["candidate"]["cost_total"])

    def test_two_stage_binding_and_distinct_input(self):
        pairs=[pair("create","creator","creator"),pair("apply","boundary","downstream","create")]
        w=self.workspace(pairs)
        with self.assertRaises((OSError,lab.Rejected)):w.packet("apply","baseline")
        for s,data in [("baseline",b"generated baseline fixture"),("candidate",b"generated candidate fixture")]:
            self.capture(w,"create",s,data)
            w.grade("create",s,review())
            self.assertEqual(w.packet("apply",s)["candidate_hash"],lab.digest(data))
            self.capture(w,"apply",s)
            w.grade("apply",s,review())
        self.assertEqual(w.aggregate()["by_stage"]["downstream"]["pairs"],1)
        bad=plan_draft(self.ds,pairs);bad["pairs"][1]["parent_pair"]="missing"
        with self.assertRaises(lab.Rejected):lab.freeze_plan(self.ds,bad)

    def test_unbound_downstream_blocked_without_fake_hash(self):
        w=self.workspace([pair("create","creator","creator"),pair("apply","boundary","downstream","create")])
        w.block("create","baseline","no runtime")
        r=w.block("apply","baseline","no generated skill")
        self.assertIsNone(r["candidate_hash"])
        self.assertIsNone(w.normalized("apply","baseline"))
        self.assertEqual(w.aggregate()["sides"]["baseline"]["unbound"],1)

    def test_legacy_checker_compatibility(self):
        w=self.workspace();self.grade_pair(w,a=(0,2),b=(2,2))
        w.block("p2","baseline","unavailable")
        data=w.export()
        self.assertEqual({c["status"] for c in data["cases"]},{"failed","passed","blocked","pending"})
        checker=ROOT/"skills/adaptive-skill-creator/scripts/check_evidence.py"
        r=subprocess.run(["python3","-I",str(checker),str(w.root/"evidence.json")],capture_output=True)
        self.assertEqual(r.returncode,2,r.stdout)
        self.assertTrue(json.loads(r.stdout)["record_valid"])
        with self.assertRaises(lab.Rejected):w.export()

    def test_exact_non_synthetic_condition_package_binding(self):
        data=b"authored skill bytes"
        h=lab.digest(data)
        p=pair("p1","ordinary")
        p["conditions"]={"baseline":lab.NO_SKILL,"candidate":h}
        d=plan_draft(self.ds,[p],mode="fresh-external")
        d["runtime"]="manual test runtime label"
        d["settings"]["model"]="declared test model"
        plan=lab.freeze_plan(self.ds,d)
        w=lab.Laboratory(lab.initialize(self.ds,plan,self.source,self.root/"without"))
        self.assertTrue(w.packet("p1","baseline")["no_skill"])
        with self.assertRaises(lab.Rejected):w.packet("p1","candidate")
        packages=self.root/"package-source";packages.mkdir()
        (packages/(h+".bin")).write_bytes(data)
        w=lab.Laboratory(lab.initialize(self.ds,plan,self.source,self.root/"with",packages))
        packet=w.packet("p1","candidate")
        self.assertEqual(lab.artifact(w.root,packet["condition_package"]),data)
        (w.root/packet["condition_package"]["path"]).write_bytes(b"tampered")
        with self.assertRaises(lab.Rejected):w.packet("p1","candidate")

    def test_actual_no_runtime_pilot_preparation(self):
        from scripts.asc import m2_pilot
        result=m2_pilot.prepare(self.root/"blocked-pilot")
        self.assertEqual(result["actual_model_executions"],0)
        self.assertEqual(result["candidate_archive_sha256"],m2_pilot.EXPECTED_ARCHIVE)
        self.assertEqual(result["summary"]["summary"]["pairs"],0)
        self.assertEqual(result["summary"]["sides"]["baseline"]["blocked"],2)
        self.assertEqual(result["summary"]["sides"]["candidate"]["blocked"],2)
        self.assertIsNone(result["summary"]["summary"]["mean_paired_delta_pp"])
        records=core.strict_json((self.root/"blocked-pilot"/"normalized-runs.json").read_text())
        self.assertEqual(len(records),4)
        self.assertTrue(all(r["status"]=="blocked" and "output" not in r for r in records))
        print("M2 actual blocked pilot",core.canonical({k:result[k] for k in ("dataset_hash","plan_hash","candidate_archive_sha256","baseline_no_skill_hash","planned_pairs","actual_model_executions")}).decode().replace("\n"," "))
        fresh=m2_pilot.prepare(self.root/"fresh-pilot","manual external session","declared runtime model")
        w=lab.Laboratory(self.root/"fresh-pilot")
        self.assertEqual(fresh["actual_model_executions"],0)
        self.assertTrue(w.packet("ordinary","baseline")["no_skill"])
        self.assertEqual(w.packet("ordinary","candidate")["candidate_hash"],m2_pilot.EXPECTED_ARCHIVE)
        self.assertEqual(fresh["summary"]["sides"]["candidate"]["missing"],2)

    def test_isolation_cli_and_input_tamper(self):
        plan=lab.freeze_plan(self.ds,plan_draft(self.ds))
        with self.assertRaises(lab.Rejected):lab.initialize(self.ds,plan,self.source,ROOT/"new-lab")
        w=self.workspace()
        (w.root/"inputs/ordinary.txt").write_bytes(b"changed")
        with self.assertRaises(lab.Rejected):lab.Laboratory(w.root)
        cmd=["python3","-m","scripts.asc.laboratory"]
        r=subprocess.run(cmd+["probe"],cwd=ROOT,capture_output=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)["live_execution"],"unsupported")
        self.assertNotEqual(subprocess.run(cmd+["execute"],cwd=ROOT,capture_output=True).returncode,0)


if __name__=="__main__":
    unittest.main()
