# GitHub Flavored Markdown Converter — private plugin

Version 1.1.0. Imported and upgraded from the supplied `github-flavored-markdown.zip` skill.

## What it does

Produces GitHub-oriented UTF-8 `.md` files; converts DOCX, HTML, ODT, RTF, TXT, existing Markdown, and text-layer PDFs; detects possible losses; validates with bounded diagnostics; and optionally packages Markdown/report/embedded media in a ZIP. Also contains skill instructions for content-aware drafting and conservative Markdown repair.

## Runtime truth

This is a **skills-only plugin**, with a tested Python script bundled inside its skill. It has **no remote MCP server**. A ChatGPT or Codex runtime with file execution can invoke the script, subject to installed dependencies; installing a skills-only plugin does not install Pandoc, PyMuPDF, nor a cloud file-conversion service on the user's iOS device.

## CLI

Run from `skills/gfm-converter/`:

```
python scripts/gfm_tool.py inspect INPUT.docx
python scripts/gfm_tool.py convert INPUT.docx -o OUTPUT.md --bundle
python scripts/gfm_tool.py validate OUTPUT.md
python -m unittest discover -s tests -v
```

Dependency availability: Python 3.10+ for .md/.markdown/.txt and validation diagnostics; `pandoc` for .docx/.odt/.rtf/.html/.htm and GFM parser checks; `PyMuPDF` for text-layer PDFs. Scans require separate authorized OCR and review. This is not a WYSIWYG Word/PDF layout converter.

## Preservation / QA

- Exact-byte Markdown passthrough (UTF-8 required), safe output naming and source protection.
- Opt-in tracked-changes handling; report ambiguous/unsupported DOCX features.
- Portable ZIP bundling and image-path diagnostics.
- AST source/target structural counters for Pandoc rich formats, alongside manual review gate.
- No claims of formal conformance, complete semantic equivalence or GitHub rendering parity.

## provenance

Source bundle's own PDF, DOCX, example Markdown, conversion rules and tests were preserved or adapted in the plugin skill; the duplicate legacy SKILL file was consolidated. No credentials or third-party connections are bundled.
