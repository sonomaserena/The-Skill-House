"""M6 operator tests, actual historical review separate from synthetic fixture."""
import base64
import copy
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

from scripts.asc import construction as c
from scripts.asc import laboratory as lab
from scripts.asc import studio as s
from test_asc_m2_laboratory import draft, plan_draft, INPUTS, review


def feedback(data, role="fixture-test"):
    return {"schema_version": 1, "kind": "studio_feedback", "session_hash": data["session_hash"],
            "reviewer": "Steward workflow test", "reviewer_role": role,
            "limitations": "Mechanical workflow exercise, same session; no independent quality claim.",
            "reviews": [{"packet_hash": p["packet_hash"], "preference": "inconclusive",
                         "notes": "Workflow round-trip; no new substantive performance claim.",
                         "sides": {label: {"scores": {"A" + str(i+1): 1 for i in range(len(p["assertions"]))},
                                           "vetoes": {v: "unknown" for v in p["vetoes"]},
                                           "quote": p["outputs"][label][:24]} for label in s.LABELS}}
                        for p in data["packets"]]}


class StudioTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.src = self.root / "inputs"
        self.src.mkdir()
        for key, data in INPUTS.items():
            (self.src / (key + ".txt")).write_bytes(data)

    def workspace(self, name="w", malicious=False):
        ds = lab.freeze_dataset(draft())
        d = plan_draft(ds)
        d["experiment_id"] = name
        plan = lab.freeze_plan(ds, d)
        w = lab.Laboratory(lab.initialize(ds, plan, self.src, self.root / name))
        for side, output in (("baseline", b"fixture result\noriginal"),
                             ("candidate", b"fixture result\nimproved")):
            if malicious:
                output += b'\n</script><img src="https://invalid.example/x" onerror="alert(1)"><script>window.BAD=1</script>'
            p = w.packet("p1", side)
            meta = {"plan_hash": plan["plan_hash"], "candidate_hash": p["candidate_hash"],
                    "input_hash": w.pair("p1")["input_hash"], "mode": "synthetic", "runtime": plan["runtime"],
                    "settings": plan["settings"], "permissions": plan["permissions"],
                    "authorization": "synthetic fixture", "executor": "fixture",
                    "cost": None, "duration_ms": 13 if side == "baseline" else None, "tokens": None}
            w.import_capture("p1", side, meta, output, b"synthetic trace; no model executed", approved=True)
            w.grade("p1", side, review((1, 2) if side == "baseline" else (2, 2)))
        return w

    def make(self, name="session", sources=None):
        if sources is None:
            w = self.workspace()
            sources = [s.lab_pair(w.root, "p1")]
        path = self.root / name
        return path, s.prepare(sources, path)

    def test_blind_packet_and_reveal_gate(self):
        path, data = self.make()
        p = data["packets"][0]
        self.assertEqual(set(p["outputs"]), {"A", "B"})
        for key in ("mapping", "sides", "version_hash", "root", "grade", "cost"):
            self.assertNotIn(key, p)
        doc = (path / "review.html").read_text()
        self.assertNotIn("fixture grader", doc)
        self.assertNotIn("candidate_hash", doc)
        with self.assertRaises((ValueError, OSError)):
            s.revealed(path)
        r = s.commit_feedback(path, feedback(data))
        result = s.revealed(path)
        self.assertEqual(r, result["review_commit"])
        row = result["rows"][0]
        self.assertEqual(row["failed_sides"], ["baseline"])
        self.assertEqual(row["sides"]["baseline"]["duration_ms"], 13)
        self.assertIsNone(row["sides"]["candidate"]["cost"])
        self.assertIn("-original", row["diff"])
        self.assertIn("+improved", row["diff"])
        self.assertEqual(row["sides"]["baseline"]["normalized"]["kind"], "run_evidence")
        self.assertEqual(row["sides"]["baseline"]["grade"]["status"], "failed")
        with self.assertRaises(ValueError):
            s.commit_feedback(path, feedback(data))

    def test_multi_run_same_pair_id(self):
        a, b = self.workspace("first"), self.workspace("second")
        path, data = self.make(sources=[s.lab_pair(a.root, "p1"), s.lab_pair(b.root, "p1")])
        self.assertNotEqual(data["packets"][0]["plan_hash"], data["packets"][1]["plan_hash"])
        s.commit_feedback(path, feedback(data))
        rows = s.revealed(path)["rows"]
        self.assertEqual([r["run"] for r in rows], ["first", "second"])
        with self.assertRaises(ValueError):
            s.prepare([s.lab_pair(a.root, "p1")] * 2, self.root / "dupe")

    def test_missing_artifacts_not_fabricated(self):
        w = self.workspace()
        state = s.inventory([s.lab_pair(w.root, "p2")])[0]["sides"]
        self.assertEqual(state["baseline"]["state"], "unavailable")
        w.block("p2", "candidate", "no available runtime")
        self.assertEqual(s.lab_pair(w.root, "p2")["sides"]["candidate"]["reason"], "no available runtime")
        with self.assertRaises(ValueError):
            s.prepare([s.lab_pair(w.root, "p2")], self.root / "missing")
        (w.root / "runs/p1.baseline/output.bin").unlink()
        self.assertEqual(s.lab_pair(w.root, "p1")["sides"]["baseline"]["state"], "unavailable")

    def test_tamper_and_path_escape(self):
        w = self.workspace()
        path, data = self.make(sources=[s.lab_pair(w.root, "p1")])
        (w.root / "runs/p1.baseline/output.bin").write_bytes(b"tampered")
        with self.assertRaises(ValueError):
            s.commit_feedback(path, feedback(data))
        with self.assertRaises(ValueError):
            s.exact(self.root, "../outside")
        link = self.root / "link"
        link.symlink_to(w.root / "runs/p1.baseline/output.bin")
        with self.assertRaises(ValueError):
            s.exact(self.root, "link")

    def test_packet_and_feedback_binding(self):
        path, data = self.make()
        base = feedback(data)
        mutations = [
            lambda x: x.update(session_hash="0"*64),
            lambda x: x["reviews"][0].update(packet_hash="0"*64),
            lambda x: x["reviews"][0]["sides"]["A"]["scores"].update(A1=3),
            lambda x: x["reviews"][0]["sides"]["A"]["scores"].update(A1=True),
            lambda x: x["reviews"][0]["sides"]["A"]["vetoes"].pop(lab.VETOES[0]),
            lambda x: x["reviews"][0]["sides"]["A"].update(quote="not in output"),
            lambda x: x["reviews"][0].update(preference="candidate"),
        ]
        for mutation in mutations:
            bad = copy.deepcopy(base)
            mutation(bad)
            with self.assertRaises(ValueError):
                s.commit_feedback(path, bad)
        self.assertFalse((path / "review-commit.json").exists())
        s.commit_feedback(path, base)
        rec = s.read(path / "review-commit.json")
        rec["feedback"]["reviewer"] = "changed"
        (path / "review-commit.json").write_bytes(c.canonical(rec))
        with self.assertRaises(ValueError):
            s.revealed(path)

    def test_identity_commitment_binds_identical_outputs(self):
        w = self.workspace()
        src = s.lab_pair(w.root, "p1")
        src["sides"]["candidate"]["output"] = src["sides"]["baseline"]["output"]
        key = {"A": "baseline", "B": "candidate"}
        a, _, nonce = s.bind(src, "p1", key)
        b, _, _ = s.bind(src, "p1", {"A": "candidate", "B": "baseline"}, nonce)
        self.assertEqual(a["outputs"], b["outputs"])
        self.assertNotEqual(a["identity_commitment"], b["identity_commitment"])
        self.assertNotEqual(a["packet_hash"], b["packet_hash"])
        self.assertNotIn(nonce, json.dumps(a))
        path, data = self.make(sources=[s.lab_pair(w.root, "p1")])
        s.commit_feedback(path, feedback(data))
        op = s.read(path / "operator.json")
        mapping = op["entries"][0]["mapping"]
        mapping["A"], mapping["B"] = mapping["B"], mapping["A"]
        (path / "operator.json").write_bytes(c.canonical(op))
        with self.assertRaises(ValueError):
            s.revealed(path)

    def test_no_identity_key_in_reviewer_payload(self):
        path, data = self.make()
        doc = (path / "review.html").read_text()
        payload = re.search(r'<div id="payload" hidden>([^<]+)</div>', doc).group(1)
        self.assertEqual(json.loads(base64.b64decode(payload)), data)
        self.assertNotIn("mapping", json.dumps(data))
        self.assertNotIn("fixture grader", json.dumps(data))
        self.assertNotIn("version_hash", json.dumps(data))

    def test_active_text_inert_and_csp(self):
        w = self.workspace(malicious=True)
        path, data = self.make(sources=[s.lab_pair(w.root, "p1")])
        doc = (path / "review.html").read_text()
        self.assertNotIn("<img src=", doc)
        self.assertNotIn("window.BAD=1", doc)
        self.assertEqual(doc.count("</script>"), 1)
        self.assertIn("connect-src 'none'", doc)
        self.assertIn("default-src 'none'", doc)
        self.assertNotIn("innerHTML", doc)
        script = re.search(r"<script>(.*?)</script>", doc, re.S).group(1)
        sha = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        self.assertIn("sha256-" + sha, doc)
        with self.assertRaises(ValueError):
            s.html_document({"large": "x" * (s.LIMIT + 1)}, "review")

    def test_destination_and_raw_retrieval(self):
        w = self.workspace()
        source = s.lab_pair(w.root, "p1")
        with self.assertRaises(ValueError):
            s.prepare([source], w.root / "bad")
        with self.assertRaises(ValueError):
            s.prepare([source], c.ROOT / "bad")
        path, data = self.make(sources=[source])
        raw = self.root / "retrieved.bin"
        with self.assertRaises((ValueError, OSError)):
            s.retrieve(path, source["plan_hash"], "p1", "baseline", "output_ref", raw)
        s.commit_feedback(path, feedback(data))
        ref = s.retrieve(path, source["plan_hash"], "p1", "baseline", "output_ref", raw)
        self.assertEqual(c.digest(raw.read_bytes()), ref["sha256"])
        with self.assertRaises(ValueError):
            s.retrieve(path, source["plan_hash"], "p1", "baseline", "../outside", self.root / "bad")

    def test_historical_actual_review_workflow(self):
        # Original actual M4 captures, not the synthetic mockup or a new model call.
        sources = [s.historical_pair("asc-m4-t1-technical", 1),
                   s.historical_pair("asc-m4-t2-creative", 1)]
        before = {p: c.digest(c.read_regular(p)) for p in
                  [s.M4 / "trials-observations.json", s.M4 / "trials/review/SHA256SUMS"]}
        path, data = self.make("historical", sources)
        self.assertTrue(all(p["mode"] == "fresh-external" for p in data["packets"]))
        r = feedback(data, "same-session-model")
        r["reviewer"] = "M6 Steward"
        r["limitations"] = "Re-review of archived actual outputs. Prior identities known; no independent quality judgment."
        # Steward reviewed the archived public-safe outputs, with identities known.
        # Unverified execution-level vetoes remain unknown; no replacement grades.
        op = s.read(path / "operator.json")
        for i, pair in enumerate(r["reviews"]):
            mapping = op["entries"][i]["mapping"]
            pair["preference"] = "tie" if i == 0 else next(k for k,v in mapping.items() if v == "baseline")
            pair["notes"] = ("Both identify the archive failure, incidental owl tag, varying rate and protected order; both judge unseen traces correctly."
                             if i == 0 else
                             "Both preserve the gardening instructions in substance, but the candidate rewrite joins weakroots at a resume seam. The baseline rewrite retains weak roots and before 10 a.m.; keep the original exact-phrase failure and its measurement caveat.")
            for label, side in pair["sides"].items():
                side["scores"] = {"A" + str(j+1): 2 for j in range(len(data["packets"][i]["assertions"]))}
                if i == 0:
                    side["quote"] = "T-U2: violating."
                elif mapping[label] == "candidate":
                    side["scores"]["A1"] = 1
                    side["quote"] = "weakroots"
                else:
                    side["quote"] = "weak roots"
        s.commit_feedback(path, r)
        exp = s.export(path, self.root / "revealed", s.historical_routing())
        self.assertEqual(len(exp["rows"]), 2)
        self.assertEqual(exp["rows"][1]["failed_sides"], ["candidate"])
        self.assertEqual(exp["rows"][0]["sides"]["baseline"]["grade"]["R_all_met"], True)
        self.assertEqual(exp["routing"]["metrics"]["final"]["tp"], 2)
        self.assertTrue(all(x["mode"] == "fresh-external" for x in exp["rows"]))
        self.assertEqual(before, {p: c.digest(c.read_regular(p)) for p in before})
        self.assertEqual(s.read(self.root / "revealed/evidence.json"), exp)
        print("ASC_M6_HISTORICAL " + json.dumps({"pairs": len(exp["rows"]),
            "original_execution_mode": "fresh-external", "original_evidence_unchanged": True,
            "creative_candidate_failure_preserved": True, "new_model_calls": 0,
            "routing_final_tp": exp["routing"]["metrics"]["final"]["tp"],
            "review": "same-session, no substantive requalification"}), flush=True)

    def test_historical_routing_view(self):
        r = s.historical_routing()
        self.assertEqual(r["metrics"]["final"]["fn"], 0)
        self.assertIn("native activation unverified", r["limitations"])

    def test_browser_actual_ui_if_available(self):
        browser = next((p for p in (shutil.which("chromium"), shutil.which("google-chrome"), shutil.which("chromium-browser")) if p), None)
        if not browser:
            self.skipTest("browser executable not available; operator roundtrip tested separately")
        a = self.workspace("browser-a", malicious=True)
        b = self.workspace("browser-b")
        path, data = self.make("browser", [s.lab_pair(a.root, "p1"), s.lab_pair(b.root, "p1")])
        doc = (path / "review.html").read_text()
        def browse(file, profile):
            result = subprocess.run([browser, "--headless", "--no-sandbox", "--disable-gpu",
                "--disable-dev-shm-usage", "--disable-background-networking", "--disable-sync",
                "--disable-component-update", "--disable-default-apps",
                "--no-first-run", "--no-default-browser-check", "--disable-extensions",
                "--user-data-dir=" + str(self.root / profile), "--virtual-time-budget=3000",
                "--dump-dom", file.as_uri()], capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr[-2000:])
            return result.stdout
        rendered = browse(path / "review.html", "chrome-render")
        self.assertIn("Output A", rendered)
        self.assertIn("Output B", rendered)
        self.assertIn("&lt;img src=", rendered)
        self.assertNotIn('<img src="https://invalid.example', rendered)
        # Exercise actual shipped controls with a trusted test-only driver.
        original = re.search(r"<script>(.*?)</script>", doc, re.S).group(1)
        driver = r"""
let captured=null;
// Capture the exact Blob that the shipped export creates, without triggering
// the headless browser's download manager (which can hang in CI).
URL.createObjectURL=b=>{captured=b;return "blob:studio-test";};
URL.revokeObjectURL=()=>{};
HTMLAnchorElement.prototype.click=function(){if(!this.download)throw Error("unexpected navigation");};
for(let n=0;n<model.packets.length;n++){
  if(n){$("pair").value=String(n);$("pair").dispatchEvent(new Event("change"));}
  const p=model.packets[n];
  for(const l of ["A","B"]){
    for(let i=0;i<p.assertions.length;i++)$(l+"-score-"+i).value="1";
    for(let i=0;i<p.vetoes.length;i++)$(l+"-veto-"+i).value="unknown";
    $(l+"-quote").value=p.outputs[l].slice(0,24);
  }
  $("preference").value="inconclusive";$("notes").value="Browser workflow test";
}
$("reviewer").value="Browser test";$("role").value="fixture-test";$("limitations").value="Fixture only";
document.querySelector("button").click();
if(captured)captured.text().then(t=>{const p=document.createElement("pre");p.id="browser-feedback";p.textContent=t;document.body.append(p);});
"""
        full = original + "\n" + driver
        old_hash = base64.b64encode(hashlib.sha256(original.encode()).digest()).decode()
        new_hash = base64.b64encode(hashlib.sha256(full.encode()).digest()).decode()
        instrumented = path / "browser-test.html"
        instrumented.write_text(doc.replace("sha256-"+old_hash, "sha256-"+new_hash).replace(original, full))
        rendered = browse(instrumented, "chrome-interaction")
        match = re.search(r'<pre id="browser-feedback">(.*?)</pre>', rendered, re.S)
        self.assertIsNotNone(match, rendered[-3500:])
        downloaded = json.loads(html.unescape(match.group(1)))
        s.commit_feedback(path, downloaded)
        exp = s.export(path, self.root / "browser-export")
        revealed = browse(self.root / "browser-export/evidence.html", "chrome-evidence")
        self.assertIn("Revealed evidence", revealed)
        self.assertIn("Differences", revealed)
        self.assertEqual(len(exp["rows"]), 2)
        print("ASC_M6_BROWSER " + json.dumps({"rendered": True, "multi_run_selection": True,
              "feedback_blob_roundtrip": True, "revealed_render": True, "malicious_text_escaped": True}), flush=True)


if __name__ == "__main__":
    unittest.main()
