"""Group files, preserve editorial evidence and expose gaps separately from coverage."""

import hashlib
import json
from collections import Counter, defaultdict
from pathlib import PurePosixPath as Path

from jsonschema import Draft202012Validator

from .discovery import FIXTURES
from .snapshot import require

ENRICHMENT = {
    "type": "object",
    "additionalProperties": {
        "type": "object",
        "required": ["summary", "by", "fingerprint"],
        "properties": {
            k: {"type": "string", "minLength": 1}
            for k in ("summary", "by", "fingerprint", "category", "evidence")
        },
        "additionalProperties": False,
    },
}


def short(key):
    return hashlib.sha256(key.encode("utf8", "surrogateescape")).hexdigest()[:20]


def resource_groups(snap, profile):
    anchors = {}
    individual = set()
    paths = snap.rows.keys() - snap.generated
    skill_dirs = {str(Path(p).parent) for p in paths if snap.rows[p]["kind"] == "skill"}
    for p in sorted(paths):
        f = Path(p)
        kind = snap.rows[p]["kind"]
        parent = str(f.parent)
        if (
            not profile.compat
            and kind == "code"
            and "src" in f.parts
            and not FIXTURES.intersection(f.parts)
        ):
            individual.add(p)
        if kind in ("archive", "submodule", "skill", "package", "guide"):
            individual.add(p)
        if kind in ("skill", "package", "guide"):
            rank = ["skill", "package", "guide"].index(kind)
            anchors[parent] = min((rank, p), anchors.get(parent, (10, "")))
        if p in profile.compat:
            continue
        in_skill = any(str(parent) in skill_dirs for parent in f.parents)
        if in_skill and kind == "guide":
            individual.discard(p)
        if not in_skill and not FIXTURES.intersection(x.lower() for x in f.parts[:-1]):
            if (
                kind == "code" and f.parent.name in {"scripts", "bin", "tools"}
            ) or p.startswith(".github/workflows/"):
                individual.add(p)
            if kind == "document" and f.suffix.lower() in (
                ".md",
                ".mdx",
                ".rst",
                ".pdf",
                ".docx",
                ".epub",
                ".adoc",
            ):
                individual.add(p)
        if len(f.parts) == 1 and kind not in ("rights", "configuration"):
            individual.add(p)
    groups = defaultdict(list)
    for p in sorted(paths):
        key = p
        if p not in individual:
            parent = Path(p).parent
            while True:
                d = str(parent)
                if d in anchors:
                    key = anchors[d][1]
                    break
                if d in profile.upstream or d == "." or len(parent.parts) == 1:
                    key = d + "/"
                    break
                parent = parent.parent
        groups[key].append(p)
    return groups


