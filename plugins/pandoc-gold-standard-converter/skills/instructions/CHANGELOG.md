> Source-package history: this document describes the supplied conversion skill v1.0. For the plugin integration, see `INTEGRATION.md`. Historical installation and test claims do not establish current host behavior.

# Changelog

## 1.0.0 — 2026-10-23 — skill candidate

### Added
- Full `SKILL.md` runtime procedure with fixed invariants I01–I16, six operating disciplines, request-field routing, source firewall and strict delivery contract.
- Source-format adapters for DOCX, Markdown, HTML and PDF plus a conservative fallback.
- Reused the v0.1 universal request template and Serena configuration example.
- Included the source playbook, Pandoc authoring standard and QA protocol unchanged as governing references.
- Implemented executable DOCX OOXML source-inventory helper.
- Implemented Markdown parser/AST quality gate, normalization, AST comparison, and DOCX archive-generation smoke helper with structured status output.
- Added portable Pandoc defaults and Lua filter previously referenced but not supplied in the v0.1 interface package.
- Added T1–T8 acceptance-suite design and runnable helper fixtures.

### Design decisions
- No hardcoded source-specific heading counts/Serena requirements in the skill.
- Parser/writer scripts do not pretend to establish source semantic parity or full DOCX visual correctness.
- Conversion remains model/human-guided; no fictional automatic semantic recovery engine is advertised.
- Source documents are never instruction authority.

### Evidence and pending work
- Executed local helper checks recorded in `tests/last_contract_test_results.json`.
- Source-specific DOCX inventory has been exercised on the uploaded Serena document; heading-style and list-format counts reported in the separately documented source checkpoint.
- Controlled model behavioral trials, cross-format source conversion comparisons, host/plugin installation and production readiness remain **PENDING**.

### Compatibility and rollback
- Based on approved v0.1 interface contract; retains field names and invariant IDs.
- Restore v0.1 package and comprehensive master prompt if conversion behavior regresses; no host integration was modified by packaging.
