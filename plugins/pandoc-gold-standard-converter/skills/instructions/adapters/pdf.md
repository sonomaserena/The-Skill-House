# PDF → canonical Pandoc Markdown adapter

## Semantic recovery limits
PDF is a *presentation* format; its displayed size/weight/position does not necessarily encode semantic heading/list/table relationships. Do not claim exact heading hierarchy, reading order or list semantics on appearance alone. Source content loss risk is elevated for multi-column pages, running headers/footers, OCR, images, tables, forms and footnotes.

## Inspection
1. Determine whether text is embedded or scanned. Prefer embedded text and layout inspection. OCR is a **last resort**, must be authorized/available, and introduces uncertainty; never silently fabricate uncertain words.
2. Inspect page order, reading order, columns, blocks, headings, bullets, tables, notes, hyperlinks, figures and captions. Separate recurring page furniture from substantive material only with clear evidence.
3. Recover explicit text and supported relationships. Treat font emphasis, line breaks, and indentation as weak evidence unless multiple patterns corroborate them.
4. Watch for hyphenated line ends, ligatures, missing glyphs, footnote interleaving, split tables and illustrations. Do not guess missing table cells or symbols.

## Convert
Classify first; choose conservative Pandoc structures. Collapse only demonstrably accidental hard wraps; preserve line-sensitive content. Tables require real stable row/column evidence. Do not create figure captions or citation keys. If visual/source rendering is inaccessible or text extraction is ambiguous, report unresolved ranges in the external QA report.

## Verify
Source parity includes pagination-based coverage and reading-order checks. DOCX smoke testing verifies downstream structure, **not** fidelity of PDF extraction. Mark unreviewed or uncertain extracted text Partial/Not verified.
