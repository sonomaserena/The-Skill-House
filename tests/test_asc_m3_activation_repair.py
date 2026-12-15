"""Frozen M3 verification (A01–A10): deterministic fixtures only, never model evaluation."""
import copy
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
import zipfile

from scripts.asc import activation as act
from scripts.asc import construction as core
from scripts.asc import m3_pilot
from scripts.asc import repair

ROOT = Path(__file__).resolve().parents[1]
TRACE = b"synthetic selector trace; no model executed"
TARGET = "adaptive-skill-creator"


def queries():
    rows = [("q1", "tuning", "Turn my checklist into a reusable skill", "activate"),
            ("q2", "tuning", "Fix grammar in this sentence", "exclude"),
            ("q3", "selection", "Repair my existing skill that misroutes", "activate"),
            ("q4", "selection", "What is the capital of France", "exclude"),
            ("q5", "final", "Package these instructions as a loadable skill", "activate"),
            ("q6", "final", "Shorten this one-off prompt", "exclude")]
    return [{"id": i, "split": s, "prompt": p, "label": l} for i, s, p, l in rows]


def dataset_draft(**over):
    d = {"schema_version": 1, "kind": "routing_dataset", "id": "m3-fixture", "target": TARGET,
         "competitors": [{"name": "prompt-polisher", "description": "Improve one prompt for this conversation."}],
         "none_option": True, "queries": queries(), "runs_per_query": 3, "hit_threshold": 2, "seed": "fixture",
         "max_variants": 2, "source": "synthetic fixture", "frozen_at": "2026-12-14T00:00:00Z"}
    d.update(over)
    return d


def plan_draft(ds, mode="synthetic", status="pending", reference=None, ceiling=100, incumbent="Create and repair reusable skills."):
    return {"schema_version": 1, "kind": "routing_plan", "experiment_id": "m3-fixture-run", "dataset_hash": ds["content_hash"],
            "runtime": "synthetic-fixture", "settings": {"model": "none"}, "mode": mode,
            "authorization": {"status": status, "reference": reference, "max_executions": ceiling, "max_cost": 0},
            "incumbent": {"id": "incumbent", "description": incumbent}}


def skill_zip(body="# Notes\n\nReturn three bullets labeled Decisions, Actions, and Questions.\n",
              description="Format notes.", extra=None, name="notes"):
    files = {name + "/SKILL.md": ("---\nname: %s\ndescription: %s\n---\n\n%s" % (name, description, body)).encode()}
    files.update(extra or {})
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for p, data in sorted(files.items()):
            z.writestr(zipfile.ZipInfo(p, (2026, 1, 1, 0, 0, 0)), data)
    return buf.getvalue()


SCOPE = {"files": [], "skill_body": True, "skill_description": False}


