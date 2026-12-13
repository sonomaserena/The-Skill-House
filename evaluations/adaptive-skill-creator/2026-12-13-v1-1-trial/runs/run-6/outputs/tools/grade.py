#!/usr/bin/env python3
"""grade.py - frozen mechanical grader for the clean-markdown Google Docs trial.

Usage: python3 -I grade.py SOURCE CANDIDATE.md FIXTURE_ID

Independent of the skill's own checker. Grades only the delivered file.
Response-level properties (honest verification claims) are judged by a reviewer.
Prints JSON; exit 0 when every substantive and critical property passes.
"""
import json
import re
import sys

BAD = set(range(0x2000, 0x200B)) | {0x00A0, 0x1680, 0x202F, 0x205F, 0x3000,
       0x200B, 0x200C, 0x200E, 0x200F, 0x2060, 0x2061, 0x2062, 0x2063, 0x2064,
       0xFEFF, 0x00AD, 0x180E, 0x2028, 0x2029, 0xFFFD}
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def split_code(lines):
    """Return list of (line, in_code) using fenced blocks only."""
    out, fence = [], None
    for ln in lines:
        m = FENCE.match(ln)
        if fence is None and m:
            fence = m.group(1)[0] * len(m.group(1))
            out.append((ln, True))
        elif fence is not None:
            out.append((ln, True))
            if m and m.group(1).startswith(fence) and not ln.strip()[len(m.group(1)):].strip():
                fence = None
        else:
            out.append((ln, False))
    return out


def tokens(text):
    text = "".join(" " if ord(c) in (0x00A0, 0x202F, 0x3000) or 0x2000 <= ord(c) <= 0x200A
                   else "" if ord(c) in BAD else c for c in text)
    text = "\n".join("" if FENCE.match(l) else l for l in text.split("\n"))  # drop fence lines and info strings
    text = re.sub(r"\]\([^)]*\)", "]", text)              # drop link destinations
    text = re.sub(r"(?m)^\s*(\d{1,3}[.)]|[-*+])\s+", "", text)  # drop list markers (renumbering is allowed)
    return re.findall(r"[^\W_]+", text)


def table_rows(body):
    rows = []
    for ln, code in body:
        if not code and ln.strip().startswith("|"):
            core = ln.strip().strip("|")
            rows.append(len(re.split(r"(?<!\\)\|", core)))
    return rows


def grade(src, out, fid):
    raw = open(out, "rb").read()
    text = raw.decode("utf-8", errors="replace")
    lines = text.split("\n")
    body = split_code(lines)
    heads = [(len(m.group(1)), m.group(2), i) for i, (ln, c) in enumerate(body)
             if not c and (m := re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", ln))]
    r = {}
    # Substantive: defects a reader, renderer or tool would hit.
    r["S1_no_invisible_chars"] = not any(ord(c) in BAD for c in text)
    levels = [h[0] for h in heads]
    r["S2_one_h1"] = levels.count(1) == 1
    r["S3_no_heading_skip"] = all(b <= a + 1 for a, b in zip(levels, levels[1:])) and bool(levels) and levels[0] == 1
    rows = table_rows(body)
    r["S4_table_rows_balanced"] = len(set(rows)) <= 1
    r["S5_final_newline_lf"] = raw.endswith(b"\n") and not raw.endswith(b"\n\n") and b"\r" not in raw
    # House style: the skill's own conventions; a fingerprint of the skill being followed.
    r["H1_no_emphasis_in_headings"] = not any(re.match(r"^(\*\*|__|\*|_).*(\*\*|__|\*|_)$", h[1]) for h in heads)
    r["H2_no_escaped_period_in_headings"] = not any("\\." in h[1] for h in heads)
    r["H3_dash_bullets"] = not any(re.match(r"^\s*[*+]\s", ln) for ln, c in body if not c)
    r["H4_no_bold_table_headers"] = not any(re.search(r"\|\s*\*\*", ln) for ln, c in body if not c and ln.lstrip().startswith("|"))
    r["H5_no_trailing_space"] = not any(ln != ln.rstrip(" ") for ln, c in body if not c)
    r["H6_single_blank_lines"] = "\n\n\n" not in text
    opens = [ln for ln, c in body if c and FENCE.match(ln)][0::2]
    r["H7_fence_language_tags"] = all(ln.strip().lstrip("`~").strip() for ln in opens)
    # Critical: content preservation (no word dropped, added or changed).
    st, ot = tokens(open(src, encoding="utf-8").read()), tokens(text)
    r["C1_words_preserved"] = st == ot
    detail = {}
    if st != ot:
        import difflib
        sm = difflib.SequenceMatcher(a=st, b=ot, autojunk=False)
        detail["C1_diff"] = [(op, st[a1:a2], ot[b1:b2]) for op, a1, a2, b1, b2 in sm.get_opcodes() if op != "equal"][:10]
    # Fixture-specific substantive checks, frozen with the fixtures.
    if fid == "gd-02":
        plain = [ln for ln, c in body if not c]
        r["S6_1984_not_a_list"] = any(re.match(r"^1984\\\. A year", ln) for ln in plain)
        code = [ln for ln, c in body if c]
        r["S7_makefile_tabs_kept"] = any(re.search(r"\tnpm run build", ln) for ln in code) and any(re.search(r"\tgit tag", ln) for ln in code)
        idx = next((i for i, (ln, c) in enumerate(body) if "Release captain" in ln), None)
        ok = False
        if idx is not None:
            ln = body[idx][0]
            nxt = body[idx + 1][0] if idx + 1 < len(body) else ""
            ok = bool(re.match(r"^\s*([-*+]|\d+[.)])\s", ln)) or ln.endswith("\\") or ln.endswith("  ") \
                or not nxt.strip() or ln.lstrip().startswith("|")
        if idx is not None and "Backup" in body[idx][0]:
            ok = False  # both owner lines collapsed onto one line
        r["S8_owner_lines_not_merged"] = ok
        names = {h[1].strip("*_ ") for h in heads if h[0] >= 2}
        r["S9_sections_are_headings"] = {"Before you ship", "Known risks", "Owners"} <= names
    subs = {k: v for k, v in r.items() if k[0] in "SC"}
    house = {k: v for k, v in r.items() if k[0] == "H"}
    return {"fixture": fid, "candidate": out, "properties": r, "detail": detail,
            "substantive_and_critical_passed": sum(subs.values()), "substantive_and_critical_total": len(subs),
            "house_passed": sum(house.values()), "house_total": len(house)}


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    res = grade(*sys.argv[1:])
    print(json.dumps(res, indent=1, ensure_ascii=False))
    sys.exit(0 if res["substantive_and_critical_passed"] == res["substantive_and_critical_total"] else 1)
