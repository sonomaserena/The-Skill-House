"""Checks for the Character Naming Game house edition (M6 assignment B).

The founder approved the routine's wording in ChatGPT, and the house edition
only adds to it. These tests fail if a revision drops one of her rules or the
version stops agreeing with the inventory.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills/character-naming-game/SKILL.md"

# Rules the founder approved in the collected edition, kept word for word.
KEPT = [
    "## 1. Start with favorites",
    "## 2. Find the patterns",
    "## 3. Suggest, rate and refine",
    "Suggest **given names only** unless the writer explicitly asks for another part.",
    "Give **10 fresh options total** per round",
    "Before sending, remove any unrequested surname",
    "Never invent votes or run several rounds without feedback.",
    "A rejection of one name alone cannot rule out a whole sound.",
    "Plan for up to five rounds by default.",
    "Leave the final choice to the writer and keep suggestions out of story records.",
]


class CharacterNamingGameTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = SKILL.read_text(encoding="utf-8")
        self.meta = yaml.safe_load(self.text.split("---", 2)[1])

    def test_founder_rules_are_kept(self) -> None:
        for line in KEPT:
            self.assertIn(line, self.text)

    def test_handoffs_name_the_neighbouring_skills(self) -> None:
        self.assertIn("## When the game isn't the job", self.text)
        self.assertIn("Linguistics & Onomastics Expert", self.text)
        self.assertIn("The Naming Room", self.text)

    def test_version_agrees_with_inventory(self) -> None:
        data = json.loads((REPO / "registry/inventory.json").read_text(encoding="utf-8"))
        entry = next(e for e in data["entries"] if e["id"] == "character-naming-game")
        self.assertEqual(self.meta["metadata"]["version"], entry["version"])
        self.assertEqual(self.meta["name"], "character-naming-game")

    def test_stays_light(self) -> None:
        self.assertLess(len(self.text.splitlines()), 80)


if __name__ == "__main__":
    unittest.main()
