---
name: clean-markdown
description: "Write, clean, and verify Markdown so it renders correctly everywhere: one title, no skipped heading levels, balanced tables, no invisible or garbled characters, no stray backslashes, single blank lines, one final newline. Use this skill whenever you create, edit, convert, or deliver any Markdown, including .md files, READMEs, notes, documentation, templates, research files, prompts saved as Markdown, and text pasted from Word, Google Docs, Notion, pandoc, or a chat window that needs cleaning. Also use it when someone asks for a Markdown template, asks why Markdown renders wrong, or mentions markdownlint, CommonMark, or GitHub Flavored Markdown. Always run its checker before handing over a Markdown file."
---

# Clean Markdown

Clean Markdown renders the same way in GitHub, Obsidian, iA Writer, Typora, static site generators, and plain viewers. It passes markdownlint, and it carries none of the debris that converters leave behind. This skill holds the rules, but the checker script is the real authority. A file is clean when the checker reports zero errors, not when it looks right.

## Workflow

1. Settle the destination before writing, because it decides two things: whether the file gets front matter, and whether raw HTML is acceptable.
2. Write or clean the file following the rules below.
3. Run the checker on it. The next section explains how to get the script.
4. For text that came from a converter, run the safe fixer first, then fix whatever remains by hand.
5. Fix every error. Fix warnings unless the destination genuinely needs the flagged thing. Judge every review item yourself, since those are the checks a script cannot make.
6. Rerun until the checker reports zero errors. If `npx` works, also run markdownlint with the configuration in this skill as a second opinion.
7. Deliver the file. Tell the person in one line that it passed, and name any warning you deliberately left in place and why.

Never hand over a Markdown file that has not been through the checker. If the checker cannot run at all, say so plainly instead of implying the file was verified.

## Getting the Checker

The checker is `validate_md.py`, a Python script that needs only the standard library. Look for it in this order and use the first that works.

1. A `scripts/validate_md.py` file in this skill's folder.
2. Extract it from this SKILL.md on disk, which avoids retyping it:

   ```bash
   SKILL=$(find / -path '*clean-markdown/SKILL.md' 2>/dev/null | head -1)
   sed -n '/^# BEGIN validate_md.py$/,/^# END validate_md.py$/p' "$SKILL" > validate_md.py
   ```

3. If neither exists, write the appendix at the end of this file to `validate_md.py` exactly as shown.

Then run it:

```bash
python3 validate_md.py notes.md                    # check; exit status 1 means errors
python3 validate_md.py notes.md --diff             # preview the safe fixes
python3 validate_md.py notes.md --fix -o clean.md  # write a fixed copy and recheck it
```

Work on a copy when the file is the person's original. Use `--in-place` only on files you created.

The fixer only makes changes that keep the meaning intact. It removes invisible characters, repairs garbled UTF-8, strips trailing spaces, collapses blank lines, adds the blank lines that headings, lists, tables, fences, and rules need, joins hard-wrapped paragraphs, turns underline-style headings into `#` headings, removes redundant backslashes, unwraps bold from headings and table headers, normalizes list markers, fence style, and rule style, adds `text` to bare code fences, completes table edge pipes, and quotes risky front matter values. It never rewrites words. Anything that needs judgment is left for you and reported.

Plain text isn't Markdown yet. When the source is a paste with no Markdown markup (from Google Docs, Word or an email), rebuild its headings, lists and tables by hand first, then run the fixer. Run first, `--fix` joins the very line breaks that show where those structures were.

## The Rules

### Front Matter and the Title

- Front matter is optional. Add it only when the destination reads it, such as a static site generator, Obsidian properties, or a docs platform, or when the person asks for it. It is not part of CommonMark or GitHub Flavored Markdown, and simpler viewers print it as raw text.
- When present, it starts on line 1 with `---`, closes with `---`, and is valid YAML.
- Quote any string value that contains a colon followed by a space or a space followed by `#`, starts with a YAML indicator such as `&`, `*`, `!`, `%`, `@`, or a backtick, or would parse as a number that loses digits, such as `1.10` or `007`. Quote `yes`, `no`, `on`, and `off` when the word itself is meant.
- A document has exactly one title. If front matter has a `title` field, that field is the title and the body has no H1, because markdownlint counts the front matter title as the H1. Otherwise the first line of content is the single H1.

### Headings

- Use `#` syntax only, with one space after the hashes, starting at the left margin. No closing hashes and no underline-style headings.
- Never skip a level on the way down. An H2 can be followed by an H3, never directly by an H4.
- Put one blank line before and after every heading.
- Do not wrap heading text in bold or italics, and do not escape the period in a numbered heading. Write `## 1. Introduction`, not `## **1\. Introduction**`.
- Do not end a heading with `.`, `,`, `;`, `:`, or `!`. A question mark is fine.
- Sibling headings under the same parent must not repeat. Repeating a name under different parents, such as a Notes section in each chapter, is fine.
- Never use a standalone bold or italic line as a heading. Use a real heading.

### Paragraphs and Spacing

- Each paragraph is one line. Do not hard-wrap. Line length is not linted.
- Never more than one blank line in a row.
- No trailing spaces, so no two-space line breaks. When a line break inside a paragraph is truly needed, as in an address or a verse, end the line with a backslash.
- The file ends with exactly one newline.
- Use LF line endings and no byte-order mark.

### Inline Formatting

- Bold is `**text**` and italics is `*text*`. Do not use underscores for emphasis.
- Every emphasis marker closes on the same line, with no space just inside the markers.
- Use inline code for file names, commands, and literal values.

### Backslash Escapes

Keep a backslash only where removing it would change how the text renders. The ones that matter in practice:

- A number and period that open a paragraph, as in `1984\. A year`, which would otherwise start a numbered list.
- A literal pipe inside a table cell, written `\|`, including inside inline code within a table.
- A literal `*` or `_` that would otherwise start emphasis, and a literal `[` or `]` that would otherwise form a link.
- A `#`, `>`, `-`, or `+` at the very start of a line that would otherwise become a heading, quote, or list.

Remove every other escape. Converters scatter `\.`, `\,`, `\'`, `\-`, and `\:` everywhere, and none of them do anything.

### Characters

- The file is valid UTF-8. Typographic quotes, dashes, accented letters, and emoji are all fine.
- Remove all of these wherever they appear, including inside code, where they break things too: non-breaking and other look-alike spaces (U+00A0, U+1680, U+2000 through U+200A, U+202F, U+205F, U+3000), zero-width and invisible characters (U+200B, U+200C, U+200E, U+200F, U+2060 through U+2064, U+FEFF, U+00AD, U+180E), the zero-width joiner U+200D except inside an emoji sequence, bidirectional controls (U+202A through U+202E, U+2066 through U+2069), line and paragraph separators (U+2028, U+2029), control characters including U+0080 through U+009F, and the replacement character U+FFFD.
- Repair mojibake, the clusters of odd accented characters that appear when UTF-8 text is read with the wrong encoding, by re-decoding the text. Do not hand-edit it, since the fixer restores the original characters exactly.
- No tabs outside code blocks. Tabs inside code are kept, since a Makefile or Go source needs them.

