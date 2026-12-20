"""Focused tests for the house validator, pinner and agent generator.

Each test builds a small throwaway house in a temporary folder, points the
scripts at it, and checks that a specific problem is caught or allowed.
"""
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

import pin  # noqa: E402
import sync_agents  # noqa: E402
import validate  # noqa: E402

SKILL = """---
name: demo-skill
description: Demonstrates the validator. Use in tests only.
---

# Demo

See [the reference](references/notes.md).
"""


class HouseTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        for rel in validate.REQUIRED_ROOT_FILES:
            src = REPO / rel
            dst = self.tmp / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if rel.endswith(".md"):
                dst.write_text("# Stub\n", encoding="utf-8")
            else:
                shutil.copy(src, dst)
        (self.tmp / "workshop/research-register.json").write_text(
            json.dumps({"schema_version": 1, "updated": "2026-12-13", "candidates": []}))
        skill = self.tmp / "skills/demo-skill"
        (skill / "references").mkdir(parents=True)
        (skill / "SKILL.md").write_text(SKILL, encoding="utf-8")
        (skill / "references/notes.md").write_text("Notes.\n", encoding="utf-8")
        self.write_inventory([self.entry()])
        shutil.copytree(REPO / "agents", self.tmp / "agents")
        (self.tmp / "evaluations").mkdir()
        self.patch_root(self.tmp)
        self.quiet(pin.main, ["demo-skill"])
        self.quiet(sync_agents.main, [])

    def tearDown(self) -> None:
        self.patch_root(REPO)
        shutil.rmtree(self.tmp)

    def patch_root(self, root: Path) -> None:
        validate.ROOT = pin.ROOT = sync_agents.ROOT = root
        sync_agents.SOURCE = root / "agents"
        sync_agents.TARGET = root / ".claude" / "agents"

    @staticmethod
    def quiet(fn, *args):
        with redirect_stdout(io.StringIO()):
            return fn(*args)

    def entry(self, **changes) -> dict:
        base = {
            "id": "demo-skill", "name": "Demo", "kind": "skill", "status": "collected",
            "owner": "founder", "summary": "A test skill.", "path": "skills/demo-skill",
            "version": None, "license": "test",
            "source": {"kind": "upload", "locator": "test", "retrieved": "2026-12-13",
                       "evidence": "verified"},
            "deployments": [], "files": {},
        }
        base.update(changes)
        return base

    def write_inventory(self, entries: list[dict]) -> None:
        (self.tmp / "registry/inventory.json").write_text(json.dumps(
            {"schema_version": 1, "updated": "2026-12-13", "entries": entries}, indent=2))

    def inventory(self) -> dict:
        return json.loads((self.tmp / "registry/inventory.json").read_text())

    def run_validator(self, *args) -> tuple[int, str]:
        out = io.StringIO()
        with redirect_stdout(out):
            code = validate.main(list(args))
        return code, out.getvalue()

    # --- the clean case -------------------------------------------------

    def test_clean_house_passes(self):
        code, out = self.run_validator()
        self.assertEqual(code, 0, out)

    # --- pinning ---------------------------------------------------------

    def test_edited_file_is_caught(self):
        (self.tmp / "skills/demo-skill/references/notes.md").write_text("Changed.\n")
        code, out = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("changed since it was pinned", out)

    def test_new_unpinned_file_is_caught(self):
        (self.tmp / "skills/demo-skill/extra.txt").write_text("x")
        code, out = self.run_validator()
        self.assertIn("unpinned file present", out)

    def test_repin_accepts_a_recorded_change(self):
        (self.tmp / "skills/demo-skill/references/notes.md").write_text("Changed.\n")
        self.quiet(pin.main, ["demo-skill"])
        self.assertEqual(self.run_validator()[0], 0)

    # --- the Agent Skills frontmatter rules ------------------------------

    def set_frontmatter(self, name: str, description: str) -> None:
        text = SKILL.replace("name: demo-skill", f"name: {name}").replace(
            "description: Demonstrates the validator. Use in tests only.",
            f"description: {description}")
        (self.tmp / "skills/demo-skill/SKILL.md").write_text(text)
        self.quiet(pin.main, ["demo-skill"])

    def test_name_must_match_folder(self):
        self.set_frontmatter("other-skill", "Fine.")
        self.assertIn("does not match folder", self.run_validator()[1])

    def test_name_rejects_consecutive_hyphens(self):
        self.set_frontmatter("demo--skill", "Fine.")
        self.assertIn("naming rule", self.run_validator()[1])

    def test_description_length_limit(self):
        self.set_frontmatter("demo-skill", "x" * 1025)
        self.assertIn("max 1024", self.run_validator()[1])

    # --- registry coverage and status ------------------------------------

    def test_unregistered_skill_folder_is_caught(self):
        orphan = self.tmp / "skills/orphan"
        orphan.mkdir()
        (orphan / "SKILL.md").write_text("---\nname: orphan\ndescription: x\n---\n")
        self.assertIn("skills/orphan has no registry entry", self.run_validator()[1])

    def test_unknown_dependency_is_caught(self):
        data = self.inventory()
        data["entries"][0]["depends_on"] = ["missing-skill"]
        self.write_inventory(data["entries"])
        self.assertIn("unknown id missing-skill", self.run_validator()[1])

    def test_long_skill_is_advisory_when_collected_but_error_when_approved(self):
        body = SKILL + "\n".join(f"line {i}" for i in range(600)) + "\n"
        (self.tmp / "skills/demo-skill/SKILL.md").write_text(body)
        self.quiet(pin.main, ["demo-skill"])
        code, out = self.run_validator()
        self.assertEqual(code, 0, out)
        self.assertIn("advisory: demo-skill: SKILL.md is", out)
        data = self.inventory()
        data["entries"][0]["status"] = "approved"
        self.write_inventory(data["entries"])
        code, out = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("ERROR: demo-skill: SKILL.md is", out)

    def test_broken_link_in_approved_skill_is_an_error(self):
        (self.tmp / "skills/demo-skill/references/notes.md").unlink()
        self.quiet(pin.main, ["demo-skill"])
        data = self.inventory()
        data["entries"][0]["status"] = "approved"
        self.write_inventory(data["entries"])
        self.assertIn("broken link", self.run_validator()[1])

    def test_broken_link_in_test_fixture_stays_advisory_when_approved(self):
        fixtures = self.tmp / "skills/demo-skill/tests"
        fixtures.mkdir(parents=True, exist_ok=True)
        (fixtures / "bad.md").write_text("# Bad\n\n![x](missing.png)\n")
        self.quiet(pin.main, ["demo-skill"])
        data = self.inventory()
        data["entries"][0]["status"] = "approved"
        self.write_inventory(data["entries"])
        code, out = self.run_validator()
        self.assertEqual(code, 0, out)
        self.assertIn("advisory: demo-skill: broken link 'missing.png'", out)

    def test_schema_rejects_unknown_status(self):
        data = self.inventory()
        data["entries"][0]["status"] = "finished"
        self.write_inventory(data["entries"])
        code, out = self.run_validator()
        self.assertEqual(code, 1)
        self.assertIn("inventory: entries/0/status", out)

    # --- whole plugins ----------------------------------------------------

    def add_plugin(self, contains=("inner-skill",)) -> None:
        plugin = self.tmp / "plugins/demo-plugin"
        (plugin / "skills/inner-skill").mkdir(parents=True)
        (plugin / "plugin.json").write_text('{"name": "demo-plugin"}')
        (plugin / "skills/inner-skill/SKILL.md").write_text(
            "---\nname: inner-skill\ndescription: Inside a plugin.\n---\n\n# Inner\n")
        data = self.inventory()
        data["entries"].append(self.entry(
            id="demo-plugin", kind="plugin", path="plugins/demo-plugin", contains=list(contains)))
        self.write_inventory(data["entries"])
        self.quiet(pin.main, ["demo-plugin"])

    def test_clean_plugin_passes(self):
        self.add_plugin()
        code, out = self.run_validator()
        self.assertEqual(code, 0, out)

    def test_plugin_contents_must_match_contains(self):
        self.add_plugin(contains=("other-skill",))
        self.assertIn("'contains' lists", self.run_validator()[1])

    def test_skill_inside_plugin_gets_frontmatter_rules(self):
        self.add_plugin()
        skill = self.tmp / "plugins/demo-plugin/skills/inner-skill/SKILL.md"
        skill.write_text(skill.read_text().replace("name: inner-skill", "name: Inner_Skill"))
        self.quiet(pin.main, ["demo-plugin"])
        self.assertIn("demo-plugin/inner-skill: name 'Inner_Skill'", self.run_validator()[1])

    def test_plugin_kind_must_live_in_plugins(self):
        data = self.inventory()
        data["entries"][0]["kind"] = "plugin"
        self.write_inventory(data["entries"])
        self.assertIn("does not belong in skills/demo-skill", self.run_validator()[1])

    def test_unregistered_plugin_folder_is_caught(self):
        (self.tmp / "plugins/stray").mkdir(parents=True)
        self.assertIn("plugins/stray has no registry entry", self.run_validator()[1])

    # --- secrets and agents ------------------------------------------------

    def test_credential_pattern_is_caught(self):
        fake = "gh" + "p_" + "A" * 36
        (self.tmp / "docs/notes.txt").write_text(f"token = {fake}\n")
        self.assertIn("possible credential", self.run_validator()[1])

    def test_stale_generated_agent_is_caught(self):
        target = self.tmp / ".claude/agents/skill-house-librarian.md"
        target.write_text(target.read_text() + "hand edit\n")
        self.assertIn("missing or stale", self.run_validator()[1])

    def test_generated_agent_maps_capabilities_to_claude_tools(self):
        text = (self.tmp / ".claude/agents/skill-house-anatomist.md").read_text()
        self.assertIn("name: skill-house-anatomist", text)
        self.assertIn("tools: Read, Grep, Glob, Bash, WebFetch, WebSearch, Write, Edit", text)


if __name__ == "__main__":
    unittest.main()
