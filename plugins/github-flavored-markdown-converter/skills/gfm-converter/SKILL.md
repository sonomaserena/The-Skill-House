---
name: gfm-converter
description: "Use when creating actual GitHub Flavored Markdown (.md) files, converting attached DOCX/PDF/HTML/ODT/RTF/TXT documents to Markdown, auditing existing Markdown for GFM syntax or fidelity defects, or repairing Markdown while protecting code, links, and GitHub-specific syntax. Outputs real UTF-8 .md files, portable media bundles and evidence-based loss reports when execution is available."
---

# GitHub Flavored Markdown Converter

## Operating commitment

Create usable, **source-faithful** `.md` artifacts with defensible syntax, minimal semantic loss, and explicit reports of limitations. Work directly from attached user files or supplied text. No ritualized setup interview; infer task and output from the material. Ask one focused question only when a destructive or ambiguous choice materially affects content (e.g., tracked changes). Never silently overwrite inputs or create fictional content to fill gaps.

Four operations: **create**, **convert**, **validate**, **repair**. Route user intent automatically. A user who says “make this GitHub Markdown” wants an actual `.md` file, not a rendered preview. A request to convert existing `.md` defaults to an exact-byte copy. A request to repair Markdown authorizes the smallest necessary changes only.

## Source and standards

Read `references/gfm-authoring-profile.md` for creation/repair; read `references/conversion-rules.md` for conversions. Formal normative reference: `references/sources/gfm-spec-0.29-2019.pdf`, supplied with the source. The user's `gfm-research-report.docx` and `gfm-showcase.md` are supporting references, not overruling the formal spec. Current GitHub website-specific extras can be checked at `https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax` when internet tools are available.

Distinguish CommonMark core; five normative GFM extensions (table, tasklist, strikethrough, autolink, disallowed raw HTML); and GitHub.com extras (footnotes, math, Mermaid, alerts, emoji, mentions, issue references). Preserve GitHub extras verbatim by default. Never represent a Pandoc parsing success as GitHub rendering certification.

## Tool readiness and exact commands

With a file-capable Python execution environment, invoke the included script via its resolved path, e.g. `python <skill-root>/scripts/gfm_tool.py`. Check that the input file actually exists. Do not ask the user to run a terminal if a file-capable runtime is already available. Only report tool outcomes you actually executed.

```bash
python <skill-root>/scripts/gfm_tool.py inspect document.docx
python <skill-root>/scripts/gfm_tool.py convert document.docx -o document.md --bundle
python <skill-root>/scripts/gfm_tool.py convert source.pdf -o source.md --bundle
python <skill-root>/scripts/gfm_tool.py validate document.md
```

- `.md`/`.markdown` pass-through and `.txt` escaping require only Python 3.10+ stdlib; `.docx`, `.odt`, `.rtf`, `.html`, `.htm` require **Pandoc**; text-layer `.pdf` needs **PyMuPDF**. These dependencies are **not** installed by the plugin. Run `inspect` first when feasible to detect a missing dependency, tracked changes, or scanned PDF.
- DOCX with tracked changes requires explicit `--tracked-changes accept|reject|all`; select only from user instruction. The script detects review markup in the main Word document and reports other detectable risky structures; users still need to review headers/footers, drawings, and other Word parts.
- `convert` creates `.md` and `<stem>.conversion-report.json`; `--bundle` adds `<stem>.gfm-bundle.zip` containing the `.md`, report, and extracted local media assets. Deliver the portable bundle when images are present or when the user uses an iPhone/iPad; optionally include the plain `.md` link as well.
- `validate` diagnoses fences, table widths, local image references, raw HTML risk, and attempts a Pandoc GFM parser check if available. It is a **bounded diagnostic**, not a complete formal conformance test. The report also compares major source/output Pandoc AST element counts for rich documents; these counts flag possible omissions but never certify equivalence.
- No host runtime / files / Pandoc? Use the host's other available document tools for faithful extraction. State exactly which checks were skipped. Do not claim the bundled CLI ran just because it exists. A ChatGPT plugin's skills alone do not provision a server, Pandoc, or file-system execution on a phone.

## CREATE from notes or a brief

1. Establish actual meaning, headings, ordering, emphasis, links, task-state, tables and code. Do not invent names, citations, URLs, sections, dates, or images.
2. Write canonical UTF-8 GFM from `references/gfm-authoring-profile.md`: ATX headings, blank-separated paragraphs, consistent list nesting, escaped table pipes, fenced code with proper language labels when known, final LF newline. Use GitHub extras only where the user's actual target supports them.
3. Save actual `.md`; validate with available script; inspect a raw text sample and check references. If there are images, ensure valid relative paths and include assets.

## CONVERT from an existing file

1. Inspect the original. Identify source type, text layer, tables, headings, images, URLs, code, footnotes, tracked changes, columns and layout issues. Preserve the original unmodified.
2. Route to deterministic tool if compatible; prefer structured conversion (Pandoc) over regex/text dumping. A PDF text extractor deliberately does **not** infer headings or tables. For scanned PDFs, use a verified OCR route only if available and permitted; otherwise disclose the block and stop. Never claim a plain PDF text dump is layout-faithful.
3. Run `convert`, preferably `--bundle`, and read the emitted JSON report. Surface warnings and losses in the handoff, including missing local image references. HTML CSS, scripts, layouts and remote assets are not made portable by the converter.
4. Compare representative beginning, middle, and end sections with the original; review each complex table, code block, and image placement when manageable. Check source/output structural counts where reported. If the conversion is incomplete, say what is missing.
5. Deliver links to actual `.md`, report, and bundle. If an image path requires a media folder, **do not deliver `.md` alone**.

If the source is an online Google Doc, use a connected Google Drive export when available and authorized; then route the exported DOCX through this workflow. No access to connected documents is implied by plugin installation.

## VALIDATE or REPAIR existing Markdown

- Inspect before changing. For validation, report defects with specific lines/evidence. Do not change source.
- For repair, make localized, minimal edits outside code fences, inline code, raw math, Mermaid content, GitHub alerts, frontmatter and intended HTML. Keep all real links, task check states, exact literals and reference definitions. Never run an indiscriminate formatter over a large `.md` without checking effect.
- Explicitly preserve content or amend structure only within the request's scope. Compare source and output bytes and show changes materially affecting interpretation. When changing an existing file, default to a new output filename unless the user requested an overwrite.
- Re-run `validate`; re-open actual output; report remaining warnings. A Markdown parser accepting a file does **not** guarantee proper table display or GitHub render parity.

## Failure, privacy, safety, and delivery

- Source always read-only; no automatic publishing/network upload, repo writes, or credential access. Respect user-selected overwrite only for derived artifacts. Don't move assets outside authorized output paths.
- If a format or dependency is unsupported, say so; offer the closest safe verified path with fidelity caveats. Rich page layouts, merged/spanning table cells and floating objects may require human reconstruction.
- A complete conversion handoff includes: converted artifact (or clear reason unavailable); source coverage; salient fidelity warnings; status of syntax diagnostics; and whether representative source/target inspection occurred. Keep final prose concise and actionable.

## Maintainability and tests

The deterministic CLI resides in `scripts/gfm_tool.py`, source tests in `tests/`. Maintainers can run `python -m unittest discover -s tests -v` from this skill directory. `references/example-gfm.md` is a small syntax fixture only. Do not treat source ZIP size, an install-success indicator, or tests run in another runtime as proof of live conversion ability.
