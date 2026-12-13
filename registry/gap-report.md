# Phase 2 gap report

*2026-12-13. Librarian's report on the collection, written by the Steward acting in that role.*

## What the house holds

Twenty-six packages, every file pinned, and every file reconciled byte-for-byte against its source: the ten Claude plugins synced into the setup session, the Adaptive Skill Creator archive, and the fifteen plugin archives the founder supplied on 2026-12-13. Eleven are standalone skills in `skills/`. Fifteen are whole plugins in `plugins/`, kept intact because their skills lean on plugin-level files and two of them each contain a skill named `instructions` ([D-013](../docs/decisions.md#d-013-whole-plugins-are-held-intact-in-plugins)). Together the plugins carry 26 skills, and all 37 skills pass the Agent Skills frontmatter rules.

The licensing is clear throughout. Everything is founder-owned. Two packages carry MIT-licensed material with its notices intact: `the-image-workshop` (from wuyoscar/GPT-Image2-Skill) and `linguistics-onomastics-expert` (methods from six credited naming skills). Nothing needed quarantine.

## Still missing

Five plug-ins are known only from the Mux registry:

- `pfs`: Prompt Foundry System. Prompt Foundry Nexus describes itself as a synthesis of PFS, so PFS may now matter mainly as history.
- `continuity-fix`: Continuity Fix.
- `casey-calder`: Casey Calder, the persona architect.
- `github-flavored-markdown-converter`: the GFM Converter.
- `plugin-intelligence-agent`: the Plugin Intelligence Agent.

Mux also records Claude editions built on 2026-10-24 for PLIA, Kepler, Research Architect, Serena O., Casey Calder, Bea and the Brainstorming System. The house holds the ChatGPT package for most of these and the Claude edition only for the Brainstorming System. Where a Claude edition differs from its ChatGPT package, it is a separate set of files the house hasn't seen.

## Versions that disagree

| Plug-in | Mux says | The package says |
| --- | --- | --- |
| Master Constraint Generator | unknown | 0.2.1+bundle.9ba6aa88 |
| Pandoc Gold Standard Converter | unknown | 0.6.0 |
| Integration Guide with Bea | conflict: 1.1.0-rc2 or 1.0.1 | 1.0.1 |
| The Fiction Workshop | not in Mux (the Inner Workshop README says 1.4.0) | 1.5.0 |
| The Brainstorming System | Claude edition 1.1.0 | ChatGPT package 1.0.1 |

The rest match: Constraint Architect, Everett, Kepler, PLIA, Research Architect and Serena O.

## Not in Mux

Twelve held packages have no Mux row: clean-markdown, linguistics-onomastics-expert, multi-file-synthesis, novel-building-templates, organize-folders, source-first-research, the-naming-room, prompt-foundry-nexus, software-foundry, the-collaboration-charter, the-fiction-workshop and the-image-workshop. If Mux is to stay the directory ([D-006](../docs/decisions.md#d-006-mux-and-the-house-divide-the-work)), it needs these rows. That's a Notion write, so the house hasn't made it.

## Duplicates and editions

- **Two skills named `instructions`**, inside Master Constraint Generator and the Pandoc converter. Harmless here, because each lives in its own plugin folder. In a host that indexes skills by name, installing both would collide. Rename at the next revision of either.
- **Two editions of The Stacks.** The Claude skill runs 128 lines. The one inside The Fiction Workshop runs 58. Which is current is a decision for the founder.
- **Two editions of the Brainstorming System**, with different files (skill v0.4 against v0.3). Held as two entries linked through `mux_id`.

## Where the skills crowd each other

These clusters are inferred from names and descriptions, not from testing. They're where assessment should look first for consolidation.

- **Prompt and instruction design:** Prompt Foundry Nexus, PLIA, Constraint Architect, Master Constraint Generator, the missing PFS, and, for personas, Casey Calder. Nexus explicitly folds in the first four. The first real question for the Laboratory after the naming pilot: does Nexus do the everyday job of the others, or do they still earn separate places? Retire nothing until that's tested.
- **Markdown and conversion:** clean-markdown, the Pandoc converter, and the missing GFM converter.
- **Research:** Research Architect for scholarship, source-first-research for web questions, The Stacks for creative reading, and Software Foundry for engineering resources. These look complementary, but their triggers will compete.
- **Coordination:** Mux, The Collaboration Charter, the Fiction Workshop's cognitive orchestration, and the house's own crew model. Four answers to "who works on this?" is at least one too many.
- **Notes and handoffs:** Everett's SMEN modules, multi-file-synthesis and the folder organizer touch the same material from different sides.

## Phase 2 exit check

The exit criteria are that the inventory reconciles with its sources and that unclear licenses are quarantined. Both are met for everything held. The phase stays open only for the five missing plug-ins and the Mux rows above.
