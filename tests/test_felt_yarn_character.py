"""felt-yarn-character lives in two places: here, and in where-stars-hatch, where it runs (L-009).

Set WHERE_STARS_HATCH to a checkout of the game (or keep one beside this repository) to compare every file.
Without one, only the rules Serena set are checked.
"""
import os
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/felt-yarn-character"
GAME = Path(os.environ.get("WHERE_STARS_HATCH", ROOT.parent / "where-stars-hatch"))


class FeltYarnCharacter(unittest.TestCase):
    def test_the_founders_two_rules_are_in_the_skill(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("The surface numbers are locked", text)
        self.assertIn("Never reshape hair", text)

    def test_the_locked_yarn_numbers(self):
        module = (SKILL / "scripts/felt-yarn.js").read_text(encoding="utf-8")
        self.assertRegex(module, re.escape("YARN = freeze({ bumpiness: 0.68, aoIntensity: 0.7, sheenGloss: 0.43 })"))
        self.assertRegex(module, re.escape("FELT = freeze({ bumpiness: 1.8, aoIntensity: 1.5, sheenGloss: 0.35 })"))

    @unittest.skipUnless((GAME / "asset-foundry/felt-yarn-character").is_dir(), "no game checkout to compare with")
    def test_same_as_the_game_repository(self):
        theirs = GAME / "asset-foundry/felt-yarn-character"
        listed = subprocess.run(["git", "ls-files"], cwd=theirs, capture_output=True, text=True, check=True).stdout.split("\n")
        listed = {name for name in listed if name}
        mine = {str(p.relative_to(SKILL)) for p in SKILL.rglob("*") if p.is_file() and "__pycache__" not in p.parts and "node_modules" not in p.parts}
        self.assertEqual(mine, listed)
        for name in sorted(listed):
            self.assertEqual((SKILL / name).read_bytes(), (theirs / name).read_bytes(), name)


if __name__ == "__main__":
    unittest.main()