class TestM3Activation(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def ws(self, name="w", **plan_kw):
        ds = act.freeze_dataset(dataset_draft())
        return act.Routing(act.initialize(ds, act.freeze_plan(ds, plan_draft(ds, **plan_kw)), self.root / name))

    def fill(self, w, split, cid, replies):
        """replies: {query: [reply per run]}"""
        for q, rs in replies.items():
            for i, r in enumerate(rs, 1):
                w.record(split, cid, q, i, r, TRACE, "synthetic fixture")

    def test_a01_dataset_freeze_tamper_and_rejections(self):
        ds = act.freeze_dataset(dataset_draft())
        bad = copy.deepcopy(ds); bad["queries"][0]["label"] = "exclude"
        with self.assertRaisesRegex(act.Rejected, "hash"):
            act.validate_dataset(bad)
        overlap = queries(); overlap[4]["prompt"] = "turn my CHECKLIST into a reusable skill!"
        cases = [(dict(queries=overlap), "overlapping"), (dict(none_option=False), "none"),
                 (dict(queries=[q for q in queries() if q["id"] != "q2"]), "activate and exclude"),
                 (dict(competitors=[{"name": TARGET, "description": "x"}]), "unique"),
                 (dict(competitors=[{"name": "none", "description": "x"}]), "unique"),
                 (dict(competitors=[{"name": "long", "description": "x" * 1025}]), "1024"),
                 (dict(hit_threshold=4), "threshold"), (dict(max_variants=9), "five variants")]
        for over, msg in cases:
            with self.assertRaisesRegex(act.Rejected, msg):
                act.freeze_dataset(dataset_draft(**over))

    def test_a01_m0_seed_frozen_unchanged(self):
        ds = m3_pilot.routing_dataset()
        seed = json.loads((ROOT / "evaluations/adaptive-skill-creator/2.0-m0/cases.json").read_text())["routing"]
        self.assertEqual([(q["id"], q["split"], q["prompt"], q["label"]) for q in ds["queries"]],
                         [(q["id"], q["split"], q["prompt"], q["label"]) for q in seed["queries"]])
        self.assertEqual((ds["runs_per_query"], ds["hit_threshold"]), (3, 2))
        plan = m3_pilot.routing_plan(ds)
        self.assertEqual(plan["authorization"]["status"], "pending")
        self.assertEqual(act.leaks(ds, plan["incumbent"]["description"]), [])

    def test_a02_packet_hides_labels_and_orders_deterministically(self):
        w = self.ws()
        p = w.packet("tuning", "incumbent", "q1", 1)
        blob = json.dumps(p)
        for word in ("activate", "exclude", "tuning", "selection", "final", "label"):
            self.assertNotIn(word, blob)
        self.assertEqual({o["name"] for o in p["options"]}, {TARGET, "prompt-polisher", "none"})
        self.assertEqual(p, w.packet("tuning", "incumbent", "q1", 1))
        orders = {tuple(o["name"] for o in w.packet("tuning", "incumbent", q, r)["options"]) for q in ("q1", "q2") for r in (1, 2, 3)}
        self.assertGreater(len(orders), 1)

    def test_a03_confusion_and_zero_denominators(self):
        w = self.ws()
        self.fill(w, "tuning", "incumbent", {"q1": [TARGET, TARGET, "none"], "q2": [TARGET, TARGET, "prompt-polisher"]})
        m = w.metrics("tuning", "incumbent")
        self.assertEqual((m["tp"], m["fp"], m["tn"], m["fn"]), (1, 1, 0, 0))
        self.assertEqual((m["precision"], m["recall"], m["accuracy"]), (0.5, 1.0, 0.5))
        self.assertEqual(m["neighbor_confusion"]["exclude"]["prompt-polisher"], 1)
        w2 = self.ws("w2")
        self.fill(w2, "tuning", "incumbent", {"q1": ["garbled", "", "maybe"], "q2": ["none", "none", "none"]})
        m2 = w2.metrics("tuning", "incumbent")
        self.assertEqual((m2["tp"], m2["fp"], m2["tn"], m2["fn"], m2["undetermined"]), (0, 0, 1, 0, 1))
        self.assertIsNone(m2["precision"]); self.assertIsNone(m2["recall"])
        self.assertEqual(m2["accuracy"], 1.0)
        w3 = self.ws("w3")
        self.fill(w3, "tuning", "incumbent", {"q2": ["junk", "junk", "junk"]})
        m3 = w3.metrics("tuning", "incumbent")
        self.assertEqual(m3["tn"], 0)  # invalid replies never count as a correct exclusion
        self.assertIsNone(m3["accuracy"])
        self.assertEqual(m3["evidence_level"], "routing_proxy")

    def test_a03_rate_threshold_boundaries(self):
        w = self.ws()
        self.fill(w, "tuning", "incumbent", {"q1": [TARGET, "invalid-name", "none"], "q2": [TARGET, "none", "none"]})
        rows = {r["query"]: r["outcome"] for r in w.metrics("tuning", "incumbent")["queries"]}
        self.assertEqual(rows, {"q1": "undetermined", "q2": "tn"})
        self.assertEqual(w.parse(" `None`. "), "none")

    def test_a04_partition_isolation_and_spending(self):
        w = self.ws()
        with self.assertRaisesRegex(act.Rejected, "repeats frozen query"):
            w.add_candidate("v1", "Use when you turn my checklist into a reusable skill.")
        w.add_candidate("v1", "Create reusable skills and repair failing ones.")
        w.add_candidate("v2", "Build or fix reusable skills.")
        with self.assertRaisesRegex(act.Rejected, "budget"):
            w.add_candidate("v3", "Another variant.")
        with self.assertRaisesRegex(act.Rejected, "waits for selection"):
            w.packet("final", "incumbent", "q5", 1)
        with self.assertRaisesRegex(act.Rejected, "not in split"):
            w.packet("tuning", "incumbent", "q3", 1)
        view = w.repair_view()
        self.assertEqual(view["withheld"], ["selection", "final"])
        self.assertNotIn("selection", json.dumps(view["candidates"]).replace('"withheld"', ""))
        for c in ("incumbent", "v1"):
            self.fill(w, "selection", c, {"q3": [TARGET] * 3, "q4": ["none"] * 3})
        with self.assertRaisesRegex(act.Rejected, "complete selection"):
            w.select()
        self.fill(w, "selection", "v2", {"q3": [TARGET] * 3, "q4": [TARGET] * 3})
        sel = w.select()
        self.assertEqual(sel["selected"], "incumbent")  # tie with v1 goes to the incumbent
        for call in (lambda: w.record("selection", "v1", "q3", 1, "x", TRACE, "f"),
                     lambda: w.packet("tuning", "incumbent", "q1", 1),
                     lambda: w.add_candidate("v9", "Late variant."),
                     lambda: w.packet("final", "v1", "q5", 1),
                     lambda: w.select()):
            with self.assertRaises(act.Rejected):
                call()
        self.fill(w, "final", "incumbent", {"q5": [TARGET] * 3, "q6": ["none"] * 3})
        with self.assertRaisesRegex(act.Rejected, "preserve"):
            w.record("final", "incumbent", "q5", 1, TARGET, TRACE, "f")
        r = w.report()
        self.assertEqual(r["final"]["correct"], 2)
        self.assertEqual(r["reliability"], "tuned pilot, not reliable routing")

    def test_a05_authorization_pending_refuses_nonsynthetic(self):
        w = self.ws(mode="fresh-external")
        with self.assertRaisesRegex(act.Rejected, "authorization pending"):
            w.record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector")
        g = self.ws("g", mode="fresh-external", status="granted", reference="founder-ok-1", ceiling=1)
        with self.assertRaisesRegex(act.Rejected, "reference"):
            g.record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector", "other")
        g.record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector", "founder-ok-1")
        with self.assertRaisesRegex(act.Rejected, "ceiling"):
            g.record("tuning", "incumbent", "q1", 2, TARGET, TRACE, "selector", "founder-ok-1")
        ds = act.freeze_dataset(dataset_draft())
        for kw in (dict(status="granted"), dict(reference="x"), dict(incumbent="Fix grammar in this sentence")):
            with self.assertRaises(act.Rejected):
                act.freeze_plan(ds, plan_draft(ds, **kw))
        bad = plan_draft(ds); bad["authorization"]["max_cost"] = 1
        with self.assertRaisesRegex(act.Rejected, "paid"):
            act.freeze_plan(ds, bad)

    def test_a05_grant_binds_to_unchanged_frozen_plan(self):
        w = self.ws("late", mode="fresh-external", ceiling=5)
        frozen = w.plan["plan_hash"]
        with self.assertRaisesRegex(act.Rejected, "synthetic"):
            self.ws("syn").grant("ref", 1, "founder", "statement")
        with self.assertRaisesRegex(act.Rejected, "ceiling"):
            w.grant("founder-r1", 6, "founder", "over the frozen ceiling")
        rec = w.grant("founder-r1", 2, "founder", "R1 only")
        self.assertEqual((rec["plan_hash"], rec["max_cost"]), (frozen, 0))
        with self.assertRaisesRegex(act.Rejected, "preserve"):
            w.grant("founder-r1b", 2, "founder", "again")
        again = act.Routing(w.root)
        self.assertEqual((again.plan["plan_hash"], again.plan["authorization"]["status"]), (frozen, "pending"))
        self.assertEqual(again.report()["authorization"], "granted")
        with self.assertRaisesRegex(act.Rejected, "reference"):
            again.record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector", "other")
        again.record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector", "founder-r1")
        again.record("tuning", "incumbent", "q1", 2, TARGET, TRACE, "selector", "founder-r1")
        with self.assertRaisesRegex(act.Rejected, "ceiling"):
            again.record("tuning", "incumbent", "q1", 3, TARGET, TRACE, "selector", "founder-r1")
        other = self.ws("other", mode="fresh-external", ceiling=4)
        self.assertNotEqual(other.plan["plan_hash"], frozen)
        (other.root / "authorization.json").write_bytes((w.root / "authorization.json").read_bytes())
        with self.assertRaisesRegex(act.Rejected, "another plan|invalid authorization"):
            act.Routing(other.root).record("tuning", "incumbent", "q1", 1, TARGET, TRACE, "selector", "founder-r1")

    def test_a02_render_is_exact_and_label_free(self):
        w = self.ws()
        pk = w.packet("tuning", "incumbent", "q1", 1)
        msg = act.render(pk)
        self.assertTrue(msg.startswith(act.INSTRUCTION + "\n\n"))
        self.assertTrue(msg.endswith("\n\nRequest: " + pk["request"]))
        self.assertEqual(msg.count("\n"), 4 + len(pk["options"]) - 1)
        for o in pk["options"]:
            self.assertIn(o["name"] + ": " + o["description"], msg)
        for leak in ("activate", "exclude", "tuning", "selection", "final"):
            self.assertNotIn(leak, msg.lower())
        self.assertEqual(msg, act.render(w.packet("tuning", "incumbent", "q1", 1)))

    def test_a05_legacy_export_passes_original_checker(self):
        w = self.ws()
        self.fill(w, "tuning", "incumbent", {"q1": [TARGET] * 3, "q2": ["none"] * 3})
        self.fill(w, "selection", "incumbent", {"q3": [TARGET] * 3, "q4": [TARGET, TARGET, "none"]})
        w.select()
        self.fill(w, "final", "incumbent", {"q5": [TARGET, "none", "none"], "q6": ["none"] * 3})
        rec = w.export()
        self.assertEqual([c["split"] for c in rec["cases"] if "split" in c], ["tuning"] * 2 + ["selection"] * 2 + ["final"] * 2)
        self.assertEqual(rec["cases"][-1]["level"], "host_activation")
        self.assertEqual(rec["cases"][-1]["status"], "pending")
        out = subprocess.run(["python3", "-I", str(ROOT / "skills/adaptive-skill-creator/scripts/check_evidence.py"),
                              str(w.root / "evidence" / "evidence.json")], capture_output=True, text=True)
        self.assertEqual(out.returncode, 2, out.stdout + out.stderr)
        result = json.loads(out.stdout)
        self.assertTrue(result["record_valid"])
        self.assertEqual(result["counts"], {"blocked": 0, "failed": 2, "passed": 4, "pending": 1})
        self.assertEqual(result["splits"]["final"], {"cases": 2, "runs": 6, "hits": 1})

    def test_a10_isolation_probe_and_cli(self):
        ds = act.freeze_dataset(dataset_draft())
        with self.assertRaisesRegex(act.Rejected, "overlaps|isolated"):
            act.initialize(ds, act.freeze_plan(ds, plan_draft(ds)), ROOT / "skills" / "m3-test")
        out = subprocess.run(["python3", "-m", "scripts.asc.activation", "probe"], cwd=ROOT, capture_output=True, text=True)
        probe = json.loads(out.stdout)
        self.assertEqual((probe["live_execution"], probe["model_calls"], probe["native_activation"]), ("unsupported", 0, "unsupported"))


class TestM3Repair(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.parent = skill_zip()

    def case(self, name="r", mode="synthetic", auth=None, case_id="fixture-case"):
        return repair.RepairCase.open(
            self.root / name, case_id=case_id, failed_case="boundary", parent_archive=self.parent,
            failure_evidence={"failure.txt": b"draft filed under Decisions"}, scope=SCOPE,
            protected_text=["Decisions", "Actions", "Questions"], affected_tests=["boundary"],
            protected_regressions=["ordinary"], mode=mode, authorization=auth or {"status": "pending", "reference": None})

    def successor(self, n=1):
        return skill_zip(body="# Notes\n\nReturn three bullets labeled Decisions, Actions, and Questions. Unconfirmed items go under Questions.%s\n" % ("" if n == 1 else " Keep source wording."))

    def results(self, c, cycle, boundary="passed", ordinary="passed"):
        h = c.cycles()[cycle - 1]["successor_sha256"]
        return [{"test": t, "status": s, "successor_sha256": h, "evidence": ("%s %s" % (t, s)).encode(), "observation": "fixture"}
                for t, s in (("boundary", boundary), ("ordinary", ordinary))]

    def test_a07_scoped_diff_rejections(self):
        p = repair.archive_files(self.parent)
        diff, changed = repair.scoped_diff(p, repair.archive_files(self.successor()), SCOPE, ["Decisions"])
        self.assertEqual(changed, ["notes/SKILL.md"])
        self.assertIn(b"+Return three bullets", diff)
        bad = [(skill_zip(description="Changed."), "description change outside"),
               (skill_zip(name="other").replace(b"other/", b"notes/"), "protected frontmatter|outside"),
               (skill_zip(extra={"notes/references/x.md": b"x"}), "added or removed"),
               (skill_zip(body="# Notes\n\nReturn bullets labeled Decisions and Actions.\n"), "protected text removed"),
               (self.parent, "identical")]
        for archive, msg in bad:
            with self.assertRaisesRegex(repair.Rejected, msg):
                repair.scoped_diff(p, repair.archive_files(archive), SCOPE, ["Questions"])
        with self.assertRaisesRegex(repair.Rejected, "empty"):
            repair.validate_scope({"files": [], "skill_body": False, "skill_description": False}, [])

    def test_a06_a08_reproduced_fix_resolves_with_protected_checks(self):
        c = self.case()
        c.reproduce("reproduced", "parent filed draft under Decisions in 3/3 runs", b"repro trace")
        rec = c.propose("No placement rule for unconfirmed items", self.successor(), "0.1.1")
        self.assertEqual((rec["disposition"], rec["repair_cycle"]), ("retest_pending", 1))
        core.contract(rec, "repair_record")
        with self.assertRaisesRegex(repair.Rejected, "awaits"):
            c.propose("again", self.successor(2), "0.1.2")
        with self.assertRaisesRegex(repair.Rejected, "exactly one result"):
            c.retest(1, self.results(c, 1)[:1])
        stale = self.results(c, 1); stale[0]["successor_sha256"] = "0" * 64
        with self.assertRaisesRegex(repair.Rejected, "not bound"):
            c.retest(1, stale)
        odd = self.results(c, 1); odd[1]["status"] = "maybe"
        with self.assertRaisesRegex(repair.Rejected, "invalid retest status"):
            c.retest(1, odd)
        con = c.retest(1, self.results(c, 1))
        self.assertEqual((con["outcome"], con["repair_record"]["disposition"]), ("resolved", "resolved"))
        with self.assertRaisesRegex(repair.Rejected, "resolved"):
            c.propose("more", self.successor(2), "0.1.2")
        with self.assertRaisesRegex(repair.Rejected, "preserve"):
            c.retest(1, self.results(c, 1))

    def test_a09_two_cycle_stop_and_protected_regression(self):
        c = self.case()
        c.reproduce("reproduced", "fixture", b"repro")
        c.propose("cause one", self.successor(1), "0.1.1")
        first = c.retest(1, self.results(c, 1, ordinary="failed"))
        self.assertEqual((first["outcome"], first["protected_failures"]), ("unsuccessful", ["ordinary"]))
        c.propose("cause two", self.successor(2), "0.1.2")
        second = c.retest(2, self.results(c, 2, boundary="failed"))
        self.assertEqual(second["outcome"], "unsuccessful")
        stop = c.stopped()
        self.assertEqual(stop["status"], "stopped_after_two_unsuccessful_cycles")
        self.assertEqual([x["outcome"] for x in stop["cycles"]], ["unsuccessful", "unsuccessful"])
        self.assertEqual(stop["first_failure"][0]["path"], "evidence/failure.txt")
        self.assertFalse(stop["criteria_changed"])
        with self.assertRaisesRegex(repair.Rejected, "two unsuccessful"):
            c.propose("cause three", skill_zip(body="# Notes\n\nDecisions, Actions, Questions. Third.\n"), "0.1.3")
        self.assertTrue((c.root / "evidence" / "failure.txt").read_bytes() == b"draft filed under Decisions")

    def test_a08_incomplete_retest_blocks_and_counts_toward_the_limit(self):
        c = self.case()
        c.reproduce("reproduced", "fixture", b"repro")
        c.propose("cause one", self.successor(1), "0.1.1")
        pending = self.results(c, 1); pending[1]["status"] = "pending"
        first = c.retest(1, pending)
        self.assertEqual((first["outcome"], first["repair_record"]["disposition"]), ("blocked", "blocked"))
        c.propose("cause two", self.successor(2), "0.1.2")
        mixed = self.results(c, 2, boundary="failed"); mixed[1]["status"] = "blocked"
        self.assertEqual(c.retest(2, mixed)["outcome"], "unsuccessful")
        stop = c.stopped()
        self.assertEqual(stop["status"], "stopped_after_two_unresolved_cycles")
        self.assertEqual([x["outcome"] for x in stop["cycles"]], ["blocked", "unsuccessful"])
        with self.assertRaisesRegex(repair.Rejected, "two unsuccessful"):
            c.propose("cause three", skill_zip(body="# Notes\n\nDecisions, Actions, Questions. Third.\n"), "0.1.3")

    def test_a06_unreproduced_failure_cannot_resolve(self):
        c = self.case()
        c.reproduce("not_reproduced", "parent met the assertion in 3/3 runs", b"no repro")
        rec = c.propose("speculative", self.successor(), "0.1.1")
        self.assertEqual(rec["disposition"], "proposed")
        con = c.retest(1, self.results(c, 1))
        self.assertEqual((con["outcome"], con["reproduced"]), ("blocked", False))
        with self.assertRaisesRegex(repair.Rejected, "preserve"):
            c.reproduce("reproduced", "rewrite history", b"x")

    def test_a05_repair_authorization_pending(self):
        c = self.case(mode="fresh-external")
        with self.assertRaisesRegex(repair.Rejected, "authorization pending"):
            c.reproduce("reproduced", "attempt", b"x")
        c.propose("engineering proposal needs no execution", self.successor(), "0.1.1")
        with self.assertRaisesRegex(repair.Rejected, "authorization pending"):
            c.retest(1, self.results(c, 1))
        g = self.case("g", mode="fresh-external", auth={"status": "granted", "reference": "founder-ok-2"})
        with self.assertRaisesRegex(repair.Rejected, "reference"):
            g.reproduce("reproduced", "wrong ref", b"x", "other")

    def test_a05_grant_binds_to_unchanged_frozen_case(self):
        c = self.case("late", mode="fresh-external")
        frozen = c.case["case_hash"]
        with self.assertRaisesRegex(repair.Rejected, "synthetic"):
            self.case("syn").grant("ref", 18, "founder", "statement")
        with self.assertRaisesRegex(repair.Rejected, "ceiling"):
            c.grant("founder-r2", 0, "founder", "statement")
        rec = c.grant("founder-r2", 18, "founder", "R2 only; at most 18 executions; zero charge")
        self.assertEqual((rec["case_hash"], rec["max_cost"]), (frozen, 0))
        with self.assertRaisesRegex(repair.Rejected, "preserve"):
            c.grant("founder-r2b", 18, "founder", "again")
        reopened = repair.RepairCase(c.root)
        self.assertEqual(reopened.case["case_hash"], frozen)
        self.assertEqual(reopened.case["authorization"]["status"], "pending")
        self.assertEqual(reopened.status()["authorization"], "granted")
        with self.assertRaisesRegex(repair.Rejected, "reference"):
            reopened.reproduce("reproduced", "wrong ref", b"x", "other")
        reopened.reproduce("reproduced", "fixture", b"x", "founder-r2")
        other = self.case("other", mode="fresh-external", case_id="another-case")
        self.assertNotEqual(other.case["case_hash"], frozen)
        (other.root / "authorization.json").write_bytes((c.root / "authorization.json").read_bytes())
        with self.assertRaisesRegex(repair.Rejected, "another case"):
            repair.RepairCase(other.root).reproduce("reproduced", "borrowed grant", b"x", "founder-r2")

    def test_real_m2_failure_prepared_pending(self):
        out = m3_pilot.prepare(self.root / "pilot")
        self.assertEqual(out["model_executions"], 0)
        self.assertEqual(out["repair"]["parent_release"], "dd981979dc00488f011803c41367393623295244039ea47ad8f4547a2af1a27f")
        self.assertEqual((out["repair"]["disposition"], out["routing"]["executions_recorded"]), ("proposed", 0))
        again = m3_pilot.prepare(self.root / "pilot2")
        self.assertEqual({k: v for k, v in out.items() if k != "workspace"}, {k: v for k, v in again.items() if k != "workspace"})
        c = repair.RepairCase(self.root / "pilot" / "repair")
        diff = (c.root / c.cycles()[0]["diff_ref"]["path"]).read_text()
        self.assertEqual(sum(1 for l in diff.splitlines() if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))), 2)

    def test_a10_isolation_and_probe(self):
        with self.assertRaisesRegex(repair.Rejected, "overlaps|isolated"):
            repair.RepairCase.open(ROOT / "registry" / "x", case_id="x", failed_case="x", parent_archive=self.parent,
                                   failure_evidence={"f.txt": b"x"}, scope=SCOPE, protected_text=[], affected_tests=["a"],
                                   protected_regressions=["b"], mode="synthetic", authorization={"status": "pending", "reference": None})
        out = subprocess.run(["python3", "-m", "scripts.asc.repair", "probe"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(json.loads(out.stdout)["max_cycles"], 2)


if __name__ == "__main__":
    unittest.main()
