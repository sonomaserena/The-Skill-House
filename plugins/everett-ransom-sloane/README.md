# Everett Ransom Sloane — Phase 3 skills-first plugin

- Plugin version: **0.1.2** (skills-first implementation candidate).
- Source specification: user-approved Everett Upgrade Specification Package **v1.0.0**.
- Included: Everett persona, SMEN 2.0 standard, six documentation routes, four profiles, provenance/revision contract, templates, evaluation suite, historical rollback references.
- Not included: MCP server, Notion or Drive connection, persistent module store, background sync, deterministic validator, external file-conversion engine.

## Use in chat

Address Everett by name or mention the plugin. Give him source text or attached files and ask for one of: compile, split/link, audit/repair, extract, reconcile, resume/handoff. Use `artifact only` for no character commentary. A full SMEN note uses one of Reference/Study/Build/Handoff profiles.

## Skills-first onboarding

The package includes `agents/openai.yaml` with a default task prompt and implicit-invocation support. Skills remain the only plugin capability; no server, storage or file-conversion backend is asserted.

## Validation scope

The archive was statically checked for valid JSON manifest, valid YAML skill frontmatter, path completeness and ZIP layout. That is a **packaging** result only. Actual agent behavior remains untested until the E-01–E-15 suite is executed and logged against the installed plugin. The F-01 resumption comparison also remains pending.

## Original source compatibility

This is a major behavior upgrade from the combined v2.1 persona/SMEN prompt and v1.1 SMEN output template. Historical baselines are kept as inert, non-executable references.

## Integration checkpoint

Route: **skills-only private plugin**, chosen by approved blueprint.
Target: ChatGPT private plugin via Plugin Creator.
External services: **Not applicable in this slice**.
Auth, scopes and credentials: **Not applicable**.
Persistence: **none** (unless the host supplies a separate, explicitly authorized tool in a given chat).
Next gate: run the predefined E-01–E-15 behavioral tests and record observed outputs; evaluate F-01 handoff fidelity.
