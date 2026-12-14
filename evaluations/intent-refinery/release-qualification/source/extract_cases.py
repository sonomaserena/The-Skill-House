"""Extract the founder's five prompts from the M5 docx, verbatim.

Each <w:p> becomes one line. <w:br/> becomes a newline and <w:tab/> a tab.
Text in <w:t> is unescaped and otherwise untouched: no reflow, no trimming
inside a case, no quote or dash normalisation. A case runs from the
paragraph after its label (T01..T05) to the paragraph before the next
label, with leading and trailing empty or whitespace-only paragraphs removed, because those
are spacing between cases, not prompt text. Each file ends with one
newline.

Usage: python3 -I extract_cases.py SOURCE_DIR(unzipped docx) OUT_DIR
"""

import html
import pathlib
import re
import sys

src = pathlib.Path(sys.argv[1]) / "word" / "document.xml"
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
xml = src.read_text(encoding="utf-8")

TOKEN = re.compile(r"<w:t(?:\s[^>]*)?>(.*?)</w:t>|<w:t\s*/>|<w:br\b[^>]*/>|<w:tab\b[^>]*/>|<w:cr\b[^>]*/>", re.S)

lines = []
for para in re.findall(r"<w:p\b[^>]*>.*?</w:p>|<w:p\b[^>]*/>", xml, re.S):
    parts = []
    for m in TOKEN.finditer(para):
        tok = m.group(0)
        if tok.startswith("<w:t"):
            parts.append(html.unescape(m.group(1) or ""))
        elif tok.startswith("<w:tab"):
            parts.append("\t")
        else:
            parts.append("\n")
    lines.append("".join(parts))

label_idx = {}
for i, line in enumerate(lines):
    m = re.fullmatch(r"\s*(T0[1-5])\s*", line)
    if m:
        assert m.group(1) not in label_idx, f"duplicate label {m.group(1)}"
        label_idx[m.group(1)] = i
assert sorted(label_idx) == ["T01", "T02", "T03", "T04", "T05"], label_idx

order = sorted(label_idx, key=label_idx.get)
for n, label in enumerate(order):
    start = label_idx[label] + 1
    end = label_idx[order[n + 1]] if n + 1 < len(order) else len(lines)
    body = lines[start:end]
    while body and body[0].strip() == "":
        body.pop(0)
    while body and body[-1].strip() == "":
        body.pop()
    text = "\n".join(body) + "\n"
    case = f"case-{n + 1}.txt"
    (out / case).write_text(text, encoding="utf-8")
    print(label, "->", case, len(text.encode("utf-8")), "bytes,", text.count("\n"), "lines")

print("title line:", repr(lines[0]))
