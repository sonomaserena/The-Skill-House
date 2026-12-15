"""Frozen M5 checks: canonical preservation and deterministic target builds."""
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from scripts.asc import compiler as m
from scripts.asc import construction as c


REFERENCE = b"# Notes\n\nKeep the source's uncertainty explicit.\n"
BLOCK = "## Editorial method\n\nKeep the rain in the sentence.\n\nDo not change the narrator's chosen words."


def fixture():
    source = {"locator": "synthetic:editorial-reference", "revision": "fixture-1",
              "git_blob_sha": hashlib.sha1(b"blob " + str(len(REFERENCE)).encode() + b"\0" + REFERENCE).hexdigest(),
              "sha256": c.digest(REFERENCE), "evidence": "verified"}
    ir = {
        "schema_version": 1, "kind": "skill_ir", "artifact_id": "editorial-fixture",
        "skill_name": "editorial-fixture", "version": "0.1.0", "purpose": "Edit recurring editorial notes.",
        "intervention": "create", "mode": "library",
        "triggers": ["Edit recurring notes"], "exclusions": ["Write an unrelated essay"],
        "inputs": ["source text"], "outputs": ["revised text"],
        "behaviors": [{"id": "B1", "rule": BLOCK, "source_refs": [],
                       "protected": True, "acceptance_ids": ["P1"]}],
        "constraints": [{"id": "C" + str(i), "class": cls, "scope": "source text",
                         "rule": "Keep rule " + str(i), "reason": "Preserve authored intent",
                         "authority": "owner", "exceptions": ["Only when the owner permits"],
                         "acceptance_ids": ["P1"]}
                        for i, cls in enumerate(("invariant", "bounded", "preference", "delegated", "experimental"))],
        "fidelity": {"intended_effect": "Quiet intensity", "register": "Literary",
                     "protected_meaning": ["rain remains"], "canon": ["The narrator is a gardener"],
                     "deliberate_language": ["weak roots"], "structural_patterns": ["short paragraphs"],
                     "permitted_transformations": ["punctuation"], "delegated_invention": ["one metaphor"],
                     "counterexamples": ["Do not add a new event"], "uncertainties": ["Rhythm varies"],
                     "acceptance_ids": ["P1"]},
        "resources": [{"path": "references/notes.md", "role": "Editorial evidence",
                       "load_when": "uncertainty needs checking", "sha256": c.digest(REFERENCE),
                       "source_ref": source, "license": "first-party"}],
        "capabilities": [{"id": "F1", "dependency": "portable-instructions", "permission_class": "none",
                          "mandatory": True, "fallback": "Stop if instructions are absent."}],
        "acceptance": ["P1"], "provenance": [source],
        "targets": [{"name": name, "adapter_version": m.VERSION, "compatibility": "unverified",
                     "feature_loss": []} for name in m.PROFILES],
        "release_ref": "previous-fixture-release",
    }
    cfg = {"description": "Edit recurring editorial notes while preserving deliberate language.",
           "interface": {"display_name": "Editorial Fixture", "short_description": "Preserve authored editorial meaning"},
           "frontmatter": {}, "dependencies": {"python": {}, "executables": {}},
           "notice_paths": {"references/notes.md": []}}
    return m.migrate(ir, cfg)


class CompilerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.resources = self.root / "sources"
        self.resources.mkdir()
        (self.resources / "references").mkdir()
        (self.resources / "references/notes.md").write_bytes(REFERENCE)
        self.ir = fixture()

    def compile(self, target="generic", name="build", ir=None):
        out = self.root / name
        report = m.compile_target(self.ir if ir is None else ir, target, self.resources, out)
        return out, report

    def test_migration_lossless(self):
        split = m.split(self.ir)
        self.assertEqual(m.migrate(split["contract"], split["packaging"]), self.ir)
        for key in m.CONFIG:
            cfg = copy.deepcopy(split["packaging"])
            del cfg[key]
            with self.assertRaises(ValueError):
                m.migrate(split["contract"], cfg)
        self.assertEqual(split["contract"]["release_ref"], "previous-fixture-release")

    def test_schema_version_and_unknown_field(self):
        for key, value in (("schema_version", 3), ("schema_version", True), ("surprise", 1)):
            ir = copy.deepcopy(self.ir)
            ir[key] = value
            with self.assertRaises(ValueError):
                m.validate_ir(ir)
        ir = copy.deepcopy(self.ir)
        ir["contract"]["schema_version"] = 2
        with self.assertRaises(ValueError):
            m.validate_ir(ir)

    def test_duplicate_id_and_dangling_acceptance(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["constraints"][0]["id"] = "B1"
        with self.assertRaises(ValueError):
            m.validate_ir(ir)
        ir = copy.deepcopy(self.ir)
        ir["contract"]["behaviors"][0]["acceptance_ids"] = ["missing"]
        with self.assertRaises(ValueError):
            m.validate_ir(ir)

    def test_duplicate_targets_and_paths(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["targets"].append(ir["contract"]["targets"][0])
        with self.assertRaises(ValueError):
            m.validate_ir(ir)
        ir = copy.deepcopy(self.ir)
        r = copy.deepcopy(ir["contract"]["resources"][0])
        r["path"] = "references/NOTES.md"
        ir["contract"]["resources"].append(r)
        ir["packaging"]["notice_paths"][r["path"]] = []
        with self.assertRaises(ValueError):
            m.validate_ir(ir)

    def test_unresolved_provenance(self):
        for key, value in (("evidence", "reported"), ("sha256", "0" * 64)):
            ir = copy.deepcopy(self.ir)
            ir["contract"]["resources"][0]["source_ref"][key] = value
            with self.assertRaises(ValueError):
                m.validate_ir(ir)

    def test_three_targets_reproducible_with_protected_bytes(self):
        bodies, hashes = [], {}
        for target in m.PROFILES:
            first, r = self.compile(target, target + "-1")
            second, s = self.compile(target, target + "-2")
            self.assertEqual(r, s)
            self.assertEqual((first / r["archive"]).read_bytes(), (second / s["archive"]).read_bytes())
            self.assertEqual(m.verify(self.ir, target, self.resources, first), r)
            self.assertEqual(m.round_trip(self.ir, target, self.resources, first), self.ir)
            path = first / "workspace/editorial-fixture"
            body = (path / "SKILL.md").read_text()
            bodies.append(body)
            self.assertIn(BLOCK, body)
            self.assertIn("weak roots", body)
            self.assertIn("Load when: uncertainty needs checking", body)
            for cls in ("invariant", "bounded", "preference", "delegated", "experimental"):
                self.assertIn("(" + cls + ")", body)
            self.assertEqual((path / "references/notes.md").read_bytes(), REFERENCE)
            self.assertEqual((path / "agents/openai.yaml").exists(), target == "codex")
            self.assertNotEqual(r["canonical_sha256"], r["content_hash"])
            self.assertEqual(r["native_verification"], "unverified")
            self.assertEqual(r["parent_release"], "previous-fixture-release")
            self.assertEqual(r["status"], "supported" if target == "codex" else "degraded")
            with zipfile.ZipFile(first / r["archive"]) as z:
                self.assertNotIn("canonical.json", z.namelist())
                self.assertNotIn("compiler-report.json", z.namelist())
            hashes[target] = {k: r[k] for k in ("canonical_sha256", "content_hash", "archive_sha256", "status")}
        self.assertEqual(len(set(bodies)), 1)
        self.assertNotEqual(hashes["codex"]["archive_sha256"], hashes["generic"]["archive_sha256"])
        print("ASC_M5_OBSERVED " + json.dumps(hashes, sort_keys=True), flush=True)

    def test_minimal_portable(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["resources"] = []
        ir["contract"]["constraints"] = []
        ir["contract"]["targets"] = [ir["contract"]["targets"][0]]
        ir["packaging"]["notice_paths"] = {}
        ir["packaging"]["interface"] = None
        out, r = self.compile(ir=ir)
        self.assertEqual(r["status"], "supported")
        self.assertEqual(m.verify(ir, "generic", self.resources, out), r)

    def test_mandatory_unknown_blocks_without_package(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["capabilities"][0]["dependency"] = "unavailable-runtime"
        out, r = self.compile(ir=ir)
        self.assertEqual(r["status"], "blocked")
        self.assertEqual(r["mandatory_blocks"][0]["id"], "F1")
        self.assertIsNone(r["archive"])
        self.assertEqual(set(p.name for p in out.iterdir()), {"canonical.json", "compiler-report.json"})
        self.assertEqual(m.verify(ir, "generic", self.resources, out), r)
        self.assertEqual(m.adapter_result("generic", "build", r)["status"], "blocked")

    def test_optional_loss_fallback(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["capabilities"].append({"id": "F2", "dependency": "unknown-tool",
            "permission_class": "external-write", "mandatory": False, "fallback": "Ask for a local file instead."})
        out, r = self.compile("codex", ir=ir)
        self.assertEqual(r["status"], "degraded")
        self.assertEqual(r["feature_losses"][0]["fallback"], "Ask for a local file instead.")
        self.assertIn("Ask for a local file instead.", (out / "workspace/editorial-fixture/SKILL.md").read_text())
        ir["contract"]["capabilities"][-1]["fallback"] = "none"
        with self.assertRaises(ValueError):
            m.validate_ir(ir)

    def test_declared_losses_and_blocked_targets(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["targets"][0]["compatibility"] = "blocked"
        self.assertEqual(m.assess(ir, "generic")["status"], "blocked")
        self.assertEqual(m.assess(ir, "missing")["status"], "blocked")
        ir["contract"]["targets"][0]["compatibility"] = "degraded"
        self.assertEqual(m.assess(ir, "generic")["status"], "blocked")
        ir["contract"]["targets"][0]["feature_loss"] = ["Owner-declared difference"]
        self.assertEqual(m.assess(ir, "generic")["feature_losses"][0]["reason"], "Owner-declared difference")

    def test_required_interface_and_permission_boundary(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["capabilities"][0]["dependency"] = "codex-interface"
        self.assertEqual(m.assess(ir, "generic")["status"], "blocked")
        self.assertEqual(m.assess(ir, "codex")["status"], "supported")
        ir["contract"]["capabilities"][0]["permission_class"] = "external-write"
        self.assertEqual(m.assess(ir, "codex")["status"], "blocked")
        ir["packaging"]["interface"] = None
        self.assertEqual(m.assess(ir, "codex")["status"], "blocked")

    def test_tamper_all_target_artifacts(self):
        for i, rel in enumerate(("canonical.json", "compiler-report.json", "workspace/candidate-manifest.json",
                                 "workspace/editorial-fixture/SKILL.md",
                                 "workspace/editorial-fixture/references/notes.md",
                                 "workspace/editorial-fixture/agents/openai.yaml", "editorial-fixture.zip")):
            out, _ = self.compile("codex", "alter-" + str(i))
            path = out / rel
            path.write_bytes(path.read_bytes() + b"\nchanged")
            with self.assertRaises((ValueError, OSError, zipfile.BadZipFile)):
                m.verify(self.ir, "codex", self.resources, out)

    def test_archive_exact_bytes_not_just_members(self):
        out, report = self.compile()
        archive = out / report["archive"]
        with zipfile.ZipFile(archive, "a") as z:
            z.comment = b"different ZIP bytes"
        with self.assertRaises(ValueError):
            m.verify(self.ir, "generic", self.resources, out)

    def test_wrong_resource_hash_and_missing(self):
        path = self.resources / "references/notes.md"
        path.write_bytes(b"edited")
        with self.assertRaises(ValueError):
            self.compile()
        self.assertFalse((self.root / "build").exists())
        path.unlink()
        with self.assertRaises(ValueError):
            self.compile()

    def test_wrong_source_blob(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["resources"][0]["source_ref"]["git_blob_sha"] = "0" * 40
        with self.assertRaises(ValueError):
            self.compile(ir=ir)

    def test_missing_third_party_notice(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["resources"][0]["license"] = "MIT"
        with self.assertRaises(ValueError):
            self.compile(ir=ir)

    def test_undeclared_dependencies(self):
        ir = copy.deepcopy(self.ir)
        ir["packaging"]["dependencies"] = {}
        with self.assertRaises(ValueError):
            self.compile(ir=ir)

    def test_path_and_destination_safety(self):
        ir = copy.deepcopy(self.ir)
        ir["contract"]["resources"][0]["path"] = "../notes.md"
        with self.assertRaises(ValueError):
            m.validate_ir(ir)
        with self.assertRaises(ValueError):
            m.compile_target(self.ir, "generic", self.resources, self.resources / "new")
        with self.assertRaises(ValueError):
            m.compile_target(self.ir, "generic", self.resources, c.ROOT / "skills" / "new")
        out, _ = self.compile()
        with self.assertRaises(ValueError):
            m.compile_target(self.ir, "generic", self.resources, out)

    def test_migration_rejects_malformed_authority_metadata(self):
        variants = [
            ("description", "x" * 1025),
            ("frontmatter", {"allowed-tools": "Bash"}),
            ("frontmatter", {"metadata": {"version": 1}}),
            ("interface", {"display_name": "Incomplete"}),
            ("dependencies", {"python": {}}),
        ]
        for key, value in variants:
            ir = copy.deepcopy(self.ir)
            ir["packaging"][key] = value
            with self.assertRaises(ValueError):
                m.validate_ir(ir)
        with self.assertRaises(ValueError):
            m.adapter_result("generic", "build")

    def test_actual_undeclared_import(self):
        ir = copy.deepcopy(self.ir)
        script = b"import uninstalled_fixture_module\n"
        (self.resources / "scripts").mkdir()
        (self.resources / "scripts/check.py").write_bytes(script)
        ir["contract"]["resources"].append({
            "path": "scripts/check.py", "role": "Fixture script", "load_when": "checking",
            "sha256": c.digest(script), "license": "first-party",
            "source_ref": {"locator": "synthetic:script", "revision": "1", "git_blob_sha": None,
                           "sha256": c.digest(script), "evidence": "verified"}})
        ir["packaging"]["notice_paths"]["scripts/check.py"] = []
        with self.assertRaises(ValueError):
            self.compile(ir=ir)

    def test_committed_example_matches_frozen_fixture(self):
        root = c.ROOT / "evaluations/adaptive-skill-creator/2.0-m5/example"
        self.assertEqual(m.read_record(root / "canonical.json"), self.ir)
        self.assertEqual((root / "resources/references/notes.md").read_bytes(), REFERENCE)

    def test_adapter_and_export(self):
        for target in m.PROFILES:
            self.assertEqual(m.capabilities(target)["adapter_version"], m.VERSION)
            for op in ("execute_case", "observe_activation"):
                self.assertEqual(m.adapter_result(target, op)["status"], "unsupported")
        out, report = self.compile("claude")
        exported = self.root / "copy.skill"
        m.export_package(self.ir, "claude", self.resources, out, exported)
        self.assertEqual(c.digest(exported.read_bytes()), report["archive_sha256"])
        self.assertEqual(m.adapter_result("claude", "package", report)["status"], "success")


if __name__ == "__main__":
    unittest.main()
