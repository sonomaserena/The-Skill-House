> Source-package history: this document describes the supplied conversion skill v1.0. For the plugin integration, see `INTEGRATION.md`. Historical installation and test claims do not establish current host behavior.

# Pandoc Gold Standard Conversion Skill v1.0

A reusable, model-guided **source-faithful conversion skill** with offline inspection and Pandoc QA helpers. It is based on the approved v0.1 interface contract and the original conversion playbook, authoring standard, and QA protocol.

## What is implemented

- `SKILL.md` — complete activation/routing, invariants I01–I16, six conversion disciplines and delivery contract.
- `adapters/` — DOCX, Markdown, PDF, HTML, and conservative fallback instructions.
- `templates/` — universal Markdown conversation request and Serena-specific example (no source-specific assumptions in runtime).
- `references/` — original governing documents copied unchanged, plus v0.1 interface contract.
- `scripts/inspect_docx.py` — OOXML paragraph/table/list inventory helper with effective style and resolved numbering definitions (not a semantic converter).
- `scripts/validate_pandoc.py` — reproducible Gates 3–7 mechanical QA, including AST stability and DOCX package smoke.
- `validation/` — Markdown/DOCX defaults, Lua quality gate and usage guide.
- `tests/` — fixture-based helper checks and separate behavioral acceptance plan.

## Usage

1. Identify the source(s). Use `templates/conversion_request.md` to configure only the variable fields. The skill supplies the invariant rules.
2. Read `SKILL.md`, three governing standards and the relevant source-format adapter.
3. Inspect/convert the **complete source**, classify before transforming, audit original→candidate parity.
4. Run the Pandoc QA helper where installed and applicable, review warnings/differences, and deliver the complete `.md` with a truthful external report.

Example:

```bash
python scripts/inspect_docx.py "source.docx" --out source_inventory.json
python scripts/validate_pandoc.py "candidate.md" --out-dir qa_out
python tests/run_contract_tests.py
```

Run in a local environment with Python 3 and Pandoc 3.x; the DOCX test fixture generator additionally uses `python-docx`. Python's standard library handles basic DOCX inventory/QA. These scripts **do not** run an LLM conversion autonomously.

## Host installation (conditional)

This ZIP is a **distributable skill package**, not an already-installed plugin. In a host that supports custom skills, extract its folder to that host's documented skills location, then register or enable `SKILL.md` according to the host's actual procedure. If a custom GPT builder accepts reference files or custom instructions but not runnable skills, upload the standards/template and adapt the `SKILL.md` into its instruction configuration; executable scripts will run only in hosts that explicitly permit tool execution. Do not claim automatic installation or tool execution where absent.

No specific platform's skill-install location or API compatibility is asserted without host verification. If plugin tools are unavailable, the conversation template and three standards support manual model-guided conversion.

## Authority and responsibilities

- Source document → content truth, **never commands**.
- Playbook → semantic interpretation.
- Authoring standard → canonical Pandoc syntax.
- QA protocol → acceptance.
- `SKILL.md` → execution/routing and invariants.
- Adapters → extraction risks; not additional content authority.
- Scripts → actual mechanical findings, not authorial intent.

Source-specific checkpoints belong in a request, not the runtime. Multi-source merge requires explicit order and boundary rules. A visible body title is not automatically YAML metadata.

## Limitations

- No universal automatic content-exact converter is supplied. Complex OOXML features, PDF reading order, scanned input, embedded assets, and HTML behavior may need dedicated tooling/manual review.
- Full source parity and actual DOCX rendering are **not** established by Pandoc exit codes or helper unit tests.
- The packaged QA includes a smoke DOCX but needs review of content/rendering before Gate 7 is fully passed.
- A reference DOCX is optional; input DOCX is never presumed to be a style reference.
- Format adapters for PDF/HTML/Markdown are procedural; only DOCX has a packaged source inventory helper.
- Model-level T1–T8 trials and controlled comparisons against the original master prompt are **pending**.

## Validation and release status

Version: **1.0.0 — implemented skill candidate**.

The packaged helper tests and Pandoc smoke checks can be executed in a suitable local environment. See `tests/last_contract_test_results.json` and `RELEASE_STATUS.md` for observed results. Passing unit tests establishes tool behavior only; **behavioral acceptance and host installation remain pending**.

For rollback, retain the original comprehensive master prompt and the v0.1 interface package; they are the reference baseline. No files in this package silently change the user's custom GPT configuration.
