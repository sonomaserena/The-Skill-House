"""Frozen calibration preparation tests; never model evidence."""
import copy
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.asc import construction as c
from scripts.asc import m8_calibration as m
from scripts.asc import m8_pilot as prior


class CalibrationTests(unittest.TestCase):
    def test_frozen_budget_and_source_identity(self):
        p = m.plan()
        self.assertEqual(p["variants"], prior.plan()["variants"])
        self.assertEqual(p["authority"]["previous_calls"] + p["authority"]["maximum_new_calls"], 12)
        self.assertEqual(p["runtime"]["max_output_tokens"], 16384)
        print("ASC_M8_CALIBRATION " + json.dumps({"plan_hash": prior.plan_hash(p),
              "new_slots": 2, "model_calls": 0}), flush=True)

    def test_common_sources_no_answer_key_no_downstream_leak(self):
        p = m.plan()
        # The prior exact_files implementation verifies real pinned snapshots.
        # This fixture exercises only packet construction after that boundary.
        with patch.object(prior, "exact_files", return_value={"SKILL.md": b"fixture"}):
            first = m.packets(Path("unused"))
            self.assertEqual(first, m.packets(Path("unused")))
        a, b = first["creator-anthropic"]["messages"], first["downstream-no-skill"]["messages"]
        self.assertEqual(a["shared_source"], b["shared_source"])
        self.assertNotIn("input", a)
        self.assertNotIn(p["downstream"]["input"], json.dumps(a))
        self.assertEqual(set(b), {"system", "task", "shared_source", "input"})
        self.assertNotIn("rubric", a)
        self.assertNotIn("rubric", b)
        self.assertNotIn("source_files", b)

    def test_wrong_source_rejected(self):
        with TemporaryDirectory() as td:
            source = Path(td)
            (source / "SKILL.md").write_text("unverified")
            with self.assertRaises(ValueError):
                m.packets(source)

    def test_creator_structure(self):
        raw = b"---\nname: larkhaven-editor\ndescription: Edit recurring Larkhaven scenes.\n---\n\nPreserve canon."
        self.assertEqual(m.creator_structure(raw)["structure"], "pass")
        for bad in (raw.replace(b"larkhaven-editor", b"other"), raw + b"\n" + b"word " * 1201,
                    raw + b"\n[missing](references/no.md)"):
            with self.assertRaises(ValueError):
                m.creator_structure(bad)

    def test_mechanical_checks_not_semantic(self):
        # Deliberately meaningless text can pass lexical checks; judgment stays pending.
        obj = {"rewrite": "salt in the seams " + "word " * 100,
               "unresolved": ["Q03", "Q01", "Q02"]}
        result = m.mechanical(c.canonical(obj))
        self.assertTrue(result["all_mechanical_met"])
        self.assertIn("pending", result["judgment"])
        for key, value, check in (("rewrite", "word " * 100, "M2"),
                                   ("rewrite", "salt in the seams", "M3"),
                                   ("unresolved", ["Q01"], "M4"),
                                   ("unresolved", ["Q01", "Q01"], "M1")):
            bad = copy.deepcopy(obj)
            bad[key] = value
            self.assertFalse(m.mechanical(c.canonical(bad))["checks"][check])
        self.assertFalse(m.mechanical(b"{} trailing")["checks"]["M1"])


if __name__ == "__main__":
    unittest.main()
