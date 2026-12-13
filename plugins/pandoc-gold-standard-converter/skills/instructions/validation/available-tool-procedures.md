# Available-Tool Procedure and Honest QA Reporting

## Scope

The source-parity audit (Gates 0–2) is independent of Pandoc. Mechanical helpers **cannot** prove completeness, source meaning, correct OCR, correct Word numbering, or unmodified identifiers merely by parsing the candidate Markdown.

The packaged `validate_pandoc.py` supports Gates 3–7, leaving Gate 7 `Partial` after valid DOCX package generation pending semantic/visual review, and Gate 8 `Not executed` pending manual promotion. A human/model reviewer must compare the original source against the candidate before claiming gold-standard quality.

## Basic procedure

From the package root:

```bash
python scripts/inspect_docx.py "source.docx" --out source_inventory.json

python scripts/validate_pandoc.py "candidate.md" --out-dir qa_out

python tests/run_contract_tests.py
```

The first command applies only to DOCX and produces an **inventory**, not a complete source conversion. For PDFs/HTML/Markdown perform source-specific inventory using the relevant adapter and actually available tools.

To use an **authorized** reference DOCX:

```bash
python scripts/validate_pandoc.py candidate.md --out-dir qa_out --reference-doc reference.docx
```

Never substitute the source DOCX for a style reference without explicit authorization. Do not ship the temporary smoke-test DOCX unless the user requested it.

## Internals

Reader extensions:
`markdown+yaml_metadata_block+fenced_divs+bracketed_spans+definition_lists+footnotes+pipe_tables+table_captions+implicit_figures+link_attributes+header_attributes+fenced_code_attributes+citations`

- **Gate 3:** `pandoc INPUT --from=READER --to=json --fail-if-warnings -o source.ast.json`
- **Gate 4:** rerun with `--lua-filter=validation/06_PANDOC_QUALITY_GATE.lua`; errors block, warnings become `Partial` until reviewed.
- **Gate 5:** `pandoc INPUT --defaults=validation/04_PANDOC_MARKDOWN_DEFAULTS.yaml -o normalized_candidate.md`, then parse again.
- **Gate 6:** compare full AST JSON after removal of the top-level `pandoc-api-version` field. Differences require investigation; the script records `Partial`, never silently accepts them.
- **Gate 7:** generate DOCX using `validation/05_PANDOC_DOCX_DEFAULTS.yaml`, verify the archive and main XML are readable; **then inspect actual Word structure/rendering** for full gate acceptance. Successful generation alone is `Partial`.
- **Gate 8:** only promote normalized Markdown after source parity and applicable tool gates genuinely pass. The script does **not** promote automatically.

## If tools are missing

Mark unavailable checks `Not executed`. Missing Pandoc does not prevent delivering a source-reviewed candidate, but it prevents a claim of mechanically validated or gold-standard accepted output. If the Lua filter or defaults are unavailable, perform documented equivalents and disclose the substitution and reduced coverage. An AST mismatch is review-required even if the document looks correct.

## Gate-specific statuses

| Gate | Proof needed | Executable helper coverage |
| --- | --- | --- |
| 0 Source integrity | Source inventory, first/last substantive blocks, extraction gaps | DOCX inventory helper; manual review required |
| 1 Semantic fidelity | Actual comparison source→candidate, once-only survival, correct relationships | Manual/model audit required |
| 2 Canonical authoring | Actual standard applied to candidate | Manual/model review, partly observable from AST |
| 3 Parse | Successful Pandoc with intended extensions, no warnings | Automated |
| 4 AST quality | Quality filter + warning review | Automated filter; warning review manual |
| 5 Normalization | Writer output re-parsed without warnings | Automated |
| 6 AST stability | Pre/post AST equal or differences satisfactorily justified | Automated equality; mismatch review manual |
| 7 DOCX smoke | Generation, structure, and target rendering are correct | Generation/XML automated; content/rendering manual |
| 8 Promote | Every applicable prior gate accepted; final file unambiguously identified | Explicit human/model decision |

## Reproducibility note

`mechanical_qa.json` records executed Pandoc commands, statuses, and artifacts. Exit code 0 means **no automated failure detected**, not that source parity or full DOCX smoke review passed. Do not interpret that exit code as production certification.