### Lists

- Bullets use `-`. Numbered lists use `1.`, either numbered in order or all `1.`, and start at 1.
- One space after the marker.
- Nested items line up with the parent's text: two spaces under a bullet, three under `1.`.
- A list has a blank line before and after it. Text placed directly under a list without a blank line gets absorbed into the last item.
- Do not switch between bullets and numbers at the same level.
- If a numbered list is interrupted by a paragraph, indent that paragraph under the previous item so the numbering continues.

### Tables

- Every row, including the delimiter row, starts and ends with a pipe and has the same number of cells as the header.
- Delimiter cells are `---`, with colons for alignment if needed.
- Do not bold header cells. Renderers already style them.
- Escape literal pipes inside cells as `\|`.
- A table has a blank line before and after it.

### Code

- Use fenced blocks with backticks and a language tag on the opening fence. Use `text` for plain text.
- Put a blank line before and after every fence.
- Never use indented code blocks.
- When the code itself contains three backticks, open the fence with four.

### Links and Images

- No bare URLs. Use `[text](url)`, or wrap the URL in angle brackets for autolinking.
- Link text has no padding spaces and is never empty. Every image has alt text.
- In-page links such as `#section-name` must match a heading's anchor.
- Every reference-style link has a definition, and every definition is used.

### Quotes, Rules, and HTML

- One space after `>`. To keep one quote across paragraphs, put a line containing only `>` between them, not a blank line.
- A horizontal rule is exactly `---` with a blank line above and below it. Without the blank line above, it turns the preceding text into a heading.
- Avoid raw HTML. The checker warns rather than fails, because some destinations, such as GitHub READMEs, legitimately use a little.

### Contents and Cross-References

- A contents list matches the headings character for character, in the same order, and links to their real anchors. No heading at a listed level is missing from it.
- Every reference such as "Section 4" points to a heading actually numbered 4 that covers the topic the sentence describes. Name sections rather than writing "see above".

## What Only You Can Check

The checker flags these for review but cannot decide them. Read the file and confirm each one.

- Every cross-reference points at the section that really covers that topic, not just a section with that number.
- Every heading accurately names what is under it, and every contents entry still matches after edits.
- Content survived the cleanup. After running the fixer on a converted file, skim it against the source for lost words, merged paragraphs, or tables that need restructuring.

## Cleaning Converted Text

| Source | What it usually leaves behind |
| --- | --- |
| Word through pandoc | Escaped periods in numbered headings, bold-wrapped headings, `\'` and `\-`, hard-wrapped paragraphs |
| Google Docs export | Bold-wrapped headings, bold table headers, non-breaking spaces, `*` bullets, extra blank lines |
| Notion export | Underscore emphasis, nested lists with uneven indentation, raw HTML for callouts |
| Copied from a web page or chat | Zero-width spaces, non-breaking spaces, garbled quotes and dashes, tabs, trailing spaces |
| Files saved on Windows | CRLF line endings, a byte-order mark, Windows-1252 text that is not valid UTF-8 |

Run the fixer first. It handles all of the mechanical debris above, including decoding Windows-1252 files. Then fix what it reports, which is usually structural: heading levels, table cell counts, list breaks, and links.

## markdownlint Configuration

When `npx markdownlint-cli2` is available, save this as `.markdownlint-cli2.jsonc` next to the file and run `npx -y markdownlint-cli2 file.md`. It matches the rules above.

```jsonc
{
  "config": {
    "default": true,
    "MD003": { "style": "atx" },
    "MD004": { "style": "dash" },
    "MD007": { "indent": 2 },
    "MD009": { "br_spaces": 0 },
    "MD010": { "code_blocks": false },
    "MD013": false,
    "MD024": { "siblings_only": true },
    "MD029": { "style": "one_or_ordered" },
    "MD033": false,
    "MD035": { "style": "---" },
    "MD046": { "style": "fenced" },
    "MD048": { "style": "backtick" },
    "MD049": { "style": "asterisk" },
    "MD050": { "style": "asterisk" },
    "MD055": { "style": "leading_and_trailing" }
  }
}
```

The checker covers more than markdownlint does, including characters, mojibake, front matter quoting, contents lists, hard wrapping, and cross-references, so it remains the deciding check.

## Appendix: validate_md.py

````python
# BEGIN validate_md.py
#!/usr/bin/env python3
"""validate_md.py - check Markdown against the clean-markdown rules, and apply safe fixes.

Usage:
  python3 validate_md.py FILE.md                  check only; exit 1 if any error
  python3 validate_md.py FILE.md --diff           show what --fix would change
  python3 validate_md.py FILE.md --fix -o OUT.md  write a fixed copy, then check it
  python3 validate_md.py FILE.md --fix --in-place fix the file itself, then check it

Levels: error (must fix), warning (fix unless the destination needs it),
review (a person or model must judge it; the script cannot).
Standard library only. PyYAML is used for front matter when installed.
"""
import argparse
import difflib
import re
import sys
import unicodedata

# ---------------------------------------------------------------- characters

SPACE_LIKE = {0x00A0, 0x1680, 0x2000, 0x2001, 0x2002, 0x2003, 0x2004, 0x2005,
              0x2006, 0x2007, 0x2008, 0x2009, 0x200A, 0x202F, 0x205F, 0x3000}
INVISIBLE = {0x00AD, 0x180E, 0x200B, 0x200C, 0x200D, 0x200E, 0x200F, 0x2028,
             0x2029, 0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2060, 0x2061,
             0x2062, 0x2063, 0x2064, 0x2066, 0x2067, 0x2068, 0x2069, 0xFEFF}
MOJIBAKE = re.compile(r"\u00e2\u20ac|\u00c3[\u0080-\u00bf\u2018-\u201e\u2020-\u2026\u0152\u0153\u0160\u0161\u017d\u017e\u0178]|\u00c2[\u00a0-\u00bf]")


MOJIBAKE_RUN = re.compile("[\u00c2-\u00f4][\u0080-\u00bf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u02c6\u02dc\u2013\u2014\u2018-\u201e\u2020-\u2022\u2026\u2030\u2039\u203a\u20ac\u2122]+")


def repair_mojibake(line):
    """Undo UTF-8 text that was mis-decoded as Windows-1252, run by run."""
    def fix_run(m):
        run = m.group(0)
        raw = bytearray()
        for ch in run:
            try:
                raw += ch.encode("cp1252")
            except UnicodeEncodeError:
                if ord(ch) < 256:
                    raw.append(ord(ch))
                else:
                    return run
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            return run
    return MOJIBAKE_RUN.sub(fix_run, line)


def is_emoji(ch):
    return bool(ch) and ord(ch) >= 0x1F000


