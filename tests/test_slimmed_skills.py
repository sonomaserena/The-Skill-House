"""Guards for the three skills slimmed on 2026-12-20.

Each skill's SKILL.md moved its bulk into a reference file word for word, so
the instructions that load on every use stay short. These tests fail if a
moved copy drifts from what it stands for, or if a SKILL.md stops pointing at
the file that now holds the material (lesson L-009).
"""
from __future__ import annotations

import hashlib
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
CEILING = 500  # lines; the Agent Skills specification's recommendation

# SHA-256 of the protected section ("## Protected templates, verbatim" to the
# end of the file), as moved out of SKILL.md. The text is the founder's and
# must never be remade, trimmed or reordered.
PROTECTED_SHA256 = "11df1c06574b6eec8ff2d92d7b937f862c0a411d5ce86125f579f106f21e40ab"


def read(rel: str) -> str:
    return (SKILLS / rel).read_text(encoding="utf-8")


class CleanMarkdownBackup(unittest.TestCase):
    def test_backup_source_matches_script(self):
        ref = read("clean-markdown/references/validate_md.md")
        match = re.search(r"^# BEGIN validate_md\.py\n(.*?)^# END validate_md\.py$",
                          ref, re.S | re.M)
        self.assertIsNotNone(match, "backup markers missing")
        script = read("clean-markdown/scripts/validate_md.py")
        self.assertEqual(match.group(1), script,
                         "references/validate_md.md has drifted from scripts/validate_md.py")

    def test_skill_points_at_backup(self):
        skill = read("clean-markdown/SKILL.md")
        self.assertIn("references/validate_md.md", skill)
        self.assertIsNone(re.search(r"^# BEGIN validate_md\.py$", skill, re.M),
                          "the full script is back inside SKILL.md")


class LinguisticsReferences(unittest.TestCase):
    def test_skill_points_at_moved_files(self):
        skill = read("linguistics-onomastics-expert/SKILL.md")
        for name in ("tools.md", "sources.md"):
            self.assertIn(f"references/{name}", skill)
            self.assertTrue((SKILLS / "linguistics-onomastics-expert/references" / name).is_file())
        for script in ("ling_lookup.py", "name_audit.py", "cast_check.py", "phonology_gen.py"):
            self.assertIn(script, skill)
            self.assertIn(script, read("linguistics-onomastics-expert/references/tools.md"))

    def test_credits_stay_in_skill(self):
        # MIT attribution stays in the file every host loads.
        self.assertIn("## Adapted skills and credits", read("linguistics-onomastics-expert/SKILL.md"))


class NovelTemplatesProtected(unittest.TestCase):
    def test_protected_section_unchanged(self):
        ref = read("novel-building-templates/references/protected-templates.md")
        start = ref.index("## Protected templates, verbatim\n")
        digest = hashlib.sha256(ref[start:].encode("utf-8")).hexdigest()
        self.assertEqual(digest, PROTECTED_SHA256, "a protected template was altered")

    def test_skill_points_at_protected_file(self):
        skill = read("novel-building-templates/SKILL.md")
        self.assertIn("references/protected-templates.md", skill)
        self.assertNotIn("## Protected templates, verbatim", skill)


class UnderCeiling(unittest.TestCase):
    def test_slimmed_skills_stay_short(self):
        for name in ("clean-markdown", "linguistics-onomastics-expert", "novel-building-templates"):
            lines = read(f"{name}/SKILL.md").count("\n")
            self.assertLess(lines, CEILING, f"{name}/SKILL.md is {lines} lines")


if __name__ == "__main__":
    unittest.main()
