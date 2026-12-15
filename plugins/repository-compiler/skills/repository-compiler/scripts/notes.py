#!/usr/bin/env python3
"""Prepare and check description notes (enrichment) for a compiled library.

    python3 notes.py draft LIBRARY NOTES.json [--scope SCOPE] [--limit N]
    python3 notes.py check NOTES.json LIBRARY

draft  writes a notes file with each record's id and exact fingerprint filled in
       and the summary left blank, and prints a worklist: title, entry path,
       member files, current text and flags for every record in it. Scopes:
         needs-description  records flagged "needs description" (default)
         stale              notes the library rejected because the files changed
         extracted          records whose text is an unreviewed excerpt
         all                every record above
       An existing NOTES.json is never overwritten.

check  confirms a filled notes file will be accepted: the shape the compiler
       requires, ids that exist, fingerprints that match the current library,
       evidence paths that belong to the record, and a file kept outside the
       library folder. Warns about summaries that are long, several sentences,
       or that only restate the file name.

Exit 0 when nothing blocks, 1 when something does, 2 for a usage error.
Only reads the library; draft writes NOTES.json and nothing else.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ALLOWED = {"summary", "by", "fingerprint", "category", "evidence"}
REQUIRED = ("summary", "by", "fingerprint")
STALE = "enrichment references earlier content"


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"{path} not found")
    except json.JSONDecodeError as e:
        raise SystemExit(f"{path} is not valid JSON: {e}")


def library(folder: Path):
    if not (folder / ".repository-compiler.json").is_file():
        raise SystemExit(
            f"{folder} is not a compiled library (no .repository-compiler.json inside). "
            "Point at the folder that holds START.md."
        )
    registry = load(folder / "registry.json")
    inventory = load(folder / "inventory.json")
    review = load(folder / "review.json")
    records = {r["id"]: r for r in registry["resources"]}
    members: dict[str, list[str]] = {}
    for row in inventory["entries"]:
        rid = row.get("resource_id")
        if rid:
            members.setdefault(rid, []).append(row["path"])
    edits_path = folder / "enrichment.json"
    edits = load(edits_path) if edits_path.is_file() else {}
    return records, members, review, edits, registry.get("source", {})


def pick(records, review, scope):
    flagged = {item["id"]: item["issues"] for item in review}
    chosen = []
    for rid, r in records.items():
        issues = flagged.get(rid, r.get("issues", []))
        if r.get("kind") == "external":
            continue
        wants = {
            "needs-description": "needs description" in issues,
            "stale": STALE in issues,
            "extracted": r.get("status") == "extracted",
        }
        if scope == "all" and any(wants.values()) or wants.get(scope):
            chosen.append(rid)
    # Entrypoints people reach for first: skills, guides, packages, then documents.
    order = {"skill": 0, "guide": 1, "package": 2, "document": 3}
    chosen.sort(key=lambda i: (order.get(records[i].get("kind"), 9), records[i]["path"]))
    return chosen


def draft(args) -> int:
    folder = Path(args.library).resolve()
    out = Path(args.notes).resolve()
    if out.is_relative_to(folder):
        raise SystemExit("Keep the notes file outside the library folder; the compiler refuses unexpected files there.")
    if out.exists():
        raise SystemExit(f"{out} already exists; choose a new name or run check on it.")
    records, members, review, edits, source = library(folder)
    chosen = pick(records, review, args.scope)
    if args.limit:
        chosen = chosen[: args.limit]
    skeleton = {
        rid: {
            "fingerprint": records[rid]["fingerprint"],
            "by": "",
            "summary": "",
            "evidence": (records[rid]["path"] if records[rid]["path"] in members.get(rid, [])
                         else (members.get(rid) or [records[rid]["path"]])[0]),
        }
        for rid in chosen
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(skeleton, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    worklist = []
    for rid in chosen:
        r = records[rid]
        item = {
            "id": rid,
            "title": r.get("title"),
            "kind": r.get("kind"),
            "category": r.get("category"),
            "path": r["path"],
            "files": members.get(rid, [])[:25],
            "file_count": r.get("files"),
            "current_text": r.get("summary", ""),
            "flags": r.get("issues", []),
        }
        if rid in edits:
            item["earlier_note"] = edits[rid].get("summary")
        worklist.append(item)
    print(json.dumps({
        "commit": source.get("commit"),
        "notes_file": str(out),
        "scope": args.scope,
        "records": len(chosen),
        "worklist": worklist,
    }, indent=2, ensure_ascii=False))
    print(f"Wrote {len(chosen)} blank note(s) to {out}. Fill summary and by; delete any you cannot support.",
          file=sys.stderr)
    return 0


def sentences(text: str) -> int:
    return len([s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'“(])", text.strip()) if s])


def check(args) -> int:
    notes_path = Path(args.notes).resolve()
    folder = Path(args.library).resolve()
    records, members, review, edits, source = library(folder)
    errors: list[str] = []
    warnings: list[str] = []
    if notes_path.is_relative_to(folder):
        errors.append("the notes file is inside the library folder; move it outside before updating")
    notes = load(notes_path)
    if not isinstance(notes, dict):
        print(json.dumps({"errors": ["expected a JSON object keyed by resource id"]}, indent=2))
        return 1
    categories = sorted({r.get("category") for r in records.values() if r.get("category")})
    new_categories: dict[str, int] = {}
    for rid, note in notes.items():
        where = f"{rid}:"
        if not isinstance(note, dict):
            errors.append(f"{where} each note must be a JSON object")
            continue
        extra = set(note) - ALLOWED
        if extra:
            errors.append(f"{where} remove {sorted(extra)}; only {sorted(ALLOWED)} are accepted")
        for key in ALLOWED & set(note):
            if not isinstance(note[key], str) or not note[key].strip():
                errors.append(f"{where} {key} must be non-empty text (delete the note if you cannot fill it)")
        for key in REQUIRED:
            if key not in note:
                errors.append(f"{where} missing {key}")
        record = records.get(rid)
        if record is None:
            errors.append(f"{where} no record with this id in the library (it would sit in the queue as 'resource absent')")
            continue
        if note.get("fingerprint") and note["fingerprint"] != record["fingerprint"]:
            errors.append(
                f"{where} fingerprint does not match {record['path']}; the files changed or the value was "
                "retyped. Run draft again rather than editing it by hand"
            )
        ev = note.get("evidence")
        if isinstance(ev, str) and ev.strip():
            mine = members.get(rid, [])
            if record.get("kind") == "external":
                pass
            elif ev not in mine and ev != record["path"]:
                owner = next((k for k, v in members.items() if ev in v), None)
                if owner:
                    warnings.append(f"{where} evidence {ev} belongs to another record ({owner})")
                else:
                    errors.append(f"{where} evidence {ev} is not a tracked file in this library")
        summary = note.get("summary") if isinstance(note.get("summary"), str) else ""
        if summary:
            if len(summary) > 280:
                warnings.append(f"{where} summary is {len(summary)} characters; aim for one sentence")
            if sentences(summary) > 1:
                warnings.append(f"{where} summary has several sentences; the catalog expects one")
            base = Path(record["path"]).stem.lower().replace("-", " ").replace("_", " ")
            plain = summary.lower().rstrip(".")
            if plain in {base, (record.get("title") or "").lower(), f"the {base} file", f"this is the {base} file"}:
                warnings.append(f"{where} summary only restates the name; say what it is for")
            if re.search(r"\b(TODO|TBD|lorem ipsum)\b", summary, re.I):
                errors.append(f"{where} summary is a placeholder")
        cat = note.get("category")
        if isinstance(cat, str) and cat and cat not in categories:
            new_categories[cat] = new_categories.get(cat, 0) + 1
    for cat, n in sorted(new_categories.items()):
        if n == 1:
            warnings.append(f"category '{cat}' is new and used once; a one-off category is usually noise")
    print(json.dumps({
        "commit": source.get("commit"),
        "notes": len(notes),
        "errors": errors,
        "warnings": warnings,
        "new_categories": new_categories,
        "existing_categories": categories,
    }, indent=2, ensure_ascii=False))
    if errors:
        print(f"BLOCKED: {len(errors)} problem(s) to fix before updating.", file=sys.stderr)
        return 1
    print(f"OK: {len(notes)} note(s) ready; {len(warnings)} warning(s).", file=sys.stderr)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("draft")
    d.add_argument("library")
    d.add_argument("notes")
    d.add_argument("--scope", choices=["needs-description", "stale", "extracted", "all"], default="needs-description")
    d.add_argument("--limit", type=int, default=0)
    c = sub.add_parser("check")
    c.add_argument("notes")
    c.add_argument("library")
    args = parser.parse_args()
    return draft(args) if args.command == "draft" else check(args)


if __name__ == "__main__":
    sys.exit(main())
