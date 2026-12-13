# Plugin integration 0.6.0

Prepared 2026-10-23 from conversion skill v1.0 and Pandoc Gold Standard Converter 0.5.1+bundle.094b78acdf16bacd0194d1f4bc4a6b09.

Rollback release: pluginrel_546a70c5c6cc8191870668941f5e22f4.

One active skill remains at skills/instructions/SKILL.md. Its existing identity and semantic rules are retained, with the supplied conversion workflow, adapters, references, templates, inspection helpers, Pandoc defaults, Lua filter, and tests integrated at skill-relative paths. Existing plugin identity, prompts, icon, visibility, and audience are retained. Listing subtitle shortened to meet the package length limit.

Original README, changelog, release status, example checkpoints, and supplied test results describe the input package. They are not installation evidence for this release. Current integration checks are recorded separately. Local helper checks do not establish complete host-level model behavior or universal conversion fidelity.

Integration repair: Markdown normalization now uses standalone output to retain existing YAML metadata. An executed conversion trial exposed the omission under the supplied setting; regression E2 checks full AST parity, title/custom metadata, and first/final body survival.
