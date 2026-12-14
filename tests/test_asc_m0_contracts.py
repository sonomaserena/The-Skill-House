"""ASC M0 tests: immutable preservation, provenance, schema and plan integrity only."""
import hashlib
import json
from pathlib import Path
import subprocess
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ASC = ROOT / "workshop/candidates/adaptive-skill-creator-2.0"
LAB = ROOT / "evaluations/adaptive-skill-creator/2.0-m0"
OLD = "fc5a06f8af1dd6616e4b3c0b62020a13707292fa"
BASE = "c1f900e06201cb9aae052d54847c7ee74526e5a8"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def git_bytes(ref, path):
    return subprocess.check_output(["git", "show", f"{ref}:{path}"], cwd=ROOT)


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


class TestASCM0(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archives = load(ASC / "provenance/archives.json")
        cls.schema = load(ASC / "contracts.schema.json")
        cls.plan = load(LAB / "cases.json")

    def test_exact_spec(self):
        data = (ASC / "MASTER-SPECIFICATION.markdown").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "575203c8faa096f32c883d7a327d1e1c5fc9cefa1580fd9931be0b728157d3fd")

    def test_preserved_original_and_house_baseline(self):
        original = self.archives["archives"][0]["files"]
        self.assertEqual(len(original), 8)
        for path, expected in original.items():
            self.assertEqual(blob_sha(git_bytes(OLD, "skills/adaptive-skill-creator/" + path)), expected)
        current = self.archives["house_baseline"]["sha256_files"]
        self.assertEqual(set(current), set(original))
        for path, expected in current.items():
            self.assertEqual(hashlib.sha256(git_bytes(BASE, "skills/adaptive-skill-creator/" + path)).hexdigest(), expected)

    def test_publisher_comparisons_and_provenance(self):
        self.assertEqual([len(a["files"]) for a in self.archives["archives"]], [8, 7, 18])
        for a in self.archives["archives"][1:]:
            for key in ("common_place", "official_pin"):
                record = a[key]
                self.assertFalse(record["truncated"])
                self.assertEqual(set(record["matched"]), set(a["files"]))
                self.assertEqual(record["missing_or_different"], [])
                self.assertEqual(record["extra"], [])
        records = []
        for name in ("s04-s08", "s09-s16", "s17-s19"):
            records.extend(load(ASC / "provenance" / (name + ".json"))["records"])
        self.assertEqual({r["id"] for r in records},
                         {f"S{i:02d}" for i in range(4, 19)} | {"S19a", "S19b", "S19c", "S19d"})
        for record in records:
            self.assertRegex(record["primary"]["git_blob_sha"], r"^[a-f0-9]{40}$")
            self.assertRegex(record["license"]["git_blob_sha"], r"^[a-f0-9]{40}$")
            self.assertTrue(record["disposition"])
            self.assertTrue(record["dependencies"])

    def test_contract_schema_and_negative_examples(self):
        Draft202012Validator.check_schema(self.schema)
        validator = Draft202012Validator(self.schema)
        self.assertEqual(len(self.schema["oneOf"]), 11)
        handoff = {"schema_version": 1, "kind": "release_handoff",
                   "artifact_id": "demo", "exact_release": "candidate", "content_hash": "a"*64,
                   "evidence_refs": [{"path": "results/evidence.json", "sha256": "b"*64}],
                   "profile": "library", "limitations": ["no host trial"],
                   "independent_assessment_requested": True, "rollback_ref": "prior", "delivery": "pending"}
        self.assertTrue(validator.is_valid(handoff))
        self.assertFalse(validator.is_valid(dict(handoff, qep_score=100)))
        self.assertFalse(validator.is_valid(dict(handoff, independent_assessment_requested=False)))
        self.assertFalse(validator.is_valid(dict(handoff, content_hash="unknown")))
        self.assertFalse(validator.is_valid(dict(handoff, evidence_refs=[{"path":"../escape","sha256":"b"*64}])))
        run = {"schema_version":1,"kind":"run_evidence","id":"run-1","run_id":"r1",
               "case_id":"case-1","candidate_hash":"a"*64,"dataset_hash":"b"*64,
               "runtime":"unavailable","settings":{},"permissions":[],"method":"not run",
               "level":"execution","status":"blocked","observation":"no runner","cost":None,
               "duration_ms":None,"grader":"none","independence_limit":"not executed","legacy_evidence_ref":None}
        self.assertTrue(validator.is_valid(run))
        self.assertFalse(validator.is_valid(dict(run,status="passed")))
        result = {"schema_version":1,"kind":"adapter_result","target":"generic","adapter_version":"0.0.0",
                  "operation":"execute_case","status":"unsupported","method":"capability probe",
                  "artifact_refs":[],"observations":[],"limitations":["no runner"],"error_code":"NO_RUNTIME"}
        self.assertTrue(validator.is_valid(result))
        self.assertFalse(validator.is_valid(dict(result,operation="install")))

    def test_every_requirement_has_frozen_case(self):
        expected = {f"P{i:02d}" for i in range(1, 11)} | {f"E{i:02d}" for i in range(1, 13)} | {f"U-{x}" for x in "ABCDEFG"}
        self.assertEqual(set(self.plan["required_ids"]), expected)
        self.assertEqual(set(self.plan["traceability"]), expected)
        cases = {c["id"]: c for c in self.plan["cases"]}
        self.assertEqual(len(cases), 30)
        for req, ids in self.plan["traceability"].items():
            self.assertTrue(ids)
            for ident in ids:
                self.assertIn(req, cases[ident]["requirements"])
                self.assertTrue(cases[ident]["assertions"])
                self.assertEqual(cases[ident]["state"], "planned_not_run")
        self.assertTrue(any("BASE-111" in c["requirements"] for c in cases.values()))
        qs = self.plan["routing"]["queries"]
        self.assertEqual(len(qs), 12)
        self.assertEqual(len({q["prompt"] for q in qs}), 12)
        for split in ("tuning", "selection", "final"):
            part = [q for q in qs if q["split"] == split]
            self.assertEqual(sorted(q["label"] for q in part), ["activate","activate","exclude","exclude"])
        self.assertEqual(self.plan["benchmark"]["thresholds"]["critical_defects_max"], 0)
        self.assertEqual(len(self.plan["benchmark"]["categories"]), 6)

    def test_modes_and_no_duplicate_registry(self):
        modes = load(ASC / "profiles.json")
        self.assertEqual(set(modes["profiles"]), {"rapid","standard","library","governed"})
        self.assertEqual(modes["repair_cycle_max"], 2)
