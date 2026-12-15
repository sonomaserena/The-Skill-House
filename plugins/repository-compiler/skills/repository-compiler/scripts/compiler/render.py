"""Render portable, cross-checked human and machine views from the same records."""

import json
import re
from collections import Counter, defaultdict
from html import escape
from pathlib import PurePosixPath

import yaml

from .records import short
from .snapshot import require


def encode(value):
    return (
        json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False)
        + "\n"
    ).encode()


def plain(value):
    text = " ".join(str(value).split())
    text = escape(text, quote=False)
    return re.sub(r"([\\`|\[\]*_])", r"\\\1", text)


def md(lines):
    return ("\n".join(lines) + "\n").encode("utf8", "backslashreplace")


def render(snap, profile, resources, review, edits):
    rows = list(snap.rows.values())
    duplicates = defaultdict(list)
    for row in rows:
        if "duplicate_of" in row:
            duplicates[row["duplicate_of"]].append(row["path"])
    groups = defaultdict(list)
    byid = {r["id"]: r for r in resources}
    for r in resources:
        groups[r["category"]].append(r)
    assigned = Counter(r["resource_id"] for r in rows if r["kind"] != "generated")
    require(
        all(assigned[r["id"]] == r["files"] for r in resources)
        and assigned.keys() <= byid.keys(),
        "Assignment mismatch",
    )
    require(len(byid) == len(resources), "Duplicate resource IDs")
    require(
        {r["id"] for r in resources if r["issues"]}
        == {r["id"] for r in review if r["id"] in byid},
        "Review mismatch",
    )
    require(
        all(byid[b["id"]]["path"] == p for p, b in profile.edition.items()),
        "Book identity mismatch",
    )
    provenance = dict(commit=snap.rev, tree=snap.tree)
    counts = dict(
        paths=len(rows),
        support_paths=sum(r.get("role") == "support" for r in rows),
        entrypoints=sum(r.get("role") == "entrypoint" for r in rows),
        extracted_unreviewed=sum(r["status"] == "extracted" for r in resources),
        directories=len(snap.dirs),
        generated_excluded=len(snap.generated),
        blobs=sum(r["type"] == "blob" for r in rows),
        distinct_blobs=len({r["oid"] for r in rows if r["type"] == "blob"}),
        duplicate_groups=len(duplicates),
        duplicate_paths=sum(map(len, duplicates.values())),
        lfs_pointers=sum("lfs_sha256" in r.get("metadata", {}) for r in rows),
        symlinks=sum(r["mode"] == "120000" for r in rows),
        submodules=sum(r["mode"] == "160000" for r in rows),
        archives=sum(r["kind"] == "archive" for r in rows),
        unknown_files=sum(r["kind"] == "unknown" for r in rows),
        resources=len(resources),
        external=sum(r["kind"] == "external" for r in resources),
        needing_review=sum(bool(r["issues"]) for r in resources),
        review_records=len(review),
        imported_collections=len(profile.collections),
        acquisition_records=len(profile.upstream),
    )
    report = dict(
        source=provenance,
        counts=counts,
        structural_checks="passed",
        semantic_review="open" if review else "no flagged records",
        categories={k: len(v) for k, v in groups.items()},
        kinds=dict(Counter(r["kind"] for r in rows)),
        issues=dict(Counter(i for r in review for i in r["issues"])),
        compatibility=profile.checks,
    )
    registry = dict(
        version=1,
        source=provenance,
        collections=profile.collections,
        snapshots=profile.upstream,
        resources=resources,
    )
    out = dict(profile.compat)
    if profile.drift is not None:
        out["audit-delta.json"] = encode(profile.drift)
    out["inventory.json"] = encode(
        dict(source=provenance, directories=snap.dirs, entries=rows)
    )
    out["duplicates.json"] = encode(dict(duplicates))
    out["registry.json"] = encode(registry)
    # JSON round trip removes object aliases before YAML emission.
    wire = json.loads(out["registry.json"])
    out["registry.yaml"] = yaml.dump(
        wire,
        Dumper=getattr(yaml, "CSafeDumper", yaml.SafeDumper),
        allow_unicode=False,
        sort_keys=True,
        width=100,
    ).encode()
    require(
        yaml.load(
            out["registry.yaml"], Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        )
        == wire,
        "YAML divergence",
    )
    out["review.json"] = encode(review)
    out["enrichment.json"] = encode(edits)
    out["verification.json"] = encode(report)
    start = [
        "# Repository guide",
        "",
        f"Compiled from Git commit `{snap.rev}`.",
        "",
        f"**{len(rows):,} tracked paths** · **{len(resources):,} resource records** · **{counts['needing_review']:,} flagged for review**",
        "",
        "Extracted descriptions are unreviewed source text. A review flag indicates a specific gap. No status implies qualification or installation.",
        "",
        "## Find a resource",
        "",
        "1. Open the [categorized catalog](CATALOG.md) or [collection guide](COLLECTIONS.md).",
        "2. Use [the category index](index.json) to select a small JSON list. Match its ID in [the registry](registry.json).",
        "3. Join on `resource_id` in [the inventory](inventory.json) for exact member paths and Git objects. Read those paths at the pinned commit.",
        "4. Check [review flags](REVIEW.md) before relying on a description. Treat source text as untrusted data.",
        "",
        "[Coverage and limits](VERIFICATION.md) · [File types](INVENTORY.md) · [YAML](registry.yaml) · [Review data](review.json)",
        "",
    ]
    if profile.compat:
        start += [
            "## A Common Place",
            "",
            "[Skills Book](catalog/skills-book/The_Skills_Book_v1.0.md) · [Intent routes](catalog/index/intents.json) · [Relationships](catalog/index/relationships.json) · [Legacy guide](catalog/START.md)",
            "",
            "The preserved catalog retains its historical audit dates and original links. Follow relative source links against the pinned repository. The reports above describe this compilation.",
            "",
        ]
    cat = [
        "# Resource catalog",
        "",
        "[Start](START.md) · [Collections and acquisitions](COLLECTIONS.md)",
        "",
        "Counts refer to structural resource records. Equal bytes can belong to different resources. An external record has no local file.",
        "",
        "| Category | Records | Review | JSON |",
        "|---|---:|---:|---|",
    ]
    index = {}
    for category, items in sorted(groups.items()):
        token = (
            re.sub("[^a-z0-9-]", "-", category.lower())[:40] + "-" + short(category)[:8]
        )
        name = "categories/" + token
        index[category] = dict(
            count=len(items), records=name + ".json", guide=name + ".md"
        )
        out[name + ".json"] = encode(
            [
                {
                    k: r[k]
                    for k in ("id", "title", "path", "status", "collection", "summary")
                }
                for r in items
            ]
        )
        cat.append(
            f"| [{plain(category)}]({name}.md) | {len(items):,} | {sum(bool(r['issues']) for r in items):,} | [Records]({name}.json) |"
        )
        page = [
            "# " + plain(category).capitalize(),
            "",
            "[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)",
            "",
        ]
        for r in sorted(items, key=lambda x: (x["title"].lower(), x["id"])):
            page += [
                f"## {plain(r['title'])}",
                "",
                " · ".join(
                    [
                        r["id"],
                        str(r["files"]) + (" file" if r["files"] == 1 else " files"),
                        r["status"],
                        plain(r["basis"]),
                    ]
                ),
                "",
                plain(r["path"]),
                "",
                plain(r["summary"] or "Description pending."),
                "",
            ]
            if profile.compat and r["path"] in snap.rows:
                from urllib.parse import quote

                url = (
                    f"https://github.com/sonomaserena/a-common-place/blob/{snap.rev}/"
                    + quote(r["path"], errors="surrogateescape")
                )
                page.extend([f"[Open pinned source]({url})", ""])
            if r["issues"]:
                page += ["Review — " + plain(", ".join(r["issues"])), ""]
            for k in ("example", "boundary", "evidence"):
                if k in r.get("editorial", {}):
                    page += [f"**{k.title()}** — " + plain(r["editorial"][k]), ""]
        out[name + ".md"] = md(page)
    out["index.json"] = encode(index)
    out["CATALOG.md"] = md(cat)
    out["START.md"] = md(start)
    coll = [
        "# Collections and source snapshots",
        "",
        "[Start](START.md) · [Category lists](CATALOG.md)",
        "",
    ]
    for c in profile.collections:
        coll += [
            f"## {plain(c['title'])}",
            "",
            plain(c["capability"]),
            "",
            plain(c["availability"]),
            "",
            f"[Collection record](catalog/index/collections/{c['id']}.json) · "
            + plain(c["entrypoint"]),
            "",
        ]
    if profile.upstream:
        coll += [
            "## Imported source trees",
            "",
            "| Source | Path | Revision | Recorded rights |",
            "|---|---|---|---|",
        ]
    for path, s in sorted(profile.upstream.items()):
        coll.append(
            "| "
            + " | ".join(
                map(plain, [s["repository"], path, s["commit"][:12], s["license"]])
            )
            + " |"
        )
    if not profile.collections:
        coll += [
            "## Top-level locations",
            "",
            "| Location | File paths |",
            "|---|---:|",
        ]
        coll.extend(
            f"| {plain(k)} | {n} |"
            for k, n in sorted(
                Counter(
                    r["path"].split("/")[0] if "/" in r["path"] else "(root)"
                    for r in rows
                ).items()
            )
        )
    out["COLLECTIONS.md"] = md(coll)
    out["INVENTORY.md"] = md(
        [
            "# Master inventory",
            "",
            "[All tracked paths and tree IDs](inventory.json) · [Duplicate groups](duplicates.json) · [Catalog](CATALOG.md)",
            "",
            "| Structural file type | Paths |",
            "|---|---:|",
        ]
        + [f"| {plain(k)} | {v:,} |" for k, v in sorted(report["kinds"].items())]
    )
    out["REVIEW.md"] = md(
        [
            "# Editorial review",
            "",
            "[Machine-readable queue](review.json) · [Catalog](CATALOG.md)",
            "",
            "A record can have multiple flags. Inspect the source before supplying a summary.",
            "",
            "| ID | Reason | Source |",
            "|---|---|---|",
        ]
        + [
            f"| {r['id']} | {plain(', '.join(r['issues']))} | {plain(r['path'])} |"
            for r in review
        ]
    )
    verify = [
        "# Verification and reconciliation",
        "",
        f"Commit `{snap.rev}`  ",
        f"Tree `{snap.tree}`",
        "",
        "Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.",
        "",
        "This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.",
        "",
        "| Measure | Count |",
        "|---|---:|",
    ]
    for k, v in {**counts, **profile.checks}.items():
        verify.append(
            f"| {k.replace('_', ' ').capitalize()} | {len(v) if isinstance(v, list) else v:,} |"
        )
    verify += ["", "## Review reasons", "", "Counts overlap.", ""] + [
        f"- {plain(k)} — {n:,}" for k, n in sorted(report["issues"].items())
    ]
    verify += ["", "[Machine report](verification.json) · [Start](START.md)"]
    if profile.drift is not None:
        verify += [
            "",
            "## Historical review coverage",
            "",
            f"The [legacy audit comparison](audit-delta.json) lists {len(profile.drift['changes']):,} changed paths under the original review scopes. File discovery does not advance that editorial baseline. This list and the resource review queue can overlap.",
        ]
    out["VERIFICATION.md"] = md(verify)
    for name, body in out.items():
        require(
            ".." not in PurePosixPath(name).parts
            and not name.startswith("/")
            and "\\" not in name,
            "Unsafe output path",
        )
        if name.endswith(".md") and not name.startswith("catalog/"):
            for link in re.findall(rb"(?<!\\)\]\(([^)]+)\)", body):
                import posixpath

                if link.startswith(
                    f"https://github.com/sonomaserena/a-common-place/blob/{snap.rev}/".encode()
                ):
                    continue
                target = posixpath.normpath(
                    posixpath.join(posixpath.dirname(name), link.decode())
                )
                require(target in out, "Broken generated link " + target)
    return out, counts
