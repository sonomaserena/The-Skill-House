"""A Common Place adapter. Reconcile the preserved edition, never rewrite it."""

import csv
import json
import re

from .snapshot import require

BOOK = "catalog/skills-book/The_Skills_Book_v1.0.md"
MANIFEST = "catalog/index/manifest.json"
PI = "catalog/index/collections/phonesthetic.json"
ACQ = "reverse-engineering/ACQUISITION.tsv"
GAME = "extracted/GAME-DEV-SOURCES.PROVENANCE.tsv"
MATERIAL = "extracted/material-maker.PROVENANCE.md"


class Profile:
    def __init__(self, snap):
        paths = snap.rows.keys() - snap.generated
        self.compat = {}
        self.collections = []
        self.skills = {}
        self.edition = {}
        self.upstream = {}
        self.external = []
        self.checks = {}
        if not {BOOK, MANIFEST, "catalog/registry.json"} <= paths:
            return
        selected = {
            p: snap.rows[p]["oid"]
            for p in paths
            if (p.startswith("catalog/") and p.endswith((".md", ".json")))
            or p in (ACQ, GAME, MATERIAL, "reverse-engineering/README.md")
        }
        require(
            sum(snap.rows[p]["bytes"] or 0 for p in selected) < 64 * 1024**2,
            "Oversize catalog",
        )
        data = dict(snap.blobs(set(selected.values())))

        def read(p):
            return data[selected[p]].decode()

        def obj(p):
            return json.loads(read(p))

        self.compat = {
            p: data[oid] for p, oid in selected.items() if p.startswith("catalog/")
        }
        legacy = obj("catalog/registry.json")
        self.collections = legacy["collections"]
        self.skills = {x["path"]: x for x in legacy["skills"]}
        require(len(legacy["skills"]) == len(self.skills), "Duplicate legacy path")
        for match in re.finditer(
            r"^### ((?:ACP|APP)-\d+) \| (.+)\n((?:\*\*.*\n)+)", read(BOOK), re.MULTILINE
        ):
            label, title, body = match.groups()
            fields = {
                k.lower(): v
                for k, v in re.findall(r"^\*\*([^:]+):\*\* (.+)$", body, re.MULTILINE)
            }
            p = fields.pop("source").split("](")[0][1:]
            require(
                p not in self.edition and p in self.skills, "Unmatched book record " + p
            )
            self.edition[p] = dict(id=label, title=title, **fields)
        ids = {x["id"] for x in self.edition.values()}
        expected = {
            f"{prefix}-{i:03}"
            for prefix, n in (("ACP", 258), ("APP", 36))
            for i in range(1, n + 1)
        }
        require(
            ids == expected and len(self.edition) == 294,
            "Incomplete Skills Book foundation edition",
        )
        require(
            self.skills.keys() <= paths,
            "Unresolved legacy paths: " + str(self.skills.keys() - paths),
        )
        manifest = obj(MANIFEST)
        registered = {x["id"] for x in self.collections}
        require(
            registered == {x["id"] for x in manifest["collections"]},
            "Collection mismatch",
        )
        refs = {"collection:" + c for c in registered}
        refs.update(
            "skill:" + v["collection"] + ":" + k for k, v in self.skills.items()
        )
        for c in manifest["collections"]:
            shard = obj(c["record"])
            require(
                c["entrypoint"] in paths and shard["collection"]["id"] == c["id"],
                "Bad collection " + c["id"],
            )
            require(
                {x["path"] for x in shard["skills"]}
                == {p for p, x in self.skills.items() if x["collection"] == c["id"]},
                "Shard mismatch " + c["id"],
            )
        topics = set()
        for record in manifest["topics"]:
            shard = obj(record["path"])
            topics.update(x["path"] for x in shard["skills"])
        require(topics == self.skills.keys(), "Topic coverage mismatch")
        routes = obj(manifest["intent_routes"])["routes"]
        edges = obj(manifest["relationships"])["edges"]
        used = {ref for r in routes for ref in r["starting_points"]}
        used.update(e[k] for e in edges for k in ("from", "to"))
        require(used <= refs, "Invalid route or relationship " + str(used - refs))
        self.checks = dict(
            book_ids=len(ids),
            registered_skills=len(self.skills),
            collections=len(registered),
            routes=len(routes),
            relationships=len(edges),
            topic_paths=len(topics),
            preserved_catalog_files=len(self.compat),
            new_skill_paths=sorted(
                p
                for p in paths
                if p.lower().split("/")[-1] == "skill.md" and p not in self.skills
            ),
        )
        for item in obj(PI)["repositories"]:
            if item["status"] == "index-only":
                self.external.append(dict(item, source=PI))
            else:
                self.upstream[item["path"]] = dict(item, source=PI)
        for source, prefix in (
            (GAME, "extracted/"),
            (ACQ, "reverse-engineering/upstream/"),
        ):
            if source not in paths:
                continue
            for row in csv.DictReader(read(source).splitlines(), delimiter="\t"):
                repo = row["repository"]
                if row["status"] == "INDEX_ONLY":
                    continue
                root = prefix + (repo.split("/")[-1] if source == GAME else repo)
                self.upstream[root] = dict(row, source=source)
        if MATERIAL in paths:
            fields = dict(
                re.findall(r"^- ([^:]+): (.+)$", read(MATERIAL), re.MULTILINE)
            )
            self.upstream["extracted/material-maker"] = dict(
                repository=fields["Upstream"],
                commit=fields["Commit"],
                license=fields["License"],
                tree=fields["Exact Git tree"],
                source=MATERIAL,
            )
        for p, info in self.upstream.items():
            tree = info.get("imported_tree", info.get("tree"))
            info["tree_matches"] = snap.dirs.get(p) == tree if tree else None
        self.checks["changed_snapshot_trees"] = sorted(
            p for p, v in self.upstream.items() if v["tree_matches"] is False
        )
        source = "reverse-engineering/README.md"
        for name, url in re.findall(
            r"\[([^\]]+)\]\((https://github.com/[^)]+)\)", read(source)
        ):
            if (
                "/" in name
                and "reverse-engineering/upstream/" + name not in self.upstream
            ):
                self.external.append(
                    dict(
                        repository=name,
                        upstream=url,
                        source=source,
                        status="index-only",
                    )
                )

    def audit(self, snap):
        """Match catalog/check_index.py scopes without advancing the editorial baseline."""
        if not self.compat:
            return None
        manifest = json.loads(self.compat[MANIFEST])
        audits = manifest.get("supplemental_audits", [])
        base = manifest["audited_source_commit"]

        def changed(commit, prefix):
            require(re.fullmatch("[a-f0-9]{40}", commit), "Invalid catalog baseline")
            args = [
                "diff",
                "--no-ext-diff",
                "--no-textconv",
                "--no-renames",
                "--name-only",
                "-z",
                commit,
                snap.rev,
                "--",
            ]
            if prefix:
                args.append(":(literal)" + prefix)
            return {
                p.decode("utf8", "surrogateescape")
                for p in snap.git(*args).split(b"\0")
                if p
            }

        paths = changed(base, "")
        for record in audits:
            prefix = record["path"] + "/"
            paths = {p for p in paths if not p.startswith(prefix)} | changed(
                record["commit"], prefix
            )
        paths = {
            p
            for p in paths - snap.generated
            if not p.startswith(("catalog/", ".github/"))
            and p not in {"README.md", "AGENTS.md", "CLAUDE.md"}
        }
        self.checks["paths_since_editorial_audit"] = len(paths)
        for p in paths & snap.rows.keys():
            snap.rows[p]["since_editorial_audit"] = True
        return dict(baseline=base, supplements=audits, changes=sorted(paths))
