"""Packaging checks that keep Intent Refinery's two editions one method.

The Claude edition lives at skills/intent-refinery. The ChatGPT edition at
plugins/intent-refinery carries a copy of the same skill plus host metadata
(D-023). These tests catch the copies drifting apart, versions disagreeing,
and metadata breaking the documented openai.yaml limits. They check
structure only, not behaviour.
"""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
CLAUDE = REPO / "skills/intent-refinery"
PLUGIN = REPO / "plugins/intent-refinery"
PLUGIN_SKILL = PLUGIN / "skills/intent-refinery"
HOST_ONLY = {"agents/openai.yaml"}
COMMANDS = ["/constrain", "/constrain-light", "/constrain-audit",
            "/constrain-from-example", "/loosen"]


def files(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes()
            for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return yaml.safe_load(text.split("---", 2)[1])


class EditionsTest(unittest.TestCase):
    def test_method_files_are_identical(self):
        claude, plugin = files(CLAUDE), files(PLUGIN_SKILL)
        self.assertEqual(set(plugin) - HOST_ONLY, set(claude),
                         "the editions hold different method files")
        for rel, data in claude.items():
            self.assertEqual(data, plugin[rel], f"{rel} differs between the editions")

    def test_versions_agree(self):
        version = frontmatter(CLAUDE / "SKILL.md")["metadata"]["version"]
        for manifest in ("plugin.json", ".codex-plugin/plugin.json"):
            data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
            self.assertEqual(data["version"], version, manifest)
            self.assertEqual(data["name"], "intent-refinery", manifest)
        inventory = json.loads((REPO / "registry/inventory.json").read_text(encoding="utf-8"))
        by_id = {e["id"]: e for e in inventory["entries"]}
        for ident in ("intent-refinery", "intent-refinery-chatgpt"):
            self.assertEqual(by_id[ident]["version"], version, ident)

    def test_every_command_is_registered(self):
        description = frontmatter(CLAUDE / "SKILL.md")["description"]
        found = re.findall(r"/constrain(?:-[a-z-]+)?|/loosen", description)
        self.assertEqual(sorted(set(found)), sorted(COMMANDS))
        for manifest in ("plugin.json", ".codex-plugin/plugin.json"):
            data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
            interface = data.get("interface") or data["extensions"]["com.openai"]["interface"]
            for command in COMMANDS:
                self.assertIn(command + " ", interface["longDescription"] + " ", manifest)

    def test_openai_yaml_limits(self):
        meta = yaml.safe_load((PLUGIN_SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))
        interface = meta["interface"]
        self.assertTrue(25 <= len(interface["short_description"]) <= 64)
        self.assertIn("$intent-refinery", interface["default_prompt"])

    def test_manifest_assets_exist(self):
        for manifest in ("plugin.json", ".codex-plugin/plugin.json"):
            data = json.loads((PLUGIN / manifest).read_text(encoding="utf-8"))
            interface = data.get("interface") or data["extensions"]["com.openai"]["interface"]
            for key in ("logo", "composerIcon"):
                self.assertTrue((PLUGIN / interface[key]).is_file(), f"{manifest} {key}")
        codex = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertTrue((PLUGIN / codex["skills"]).is_dir())


if __name__ == "__main__":
    unittest.main()
