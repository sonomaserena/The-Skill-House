"""Focused tests for the Adaptive Skill Creator's evidence checker.

Covers the optional rate and split fields added in the trigger-tuning upgrade,
and confirms records written before it still pass unchanged.
"""
from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHECKER = REPO / "skills/adaptive-skill-creator/scripts/check_evidence.py"
spec = importlib.util.spec_from_file_location("check_evidence", CHECKER)
check_evidence = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_evidence)


class CheckEvidenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name).resolve()
        (self.base / "in.txt").write_text("a task\n")
        (self.base / "out.txt").write_text("an output\n")
        self.sha = hashlib.sha256((self.base / "out.txt").read_bytes()).hexdigest()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def case(self, ident: str, status: str = "passed", **extra) -> dict:
        case = {"id": ident, "level": "routing_proxy", "status": status,
                "method": "fresh selector", "observation": "noted"}
        if status in {"passed", "failed"}:
            case.update(input="in.txt", output="out.txt", output_sha256=self.sha)
        case.update(extra)
        return case

    def record(self, *cases: dict) -> dict:
        return {"schema_version": 1, "run": "test-run", "cases": list(cases)}

    def run_main(self, record: dict) -> tuple[int, dict]:
        path = self.base / "evidence.json"
        path.write_text(json.dumps(record))
        out = io.StringIO()
        argv = sys.argv
        sys.argv = ["check_evidence.py", str(path)]
        try:
            with redirect_stdout(out):
                code = check_evidence.main()
        finally:
            sys.argv = argv
        return code, json.loads(out.getvalue())

    def test_record_without_new_fields_is_unchanged(self) -> None:
        code, result = self.run_main(self.record(self.case("exec-01"), self.case("host-01", "pending")))
        self.assertEqual(code, 2)
        self.assertTrue(result["record_valid"])
        self.assertNotIn("splits", result)

    def test_all_passed_still_exits_zero(self) -> None:
        code, _ = self.run_main(self.record(self.case("exec-01")))
        self.assertEqual(code, 0)

    def test_rates_and_splits_are_totalled(self) -> None:
        code, result = self.run_main(self.record(
            self.case("t1", split="tuning", runs=3, hits=1),
            self.case("t2", split="tuning", runs=3, hits=3),
            self.case("s1", split="selection", runs=3, hits=2),
            self.case("f1", split="final", runs=3, hits=3),
        ))
        self.assertEqual(code, 0)
        self.assertEqual(result["splits"]["tuning"], {"cases": 2, "runs": 6, "hits": 4})
        self.assertEqual(list(result["splits"]), ["tuning", "selection", "final"])

    def test_hits_above_runs_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "hits"):
            check_evidence.validate(self.record(self.case("r1", runs=3, hits=4)), self.base)

    def test_rate_fields_must_come_together(self) -> None:
        for extra in ({"runs": 3}, {"hits": 1}):
            with self.assertRaises(ValueError):
                check_evidence.validate(self.record(self.case("r1", **extra)), self.base)

    def test_rate_fields_must_be_counts(self) -> None:
        for runs, hits in ((0, 0), (3.0, 1), (True, 1), ("3", 1), (3, -1)):
            with self.assertRaises(ValueError, msg=f"runs={runs!r} hits={hits!r}"):
                check_evidence.validate(self.record(self.case("r1", runs=runs, hits=hits)), self.base)

    def test_unknown_split_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "split"):
            check_evidence.validate(self.record(self.case("r1", split="holdout")), self.base)

    def test_work_after_final_rejected(self) -> None:
        record = self.record(self.case("f1", split="final"), self.case("t1", split="tuning"))
        code, result = self.run_main(record)
        self.assertEqual(code, 1)
        self.assertIn("after a final case", result["error"])

    def test_unsplit_cases_after_final_allowed(self) -> None:
        code, _ = self.run_main(self.record(self.case("f1", split="final"), self.case("exec-01")))
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
