import importlib.util
import sqlite3
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1]/"qualification/sentinel/adapter.py"
spec = importlib.util.spec_from_file_location("sentinel_adapter", path)
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)

class SentinelTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        s.initialize(self.db)
    def row(self, id, release):
        return dict(source_id=id, edition="house", profile="standalone_skill", release_key=release, version_label="1")
    def run_scan(self, n, rows, rev, **kw):
        return s.reconcile(self.db, run_id=str(n), source="synthetic", scope="test",
                           timestamp=f"2026-12-14T00:00:{n:02}Z", expected_revision=rev,
                           reference="synthetic", rows=rows, **kw)
    def test_baseline_changes_repeat_and_failures(self):
        a,b = self.row("a","r1"), self.row("b","r1")
        self.assertEqual(self.run_scan(1,[a],0),(1,0,0))
        self.assertEqual(self.run_scan(2,[self.row("a","r2"),b],1),(2,1,1))
        self.assertEqual(self.run_scan(3,[self.row("a","r2"),b],2),(2,0,0))
        self.assertEqual(self.db.execute("SELECT count(*) FROM sentinel_notification").fetchone()[0],2)
        self.run_scan(4,[],3,coverage="blocked",gap="source_unavailable")
        self.run_scan(5,[],3,coverage="blocked",gap="source_unavailable")
        self.assertEqual(self.db.execute("SELECT revision FROM sentinel_checkpoint").fetchone()[0],3)
        self.assertEqual(self.db.execute("SELECT count(*) FROM sentinel_notification").fetchone()[0],3)
        with self.assertRaises(sqlite3.IntegrityError):
            self.run_scan(6,[a],2)
        with self.assertRaises(sqlite3.IntegrityError):
            self.run_scan(7,[a,a],3)
        self.assertEqual(self.db.execute("SELECT count(*) FROM sentinel_run").fetchone()[0],5)
        self.run_scan(8,[a],3)
        self.assertEqual(self.db.execute("SELECT count(*) FROM sentinel_artifact").fetchone()[0],2)
    def test_adapters(self):
        self.assertEqual(s.plugins_snapshot([dict(scope="USER",plugin_id="a",current_release_id="r")])[0]["release_key"],"r")
        with self.assertRaises(ValueError):
            s.plugins_snapshot([dict(scope="USER",plugin_id="a")])
        inv={"entries":[dict(kind="skill",owner="founder",id="a",path="skills/a"),dict(kind="skill",owner="third-party",id="b",path="skills/b")]}
        self.assertEqual(len(s.skills_snapshot(inv,{"tree":[dict(type="tree",path="skills/a",sha="abc")]})),1)
        with self.assertRaises(ValueError):
            s.skills_snapshot(inv,{"truncated":True,"tree":[]})