def bad_chars(line):
    """Yield (column, codepoint) for characters that must not appear."""
    for i, ch in enumerate(line):
        cp = ord(ch)
        if cp == 0x200D and 0 < i < len(line) - 1 and (is_emoji(line[i - 1]) or ord(line[i - 1]) == 0xFE0F) and is_emoji(line[i + 1]):
            continue  # zero-width joiner inside an emoji sequence
        if cp in SPACE_LIKE or cp in INVISIBLE or cp == 0xFFFD:
            yield i, cp
        elif (cp < 32 and ch != "\t") or 0x80 <= cp <= 0x9F:
            yield i, cp


def clean_chars(line):
    out = []
    for i, ch in enumerate(line):
        cp = ord(ch)
        if cp == 0x200D and 0 < i < len(line) - 1 and (is_emoji(line[i - 1]) or ord(line[i - 1]) == 0xFE0F) and is_emoji(line[i + 1]):
            out.append(ch)
        elif cp in SPACE_LIKE:
            out.append(" ")
        elif cp in INVISIBLE or (cp < 32 and ch != "\t") or 0x80 <= cp <= 0x9F:
            continue
        else:
            out.append(ch)
    return "".join(out)


# ---------------------------------------------------------------- patterns

FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
ATX = re.compile(r"^(#{1,6})(?=\s|$)(.*)$")
ATX_NOSPACE = re.compile(r"^#{1,6}[^#\s]")
HR = re.compile(r"^ {0,3}([-*_])( *\1){2,} *$")
ITEM = re.compile(r"^(\s*)([-*+]|\d{1,9}[.)])( +)(.*)$")
DELIM = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")
QUOTE = re.compile(r"^ {0,3}>")
REFDEF = re.compile(r"^ {0,3}\[([^\]]+)\]:\s*\S")
CODESPAN = re.compile(r"(`+)(.+?)\1")
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)]*)\)")
REFLINK = re.compile(r"(?<!!)\[([^\]]+)\]\[([^\]]*)\]")
AUTOLINK = re.compile(r"<(?:https?://|mailto:)[^>\s]+>|<[^@>\s]+@[^@>\s]+\.[^>\s]+>")
BARE_URL = re.compile(r"https?://[^\s<>()\[\]]+")
HTML_TAG = re.compile(r"</?[A-Za-z][A-Za-z0-9-]*(?:\s[^<>]*)?/?>")
REDUNDANT_ESC = re.compile(r"\\([.,;:!?'\"%@=/-])")
XREF = re.compile(r"\b(Section|section|Chapter|chapter|Part|part)\s+(\d+(?:\.\d+)*)|\u00a7\s*(\d+(?:\.\d+)*)")
NUMBERED_HEAD = re.compile(r"^(?:(?:Section|Chapter|Part)\s+)?(\d+(?:\.\d+)*)[.):]?\s")
SPACED_EMPH = re.compile(r"(?<![\S])(\*{1,2})[ \t]+([^*\n]*?[A-Za-z][^*\n]*?)[ \t]+\1(?![^\s.,;:!?)])")
TOC_NAMES = {"contents", "table of contents", "toc", "in this document", "on this page"}
YAML_RISKY = re.compile(r"^(yes|no|on|off|y|n|true|false|null|~)$", re.I)


def mask_code(text):
    """Replace inline code with x's so inline checks skip it."""
    return CODESPAN.sub(lambda m: "x" * len(m.group(0)), text)


def unescaped_pipes(text):
    return [i for i, ch in enumerate(text) if ch == "|" and (i == 0 or text[i - 1] != "\\")]


def split_cells(row):
    s = row.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, prev = [], "", ""
    for ch in s:
        if ch == "|" and prev != "\\":
            cells.append(cur)
            cur = ""
        else:
            cur += ch
        prev = ch
    cells.append(cur)
    return [c.strip() for c in cells]


def plain_heading(text):
    t = re.sub(r"`([^`]*)`", r"\1", text)
    t = LINK.sub(r"\2", t)
    t = re.sub(r"(\*\*|__|\*|_)(.+?)\1", r"\2", t)
    return t.replace("\\", "").strip()


def slugify(text):
    s = plain_heading(text).lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def redundant_escapes(text, at_line_start, in_heading):
    """Return list of match objects for escapes that do nothing."""
    hits = []
    for m in REDUNDANT_ESC.finditer(text):
        ch, pos = m.group(1), m.start()
        before = text[:pos]
        if not in_heading:
            if ch == "." and at_line_start and re.fullmatch(r"\s*\d{1,9}", before):
                continue  # "1984\. was" at a paragraph start would become a list
            if ch in "-+=" and at_line_start and before.strip() == "":
                continue
        if ch == "!" and text[m.end():m.end() + 1] == "[":
            continue
        hits.append(m)
    return hits


def remove_redundant_escapes(text, at_line_start, in_heading):
    masked = mask_code(text)
    hits = redundant_escapes(masked, at_line_start, in_heading)
    for m in reversed(hits):
        text = text[:m.start()] + text[m.start() + 1:]
    return text


# ---------------------------------------------------------------- structure

def classify(lines):
    """Return per-line kinds and front-matter span."""
    kinds = [None] * len(lines)
    fm_end = -1
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() in ("---", "..."):
                fm_end = j
                break
        if fm_end > 0:
            for j in range(0, fm_end + 1):
                kinds[j] = "fm"
    fence = None
    i = fm_end + 1
    while i < len(lines):
        line = lines[i]
        if fence:
            m = FENCE.match(line)
            if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= len(fence) and not m.group(3).strip():
                kinds[i] = "fence-close"
                fence = None
            else:
                kinds[i] = "code"
            i += 1
            continue
        m = FENCE.match(line)
        if m and not (m.group(2)[0] == "`" and "`" in m.group(3)):
            kinds[i] = "fence-open"
            fence = m.group(2)
        elif not line.strip():
            kinds[i] = "blank"
        elif ATX.match(line):
            kinds[i] = "heading"
        elif HR.match(line):
            kinds[i] = "hr"
        elif QUOTE.match(line):
            kinds[i] = "quote"
        elif REFDEF.match(line):
            kinds[i] = "refdef"
        elif ITEM.match(line):
            kinds[i] = "item"
        elif unescaped_pipes(line) and i + 1 < len(lines) and DELIM.match(lines[i + 1]) and "|" in lines[i + 1]:
            kinds[i] = "table"
            kinds[i + 1] = "table-delim"
            i += 2
            while i < len(lines) and lines[i].strip() and unescaped_pipes(lines[i]):
                kinds[i] = "table"
                i += 1
            continue
        elif line.lstrip().startswith("<"):
            kinds[i] = "html"
        elif line.startswith("    ") or line.startswith("\t"):
            kinds[i] = "indented"
        else:
            kinds[i] = "para"
        i += 1
    return kinds, fm_end, fence


