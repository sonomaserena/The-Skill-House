# Constraint Architect — private skills-based plugin

Version: 1.1.0. Converted from the user-supplied Constraint Architect Custom GPT source files without introducing fictitious MCP/API integrations.

## Upgrade notes

Includes eleven selectively routed runtime mechanisms; the twelfth (regression testing) remains offline in The Skill House. Founder approved normal private use with integrated performance and efficiency still unproven. No public release or production qualification claim. The original 1.0.0 release and rollback archive are preserved.

## Usage

- Start a message with `/architect` to produce the eight-part constraint architecture, ten-row quality check, repairs, execution divider, and **then** execute the task.
- Ask to "audit this constraint system" to diagnose and repair it without forcing the full execution protocol.
- Ask for "constraints only" without `/architect` to receive a constraint architecture without downstream task execution.

## File roles

- `plugin.json`: portable plugin identity and interface.
- `skills/constraint-architecture/SKILL.md`: the activated operational behavior and plugin-specific routing.
- `skills/constraint-architecture/references/MASTER.md`: original canonical eight-part source.
- `.../references/Plugin_Authority_and_Consultation_Map.md`: plugin-specific authority/consultation adaptation.
- `.../references/00_*`, `02_*`, `03_*`, `05_*` and doctrine: supporting runtime mechanisms.
- `.../references/original-sources/`: exact original eight-file snapshot for provenance/audits **only**.
- `.../agents/openai.yaml`: skill invocation metadata.
- `assets/`: original icon made for this package.

This release is skills-only; the supplied source contains Markdown knowledge and no working server endpoints, so `mcp.json` is intentionally omitted. Uploaded reference files remain part of the private plugin's package, but they are not automatically a searchable database or an executable API. No persistent memory or automatic cross-run logs are claimed.
