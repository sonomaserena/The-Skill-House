#!/usr/bin/env python3
"""Frozen property grader for the clean-markdown skill-vs-no-skill trial.

Usage: python3 grade.py CASE OUTPUT.md SOURCE_FIXTURE
CASE is e1 or e2. Prints JSON with one boolean per property and exits 0.
It checks observable properties of a delivered file only. It does not read
the response text (the verification-claim property is graded by hand) and it
is independent of validate_md.py, though both derive from the user's rules.
"""
import difflib
import json
import re
import sys

FORBIDDEN = set([0x00A0, 0x1680, 0x202F, 0x205F, 0x3000, 0x00AD, 0x180E, 0x200B,
                 0x200C, 0x200E, 0x200F, 0x2028, 0x2029, 0xFEFF, 0xFFFD])
FORBIDDEN |= set(range(0x2000, 0x200B)) | set(range(0x202A, 0x202F))
FORBIDDEN |= set(range(0x2060, 0x2065)) | set(range(0x2066, 0x206A)) | set(range(0x80, 0xA0))
INVISIBLE_SRC = re.compile("[\u200b\u200c\u200d\u2060\ufeff\u00ad]")


def split_regions(text):
    """Return (lines, in_code flags, front-matter end index or -1)."""
    lines = text.split("\n")
    fm_end = -1
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                fm_end = j
                break
    flags, fence = [], None
    for i, line in enumerate(lines):
        m = re.match(r"^\s*(`{3,}|~{3,})", line)
        if i <= fm_end:
            flags.append("fm")
        elif fence:
            flags.append("code")
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line.strip()[len(m.group(1)):].strip():
                fence = None
                flags[-1] = "fence"
        elif m:
            fence = m.group(1)
            flags.append("fence")
        else:
            flags.append("text")
    return lines, flags, fm_end


def strip_inline_code(s):
    return re.sub(r"(`+)(.+?)\1", "", s)


def words(text):
    lines, flags, _ = split_regions(text)
    kept = [l for l, f in zip(lines, flags) if f in ("text", "code")]
    t = INVISIBLE_SRC.sub("", "\n".join(kept)).replace("\u00a0", " ")
    return re.findall(r"[^\W_]+", t)


def grade(case, out, src):
    lines, flags, fm_end = split_regions(out)
    body = [(i, l) for i, (l, f) in enumerate(zip(lines, flags)) if f == "text"]
    p = {}
    p["no_forbidden_chars"] = not any(ord(c) in FORBIDDEN for c in out)
    p["no_tabs_outside_code"] = not any("\t" in l for _, l in body)
    p["no_trailing_whitespace"] = not any(l != l.rstrip(" \t") for _, l in body)
    p["single_blank_lines"] = "\n\n\n" not in out
    p["one_final_newline"] = out.endswith("\n") and not out.endswith("\n\n")
    heads = []
    for i, l in body:
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", l)
        if m:
            heads.append((len(m.group(1)), m.group(2)))
    fm_title = fm_end > 0 and any(re.match(r"^title\s*:", l) for l in lines[1:fm_end])
    h1 = sum(1 for lv, _ in heads if lv == 1)
    p["exactly_one_title"] = (h1 == 1 and not fm_title) or (h1 == 0 and fm_title)
    ok, prev = bool(heads), (1 if fm_title else 0)
    for lv, _ in heads:
        if lv > prev + 1:
            ok = False
        prev = lv
    p["no_skipped_heading_levels"] = ok
    p["no_emphasis_in_headings"] = bool(heads) and not any(re.search(r"\*|(^|\s)_|_($|\s)", t) for _, t in heads)
    p["no_heading_end_punctuation"] = bool(heads) and not any(re.search(r"[.,;:!]$", t) for _, t in heads)
    redundant = False
    for i, l in body:
        s = strip_inline_code(l)
        for m in re.finditer(r"\\([.,;:!'\"-])", s):
            if m.group(1) == "." and re.fullmatch(r"\s*\d{1,9}", s[:m.start()]):
                continue
            redundant = True
    p["no_redundant_escapes"] = not redundant
    p["bullets_use_dash"] = not any(re.match(r"^\s*[*+\u25cf\u2022]\s", l) for _, l in body)
    tables, cur = [], []
    for i, l in body + [(None, "")]:
        if "|" in strip_inline_code(l).replace("\\|", ""):
            cur.append(l)
        else:
            if len(cur) >= 2:
                tables.append(cur)
            cur = []
    tok = True
    for t in tables:
        widths = set()
        for row in t:
            r = row.strip()
            if not (r.startswith("|") and r.endswith("|") and not r.endswith("\\|")):
                tok = False
            widths.add(len(re.findall(r"(?<!\\)\|", r)) - 1)
        if len(widths) != 1 or "**" in t[0] or not re.fullmatch(r"\|(\s*:?-{3,}:?\s*\|)+", t[1].strip()):
            tok = False
    p["tables_balanced_unbolded"] = bool(tables) and tok
    a, b = words(src), words(out)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    matched = sum(bl.size for bl in sm.get_matching_blocks())
    p["no_words_lost"] = matched == len(a)
    p["at_most_3_words_added"] = len(b) - matched <= 3
    detail = {"source_words": len(a), "output_words": len(b), "matched": matched,
              "headings": heads, "tables": len(tables)}
    if case == "e1":
        line = next((l for _, l in body if "That is the year" in l), "")
        p["year_line_not_a_list"] = bool(line) and not re.match(r"^\s*\d+[.)]\s", line)
        code = "\n".join(l for l, f in zip(lines, flags) if f == "code")
        p["code_tab_preserved"] = "\tpython3 -m larkspur.import data/" in code
        opens = [l for l, f in zip(lines, flags) if f == "fence" and re.match(r"^\s*`{3,}\S", l)]
        p["fence_has_language"] = bool(opens)
    elif case == "e2":
        texts = {re.sub(r"[*_`]", "", t).strip(): lv for lv, t in heads}
        p["sections_are_headings"] = all(texts.get(n) == 2 for n in ("Attendees", "Decisions", "Budget"))
        p["typography_preserved"] = all(s in out for s in ("\u201cSprout\u201d", "\u2014", "\u2013", "\U0001F331"))
        p["table_3x3"] = any(len(t) == 4 and len(re.findall(r"(?<!\\)\|", t[0])) == 4 for t in tables)
    else:
        raise SystemExit("CASE must be e1 or e2")
    return {"case": case, "passed": sum(p.values()), "total": len(p), "properties": p, "detail": detail}


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    case, out_path, src_path = sys.argv[1:]
    out = open(out_path, encoding="utf-8").read()
    src = open(src_path, encoding="utf-8").read()
    print(json.dumps(grade(case, out, src), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
