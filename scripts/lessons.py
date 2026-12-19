#!/usr/bin/env python3
"""Find, read and check the house's lesson records (docs/learning/lessons.json).

Usage:
    python3 scripts/lessons.py find WORD [WORD ...] [--applies-to TAG] [--all]
    python3 scripts/lessons.py show L-001
    python3 scripts/lessons.py list [--applies-to TAG] [--all]
    python3 scripts/lessons.py check

`find` ranks active lessons by how many of the words they contain. A match on
a superseded lesson is replaced by the lesson that superseded it, so a later
correction always wins. Retired lessons only appear with --all.

`check` runs the same structural checks the validator runs. Exit 0 means the
collection is sound, 1 means it isn't.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = Path("docs/learning/lessons.json")
SCHEMA = Path("docs/learning/lessons.schema.json")
WORD_RE = re.compile(r"[a-z0-9]+")


def load(root: Path = ROOT) -> dict:
    return json.loads((root / LESSONS).read_text(encoding="utf-8"))


def check(root: Path = ROOT) -> list[str]:
    """Every problem with the collection at `root`, as readable sentences."""
    from jsonschema import Draft202012Validator

    try:
        data = load(root)
    except (OSError, ValueError) as exc:
        return [f"lessons: cannot read {LESSONS} ({exc.__class__.__name__})"]
    schema = json.loads((root / SCHEMA).read_text(encoding="utf-8"))
    problems = []
    for err in sorted(Draft202012Validator(schema).iter_errors(data), key=str):
        loc = "/".join(str(p) for p in err.absolute_path)
        problems.append(f"lessons: {loc or '(root)'}: {err.message}")
    if problems:
        return problems

    lessons = data["lessons"]
    ids = [lesson["id"] for lesson in lessons]
    by_id = {lesson["id"]: lesson for lesson in lessons}
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"lessons: duplicate id {dup}")
    for lesson in lessons:
        ident = lesson["id"]
        for ev in lesson["evidence"]:
            if not (root / ev["path"]).exists():
                problems.append(f"lessons: {ident} cites missing evidence {ev['path']}")
        status, successor = lesson["status"], lesson.get("superseded_by")
        if status == "superseded":
            if not successor:
                problems.append(f"lessons: {ident} is superseded but names no successor")
            elif successor not in by_id:
                problems.append(f"lessons: {ident} is superseded by unknown {successor}")
            elif successor == ident:
                problems.append(f"lessons: {ident} supersedes itself")
        elif successor:
            problems.append(f"lessons: {ident} names a successor but is {status}")
        if status == "retired" and not lesson.get("retired_because"):
            problems.append(f"lessons: {ident} is retired without a reason")
    for lesson in lessons:
        seen, current = set(), lesson
        while current.get("status") == "superseded" and current.get("superseded_by") in by_id:
            if current["id"] in seen:
                problems.append(f"lessons: supersession loop through {lesson['id']}")
                break
            seen.add(current["id"])
            current = by_id[current["superseded_by"]]
    return problems


def current(lesson: dict, by_id: dict) -> dict:
    """Follow supersession to the lesson that holds now."""
    seen = set()
    while lesson["status"] == "superseded" and lesson.get("superseded_by") in by_id:
        if lesson["id"] in seen:
            break
        seen.add(lesson["id"])
        lesson = by_id[lesson["superseded_by"]]
    return lesson


def words(text: str) -> set[str]:
    return set(WORD_RE.findall(text.lower()))


def find(query: list[str], data: dict, applies_to: str | None = None,
         include_all: bool = False) -> list[tuple[int, dict]]:
    lessons = data["lessons"]
    by_id = {lesson["id"]: lesson for lesson in lessons}
    wanted = words(" ".join(query))
    best: dict[str, int] = {}
    for lesson in lessons:
        text = " ".join([lesson["title"], lesson["lesson"], " ".join(lesson["applies_to"])])
        score = len(wanted & words(text)) if wanted else 1
        if score == 0:
            continue
        holding = lesson if include_all else current(lesson, by_id)
        if holding["status"] == "retired" and not include_all:
            continue
        if applies_to and applies_to not in holding["applies_to"]:
            continue
        best[holding["id"]] = max(best.get(holding["id"], 0), score)
    ranked = sorted(best.items(), key=lambda item: (-item[1], item[0]))
    return [(score, by_id[ident]) for ident, score in ranked]


def render(lesson: dict, full: bool = False) -> str:
    head = f"{lesson['id']} ({lesson['kind']}, {lesson['how_known']}, {lesson['status']}): {lesson['title']}"
    if not full:
        return head
    lines = [head, "", lesson["lesson"], "", f"Limits: {lesson['limits']}",
             f"Applies to: {', '.join(lesson['applies_to'])}", "Evidence:"]
    for ev in lesson["evidence"]:
        lines.append(f"  - {ev['path']}" + (f" ({ev['note']})" if ev.get("note") else ""))
    if lesson.get("superseded_by"):
        lines.append(f"Superseded by {lesson['superseded_by']}")
    if lesson.get("retired_because"):
        lines.append(f"Retired: {lesson['retired_because']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_find = sub.add_parser("find")
    p_find.add_argument("words", nargs="+")
    p_list = sub.add_parser("list")
    p_find.add_argument("--limit", type=int, default=5, help="most lessons to show (default 5)")
    for p in (p_find, p_list):
        p.add_argument("--applies-to")
        p.add_argument("--all", action="store_true", help="include superseded and retired lessons")
    p_show = sub.add_parser("show")
    p_show.add_argument("id")
    sub.add_parser("check")
    args = parser.parse_args(argv)

    if args.command == "check":
        problems = check()
        for problem in problems:
            print(problem)
        print(json.dumps({"ok": not problems, "problems": len(problems)}))
        return 1 if problems else 0

    data = load()
    if args.command == "show":
        by_id = {lesson["id"]: lesson for lesson in data["lessons"]}
        if args.id not in by_id:
            print(f"no lesson {args.id}", file=sys.stderr)
            return 1
        print(render(by_id[args.id], full=True))
        return 0

    query = args.words if args.command == "find" else []
    results = find(query, data, args.applies_to, args.all)
    if not results:
        print("No lesson matches. Try other words, or list --all.")
        return 0
    if args.command == "find":
        results = results[:args.limit]
    for _, lesson in results:
        print(render(lesson, full=args.command == "find"))
        if args.command == "find":
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
