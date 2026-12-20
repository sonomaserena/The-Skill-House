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
2. Extract it from `references/validate_md.md`, which holds the full source as a backup, so you never retype it:

   ```bash
   REF=$(find / -path '*clean-markdown/references/validate_md.md' 2>/dev/null | head -1)
   sed -n '/^# BEGIN validate_md.py$/,/^# END validate_md.py$/p' "$REF" > validate_md.py
   ```

3. If you can read that file but can't run a shell command, write its code block to `validate_md.py` exactly as shown.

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