class Checker:
    def __init__(self, path, text):
        self.path, self.text, self.out = path, text, []

    def add(self, line, level, rule, msg):
        self.out.append((line, level, rule, msg))

    def run(self):
        raw = self.text
        if raw.startswith("\ufeff"):
            self.add(1, "error", "encoding", "file starts with a byte-order mark; remove it")
            raw = raw[1:]
        if "\r" in raw:
            self.add(1, "error", "line-endings", "Windows or old Mac line endings found; use LF only")
            raw = raw.replace("\r\n", "\n").replace("\r", "\n")
        if not raw.strip():
            self.add(1, "error", "empty", "file is empty")
            return self.out
        if not raw.endswith("\n"):
            self.add(raw.count("\n") + 1, "error", "MD047", "file must end with exactly one newline")
        elif raw.endswith("\n\n"):
            self.add(raw.rstrip("\n").count("\n") + 2, "error", "MD047", "file ends with extra blank lines; end with exactly one newline")
        lines = raw.split("\n")
        if lines and lines[-1] == "":
            lines = lines[:-1]
        self.lines = lines
        kinds, fm_end, open_fence = classify(lines)
        self.kinds = kinds
        if open_fence:
            last = max(i for i, k in enumerate(kinds) if k == "fence-open")
            self.add(last + 1, "error", "fence", "code fence is never closed")
        fm_title = self.check_front_matter(lines, fm_end)
        self.check_lines(lines, kinds)
        headings = self.check_headings(lines, kinds, fm_title)
        self.check_lists(lines, kinds)
        self.check_tables(lines, kinds)
        self.check_inline(lines, kinds, headings)
        self.check_toc(lines, kinds, headings)
        self.check_xrefs(lines, kinds, headings)
        return self.out

    # -- front matter
    def check_front_matter(self, lines, fm_end):
        if lines[0].strip() == "---" and fm_end < 0:
            self.add(1, "error", "front-matter", "front matter opens with --- but never closes")
            return False
        if fm_end < 0:
            return False
        body = lines[1:fm_end]
        if not any(l.strip() for l in body):
            self.add(1, "error", "front-matter", "front matter is empty; remove it or add fields")
        title = False
        for n, l in enumerate(body, start=2):
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", l)
            if not m:
                continue
            key, val = m.group(1), m.group(2).strip()
            if key == "title":
                title = True
            if not val or val[0] in "\"'[{|>":
                continue
            if val[0] in "&*!%@`#" or ": " in val or " #" in val or val.endswith(":"):
                self.add(n, "error", "yaml-quote", "value for '%s' must be quoted; YAML will misread it" % key)
            elif YAML_RISKY.match(val) and key not in ("draft", "published", "toc", "comments", "pinned", "hidden", "featured"):
                self.add(n, "warning", "yaml-quote", "'%s: %s' parses as a boolean or null; quote it if you mean the word" % (key, val))
            elif re.fullmatch(r"0\d+|\d+\.\d*0", val):
                self.add(n, "error", "yaml-quote", "'%s: %s' parses as a number and loses digits; quote it" % (key, val))
        try:
            import yaml  # noqa
            try:
                data = yaml.safe_load("\n".join(body))
                if data is not None and not isinstance(data, dict):
                    self.add(1, "error", "front-matter", "front matter must be a set of key: value fields")
            except yaml.YAMLError as e:
                mark = getattr(e, "problem_mark", None)
                self.add((mark.line + 2) if mark else 1, "error", "front-matter", "front matter is not valid YAML: %s" % getattr(e, "problem", e))
        except ImportError:
            pass
        return title

    # -- line-level
    def check_lines(self, lines, kinds):
        prev_blank = False
        for i, line in enumerate(lines):
            n, k = i + 1, kinds[i]
            for col, cp in bad_chars(line):
                name = unicodedata.name(chr(cp), "control character")
                self.add(n, "error", "characters", "U+%04X %s at column %d" % (cp, name, col + 1))
            if MOJIBAKE.search(line):
                self.add(n, "error", "characters", "garbled text (mojibake) such as '%s'; re-decode the source as UTF-8" % MOJIBAKE.search(line).group(0))
            if k in ("code", "fm"):
                if line != line.rstrip(" \t") and k == "code":
                    self.add(n, "warning", "MD009", "trailing whitespace inside code block")
                continue
            if "\t" in line:
                self.add(n, "error", "MD010", "tab character outside a code block; use spaces")
            if line != line.rstrip(" \t"):
                self.add(n, "error", "MD009", "trailing whitespace")
            blank = k == "blank"
            if blank and prev_blank:
                self.add(n, "error", "MD012", "more than one blank line in a row")
            prev_blank = blank
            # blank lines around block elements
            prev = kinds[i - 1] if i > 0 else None
            nxt = kinds[i + 1] if i + 1 < len(lines) else None
            if k == "fence-open" and prev not in (None, "blank", "fm"):
                self.add(n, "error", "MD031", "code fence needs a blank line before it")
            if k == "fence-close" and nxt not in (None, "blank"):
                self.add(n, "error", "MD031", "code fence needs a blank line after it")
            if k == "fence-open":
                m = FENCE.match(line)
                if m.group(2)[0] == "~":
                    self.add(n, "error", "MD048", "use backtick fences, not tildes")
                if not m.group(3).strip():
                    self.add(n, "error", "MD040", "code fence needs a language tag; use 'text' for plain text")
            if k == "hr":
                if line.strip() != "---":
                    self.add(n, "error", "MD035", "horizontal rule must be exactly ---")
                if prev not in (None, "blank", "fm") or nxt not in (None, "blank"):
                    self.add(n, "error", "hr-spacing", "horizontal rule needs a blank line before and after it")
            if k == "para" and re.fullmatch(r"\s*(=+|-+)\s*", line) is None and nxt == "hr" and re.fullmatch(r"-+", lines[i + 1].strip()):
                self.add(n + 1, "error", "MD003", "a line of dashes right under text turns that text into a heading; add a blank line above it for a rule, or use ## for a heading")
            if k == "para" and i + 1 < len(lines) and re.fullmatch(r"=+", lines[i + 1].strip()):
                self.add(n + 1, "error", "MD003", "underline-style heading; use # syntax")
            if k == "indented" and prev == "blank":
                j = i - 1
                while j >= 0 and kinds[j] in ("blank", "indented"):
                    j -= 1
                if j < 0 or kinds[j] not in ("item",) and not (lines[j].startswith(" ") and kinds[j] == "para"):
                    self.add(n, "error", "MD046", "indented code block; use a fenced block with a language tag")
            if k == "quote":
                if re.match(r"^ {0,3}> {2,}\S", line):
                    self.add(n, "error", "MD027", "more than one space after >")
                if prev == "blank" and i >= 2 and kinds[i - 2] == "quote":
                    self.add(n - 1, "error", "MD028", "blank line inside a block quote splits it in two; use a line with only >")
            if k == "para" and prev == "para" and not lines[i - 1].endswith("\\"):
                if not ITEM.match(line):
                    self.add(n, "error", "hard-wrap", "paragraph is hard-wrapped; join it into one line")
            if k == "quote" and prev == "quote":
                a, b = lines[i - 1].lstrip(" >").strip(), line.lstrip(" >").strip()
                if a and b and not lines[i - 1].endswith("\\") and not ITEM.match(line.lstrip(" >")) and not ATX.match(line.lstrip(" >")) and not ITEM.match(lines[i - 1].lstrip(" >")):
                    self.add(n, "error", "hard-wrap", "quoted paragraph is hard-wrapped; join it into one line")
            if k == "table" and (i == 0 or kinds[i - 1] not in ("table", "table-delim")) and prev not in (None, "blank"):
                self.add(n, "error", "MD058", "table needs a blank line before it")
            if k in ("table", "table-delim") and nxt not in (None, "blank", "table", "table-delim"):
                self.add(n, "error", "MD058", "table needs a blank line after it")
            if k == "html" and not line.lstrip().startswith("<!--"):
                self.add(n, "warning", "MD033", "raw HTML; use Markdown unless the destination needs HTML")
            if k == "para" and line.strip().startswith("|") and line.strip().endswith("|"):
                self.add(n, "error", "MD056", "looks like a table row but has no delimiter row under the header")

    # -- headings
    def check_headings(self, lines, kinds, fm_title):
        heads, h1 = [], 0
        prev_level = 1 if fm_title else 0
        siblings = {}
        stack = []
        first_content = next((i for i, k in enumerate(kinds) if k not in ("fm", "blank")), None)
        for i, line in enumerate(lines):
            n, k = i + 1, kinds[i]
            if k in ("para", "item") and ATX_NOSPACE.match(line) and not line.startswith("#!"):
                self.add(n, "error", "MD018", "missing space after # (if this is a tag, it will not render as one in most viewers)")
            if k == "para" and re.match(r"^ {1,3}#{1,6}\s", line):
                self.add(n, "error", "MD023", "heading must start at the left margin")
            if k == "para":
                s = line.strip()
                m = re.fullmatch(r"(\*\*|__|\*|_)([^*_].*?)\1", s)
                if m and not re.search(r"[.!?:,;]$", m.group(2)) and kinds[i - 1 if i else 0] in ("blank", "fm") and (i + 1 >= len(lines) or kinds[i + 1] == "blank"):
                    self.add(n, "error", "MD036", "a bold or italic line standing alone is a fake heading; use a real heading")
            if k != "heading":
                continue
            m = ATX.match(line)
            level, text = len(m.group(1)), m.group(2)
            if re.match(r"^\s{2,}", text):
                self.add(n, "error", "MD019", "use a single space after the #")
            text = text.strip()
            if re.search(r"\s#+$", text) or text == "#" * len(text) and text:
                self.add(n, "error", "MD003", "closing #'s on a heading; remove them")
                text = re.sub(r"\s#+$", "", text)
            if not text:
                self.add(n, "error", "heading", "empty heading")
            if re.fullmatch(r"(\*\*|__|\*|_)(.+)\1", text):
                self.add(n, "error", "heading-emphasis", "heading text is wrapped in bold or italics; headings are already styled")
            if re.search(r"[.,;:!]$", plain_heading(text)) and not plain_heading(text).endswith("..."):
                self.add(n, "error", "MD026", "heading ends with punctuation")
            if level == 1:
                h1 += 1
                if fm_title:
                    self.add(n, "error", "MD025", "front matter already has a title, which counts as the H1; drop this H1 or the title field")
                elif h1 > 1:
                    self.add(n, "error", "MD025", "more than one H1; a document has exactly one")
            if level > prev_level + 1:
                self.add(n, "error", "MD001", "heading jumps from H%d to H%d" % (prev_level, level) if prev_level else "first heading is H%d; start at H1" % level)
            prev_level = level
            if i > 0 and kinds[i - 1] not in ("blank", "fm"):
                self.add(n, "error", "MD022", "heading needs a blank line before it")
            if i + 1 < len(lines) and kinds[i + 1] != "blank":
                self.add(n, "error", "MD022", "heading needs a blank line after it")
            while stack and stack[-1][0] >= level:
                stack.pop()
            parent = tuple(t for _, t in stack)
            key = (parent, plain_heading(text).lower())
            if key in siblings:
                self.add(n, "error", "MD024", "duplicate heading '%s' under the same parent (line %d)" % (plain_heading(text), siblings[key]))
            siblings.setdefault(key, n)
            stack.append((level, plain_heading(text)))
            heads.append((n, level, text))
        if not fm_title and h1 == 0:
            self.add(1, "error", "MD025", "no H1; a document needs exactly one title heading")
        if not fm_title and first_content is not None and not (kinds[first_content] == "heading" and lines[first_content].startswith("# ")):
            self.add(first_content + 1, "error", "MD041", "the first line of content should be the H1")
        return heads

    # -- lists
    def check_lists(self, lines, kinds):
        stack = []  # entries: [marker_indent, content_col, ordered, last_number, ones_mode, count]
        for i, line in enumerate(lines):
            n, k = i + 1, kinds[i]
            if k in ("code", "fence-open", "fence-close") and stack:
                continue
            if k == "blank":
                continue
            m = ITEM.match(line) if k == "item" else None
            if not m:
                indent = len(line) - len(line.lstrip(" "))
                if stack and indent >= stack[0][1]:
                    continue  # continuation inside an item
                if stack and k == "para" and kinds[i - 1] != "blank":
                    self.add(n, "error", "MD032", "text right after a list with no blank line gets swallowed into the last item; add a blank line or indent it")
                stack = []
                continue
            indent, marker, gap, content = len(m.group(1)), m.group(2), m.group(3), m.group(4)
            ordered = marker[0].isdigit()
            if not stack:
                if i > 0 and kinds[i - 1] not in ("blank", "fm", "item"):
                    self.add(n, "error", "MD032", "list needs a blank line before it")
                if indent:
                    self.add(n, "error", "MD007", "list should start at the left margin")
            if marker in "*+":
                self.add(n, "error", "MD004", "use - for bullet points, not %s" % marker)
            if ordered and marker.endswith(")"):
                self.add(n, "error", "list-marker", "use 1. not 1) for numbered lists")
            if len(gap) > 1 and content:
                self.add(n, "error", "MD030", "use one space after the list marker")
            content_col = indent + len(marker) + len(gap)
            while stack and indent < stack[-1][0]:
                stack.pop()
            if stack and indent == stack[-1][0]:
                top = stack[-1]
                if top[2] != ordered:
                    self.add(n, "error", "list-type", "list switches between bullets and numbers at the same level")
                    stack[-1] = [indent, content_col, ordered, int(marker[:-1]) if ordered else 0, False, 1]
                    continue
                if ordered:
                    num = int(marker[:-1])
                    if top[5] == 1:
                        top[4] = (top[3] == 1 and num == 1)
                    expected = 1 if top[4] else top[3] + 1
                    if num != expected:
                        self.add(n, "error", "MD029", "numbering goes from %d to %d; expected %d" % (top[3], num, expected))
                    top[3] = num
                top[1] = content_col
                top[5] += 1
            elif not stack or indent >= stack[-1][1]:
                if stack and indent != stack[-1][1]:
                    self.add(n, "error", "MD007", "nested item is indented %d spaces; indent it %d to line up with the parent's text" % (indent, stack[-1][1]))
                num = int(marker[:-1]) if ordered else 0
                if ordered and num not in (0, 1):
                    self.add(n, "error", "MD029", "numbered list starts at %d; start at 1, or indent the text that interrupted the earlier list so it continues" % num)
                stack.append([indent, content_col, ordered, num, False, 1])
            else:
                self.add(n, "error", "MD007", "list item indentation does not line up with any parent item")
                stack.append([indent, content_col, ordered, int(marker[:-1]) if ordered else 0, False, 1])

    # -- tables
    def check_tables(self, lines, kinds):
        i = 0
        while i < len(lines):
            if kinds[i] != "table":
                i += 1
                continue
            start = i
            rows = []
            while i < len(lines) and kinds[i] in ("table", "table-delim"):
                rows.append(i)
                i += 1
            width = len(split_cells(lines[start]))
            for r in rows:
                line, n = lines[r], r + 1
                s = line.strip()
                if not s.startswith("|") or not s.endswith("|") or s.endswith("\\|"):
                    self.add(n, "error", "MD055", "table row must start and end with a pipe")
                cells = split_cells(line)
                if len(cells) != width:
                    self.add(n, "error", "MD056", "row has %d cells; the header has %d" % (len(cells), width))
                if kinds[r] == "table-delim":
                    for c in cells:
                        if not re.fullmatch(r":?-{3,}:?", c):
                            self.add(n, "error", "table-delim", "delimiter cells must be --- with optional colons")
                            break
                    continue
                for c in cells:
                    mc = mask_code(c)
                    if r == start and re.fullmatch(r"(\*\*|__)(.+)\1", c):
                        self.add(n, "error", "table-header-bold", "header cell '%s' is bolded; headers are already styled" % c)
                    if mc.count("**") % 2:
                        self.add(n, "error", "table-cell", "unclosed ** in cell '%s'" % c)

    # -- inline
    def check_inline(self, lines, kinds, headings):
        slugs, seen = set(), {}
        for _, _, text in headings:
            base = slugify(text)
            if base in seen:
                seen[base] += 1
                slugs.add("%s-%d" % (base, seen[base]))
            else:
                seen[base] = 0
                slugs.add(base)
        defs, used = {}, set()
        for i, line in enumerate(lines):
            if kinds[i] == "refdef":
                defs.setdefault(REFDEF.match(line).group(1).lower(), i + 1)
        for i, line in enumerate(lines):
            n, k = i + 1, kinds[i]
            if k not in ("para", "item", "heading", "quote", "table"):
                continue
            body = line
            at_start = True
            if k == "heading":
                body = ATX.match(line).group(2)
            elif k == "quote":
                body = re.sub(r"^ {0,3}(> ?)+", "", line)
            elif k == "item":
                body = ITEM.match(line).group(4)
            elif k == "table":
                at_start = False
            for cm in CODESPAN.finditer(body):
                inner = cm.group(2)
                if inner.strip() and (inner[0] == " " or inner[-1] == " ") and not (inner.startswith(" `") or inner.endswith("` ")):
                    self.add(n, "error", "MD038", "space just inside inline code %s" % cm.group(0))
            masked = mask_code(body)
            for m in redundant_escapes(masked, at_start, k == "heading"):
                self.add(n, "error", "escape", "unneeded backslash before '%s'" % m.group(1))
            # emphasis balance and inner spaces
            work = re.sub(r"\\[*_]", "xx", masked)
            work = AUTOLINK.sub(lambda mm: "x" * len(mm.group(0)), work)
            work = LINK.sub(lambda mm: mm.group(1) + "[" + mm.group(2) + "]" + "x" * (len(mm.group(3)) + 2), work)
            self.check_emphasis(n, work)
            # links
            for lm in LINK.finditer(masked):
                img, label, dest = lm.group(1), lm.group(2), lm.group(3).strip()
                if img and not label.strip():
                    self.add(n, "error", "MD045", "image needs alt text")
                if not img and not label.strip():
                    self.add(n, "error", "MD042", "link has no text")
                if label != label.strip() and label.strip():
                    self.add(n, "error", "MD039", "spaces inside link text")
                if dest in ("", "#"):
                    self.add(n, "error", "MD042", "link has no destination")
                elif dest.startswith("#") and dest[1:].lower() not in slugs:
                    self.add(n, "error", "MD051", "link to '%s' matches no heading in this file" % dest)
            for rm in REFLINK.finditer(masked):
                label = (rm.group(2) or rm.group(1)).lower()
                used.add(label)
                if label not in defs:
                    self.add(n, "error", "MD052", "reference link '[%s]' has no definition" % label)
            stripped = LINK.sub("", AUTOLINK.sub("", masked))
            for um in BARE_URL.finditer(stripped):
                self.add(n, "error", "MD034", "bare URL; wrap it in <> or make it a link")
            for hm in HTML_TAG.finditer(AUTOLINK.sub("", masked)):
                self.add(n, "warning", "MD033", "inline HTML %s" % hm.group(0)[:30])
        for label, n in defs.items():
            if label not in used and not any(re.search(r"\[" + re.escape(label) + r"\]", l, re.I) for j, l in enumerate(lines) if kinds[j] != "refdef"):
                self.add(n, "error", "MD053", "link definition '[%s]' is never used" % label)

    def check_emphasis(self, n, work):
        for marker, rule in (("**", "MD037"), ("__", "MD050")):
            toks = [m.start() for m in re.finditer(re.escape(marker), work)]
            toks = [p for p in toks if not (work[p - 1:p].isspace() and work[p + 2:p + 3].isspace())]
            if marker == "__":
                toks = [p for p in toks if not (work[p - 1:p].isalnum() and work[p + 2:p + 3].isalnum())]
                if toks:
                    self.add(n, "error", "MD050", "use ** for bold, not __")
            if len(toks) % 2:
                self.add(n, "error", "emphasis", "unclosed %s on this line" % marker)
            for a, b in zip(toks[0::2], toks[1::2]):
                inner = work[a + 2:b]
                if inner and (inner[0].isspace() or inner[-1].isspace()):
                    self.add(n, "error", "MD037", "spaces just inside %s...%s" % (marker, marker))
        math = re.search(r"(\b\w\b|\d)\s\*\s(\b\w\b|\d)", work)
        for m in ([] if math else SPACED_EMPH.finditer(work)):
            self.add(n, "error", "MD037", "spaces just inside %s...%s, so it shows as literal asterisks" % (m.group(1), m.group(1)))
        work = SPACED_EMPH.sub(lambda m: "x" * len(m.group(0)), work)
        single = re.sub(r"\*\*|__", "  ", work)
        stars = [m.start() for m in re.finditer(r"\*", single)]
        stars = [p for p in stars if not (single[p - 1:p] in (" ", "") and single[p + 1:p + 2] in (" ", ""))]
        if len(stars) % 2:
            self.add(n, "error", "emphasis", "unclosed * on this line")
        for a, b in zip(stars[0::2], stars[1::2]):
            inner = single[a + 1:b]
            if inner and (inner[0].isspace() or inner[-1].isspace()):
                self.add(n, "error", "MD037", "spaces just inside *...*")
        if re.search(r"(?<![\w\\_])_(?=[^\s_])[^_]+(?<=[^\s_])_(?![\w_])", single):
            self.add(n, "error", "MD049", "use * for italics, not _")

    # -- table of contents
    def check_toc(self, lines, kinds, headings):
        for idx, (n, level, text) in enumerate(headings):
            if plain_heading(text).lower() not in TOC_NAMES:
                continue
            end = headings[idx + 1][0] - 1 if idx + 1 < len(headings) else len(lines)
            entries, started = [], False
            for j in range(n, end):
                if kinds[j] == "item":
                    started = True
                    entries.append((j + 1, ITEM.match(lines[j]).group(4).strip()))
                elif started and kinds[j] != "blank":
                    break  # the contents list ends at the first non-list line
            by_text = {plain_heading(t): (hn, lv, t) for hn, lv, t in headings if hn != n}
            listed, levels = [], set()
            for en, entry in entries:
                lm = re.fullmatch(r"\[(.+)\]\((#[^)]*)\)", entry)
                label = lm.group(1) if lm else entry
                label_plain = plain_heading(label)
                if label_plain not in by_text:
                    close = difflib.get_close_matches(label_plain, list(by_text), n=1)
                    hint = "; closest heading is '%s'" % close[0] if close else ""
                    self.add(en, "error", "toc", "contents entry '%s' matches no heading exactly%s" % (label_plain, hint))
                    continue
                hn, lv, t = by_text[label_plain]
                listed.append(hn)
                levels.add(lv)
                if lm and lm.group(2)[1:].lower() != slugify(t):
                    self.add(en, "error", "toc", "contents entry '%s' links to %s but the heading's anchor is #%s" % (label_plain, lm.group(2), slugify(t)))
            if listed != sorted(listed):
                self.add(n, "error", "toc", "contents entries are not in the same order as the headings")
            for hn, lv, t in headings:
                if lv in levels and hn > n and hn not in listed and hn not in [x for x in listed]:
                    self.add(hn, "error", "toc", "heading '%s' is missing from the contents" % plain_heading(t))

    # -- cross references
    def check_xrefs(self, lines, kinds, headings):
        numbered = {}
        for hn, lv, t in headings:
            m = NUMBERED_HEAD.match(plain_heading(t))
            if m:
                numbered[m.group(1)] = plain_heading(t)
        for i, line in enumerate(lines):
            if kinds[i] not in ("para", "item", "quote", "table"):
                continue
            for m in XREF.finditer(mask_code(line)):
                num = m.group(2) or m.group(3)
                if num in numbered:
                    self.add(i + 1, "review", "xref", "'%s' points to heading '%s'; confirm that section covers what this sentence says" % (m.group(0), numbered[num]))
                elif numbered:
                    self.add(i + 1, "error", "xref", "'%s' is referenced but no heading is numbered %s" % (m.group(0), num))
                else:
                    self.add(i + 1, "review", "xref", "'%s' is referenced but headings are unnumbered; confirm the target exists and matches" % m.group(0))
            if re.search(r"\b(see|as discussed|described|shown|mentioned) (above|below)\b", line, re.I):
                self.add(i + 1, "review", "xref", "vague reference ('above' or 'below'); confirm it points somewhere real, or name the section")


