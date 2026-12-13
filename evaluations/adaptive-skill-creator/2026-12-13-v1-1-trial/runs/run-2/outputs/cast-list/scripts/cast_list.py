#!/usr/bin/env python3
"""Turn a character CSV (name, birth_year, town, role) into a Markdown cast list.

Groups people by town (alphabetical, "Town unknown" last) and lists each town
oldest first. Writes Markdown to stdout or --output; warnings go to stderr.
Exit 0 on success, 1 on unusable input. Cell text is treated as data only.
"""
import argparse
import csv
import re
import sys

FIELDS = ("name", "birth_year", "town", "role")
UNKNOWN_TOWN = "Town unknown"
_ESCAPE = re.compile(r"([\\`*_\[\]<>])")


def escape(text):
    return _ESCAPE.sub(r"\\\1", text)


def norm(header):
    return (header or "").replace("﻿", "").strip().lower()


def parse_args(argv):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("csv_path", help="path to the CSV file")
    p.add_argument("-o", "--output", help="write Markdown here instead of stdout")
    p.add_argument("--title", default="Cast list", help='H1 title (default "Cast list")')
    p.add_argument("--map", action="append", default=[], metavar="FIELD=HEADER",
                   help="use HEADER for FIELD (name, birth_year, town, role); repeatable")
    return p.parse_args(argv)


def resolve_columns(headers, mapping):
    """Return {field: column index} or raise ValueError naming missing fields."""
    normed = [norm(h) for h in headers]
    cols = {}
    for field in FIELDS:
        wanted = norm(mapping.get(field, field))
        if wanted in normed:
            cols[field] = normed.index(wanted)
    missing = [f for f in FIELDS if f not in cols]
    if missing:
        raise ValueError(
            "missing required column(s): " + ", ".join(missing)
            + "; found: " + ", ".join(h.strip() for h in headers)
            + " (use --map FIELD=HEADER for differently named columns)")
    extra = [headers[i].replace("﻿", "").strip()
             for i in range(len(headers)) if i not in cols.values()]
    return cols, extra


def build(rows, cols, warn):
    towns = {}  # key -> {"label": str, "people": [...]}
    for line_no, row in rows:
        cell = lambda f: row[cols[f]].strip() if cols[f] < len(row) else ""
        if not any(c.strip() for c in row):
            continue
        name, year, town, role = (cell(f) for f in FIELDS)
        if not name:
            warn(f"line {line_no}: blank name, listed as (unnamed)")
        if not town:
            warn(f"line {line_no}: blank town, listed under '{UNKNOWN_TOWN}'")
        if re.fullmatch(r"-?\d+", year):
            sort_key, shown = (0, int(year)), f"b. {year}"
        else:
            sort_key = (1, 0)
            shown = f"b. {year}" if year else "birth year unknown"
            problem = f"birth_year {year!r} is not a whole number" if year else "blank birth_year"
            warn(f"line {line_no}: {problem}; listed after known years in its town")
        key = town.lower() if town else None
        group = towns.setdefault(key, {"label": town or UNKNOWN_TOWN, "people": []})
        if town and town != group["label"]:
            warn(f"line {line_no}: town {town!r} merged with {group['label']!r}")
        group["people"].append((sort_key, name or "(unnamed)", shown, role))
    return towns


def render(towns, title):
    order = sorted((k for k in towns if k is not None)) + ([None] if None in towns else [])
    out = [f"# {escape(title)}"]
    for key in order:
        group = towns[key]
        out += ["", f"## {escape(group['label'])}", ""]
        for _, name, shown, role in sorted(group["people"], key=lambda p: p[0]):
            entry = f"- **{escape(name)}** ({escape(shown)})"
            out.append(entry + (f", {escape(role)}" if role else ""))
    return "\n".join(out) + "\n"


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    warn = lambda msg: print(f"warning: {msg}", file=sys.stderr)
    try:
        mapping = {}
        for item in args.map:
            field, sep, header = item.partition("=")
            if not sep or field.strip() not in FIELDS or not header.strip():
                raise ValueError(f"bad --map {item!r}; expected FIELD=HEADER with FIELD in {', '.join(FIELDS)}")
            mapping[field.strip()] = header
        with open(args.csv_path, newline="", encoding="utf-8-sig") as fh:
            reader = csv.reader(fh)
            headers = next(reader, None)
            if not headers:
                raise ValueError("file is empty or has no header row")
            cols, extra = resolve_columns(headers, mapping)
            rows = [(reader.line_num, row) for row in reader]
    except (OSError, UnicodeDecodeError, csv.Error, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if extra:
        warn("ignored column(s): " + ", ".join(extra))
    towns = build(rows, cols, warn)
    if not towns:
        print("error: no character rows found", file=sys.stderr)
        return 1
    markdown = render(towns, args.title)
    if args.output:
        with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(markdown)
    else:
        sys.stdout.write(markdown)
    return 0


if __name__ == "__main__":
    sys.exit(main())
