"""M7 frozen tests. All QEP mutations are synthetic and in memory."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts.asc import construction as c
from scripts.asc import compiler
from scripts.asc import integration as m
from scripts.asc import laboratory as lab
from test_asc_m5_compiler import fixture, REFERENCE


class IntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.resources = self.root / "resources"
        (self.resources / "references").mkdir(parents=True)
        (self.resources / "references/notes.md").write_bytes(REFERENCE)
        self.ir = fixture()
        self.ir["contract"]["artifact_id"] = "m7-fixture-editorial"

    def compile(self, envelope=None, target="generic", name="build"):
        envelope = self.ir if envelope is None else envelope
        path = self.root / name
        compiler.compile_target(envelope, target, self.resources, path)
        rollback = envelope["contract"]["release_ref"] or "none:new-candidate"
        return path, rollback

    def record(self, envelope=None, target="generic", name="build"):
        envelope = self.ir if envelope is None else envelope
        path, rollback = self.compile(envelope, target, name)
        rec, _ = m.proposal(envelope, target, self.resources, path, rollback)
        manifest = m.read(path / "workspace/candidate-manifest.json")
        return path, rollback, rec, manifest

    def successors(self):
        _, _, parent, pm = self.record()
        nxt = copy.deepcopy(self.ir)
        nxt["contract"]["release_ref"] = parent["handoff"]["exact_release"]
        nxt["contract"]["purpose"] += " Check uncertain dates."
        _, _, successor, sm = self.record(nxt, name="successor")
        scope = {"parent_release": parent["handoff"]["exact_release"],
                 "rollback": parent["handoff"]["exact_release"], "target_paths": ["SKILL.md"],
                 "preserve": ["references/notes.md"], "acceptance_checks": ["Reproduce core task"],
                 "protected_checks": ["Preserve source uncertainty"], "affected_criteria": ["functional_effectiveness"]}
        return parent, successor, pm, sm, scope

    def test_pending_exact_release_handoff(self):
        path, rollback = self.compile()
        dest = self.root / "handoff"
        rec = m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
        c.contract(rec["handoff"], "release_handoff")
        self.assertEqual(m.verify(self.ir, "generic", self.resources, path, rollback, dest), rec)
        self.assertEqual(rec["handoff"]["exact_release"], "sha256:" + rec["handoff"]["content_hash"])
        self.assertEqual(rec["handoff"]["delivery"], "pending")
        self.assertEqual(rec["qualification"], "unassessed")
        self.assertFalse(rec["release_allowed"])
        self.assertEqual(rec["standard_version"], "1.0")
        self.assertEqual(rec["identity"]["artifact_id"], self.ir["contract"]["artifact_id"])
        self.assertEqual(dest.stat().st_mode & 0o777, 0o700)
        for r in rec["handoff"]["evidence_refs"]:
            p = dest / r["path"]
            self.assertEqual(c.digest(p.read_bytes()), r["sha256"])
            self.assertEqual(p.stat().st_mode & 0o777, 0o600)
        self.assertEqual(len(rec["handoff"]["evidence_refs"]), 4)

    def test_exact_identity_and_edition(self):
        _, _, a, _ = self.record(name="generic")
        _, _, b, _ = self.record(target="claude", name="claude")
        _, _, d, _ = self.record(target="codex", name="codex")
        self.assertEqual(a["handoff"]["content_hash"], b["handoff"]["content_hash"])
        self.assertNotEqual(a["request_key"], b["request_key"])
        self.assertNotEqual(a["request_key"], d["request_key"])
        self.assertEqual(a["version_label"], b["version_label"])
        self.assertTrue(a["identity"]["namespace"].endswith("-proposed"))
        self.assertFalse(a["handoff"]["exact_release"].startswith("git-tree:"))

    def test_same_label_changed_release(self):
        parent, successor, pm, sm, scope = self.successors()
        self.assertEqual(parent["version_label"], successor["version_label"])
        self.assertNotEqual(parent["request_key"], successor["request_key"])
        result = m.successor_scope(parent, successor, pm, sm, scope)
        self.assertEqual(result["changed_paths"], ["SKILL.md"])
        self.assertIsNone(result["score"])

    def test_tampered_handoff_files(self):
        path, rollback = self.compile()
        for i, rel in enumerate(("canonical.json", "compiler-report.json", "candidate-manifest.json",
                                 "package.zip", "handoff.json")):
            dest = self.root / ("handoff-" + str(i))
            m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
            member = dest / rel
            member.write_bytes(member.read_bytes() + b"\nchanged")
            with self.assertRaises(ValueError):
                m.verify(self.ir, "generic", self.resources, path, rollback, dest)

    def test_forged_handoff_authority_and_profile(self):
        path, rollback = self.compile()
        dest = self.root / "handoff"
        rec = m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
        for key, value in (("release_allowed", True), ("live_intake", "authorized"),
                           ("standard_version", "2.0"), ("request_key", "0"*64)):
            bad = copy.deepcopy(rec)
            bad[key] = value
            (dest / "handoff.json").write_bytes(c.canonical(bad))
            with self.assertRaises(ValueError):
                m.verify(self.ir, "generic", self.resources, path, rollback, dest)
        bad = copy.deepcopy(rec)
        bad["handoff"]["profile"] = "mcp_enabled_plugin"
        (dest / "handoff.json").write_bytes(c.canonical(bad))
        with self.assertRaises(ValueError):
            m.verify(self.ir, "generic", self.resources, path, rollback, dest)

    def test_blocked_and_wrong_rollback(self):
        path, rollback = self.compile()
        with self.assertRaises(ValueError):
            m.proposal(self.ir, "generic", self.resources, path, "unrelated")
        ir = copy.deepcopy(self.ir)
        ir["contract"]["capabilities"][0]["dependency"] = "unavailable"
        path, rollback = self.compile(ir, name="blocked")
        with self.assertRaises(ValueError):
            m.proposal(ir, "generic", self.resources, path, rollback)

    def test_compiler_tamper_refused(self):
        path, rollback = self.compile()
        (path / "workspace/editorial-fixture/SKILL.md").write_text("changed")
        with self.assertRaises(ValueError):
            m.proposal(self.ir, "generic", self.resources, path, rollback)

    def test_role_denial(self):
        path, rollback = self.compile()
        for role in ("owner", "mux", "sentinel", "public", m.FIXTURE_ROLE):
            with self.assertRaises(PermissionError):
                m.prepare(self.ir, "generic", self.resources, path, rollback, self.root / "bad", role)
        for role in m.ROLE_ACTIONS:
            for action in ("live_intake", "publish", "release", "score", "reassess_live"):
                with self.assertRaises(PermissionError):
                    m.authorize(role, action)
        self.assertFalse((self.root / "bad").exists())

    def test_destination_and_symlink(self):
        path, rollback = self.compile()
        for dest in (self.resources / "bad", path / "bad", c.ROOT / "bad"):
            with self.assertRaises(ValueError):
                m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
        dest = self.root / "handoff"
        m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
        member = dest / "package.zip"
        member.unlink()
        member.symlink_to(path / "editorial-fixture.zip")
        with self.assertRaises(ValueError):
            m.verify(self.ir, "generic", self.resources, path, rollback, dest)

    def test_successor_scope_denials(self):
        parent, successor, pm, sm, scope = self.successors()
        for key, value in (("target_paths", ["references/notes.md"]), ("target_paths", ["../outside"]),
                           ("preserve", ["SKILL.md"]), ("protected_checks", []),
                           ("parent_release", "wrong"), ("affected_criteria", ["unknown"])):
            bad = copy.deepcopy(scope)
            bad[key] = value
            with self.assertRaises(ValueError):
                m.successor_scope(parent, successor, pm, sm, bad)
        bad = copy.deepcopy(successor)
        bad["identity"]["artifact_id"] = "other"
        with self.assertRaises(ValueError):
            m.successor_scope(parent, bad, pm, sm, scope)
        with self.assertRaises(ValueError):
            m.successor_scope(parent, parent, pm, pm, scope)
        bad = copy.deepcopy(sm)
        bad["file_hashes"].append(bad["file_hashes"][0])
        with self.assertRaises(ValueError):
            m.successor_scope(parent, successor, pm, bad, scope)

    def test_scope_manifest_digest_and_private_mode(self):
        parent, successor, pm, sm, scope = self.successors()
        bad = copy.deepcopy(sm)
        bad["file_hashes"][0]["sha256"] = "a" * 64
        with self.assertRaises(ValueError):
            m.successor_scope(parent, successor, pm, bad, scope)
        path, rollback = self.compile(name="privacy")
        dest = self.root / "private"
        m.prepare(self.ir, "generic", self.resources, path, rollback, dest)
        (dest / "package.zip").chmod(0o644)
        with self.assertRaises(ValueError):
            m.verify(self.ir, "generic", self.resources, path, rollback, dest)
        (dest / "package.zip").chmod(0o600)
        dest.chmod(0o755)
        with self.assertRaises(ValueError):
            m.verify(self.ir, "generic", self.resources, path, rollback, dest)

    def test_synthetic_integration_denied_live_inputs(self):
        args = self.successors()
        for kwargs in ({"role": "steward", "synthetic": True},
                       {"role": m.FIXTURE_ROLE, "synthetic": False},
                       {"role": m.FIXTURE_ROLE, "synthetic": True, "destination": "private-d1"}):
            with self.assertRaises(PermissionError):
                m.exercise_fixture(*args, **kwargs)
        bad = copy.deepcopy(args[0])
        bad["identity"]["artifact_id"] = "real-user"
        with self.assertRaises(ValueError):
            m.exercise_fixture(bad, *args[1:], role=m.FIXTURE_ROLE, synthetic=True)

    def test_actual_synthetic_qep_replay_and_remediation(self):
        result = m.exercise_fixture(*self.successors(), role=m.FIXTURE_ROLE, synthetic=True)
        self.assertEqual(result["events"], 2)
        self.assertEqual(result["cases"], 2)
        self.assertEqual(result["replays_inserted"], 0)
        self.assertEqual(result["checkpoints_changed"], 0)
        self.assertTrue(result["parent_preserved"])
        self.assertTrue(result["distinct_successor"])
        self.assertIsNone(result["successor_score"])
        self.assertEqual(result["successor_status"], "blocked")
        self.assertTrue(result["wrong_owner_denied"])
        self.assertEqual(result["carry_count"], 0)
        self.assertEqual(result["live_writes"], 0)
        self.assertFalse(result["release_allowed"])
        print("ASC_M7_OBSERVED " + json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    unittest.main()
