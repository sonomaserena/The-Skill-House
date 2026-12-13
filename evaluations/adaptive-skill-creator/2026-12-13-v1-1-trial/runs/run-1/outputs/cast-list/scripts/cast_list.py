#!/usr/bin/env python3
"""Turn a character CSV (name, birth_year, town, role) into a Markdown cast list.

Groups characters by town (towns in alphabetical order), oldest first within
each town. Ties on birth year keep the CSV's row order. Rows whose birth year is
blank or not a plain whole number go last in their town, in row order, with the
original text shown. Nothing is invented: blank values are shown as missing.

Usage: cast_list.py INPUT.csv [-o OUTPUT.md] [--title TITLE]
Exit codes: 0 written (warnings, if any, on stderr); 1 unusable input.
"""
import argparse
import csv
import io
import re
import sys
from pathlib import Path

REQUIRED = ("name", "birth_year", "town", "role")
NO_TOWN = "No town listed"
MD_SPECIAL = re.compile(r"([\\`*_\[\]<>|])")


def md(text):
    """Escape characters that would change inline Markdown formatting."""
    return MD_SPECIAL.sub(r"\\\1", text)


def read_rows(path):
    try:
        raw = Path(path).read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as exc:
        raise ValueError(f"cannot read {path}: {exc}")
    reader = csv.reader(io.StringIO(raw, newline=""))
    header = next(reader, None)
    if header is None or not any(cell.strip() for cell in header):
        raise ValueError("the file is empty; expected a header row: " + ",".join(REQUIRED))
    keys = [cell.strip().lower() for cell in header]
    missing = [col for col in REQUIRED if col not in keys]
    if missing:
        raise ValueError(f"missing required column(s): {', '.join(missing)}; found: {', '.join(keys)}")
    warnings = []
    extra = [k for k in keys if k not in REQUIRED and k]
    if extra:
        warnings.append(f"ignored extra column(s): {', '.join(extra)}")
    index = {col: keys.index(col) for col in REQUIRED}
    rows = []
    for cells in reader:
        line_no = reader.line_num
        if not any(cell.strip() for cell in cells):
            continue
        if len(cells) != len(keys):
            warnings.append(f"line {line_no}: expected {len(keys)} fields, found {len(cells)}")
        row = {col: (cells[i].strip() if i < len(cells) else "") for col, i in index.items()}
        row["line"] = line_no
        rows.append(row)
    return rows, warnings


def build(rows, warnings, title):
    towns = {}
    for order, row in enumerate(rows):
        if not row["name"]:
            warnings.append(f"line {row['line']}: name is blank")
        year = row["birth_year"]
        if re.fullmatch(r"\d{1,4}", year):
            sort_key = (0, int(year), order)
        else:
            sort_key = (1, 0, order)
            problem = f"birth_year {year!r} is not a whole year" if year else "birth_year is blank"
            warnings.append(f"line {row['line']}: {problem}; listed last in its town")
        town = row["town"] or NO_TOWN
        if not row["town"]:
            warnings.append(f"line {row['line']}: town is blank; grouped under '{NO_TOWN}'")
        towns.setdefault(town, []).append((sort_key, row))

    folded = {}
    for town in towns:
        folded.setdefault(" ".join(town.split()).casefold(), []).append(town)
    for variants in folded.values():
        if len(variants) > 1:
            warnings.append("towns that differ only in case or spacing were kept separate: "
                            + ", ".join(repr(v) for v in sorted(variants)))

    named = sorted((t for t in towns if t != NO_TOWN), key=lambda t: (t.casefold(), t))
    order = named + ([NO_TOWN] if NO_TOWN in towns else [])
    lines = [f"# {md(title)}", ""]
    if not rows:
        lines += ["_No characters found._", ""]
        warnings.append("no character rows found")
    for town in order:
        lines += [f"## {md(town)}", ""]
        for _, row in sorted(towns[town], key=lambda item: item[0]):
            name = md(row["name"]) if row["name"] else "(name missing)"
            year = row["birth_year"]
            born = f"b. {md(year)}" if year else "birth year unknown"
            entry = f"- **{name}** ({born})"
            if row["role"]:
                entry += f" — {md(row['role'])}"
            lines.append(entry)
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input")
    parser.add_argument("-o", "--output", help="write here instead of stdout")
    parser.add_argument("--title", default="Cast List")
    args = parser.parse_args(argv)
    try:
        rows, warnings = read_rows(args.input)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    text = build(rows, warnings, args.title)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
