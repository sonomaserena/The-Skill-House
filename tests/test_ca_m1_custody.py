"""M1 custody and credential exception regression tests (no upstream execution)."""
import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))
import validate


class CAM1Custody(unittest.TestCase):
    def test_all_archived_files_match_manifest(self):
        root = REPO / "projects/constraint-architect"
        manifest = json.loads((root / "registry/m1-acquisition.json").read_text())
        self.assertEqual(manifest["counts"], {"acquired": 76, "partial": 0, "blocked": 0})
        self.assertEqual(len({v["id"] for v in manifest["entries"]}), 76)
        total = 0
        for repo in manifest["repositories"]:
            for row in repo["files"]:
                path = root / "upstream" / repo["code"] / row["path"]
                self.assertFalse(path.is_symlink())
                data = path.read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), row["sha256"], str(path))
                blob = b"blob " + str(len(data)).encode() + b"\0" + data
                self.assertEqual(hashlib.sha1(blob).hexdigest(), row["upstream_blob"])
                total += 1
        self.assertEqual(total, 539)

    def test_exact_reviewed_files_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = validate.ROOT
            validate.ROOT = Path(tmp)
            try:
                for rel in validate.CA_M1_REVIEWED_URLS:
                    p = validate.ROOT / rel
                    p.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(REPO / rel, p)
                report = validate.Report()
                validate.check_secrets(report)
                self.assertEqual(report.errors, [])
            finally:
                validate.ROOT = old

    def test_no_path_or_content_wide_bypass(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = validate.ROOT
            validate.ROOT = Path(tmp)
            try:
                for rel in validate.CA_M1_REVIEWED_URLS:
                    path = validate.ROOT / rel
                    path.parent.mkdir(parents=True, exist_ok=True)
                    data = (REPO / rel).read_bytes()
                    path.write_bytes(data + b"\nchanged\n")
                other = validate.ROOT / "relocated.md"
                other.write_bytes((REPO / next(iter(validate.CA_M1_REVIEWED_URLS))).read_bytes())
                report = validate.Report()
                validate.check_secrets(report)
                self.assertEqual(len(report.errors), 4)
                for rel in validate.CA_M1_REVIEWED_URLS:
                    self.assertTrue(any(rel in e for e in report.errors))
                self.assertTrue(any("relocated.md" in e for e in report.errors))
            finally:
                validate.ROOT = old

    def test_all_seven_credential_patterns_remain_active(self):
        samples = ["sk-" + "X" * 24, "sk-ant-" + "Y" * 24,
                   "ghp_" + "X" * 32, "github_pat_" + "X" * 32,
                   "AKIA" + "A" * 16, "-----BEGIN " + "PRIVATE KEY-----",
                   "xoxb-" + "X" * 16]
        with tempfile.TemporaryDirectory() as tmp:
            old = validate.ROOT
            validate.ROOT = Path(tmp)
            try:
                for i, s in enumerate(samples):
                    (validate.ROOT / f"sample-{i}.txt").write_text(s)
                report = validate.Report()
                validate.check_secrets(report)
                self.assertEqual(len(report.errors), 7)
            finally:
                validate.ROOT = old
