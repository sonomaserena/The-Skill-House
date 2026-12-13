# Source-to-GFM conversion rules

Read for conversions, especially rich layouts and preservation claims. Use a loss inventory before and after a conversion, and distinguish extraction from actual semantic structure mapping.

| Source | Default path | Strengths | Loss / review risks |
| --- | --- | --- | --- |
| `.md`/`.markdown` | Exact byte copy | Preserves GFM and GitHub extras | No normalization performed; original invalid syntax stays invalid |
| `.docx` | Pandoc `docx -> gfm` | Headings, tables, emphasis, links, lists, extractable images | Merged cells, columns, floating layout, text boxes, content controls, tracked changes, references |
| `.odt`, `.rtf` | Pandoc `odt/rtf -> gfm` | Many ordinary rich-text structures | Advanced layout, styles, embedded items, tables |
| `.html`/`.htm` | Pandoc `html -> gfm` | Headings, lists, links, simple tables | CSS, interactions, scripts, complex tables, remote images; HTML sanitizer remains separate |
| `.txt` | Literal text escaper | Avoids accidentally turning headings/quotes into syntax | No inferred document structure; line breaks may render differently |
| `.pdf` (extractable) | PyMuPDF text blocks -> escaped Markdown paragraphs | Extracted text content in page order | Headings, tables, columns, links, images, reading order, pagination, hierarchy; MUST REVIEW |
| `.pdf` (scan) | Cannot extract meaningful text without OCR | None in basic converter | Refuse empty success, request/perform verified OCR separately when authorized |
| Slides/sheets/misc. | Appropriate specialized extractor if available | Depends on source | Do not claim support merely because extension exists |

## Preservation contract

**Protect:** words, numbers, named labels, content order, user-authored heading/list relationships, checkboxes, code, math, citations, URLs, internal links and the association between referenced images and captions when observable. Keep unaltered source as the fallback evidence.

**May normalize for NEW content:** heading notation, bullet marker, delimiter style, surrounding blank lines, LF and final newline, unless exact source bytes are requested.

**Do not infer:** tables with missing columns, dates or source citations, a semantically significant heading based only on font size, an image description from an unseen figure, or a mathematical expression from a poor PDF extraction.

**Warnings:** report uncertain reading order, missing or remote images, complex merged/rowspanned table cells, embedded objects, tracked changes, and source constructs GFM cannot carry. A warning is a deliverable property, not an optional apology.

## Fidelity triage

1. Establish document type and scan/selection status; if PDF extraction yields no text, stop and disclose missing OCR.
2. Inspect headings, lists, complex tables, hyperlinks, pictures, code and footnotes. An AST/structured converter is preferable to repeated search-and-replace.
3. Convert with tools actually available, save `.md` plus media and a report. No network calls required or authorized.
4. Compare representative beginning/middle/end samples with original. Check every complex table and code block when manageable.
5. Review GFM with a suitable parser; count missing/unexpected links and files. Parsing a Markdown string is not proof of exact meaning or GitHub rendering parity.

## CLI specifics

```
python scripts/gfm_tool.py convert document.docx -o document.md
python scripts/gfm_tool.py convert document.docx -o document.md --tracked-changes all
python scripts/gfm_tool.py convert source.pdf -o source.md
python scripts/gfm_tool.py validate document.md
```

`convert` will refuse to replace an existing output unless `--overwrite` is set. With DOCX tracked changes, it requires explicit `--tracked-changes accept|reject|all` and records the choice. Pandoc and PyMuPDF are optional executable dependencies, not magically installed by a ChatGPT skill. The report is a JSON sidecar named `<output>.conversion-report.json`. Asset directories are named `<stem>_media` and delivered with the Markdown when present.
