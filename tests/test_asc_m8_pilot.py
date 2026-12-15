"""M8 deterministic preparation tests. No model calls."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from scripts.asc import construction as c
from scripts.asc import m8_pilot as m


SKILL = b"---\nname: record-normalizer\ndescription: Normalize records with explicit validation.\n---\n\nFollow the supplied transformation rules.\n"


class M8Tests(unittest.TestCase):
    def setUp(self):
        self.p = m.plan()
        self.files = m.exact_files(m.variant(self.p, "asc-2.0"), m.CANDIDATE)
        self.packet = m.build_packet(self.p, "asc-2.0", self.files)

    def capture(self, output=SKILL, trace=b"synthetic test transcript"):
        # Synthetic fixture metadata exercises the schema only; not evidence.
        return {"plan_hash": m.plan_hash(self.p), "packet_hash": self.packet["packet_hash"],
                "variant": "asc-2.0", "mode": "fresh-external", "runtime": "synthetic-test-fixture",
                "output_sha256": c.digest(output), "transcript_sha256": c.digest(trace),
                "complete": True, "resumed": False, "overage": False}

    def test_exact_candidate_preservation(self):
        result = m.candidate_check(self.p)
        self.assertEqual(result["files"], 9)
        self.assertEqual(result["preserved_files"], 7)
        self.assertTrue(result["entrypoint_core_preserved"])
        self.assertTrue(result["metadata_preserved"])
        print("ASC_M8_PREP " + json.dumps({"plan_hash": m.plan_hash(self.p), "candidate": result,
              "slots": len(m.slots(self.p)), "model_calls": 0}, sort_keys=True), flush=True)

    def test_budget_and_controls(self):
        slots = m.slots(self.p)
        self.assertEqual(len(slots), 11)
        self.assertEqual(sum(x["stage"] == "creator" for x in slots), 5)
        self.assertEqual(sum(x["variant"] == "no-skill" for x in slots), 1)
        self.assertTrue(all(x["status"] == "pending" for x in slots))

    def test_matched_creator_scope_and_no_answer_key(self):
        other = m.build_packet(self.p, "house-1.1.1", m.exact_files(m.variant(self.p, "house-1.1.1"), m.HOUSE))
        self.assertEqual(self.packet["messages"]["system"], other["messages"]["system"])
        self.assertEqual(self.packet["messages"]["task"], other["messages"]["task"])
        self.assertEqual(set(other["messages"]), {"system", "task", "source_files"})
        self.assertNotIn("records", self.packet["messages"])
        self.assertNotIn("expected", self.packet["messages"])
        self.assertEqual(self.packet, m.build_packet(self.p, "asc-2.0", self.files))

    def test_changed_source_rejected(self):
        wrong = dict(self.files)
        wrong["SKILL.md"] += b"\nChanged."
        with self.assertRaises(ValueError):
            m.build_packet(self.p, "asc-2.0", wrong)

    def test_zip_identity_and_member_verification(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "fixture.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("skill-creator/SKILL.md", SKILL)
            spec = {"files": {"SKILL.md": m.blob(SKILL)}, "archive_sha256": c.digest(archive.read_bytes())}
            self.assertEqual(m.exact_files(spec, archive), {"SKILL.md": SKILL})
            spec["archive_sha256"] = "0"*64
            with self.assertRaises(ValueError):
                m.exact_files(spec, archive)

    def test_zip_path_escape_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "fixture.zip"
            with zipfile.ZipFile(archive, "w") as z:
                z.writestr("skill-creator/../outside", "bad")
            spec = {"files": {"../outside": m.blob(b"bad")}, "archive_sha256": c.digest(archive.read_bytes())}
            with self.assertRaises(ValueError):
                m.exact_files(spec, archive)

    def test_downstream_lineage_and_matched_task(self):
        candidate = m.downstream_packet(self.p, "asc-2.0", self.packet, self.capture(), SKILL, b"synthetic test transcript")
        bare = m.downstream_packet(self.p, "no-skill")
        self.assertIsNone(bare["lineage"])
        self.assertNotIn("generated_skill", bare["messages"])
        self.assertEqual({k:v for k,v in candidate["messages"].items() if k != "generated_skill"}, bare["messages"])
        self.assertEqual(candidate["lineage"]["generated_skill_sha256"], c.digest(SKILL))
        self.assertNotIn("expected", candidate["messages"])
        with self.assertRaises(ValueError):
            m.downstream_packet(self.p, "asc-2.0")

    def test_capture_integrity_and_runtime_deviation(self):
        for field, value in (("complete", False), ("resumed", True), ("overage", True),
                             ("output_sha256", "0"*64), ("transcript_sha256", "0"*64),
                             ("mode", "synthetic"), ("variant", "openai")):
            capture = self.capture()
            capture[field] = value
            with self.assertRaises(ValueError):
                m.downstream_packet(self.p, "asc-2.0", self.packet, capture, SKILL, b"synthetic test transcript")

    def test_generated_skill_bad_format(self):
        for output in (b"not a skill", SKILL.replace(b"record-normalizer", b"other"),
                       SKILL + b"\n[missing](references/missing.md)"):
            with self.assertRaises(ValueError):
                m.generated_skill(output)

    def test_frozen_mechanical_anchors(self):
        expected = self.p["downstream"]["expected"]
        result = m.grade_downstream(self.p, c.canonical(expected))
        self.assertEqual(result["points"], 6)
        self.assertTrue(result["all_mandatory_met"])
        wrong = copy.deepcopy(expected)
        wrong["accepted"][0]["cents"] = 8
        result = m.grade_downstream(self.p, c.canonical(wrong))
        self.assertEqual(result["scores"], {"D1": 2, "D2": 1, "D3": 2})
        self.assertFalse(result["all_mandatory_met"])
        wrong["accepted"][0]["cents"] = True
        self.assertEqual(m.grade_downstream(self.p, c.canonical(wrong))["points"], 0)
        self.assertEqual(m.grade_downstream(self.p, b"{} extra")["points"], 0)


if __name__ == "__main__":
    unittest.main()