# ---------------------------------------------------------------- fixer

def to_asterisks(line):
    """Turn __bold__ and _italic_ into ** and *, outside inline code."""
    parts = re.split(r"(`+[^`]*`+)", line)
    for n, part in enumerate(parts):
        if part.startswith("`"):
            continue
        part = re.sub(r"(?<![\w\\_])__(?=\S)(.+?)(?<=\S)__(?![\w_])", r"**\1**", part)
        part = re.sub(r"(?<![\w\\_])_(?=[^\s_])([^_]+?)(?<=[^\s_])_(?![\w_])", r"*\1*", part)
        parts[n] = part
    return "".join(parts)


def fix(text):
    """Apply only safe fixes: spacing, invisible characters, converter artifacts.
    Never rewrites words and never touches the inside of code blocks except
    to remove invisible characters, which break code too."""
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    lines = [clean_chars(repair_mojibake(l)) for l in text.split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    kinds, fm_end, _ = classify(lines)
    # underline-style headings become # headings (renders the same)
    conv, skip = [], False
    for i, l in enumerate(lines):
        if skip:
            skip = False
            continue
        if (kinds[i] == "para" and i + 1 < len(lines) and kinds[i + 1] in ("para", "hr")
                and re.fullmatch(r" {0,3}(=+|-+)[ \t]*", lines[i + 1])
                and (i == 0 or kinds[i - 1] != "para")):
            conv.append(("#" if lines[i + 1].strip()[0] == "=" else "##") + " " + l.strip())
            skip = True
            continue
        conv.append(l)
    lines = conv
    kinds, fm_end, _ = classify(lines)
    out = []
    fence_char = None
    for i, line in enumerate(lines):
        k = kinds[i]
        if k == "fm":
            m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
            if m and line.strip() not in ("---", "..."):
                key, val = m.group(1), m.group(2).strip()
                if val and val[0] not in "\"'[{|>" and (val[0] in "&*!%@`#" or ": " in val or " #" in val or val.endswith(":") or re.fullmatch(r"0\d+|\d+\.\d*0", val)):
                    line = '%s: "%s"' % (key, val.replace("\\", "\\\\").replace('"', '\\"'))
            out.append(line)
            continue
        if k == "code":
            out.append(line)
            continue
        if k == "fence-open":
            m = FENCE.match(line)
            fence_char = m.group(2)[0]
            body_has_ticks = any("```" in lines[j] for j in range(i + 1, len(lines)) if kinds[j] == "code")
            ticks = "`" * max(3, len(m.group(2))) if (fence_char == "~" and not body_has_ticks) else m.group(2)
            info = m.group(3).strip() or "text"
            out.append(m.group(1) + ticks + info)
            continue
        if k == "fence-close":
            m = FENCE.match(line)
            if fence_char == "~" and m.group(2)[0] == "~":
                opener = out[max(j for j in range(len(out)) if kinds[j] == "fence-open")]
                line = m.group(1) + FENCE.match(opener).group(2)
            out.append(line.rstrip())
            continue
        line = line.rstrip(" \t")
        if k != "item" and "\t" in line.lstrip("\t"):
            lead = len(line) - len(line.lstrip("\t"))
            line = line[:lead] + re.sub(r"\t+", " ", line[lead:])
        if k == "hr":
            line = "---"
        if k == "heading":
            m = ATX.match(line)
            hashes, t = m.group(1), m.group(2).strip()
            t = re.sub(r"\s+#+$", "", t)
            em = re.fullmatch(r"(\*\*|__|\*|_)(.+)\1", t)
            if em:
                t = em.group(2).strip()
            t = remove_redundant_escapes(t, False, True)
            line = hashes + " " + t
        elif k == "para":
            line = remove_redundant_escapes(line, True, False)
        elif k == "item":
            m = ITEM.match(line)
            marker = m.group(2)
            if marker in "*+":
                marker = "-"
            elif marker.endswith(")"):
                marker = marker[:-1] + "."
            line = m.group(1) + marker + m.group(3) + remove_redundant_escapes(m.group(4), True, False)
        elif k == "quote":
            m = re.match(r"^( {0,3})((?:> ?)+)( {0,3})(.*)$", line)
            prefix = re.sub(r"> ?", "> ", m.group(2)).rstrip() + (" " if m.group(4) else "")
            line = m.group(1) + prefix + remove_redundant_escapes(m.group(4), True, False)
        elif k in ("table", "table-delim"):
            line = remove_redundant_escapes(line, False, False) if k == "table" else line
            st = line.strip()
            if not st.startswith("|"):
                st = "| " + st
            if not st.endswith("|") or st.endswith("\\|"):
                st = st + " |"
            line = st
            if k == "table-delim":
                line = "| " + " | ".join(re.sub(r"^(:?)-{1,2}(:?)$", lambda d: d.group(1) + "---" + d.group(2), c) for c in split_cells(line)) + " |"
            if i + 1 < len(lines) and kinds[i + 1] == "table-delim":
                line = re.sub(r"\|\s*(\*\*|__)([^|]+?)\1\s*(?=\|)", lambda mm: "| " + mm.group(2).strip() + " ", line)
        if k in ("para", "item", "quote", "table", "heading"):
            line = to_asterisks(line)
            parts = re.split(r"(`+[^`]*`+)", line)
            if not re.search(r"(\b\w\b|\d)\s\*\s(\b\w\b|\d)", line):
                line = "".join(p if p.startswith("`") else SPACED_EMPH.sub(lambda m: m.group(1) + m.group(2).strip() + m.group(1), p) for p in parts)
        out.append(line)
    # join hard-wrapped paragraph lines (renders identically)
    joined, jk = [], []
    for i, line in enumerate(out):
        k = kinds[i]
        if k == "para" and jk and jk[-1] == "para" and not joined[-1].endswith("\\") and not ITEM.match(line):
            joined[-1] = joined[-1] + " " + line.strip()
            continue
        if k == "quote" and jk and jk[-1] == "quote":
            a = re.sub(r"^ {0,3}(> ?)+", "", joined[-1]).strip()
            b = re.sub(r"^ {0,3}(> ?)+", "", line).strip()
            if a and b and not joined[-1].endswith("\\") and not ITEM.match(b) and not ATX.match(b) and not ITEM.match(a) and not ATX.match(a):
                joined[-1] = joined[-1] + " " + b
                continue
        joined.append(line)
        jk.append(k)
    out, kinds = joined, jk
    # blank lines around headings, fences, tables, rules, and before lists
    result = []
    for i, line in enumerate(out):
        k = kinds[i]
        prev = kinds[i - 1] if i else None
        need_before = (k in ("heading", "fence-open", "hr") or (k == "table" and prev not in ("table", "table-delim")) or (k == "item" and prev not in ("item", "blank", "fm", None) and not (out[i - 1].startswith(" ") and prev in ("para", "indented"))))
        if need_before and result and result[-1].strip() and prev != "fm":
            result.append("")
        result.append(line)
        nxt = kinds[i + 1] if i + 1 < len(out) else None
        if nxt is not None and nxt != "blank":
            if k in ("heading", "fence-close", "hr") or (k in ("table", "table-delim") and nxt not in ("table", "table-delim")):
                result.append("")
    # collapse runs of blank lines outside code
    kinds2, _, _ = classify(result)
    final = []
    for i, line in enumerate(result):
        if kinds2[i] == "blank" and final and final[-1] == "" and (i == 0 or kinds2[i - 1] == "blank"):
            continue
        final.append(line)
    while final and final[0] == "" :
        final.pop(0)
    return "\n".join(final) + "\n"


# ---------------------------------------------------------------- main

def report(path, results):
    order = {"error": 0, "warning": 1, "review": 2}
    results = sorted(set(results), key=lambda r: (r[0], order[r[1]], r[2]))
    for line, level, rule, msg in results:
        print("%s:%d: %s [%s] %s" % (path, line, level, rule, msg))
    e = sum(1 for r in results if r[1] == "error")
    w = sum(1 for r in results if r[1] == "warning")
    v = sum(1 for r in results if r[1] == "review")
    print("%s: %d error(s), %d warning(s), %d item(s) to review" % (path, e, w, v))
    return e


def read(path):
    data = open(path, "rb").read()
    try:
        return data.decode("utf-8"), None
    except UnicodeDecodeError as e:
        line = data[:e.start].count(b"\n") + 1
        return data.decode("utf-8", errors="replace"), (line, e)


def main():
    ap = argparse.ArgumentParser(description="Check Markdown against the clean-markdown rules.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--fix", action="store_true", help="apply safe fixes (needs -o or --in-place)")
    ap.add_argument("-o", "--out", help="write the fixed copy here (one input file only)")
    ap.add_argument("--in-place", action="store_true", help="overwrite the input with the fixed copy")
    ap.add_argument("--diff", action="store_true", help="show what --fix would change, write nothing")
    a = ap.parse_args()
    if a.fix and not (a.out or a.in_place):
        ap.error("--fix needs -o OUT.md or --in-place")
    if a.out and len(a.files) != 1:
        ap.error("-o works with one input file")
    total = 0
    for path in a.files:
        text, bad = read(path)
        if bad and (a.fix or a.diff):
            text = open(path, "rb").read().decode("cp1252", errors="replace")
            print("%s: not valid UTF-8; decoded as Windows-1252 before fixing" % path)
        elif bad:
            print("%s:%d: error [encoding] not valid UTF-8 (%s); re-decode the source (often Windows-1252) before anything else" % (path, bad[0], bad[1].reason))
            total += 1
            continue
        if a.diff or a.fix:
            fixed = fix(text)
            if a.diff:
                sys.stdout.writelines(difflib.unified_diff(text.splitlines(True), fixed.splitlines(True), path, path + " (fixed)"))
                continue
            target = a.out or path
            with open(target, "w", encoding="utf-8", newline="\n") as f:
                f.write(fixed)
            print("wrote %s; remaining issues:" % target)
            path, text = target, fixed
        total += report(path, Checker(path, text).run())
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
# END validate_md.py
````
