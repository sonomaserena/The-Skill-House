"""Checks for the M2 pin of the canonical Adaptive Skill Creator.

The canonical core is private, so CI can't compare against it. These tests
keep the pin record sound and prove the comparison catches a changed, missing
or added file, using a synthetic checkout built from the pin itself.
"""
from __future__ import annotations

import copy
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import adaptive_pin  # noqa: E402


def fake_checkout(root: Path, pin: dict) -> dict:
    """Write a checkout whose core hashes match a rewritten copy of the pin."""
    pin = copy.deepcopy(pin)
    core = root / pin["canonical"]["path"]
    files = {}
    for rel in pin["canonical"]["files"]:
        data = f"synthetic {rel}\n".encode()
        (core / rel).parent.mkdir(parents=True, exist_ok=True)
        (core / rel).write_bytes(data)
        files[rel] = hashlib.sha256(data).hexdigest()
    pin["canonical"]["files"] = files
    return pin


class AdaptivePinTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pin = adaptive_pin.load()

    def test_pin_record_is_sound(self) -> None:
        self.assertEqual(adaptive_pin.lint(self.pin), [])

    def test_lint_catches_a_bad_record(self) -> None:
        bad = copy.deepcopy(self.pin)
        bad["canonical"]["commit"] = "main"
        bad["house_held"]["path"] = "skills/not-here"
        errors = adaptive_pin.lint(bad)
        self.assertTrue(any("commit" in e for e in errors))
        self.assertTrue(any("house_held" in e for e in errors))

    def test_matching_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            pin = fake_checkout(Path(tmp), self.pin)
            self.assertEqual(adaptive_pin.compare(pin, Path(tmp))["verdict"], "match")

    def test_changed_missing_and_added_files_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pin = fake_checkout(root, self.pin)
            core = root / pin["canonical"]["path"]
            (core / "SKILL.md").write_text("edited\n", encoding="utf-8")
            victim = sorted(r for r in pin["canonical"]["files"] if r != "SKILL.md")[0]
            (core / victim).unlink()
            (core / "references/new.md").parent.mkdir(parents=True, exist_ok=True)
            (core / "references/new.md").write_text("new\n", encoding="utf-8")
            report = adaptive_pin.compare(pin, root)
            self.assertEqual(report["verdict"], "differs")
            self.assertEqual(report["changed"], ["SKILL.md"])
            self.assertEqual(report["missing"], [victim])
            self.assertEqual(report["added"], ["references/new.md"])

    def test_wrong_folder_is_not_found(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(adaptive_pin.compare(self.pin, Path(tmp))["verdict"], "not-found")

    def test_house_held_entry_matches_registry(self) -> None:
        import json
        inventory = json.loads((REPO / "registry/inventory.json").read_text(encoding="utf-8"))
        by_id = {e["id"]: e for e in inventory["entries"]}
        held = self.pin["house_held"]
        self.assertEqual(by_id[held["id"]]["path"], held["path"])


if __name__ == "__main__":
    unittest.main()
