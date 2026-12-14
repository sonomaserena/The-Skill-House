# ASC M1 construction verification

M1 exercises the construction part of frozen ASC-C17 (E07) and deterministic portions of ASC-C02, ASC-C05, ASC-C06 and ASC-C08. The M0 cases and benchmark thresholds remain unchanged. This is structural engineering evidence; it does not score the language-model creator or downstream skills.

- Minimal fixture: completed meeting-note skill, three labeled outputs, no optional resources, generated on all three target profiles twice; compare all file bytes, canonical manifest and archive digests.
- Resource-rich fixture: authored entrypoint, conditional reference, Python helper and icon with exact hashes, generated OpenAI metadata, repeated build and archive; compare bytes and verify ZIP membership.
- Negative fixtures: invalid/duplicate YAML, slug and required field errors, unresolved links, traversal, case and prefix collisions, missing dependencies, placeholders, credential patterns, absent license notice, tampering, archive symlinks and extra members, unsafe destinations and active SVG.
- Scoped repair fixture: replace only description on an exact content-hash-bound copy; verify unchanged body, metadata and all other files; refuse unapproved body change and never modify source.
- Preserve historical ASC and current baseline at M1 integration; execute the frozen v1 checker with malformed and pending records; existing House tests exercise its other behavior. No model call or native activation.
- Record actual hashes and CI results in the [progress register](../../../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md). Full P/U/E behavioral assertions remain unrun.

The executable cases live in [test_asc_m1_construction.py](../../../tests/test_asc_m1_construction.py). No private material enters these fixtures.
