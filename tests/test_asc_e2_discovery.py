"""AE-KT01–06: bounded deterministic discovery adapter acceptance."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.asc import knowledge as k
from test_asc_m4_knowledge import make_library, tree_digest

SUBJECT = "Research and discovery"
A = "alpha/skills/method-a/SKILL.md"
B = "beta/notes.md"
FP = "a" * 64


def record(i, path, name="Research method", **overrides):
    return dict(id=i, name=name, category=SUBJECT, description="Research discovery",
                capabilities=["research"], limitations="review required", approved=False,
                tested=False, related_ids=[], source=dict(repository="sonomaserena/a-common-place",
                revision="0"*40, path=path, url="https://example.invalid/read-only", fingerprint=FP),
                **overrides)


class E2Discovery(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = make_library(self.tmp.name)
        self.lib = k.Library(self.root)
        self.views = self.root / "library/views"
        (self.views / "subjects").mkdir(parents=True)
        self.rows = [record("ACP-1", A)]
        self.additions = {"res-2": record("res-2", B, "Repository compiler")}
        self.changes = {}

    def write_views(self, marker=True):
        index = {"edition_revision": "0"*40, "changes": "changes.json",
                 "subjects": {SUBJECT: {"file": "subjects/research.json",
                                       "ids": [r["id"] for r in self.rows]}}}
        files = {"index.json": index, "subjects/research.json": self.rows,
                 "changes.json": self.changes}
        for name, value in files.items():
            (self.views / name).write_text(json.dumps(value))
        (self.root / "library/additions.json").write_text(json.dumps(self.additions))
        mark = self.views / ".repository-compiler.json"
        if marker:
            mark.write_text(json.dumps({"producer": "library/refresh.py", "files": {
                name: k.sha256((self.views / name).read_bytes()) for name in files}}))
        else:
            mark.unlink(missing_ok=True)

    def lookup(self, query="research", **kwargs):
        before = tree_digest(self.root)
        try:
            return self.lib.discover_subject(SUBJECT, query, **kwargs)
        finally:
            self.assertEqual(tree_digest(self.root), before)

    def test_ae_kt01_addition_discoverable_before_refresh(self):
        self.write_views()
        rows = {r["id"]: r for r in self.lookup()["candidates"]}
        self.assertEqual(set(rows), {"ACP-1", "res-2"})
        a = rows["res-2"]
        self.assertEqual(a["discovery_origins"], ["reviewed_addition"])
        self.assertEqual(a["editorial_status"]["approved"], False)
        self.assertEqual(a["editorial_status"]["tested"], False)
        self.assertEqual(a["group_status"], "unknown")
        self.assertFalse(a["adoption_authorized"])
        self.assertEqual(a["entrypoint"]["source_ref"]["evidence"], "observed")
        self.assertEqual(self.lookup("compiler")["candidates"][0]["id"], "res-2")
        self.assertEqual(self.lookup(limit=1)["candidates"][0]["id"], "ACP-1")

    def test_ae_kt02_legacy_unchanged_and_unavailable_new_path(self):
        before = self.lib.route("reconstruct a codebase system")
        self.assertEqual(before["freshness"]["status"], "stale")
        self.assertEqual(before["routes"][0]["id"], "R1")
        with self.assertRaisesRegex(k.Rejected, "discovery unavailable"):
            self.lookup()
        self.write_views()
        self.assertEqual(before, self.lib.route("reconstruct a codebase system"))
        with self.assertRaises(k.Rejected):
            self.lib.route("reconstruct privatecase")

    def test_ae_kt03_stale_missing_pin_marker_and_unknown_group(self):
        self.rows.append(record("ACP-3", "alpha/missing.md"))
        self.changes["ACP-1"] = {"state": "changed", "path": A, "issues": []}
        self.write_views(marker=False)
        result = self.lookup(pins={"ACP-1": "f"*40})
        self.assertEqual(result["discovery_status"], "integrity_unknown")
        rows = {r["id"]: r for r in result["candidates"]}
        self.assertEqual(rows["ACP-3"]["entrypoint_status"], "missing")
        self.assertEqual(rows["ACP-1"]["entrypoint_status"], "mismatch")
        self.assertNotEqual(rows["ACP-1"]["entrypoint"]["source_ref"]["evidence"], "verified")
        self.assertEqual(rows["ACP-1"]["metadata_status"], "changed")
        self.assertEqual(rows["ACP-1"]["group_status"], "unknown")
        self.assertTrue(rows["ACP-1"]["review_required"])
        self.write_views()
        (self.views / "changes.json").write_text("{}")
        with self.assertRaisesRegex(k.Rejected, "discovery unavailable"):
            self.lookup()

    def test_ae_kt04_duplicates_conflict_and_alias(self):
        self.additions["ACP-1"] = copy.deepcopy(self.rows[0])
        self.additions["alias"] = record("alias", A)
        self.write_views()
        rows = {r["id"]: r for r in self.lookup()["candidates"]}
        self.assertEqual(rows["ACP-1"]["discovery_origins"], ["subject_view", "reviewed_addition"])
        self.assertTrue(rows["ACP-1"]["path_alias"])
        self.assertTrue(rows["alias"]["path_alias"])
        self.additions["ACP-1"]["source"]["path"] = B
        self.write_views()
        row = next(r for r in self.lookup()["candidates"] if r["id"] == "ACP-1")
        self.assertEqual(row["metadata_status"], "conflict")
        self.assertIsNone(row["source"])
        self.assertIsNone(row["entrypoint"])
        self.assertFalse(row["adoption_authorized"])

    def test_ae_kt05_real_pin_separate_from_group_and_rights(self):
        self.rows += [record("escape", "../outside"), record("symlink", "alpha/linked.md")]
        (self.root / "alpha/linked.md").symlink_to(self.root / B)
        self.write_views()
        pin = k.blob_sha((self.root / A).read_bytes())
        rows = {r["id"]: r for r in self.lookup(pins={"ACP-1": pin})["candidates"]}
        row = rows["ACP-1"]
        self.assertEqual(row["entrypoint"]["source_ref"]["git_blob_sha"], pin)
        self.assertEqual(row["entrypoint"]["source_ref"]["evidence"], "verified")
        self.assertEqual(row["source"]["group_fingerprint"], FP)
        self.assertEqual(row["group_status"], "unknown")
        self.assertEqual(row["license"]["kind"], "MIT")
        for i in ["escape", "symlink"]:
            self.assertEqual(rows[i]["entrypoint_status"], "unavailable_or_unsafe")
        no_rights = rows["res-2"]
        self.assertEqual(no_rights["license"]["kind"], "unknown")
        self.assertFalse(no_rights["adoption_authorized"])
        with self.assertRaises(k.Rejected):
            self.lookup(pins={"ACP-1": FP})

    def test_ae_kt06_private_query_and_malicious_locator(self):
        self.write_views()
        for query, hashes in [("secret willow", k.private_hashes(["secret willow"])),
                              ("PrivateCase", []), ("research", k.private_hashes(["research"]))]:
            with self.assertRaises(k.Rejected) as exc:
                self.lookup(query, hashes=hashes)
            self.assertNotIn(query.lower(), str(exc.exception).lower())
        with patch("socket.socket", side_effect=AssertionError("network")), \
             patch("subprocess.Popen", side_effect=AssertionError("subprocess")):
            self.assertTrue(self.lookup()["candidates"])
        index = self.views / "index.json"
        val = json.loads(index.read_text())
        val["subjects"][SUBJECT]["file"] = "../escape.json"
        index.write_text(json.dumps(val))
        (self.views / ".repository-compiler.json").unlink()
        with self.assertRaisesRegex(k.Rejected, "discovery unavailable"):
            self.lookup()


if __name__ == "__main__":
    unittest.main()
