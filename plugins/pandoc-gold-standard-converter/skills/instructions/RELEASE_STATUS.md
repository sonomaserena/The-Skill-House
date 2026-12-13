> Source-package history: this document describes the supplied conversion skill v1.0. For the plugin integration, see `INTEGRATION.md`. Historical installation and test claims do not establish current host behavior.

# Pandoc Gold Standard Conversion Skill v1.0 — Release Status

**Status:** Packaged, statically reviewed skill candidate. **Behavioral validation and host installation pending.**

## Evidence executed

- `SKILL.md` plus supporting Markdown files parsed in installed Pandoc 3.1.11.1 without warnings.
- Four original governing/scaffold references were copied byte-for-byte (SHA-256 checked).
- DOCX inspection helper executed against the supplied Serena source, observing one Heading 1, fourteen Heading 2, forty-three Heading 3, 180 bullet and 27 decimal list paragraphs. See `examples/serena_source_checkpoint.md`.
- `python tests/run_contract_tests.py` executed: nine checks reported `Passed`. Several cover **only tools/static contracts**, not model conversion behavior. See `tests/last_contract_test_results.json`.
- Full Pandoc parse → AST filter → normalize → AST equality → DOCX archive smoke path exercised on a controlled Markdown fixture; DOCX generation is only `Partial` pending content/rendering inspection.

## Not established

- No installation or activation in a specific GPT/plugin host was performed.
- No model-performed end-to-end conversion of T1–T8 was run.
- No controlled comparison of the prior comprehensive master prompt against skill + compact request was run.
- PDF and HTML semantic conversion adapters have procedural coverage but no dedicated executable extraction tools or cross-format behavioral tests.
- No production certification or universal lossless-conversion guarantee is claimed.

## Release decision

**Accept v1.0 as a distributable implementation candidate for controlled testing.**

Do not replace the existing master prompt as a certified baseline until conversion-quality comparisons establish parity or improvement on actual source documents.
