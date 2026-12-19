"""Tests for the institutional learning collection and its retrieval script."""
from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import lessons  # noqa: E402


def lesson(ident: str, **extra) -> dict:
    record = {
        "id": ident,
        "title": f"Lesson {ident}",
        "kind": "practice",
        "lesson": "Size the output cap for thinking plus the longest answer.",
        "applies_to": ["evaluation"],
        "evidence": [{"path": "AGENTS.md"}],
        "how_known": "observed",
        "limits": "Synthetic.",
        "status": "active",
        "recorded": "2026-12-19",
    }
    record.update(extra)
    return record


class CollectionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "docs/learning").mkdir(parents=True)
        shutil.copy(REPO / lessons.SCHEMA, self.tmp / lessons.SCHEMA)
        (self.tmp / "AGENTS.md").write_text("# Stub\n", encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def write(self, *records: dict) -> None:
        data = {"schema_version": 1, "updated": "2026-12-19", "lessons": list(records)}
        (self.tmp / lessons.LESSONS).write_text(json.dumps(data), encoding="utf-8")

    def test_real_collection_is_sound(self) -> None:
        self.assertEqual(lessons.check(REPO), [])

    def test_sound_synthetic_collection(self) -> None:
        self.write(lesson("L-001"))
        self.assertEqual(lessons.check(self.tmp), [])

    def test_missing_evidence_is_caught(self) -> None:
        self.write(lesson("L-001", evidence=[{"path": "nowhere.md"}]))
        self.assertTrue(any("missing evidence" in p for p in lessons.check(self.tmp)))

    def test_duplicate_id_is_caught(self) -> None:
        self.write(lesson("L-001"), lesson("L-001"))
        self.assertTrue(any("duplicate" in p for p in lessons.check(self.tmp)))

    def test_superseded_needs_known_successor(self) -> None:
        self.write(lesson("L-001", status="superseded"))
        self.assertTrue(any("names no successor" in p for p in lessons.check(self.tmp)))
        self.write(lesson("L-001", status="superseded", superseded_by="L-009"))
        self.assertTrue(any("unknown L-009" in p for p in lessons.check(self.tmp)))

    def test_active_lesson_cannot_name_successor(self) -> None:
        self.write(lesson("L-001", superseded_by="L-002"), lesson("L-002"))
        self.assertTrue(any("names a successor" in p for p in lessons.check(self.tmp)))

    def test_retired_needs_reason(self) -> None:
        self.write(lesson("L-001", status="retired"))
        self.assertTrue(any("without a reason" in p for p in lessons.check(self.tmp)))

    def test_supersession_loop_is_caught(self) -> None:
        self.write(lesson("L-001", status="superseded", superseded_by="L-002"),
                   lesson("L-002", status="superseded", superseded_by="L-001"))
        self.assertTrue(any("loop" in p for p in lessons.check(self.tmp)))

    def test_schema_rejects_unknown_kind(self) -> None:
        self.write(lesson("L-001", kind="rumour"))
        self.assertTrue(lessons.check(self.tmp))


class RetrievalTest(unittest.TestCase):
    def data(self, *records: dict) -> dict:
        return {"schema_version": 1, "updated": "2026-12-19", "lessons": list(records)}

    def test_correction_wins(self) -> None:
        old = lesson("L-001", status="superseded", superseded_by="L-002",
                     lesson="Use a 4096 token cap for creator packages.")
        new = lesson("L-002", lesson="Use a 16384 token cap; the old one was too small.")
        results = lessons.find(["4096", "cap"], self.data(old, new))
        self.assertEqual([r["id"] for _, r in results], ["L-002"])

    def test_retired_hidden_unless_all(self) -> None:
        gone = lesson("L-001", status="retired", retired_because="Tool removed.")
        self.assertEqual(lessons.find(["cap"], self.data(gone)), [])
        self.assertEqual(len(lessons.find(["cap"], self.data(gone), include_all=True)), 1)

    def test_applies_to_filter(self) -> None:
        a = lesson("L-001", applies_to=["budget"])
        b = lesson("L-002", applies_to=["evaluation"])
        results = lessons.find(["cap"], self.data(a, b), applies_to="budget")
        self.assertEqual([r["id"] for _, r in results], ["L-001"])

    def test_ranking_prefers_more_shared_words(self) -> None:
        a = lesson("L-001", lesson="Shallow clones break two tests.")
        b = lesson("L-002", lesson="Shallow clones break history tests in CI checkouts.")
        results = lessons.find(["shallow", "history", "ci"], self.data(a, b))
        self.assertEqual(results[0][1]["id"], "L-002")

    def test_real_collection_answers_a_task(self) -> None:
        """A fresh session planning an agent batch should be pointed at D-022's lesson."""
        data = lessons.load(REPO)
        top = [r["id"] for _, r in lessons.find(["agent", "batch", "estimate"], data)[:3]]
        self.assertIn("L-001", top)

    def test_cli_find_and_check(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            code = lessons.main(["find", "shallow", "clone"])
        self.assertEqual(code, 0)
        self.assertIn("L-003", out.getvalue())
        out = io.StringIO()
        with redirect_stdout(out):
            code = lessons.main(["check"])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
