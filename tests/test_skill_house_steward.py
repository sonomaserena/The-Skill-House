"""Checks for the Skill House Steward entry point (institutional M4).

The Steward routes every request, so a stale path or a missing mode would
send the founder somewhere that isn't there. These tests keep the routing
honest and the Claude Code copy identical to the held skill.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills/skill-house-steward"
CLAUDE_COPY = REPO / ".claude/skills/skill-house-steward"
MODES = ["Discovery", "Investigation", "Creation", "Synthesis", "Evolution",
         "Evaluation", "Portfolio review", "Distribution"]
PATH_RE = re.compile(r"`((?:docs|skills|workshop|evaluations|registry|scripts|qualification|tests)/[^`\s]*)`")


def files(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


class StewardTest(unittest.TestCase):
    def test_claude_code_copy_is_identical(self) -> None:
        self.assertEqual(files(SKILL), files(CLAUDE_COPY),
                         "copy skills/skill-house-steward to .claude/skills/ after editing")

    def test_every_operating_mode_is_routed(self) -> None:
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        routing = (SKILL / "references/routing-map.md").read_text(encoding="utf-8")
        for mode in MODES:
            self.assertRegex(skill, rf"\| {mode} \|", f"{mode} missing from the mode table")
            self.assertIn(f"## {mode}", routing, f"{mode} missing from the routing map")

    def test_every_named_house_path_exists(self) -> None:
        for md in SKILL.rglob("*.md"):
            for path in PATH_RE.findall(md.read_text(encoding="utf-8")):
                if "<" in path:
                    continue
                self.assertTrue((REPO / path.rstrip("/")).exists(),
                                f"{md.relative_to(REPO)} names {path}, which doesn't exist")

    def test_founder_lines_are_stated(self) -> None:
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for needle in ("D-022", "D-018", "D-014", "QEP"):
            self.assertIn(needle, skill)


if __name__ == "__main__":
    unittest.main()
