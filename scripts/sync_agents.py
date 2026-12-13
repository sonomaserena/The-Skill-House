#!/usr/bin/env python3
"""Generate Claude Code subagents in .claude/agents/ from the portable roles in agents/.

Usage:
    python3 scripts/sync_agents.py          # write the generated files
    python3 scripts/sync_agents.py --check  # exit 1 if they are missing or stale
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "agents"
TARGET = ROOT / ".claude" / "agents"
PREFIX = "skill-house-"

# Portable capabilities -> Claude Code tool names.
CLAUDE_TOOLS = {
    "read": ["Read", "Grep", "Glob"],
    "shell": ["Bash"],
    "write": ["Write", "Edit"],
    "web": ["WebFetch", "WebSearch"],
}
REQUIRED = ("name", "role", "description", "question", "capabilities", "writes")


def load_role(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path.name}: missing frontmatter")
    head, body = text[4:].split("\n---\n", 1)
    meta = yaml.safe_load(head)
    missing = [k for k in REQUIRED if k not in meta]
    if missing:
        raise ValueError(f"{path.name}: missing {', '.join(missing)}")
    if meta["name"] != path.stem:
        raise ValueError(f"{path.name}: name '{meta['name']}' must match the file name")
    unknown = set(meta["capabilities"]) - set(CLAUDE_TOOLS)
    if unknown:
        raise ValueError(f"{path.name}: unknown capabilities {sorted(unknown)}")
    return meta, body.lstrip("\n")


def render(meta: dict, body: str, source: Path) -> str:
    tools = [t for cap in meta["capabilities"] for t in CLAUDE_TOOLS[cap]]
    head = {
        "name": PREFIX + meta["name"],
        "description": meta["description"],
        "tools": ", ".join(tools),
    }
    front = yaml.safe_dump(head, sort_keys=False, allow_unicode=True, width=10_000).strip()
    note = (f"<!-- Generated from {source.relative_to(ROOT).as_posix()} by scripts/sync_agents.py. "
            f"Edit the source, not this file. -->\n\n")
    writes = ", ".join(f"`{w}`" for w in meta["writes"])
    preface = (f"Central question: *{meta['question']}*\n\n"
               f"Write only to {writes}. Read `AGENTS.md` before starting.\n\n")
    return f"---\n{front}\n---\n\n{note}{preface}{body}"


def main(argv: list[str]) -> int:
    check = "--check" in argv
    expected: dict[Path, str] = {}
    try:
        for path in sorted(SOURCE.glob("*.md")):
            if path.name == "README.md":
                continue
            meta, body = load_role(path)
            expected[TARGET / f"{PREFIX}{meta['name']}.md"] = render(meta, body, path)
    except ValueError as exc:
        print(exc)
        return 1

    existing = set(TARGET.glob(f"{PREFIX}*.md")) if TARGET.is_dir() else set()
    if check:
        problems = [f"{p.relative_to(ROOT)} is missing or stale; run scripts/sync_agents.py"
                    for p, text in expected.items()
                    if not p.is_file() or p.read_text(encoding="utf-8") != text]
        problems += [f"{p.relative_to(ROOT)} has no source in agents/" for p in existing - set(expected)]
        for line in problems:
            print(line)
        return 1 if problems else 0

    TARGET.mkdir(parents=True, exist_ok=True)
    for path, text in expected.items():
        path.write_text(text, encoding="utf-8")
    for stale in existing - set(expected):
        stale.unlink()
    print(f"wrote {len(expected)} agents to {TARGET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