def reconcile(snap, profile, edits):
    Draft202012Validator(ENRICHMENT).validate(edits)
    origins = snap.origins()
    resources = []
    review = []
    used = set()
    collections = {
        x["path"]: x["id"]
        for x in profile.collections
        if "INDEX ONLY" not in x["availability"]
    }
    roots = sorted(collections, key=len, reverse=True)

    def add(r):
        rid = r["id"]
        require(rid not in used, "Resource identity collision " + rid)
        used.add(rid)
        note = edits.get(rid)
        issues = r["issues"]
        if note:
            r["enrichment"] = note
            if note["fingerprint"] == r["fingerprint"]:
                r["summary"] = note["summary"]
                r["basis"] = "enrichment"
                r["category"] = note.get("category", r["category"])
                issues[:] = [i for i in issues if i != "needs description"]
            else:
                issues.append("enrichment references earlier content")
        r["status"] = (
            "review"
            if issues
            else ("extracted" if r["basis"].startswith("source") else "described")
        )
        if issues:
            review.append(
                {k: r[k] for k in ("id", "path", "title", "fingerprint", "issues")}
            )
        resources.append(r)

    for path, members in resource_groups(snap, profile).items():
        group = path.endswith("/")
        row = snap.rows[members[0] if group else path]
        kind = "support-set" if group else row["kind"]
        meta = {} if group else row.get("metadata", {})
        legacy = profile.skills.get(path, {})
        book = profile.edition.get(path, {})
        coll = legacy.get("collection") or next(
            (collections[d] for d in roots if path.startswith(d + "/")), None
        )
        base = origins.get(path, path)
        if base != path and base in snap.rows:
            base = path
        rid = book.get("id", "res-" + short(base))
        title = (
            book.get("title")
            or meta.get("name")
            or meta.get("title")
            or Path(path).name
            or "Repository support"
        )
        category = legacy.get("kind") or kind
        context = set(x.lower() for x in Path(path).parts[:-1]) & FIXTURES
        if context and not legacy and kind not in ("archive", "submodule"):
            category = (
                "example"
                if context & {"examples", "samples"}
                else ("template" if "templates" in context else "test-material")
            )
        summary = (
            book.get("purpose") or meta.get("description") or meta.get("excerpt") or ""
        )
        basis = (
            "Skills Book"
            if book
            else (
                "source metadata"
                if meta.get("description")
                else ("source excerpt" if summary else "structure only")
            )
        )
        evidence = hashlib.sha256()
        counts = Counter()
        issues = []
        for p in members:
            entry = snap.rows[p]
            entry["resource_id"] = rid
            entry["role"] = "entrypoint" if p == path else "support"
            counts[entry["kind"]] += 1
            if entry.get("metadata", {}).get("issue"):
                issues.append(entry["metadata"]["issue"])
            if entry.get("metadata", {}).get("lfs_sha256"):
                issues.append("LFS payload not inspected")
            if entry["kind"] == "unknown":
                issues.append("unclassified file format")
            evidence.update(json.dumps([p, entry["mode"], entry["oid"]]).encode())
        if group and counts["code"]:
            category = "test-material" if Path(path).name in FIXTURES else "code"
        if not summary:
            issues.append("needs description")
        if kind in ("archive", "submodule"):
            issues.append("contents not inspected")
        if kind == "skill" and not book:
            issues.append("unreviewed skill role")
        r = dict(
            id=rid,
            path=path,
            title=title,
            category=category,
            kind=kind,
            collection=coll,
            summary=summary,
            basis=basis,
            files=len(members),
            file_kinds=dict(counts),
            fingerprint=evidence.hexdigest(),
            issues=sorted(set(issues)),
        )
        if group:
            r["title"] = Path(path).name or "Repository support"
        if meta:
            r["metadata"] = meta
        if base != path:
            r["original_path"] = base
        if book:
            r["editorial"] = book
        if legacy:
            r["legacy"] = legacy
            r["legacy_id"] = "skill:" + coll + ":" + path
        upstream = next((d for d in profile.upstream if path.startswith(d + "/")), None)
        if upstream:
            r["snapshot"] = upstream
        add(r)
    if not profile.compat:
        for url in (
            snap.rows.get("README.md", {}).get("metadata", {}).get("references", [])
        ):
            profile.external.append(
                dict(repository=url, upstream=url, source="README.md", status="linked")
            )
    for item in profile.external:
        url = item["upstream"]
        add(
            dict(
                id=item.get("id", "ref-" + short(url)),
                title=item["repository"],
                path=url,
                category="external",
                kind="external",
                collection=None,
                files=0,
                summary=item.get("role", ""),
                basis=item["source"],
                fingerprint=hashlib.sha256(
                    json.dumps(item, sort_keys=True).encode()
                ).hexdigest(),
                provenance=item,
                issues=["external reference not inspected"],
            )
        )
    for key in sorted(edits.keys() - used):
        review.append(
            dict(
                id=key,
                title="Unmatched enrichment",
                path="",
                issues=["resource absent"],
                fingerprint=edits[key]["fingerprint"],
            )
        )
    return resources, review
