"""QEP Sentinel snapshot contract and local verification adapter; no network or scheduling."""
import json
from pathlib import Path
SQL = Path(__file__).with_name("registry.sql")

def initialize(db):
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript(SQL.read_text())

def skills_snapshot(inventory, tree):
    if tree.get("truncated") or not isinstance(tree.get("tree"), list):
        raise ValueError("incomplete Git tree")
    trees = {x["path"]: x["sha"] for x in tree["tree"] if x["type"] == "tree"}
    rows = []
    for entry in inventory["entries"]:
        if entry["kind"] != "skill" or entry["owner"] != "founder":
            continue
        path = entry["path"]
        if path not in trees:
            raise ValueError("missing registered skill tree")
        rows.append(dict(source_id=entry["id"], edition="house", profile="standalone_skill",
                         release_key="git-tree:"+trees[path], version_label=entry.get("version")))
    return rows

def plugins_snapshot(plugins):
    rows = []
    for p in plugins:
        if p.get("scope") != "USER" or not p.get("plugin_id") or not p.get("current_release_id"):
            raise ValueError("missing owned personal plugin identity or release")
        rows.append(dict(source_id=p["plugin_id"], edition="chatgpt", profile=None,
                         release_key=p["current_release_id"], version_label=p.get("version")))
    return rows

def reconcile(db, *, run_id, source, scope, timestamp, expected_revision, reference,
              rows, coverage="complete", gap=None):
    with db:
        db.execute("""INSERT INTO sentinel_run(id,source_namespace,scope,started_at,expected_revision,
          coverage_status,inventory_ref,snapshot,gap_code) VALUES(?,?,?,?,?,?,?,?,?)""",
          (run_id,source,scope,timestamp,expected_revision,coverage,reference,json.dumps(rows),gap))
        return db.execute("SELECT inventory_count,new_count,changed_count FROM sentinel_run WHERE id=?", (run_id,)).fetchone()
