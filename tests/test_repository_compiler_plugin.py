"""Checks for the Repository Compiler plugin (D-029).

The plugin bundles the compiler engine unchanged. These tests fail if that
copy drifts from the blob IDs recorded in scripts/ENGINE.md, if the two
manifests and the skill disagree on name or version, or if the helper
scripts stop working with the bundled engine on a small throwaway Git
repository. They check structure and mechanics, not the skill's behaviour.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
PLUGIN = REPO / "plugins/repository-compiler"
SKILL = PLUGIN / "skills/repository-compiler"
SCRIPTS = SKILL / "scripts"
HAS_GIT = shutil.which("git") is not None


def blob_id(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def run(*args, cwd=None, env=None, check=True):
    return subprocess.run([*args], cwd=cwd, env=env, capture_output=True, text=True, check=check)


class PackagingTest(unittest.TestCase):
    def test_engine_matches_recorded_blobs(self):
        table = dict(re.findall(r"\| `([\w.]+\.py)` \| `([0-9a-f]{40})` \|",
                                (SCRIPTS / "ENGINE.md").read_text(encoding="utf-8")))
        bundled = {p.name for p in (SCRIPTS / "compiler").glob("*.py")}
        self.assertEqual(set(table), bundled, "ENGINE.md must list every bundled engine file")
        for name, oid in table.items():
            self.assertEqual(blob_id(SCRIPTS / "compiler" / name), oid, f"{name} differs from the pinned engine")

    def test_names_and_versions_agree(self):
        fm = yaml.safe_load((SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1])
        codex = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        shared = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(fm["name"], "repository-compiler")
        self.assertEqual(codex["name"], shared["name"])
        self.assertEqual({codex["version"], shared["version"], fm["metadata"]["version"]}, {"0.1.0"})
        self.assertEqual(codex["interface"], shared["extensions"]["com.openai"]["interface"])
        self.assertIn(fm["metadata"]["engine"].split()[-1],
                      (SCRIPTS / "ENGINE.md").read_text(encoding="utf-8"))


@unittest.skipUnless(HAS_GIT, "git is not installed")
class ScriptsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.src = self.tmp / "src"
        self.src.mkdir()
        (self.src / "README.md").write_text("# Sample\n\nA tiny repository for tests.\n")
        (self.src / "notes").mkdir()
        (self.src / "notes" / "ideas.txt").write_text("plain text with no heading\n")
        (self.src / "tool.py").write_text("print('hi')\n")
        ident = ["-c", "user.email=test@example.invalid", "-c", "user.name=test"]
        run("git", "init", "-q", cwd=self.src)
        run("git", "add", "-A", cwd=self.src)
        run("git", *ident, "commit", "-qm", "start", cwd=self.src)
        self.env = dict(os.environ, PYTHONPATH=str(SCRIPTS))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_runtime_check(self):
        ok = run(sys.executable, str(SCRIPTS / "runtime_check.py"), str(self.src), check=False)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        self.assertIn("READY", ok.stdout)
        sub = run(sys.executable, str(SCRIPTS / "runtime_check.py"), str(self.src / "notes"), check=False)
        self.assertEqual(sub.returncode, 1)
        self.assertIn("repository root", sub.stdout)
        plain = self.tmp / "plain"
        plain.mkdir()
        bad = run(sys.executable, str(SCRIPTS / "runtime_check.py"), str(plain), check=False)
        self.assertEqual(bad.returncode, 1)

    def test_notes_round_trip(self):
        lib = self.tmp / "lib"
        run(sys.executable, "-m", "compiler", "compile", str(self.src), "-o", str(lib), env=self.env, cwd=self.tmp)
        notes = self.tmp / "notes.json"
        drafted = run(sys.executable, str(SCRIPTS / "notes.py"), "draft", str(lib), str(notes),
                      "--scope", "all")
        work = json.loads(drafted.stdout)
        self.assertGreater(work["records"], 0)
        blank = run(sys.executable, str(SCRIPTS / "notes.py"), "check", str(notes), str(lib), check=False)
        self.assertEqual(blank.returncode, 1, "blank notes must be refused")
        data = json.loads(notes.read_text())
        for note in data.values():
            note["summary"] = "Describes the sample repository used by the plugin tests."
            note["by"] = "test"
        notes.write_text(json.dumps(data))
        good = run(sys.executable, str(SCRIPTS / "notes.py"), "check", str(notes), str(lib), check=False)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        run(sys.executable, "-m", "compiler", "update", str(self.src), "-o", str(lib),
            "--enrichment", str(notes), env=self.env, cwd=self.tmp)
        records = {r["id"]: r for r in json.loads((lib / "registry.json").read_text())["resources"]}
        for rid in data:
            self.assertEqual(records[rid]["basis"], "enrichment")
        run(sys.executable, "-m", "compiler", "check", str(self.src), "-o", str(lib), env=self.env, cwd=self.tmp)
        first = next(iter(data))
        data[first]["fingerprint"] = "0" * 64
        notes.write_text(json.dumps(data))
        wrong = run(sys.executable, str(SCRIPTS / "notes.py"), "check", str(notes), str(lib), check=False)
        self.assertEqual(wrong.returncode, 1)
        self.assertIn("fingerprint", wrong.stdout)


if __name__ == "__main__":
    unittest.main()
