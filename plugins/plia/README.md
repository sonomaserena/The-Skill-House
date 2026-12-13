# PLIA — ChatGPT plugin package

This is the installed **skills-only** PLIA package. It uses the author's supplied `plia.zip` as the canonical content source. Original source files are preserved as references; behavior-specific entry skills explain how to run each workflow.

## Provided capabilities

| Skill | Invocation | Source |
|---|---|---|
| `plia-architect` | "Activate PLIA", create/improve/diagnose/evaluate instructions | Core 5.1.1 |
| `plia-preflight` | "PLIA Preflight", turn unstructured notes into a paste-ready PLIA prompt | Preflight v1.0 |
| `plia-developer` | "Activate PLIA-Dev", generate PLIA-compatible extensions | Dev spec filename v1.1.1 (in-file 1.0.1) |
| `plia-integrity` | "PIUL/SCAN", "PIUL/FULL", compatibility audits, patch proposals | PIUL v1.0 |
| `plia-project-naming` | "PLIA Naming Architect", project folder and filename conventions | Naming Architect v1.0 DOCX (converted to Markdown) |

Three **optional** packs are preserved in the main skill's references: Ops, Orchestration, and Libraries. Load each only by an explicit request as defined in its source. The skills-only build does not include an MCP server, database connection, app view, or automatic filesystem operations.

## Original-source compatibility note

`plia_core_v5.1.1_spec.md` is the highest supplied canonical PLIA core. The Dev and PIUL documents explicitly target a separate **v5.0.0** source that was **not** included in the uploaded ZIP. Their v5.0.0 claims are retained verbatim as original provenance, but cannot be independently verified against an absent v5.0.0 file. They may be run against the provided v5.1.1 core with explicit source-label adjustment and compatibility review; never claim 100% backward compatibility absent a supplied baseline and tests. The Dev filename says **v1.1.1** while its internal VERSION says **1.0.1**; neither is silently corrected.

## Use

Invoke `@PLIA` with your task, e.g.:

- `Activate PLIA. MODE: IMPROVE. Here is my system prompt: ...`
- `PLIA Preflight: turn these disorganized requirements into a paste-ready prompt: ...`
- `PLIA Naming Architect: build a folder and file naming structure for my novel.`
- `PIUL/SCAN: audit this spec and identify contract collisions.`
- `Activate PLIA-Dev. Make a new optional pack for ...`

## Privacy / execution

This package is instruction content only. It has no own network endpoint, OAuth connection, write access, persistence service, or external data collection. Any future integrations must be separately configured, permitted, and validated.

## Package lineage

- Core version in source: v5.1.1
- Plugin format: Agent Plugins 1.0
- Plugin release: 1.0.0
- Original bundle: `plia.zip`
- Converted DOCX text: `skills/plia-project-naming/references/plia_naming_architect_v1_agent.md`
- Source hashes: `SOURCE_MANIFEST.json`
