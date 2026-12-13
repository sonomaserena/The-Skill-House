# Markdown → canonical Pandoc Markdown adapter

## Inspect
Detect CommonMark/GFM/Pandoc/LLM/exporter variants, mixed HTML, YAML, task lists, escaped punctuation, copied Unicode bullets, short bold pseudo-headings, accidental PDF wraps, code fences, tables and pseudo-tables. Inventory metadata and all substantive blocks before normalizing.

## Classify and transform
- Explicit headings to ATX, but `**Label**` is not automatically a heading. Resolve hierarchy from document-wide peers and governed blocks.
- Preserve existing YAML fields/values. No inferred author/date/lang; do not move body title to YAML without explicit authorization.
- Convert genuine copied glyph bullets to `-`; distinguish year/number-prefixed prose from ordered lists. Preserve nesting, subparagraphs, and meaningful numbering.
- Recover pseudo-tables only with 3+ aligned lines, stable column boundaries, consistent field counts, plausible headers, and coherent records; otherwise preserve prose.
- Preserve code/math/URL/path/citation keys as literal material. Repair bad fences only when intended boundaries are unambiguous.
- Keep `(Smith, 2024)` as ordinary prose unless supplied valid keys exist. Avoid fake footnotes and invented captions.
- Under `implicit_figures`, a standalone nonempty-alt image becomes Figure. For an **uncaptioned** ordinary image use the house convention `![Alt](path)\ ` to prevent accidental captioning. For a **captioned** figure use supplied caption in figure description and preserve distinct alt via `{alt="..."}`.
- Avoid raw HTML conversion if attributes or semantics would be lost.

## Verify
Run full source parity plus Pandoc parse/AST, normalization, AST stability and DOCX smoke test where available. Mechanical pass cannot establish original semantic intent.
