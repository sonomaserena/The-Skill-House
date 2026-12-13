# Phase 2 gap report

*2026-12-13, updated after the second delivery the same day. Librarian's report on the collection, written by the Steward acting in that role.*

## What the house holds

Thirty-two packages, every file pinned, and every file reconciled byte-for-byte against its source: the ten Claude plugins synced into the setup session, the Adaptive Skill Creator archive, and the twenty-one plugin archives the founder supplied across two deliveries. A second PLIA archive in the later delivery was identical to the first, so nothing changed there.

Eleven packages are standalone skills in `skills/`. Twenty-one are whole plugins in `plugins/`, kept intact ([D-013](../docs/decisions.md#d-013-whole-plugins-are-held-intact-in-plugins)). Together they carry 43 skills, and every one passes the Agent Skills frontmatter rules.

The licensing is clear throughout. Everything is founder-owned. Two packages carry MIT-licensed material with its notices intact: `the-image-workshop` (from wuyoscar/GPT-Image2-Skill) and `linguistics-onomastics-expert` (methods from six credited naming skills). Nothing needed quarantine.

## Still missing

Every plug-in in the Mux registry is now held. What remains is editions. Mux records Claude editions built on 2026-10-24 for PLIA, Kepler, Research Architect, Serena O., Casey Calder and Bea. The house holds the ChatGPT packages for these and the Claude edition only for the Brainstorming System and Mux. Where a Claude edition differs from its ChatGPT package, it's a separate set of files the house hasn't seen. That's worth collecting when convenient, but it doesn't block anything.

## Versions that disagree

| Plug-in | Mux says | The package says |
| --- | --- | --- |
| Prompt Foundry System | 1.3.0 candidate (runtime instructions) | 0.4.1+bundle.8459cea6 (bundle numbered separately) |
| Master Constraint Generator | unknown | 0.2.1+bundle.9ba6aa88 |
| Pandoc Gold Standard Converter | unknown | 0.6.0 |
| Integration Guide with Bea | conflict: 1.1.0-rc2 or 1.0.1 | 1.0.1 |
| Continuity Fix | 1.0.0 | 1.0.1 |
| Mux | ChatGPT plugin 0.1.0 | 0.2.0 |
| The Fiction Workshop | not in Mux (the Inner Workshop README says 1.4.0) | 1.5.0 |
| The Brainstorming System | Claude edition 1.1.0 | ChatGPT package 1.0.1 |

The rest match: Casey Calder, Constraint Architect, Everett, the GFM Converter, Kepler, PLIA, the Plugin Intelligence Agent, Research Architect and Serena O.

## Not in Mux

Twelve held packages have no Mux row: clean-markdown, linguistics-onomastics-expert, multi-file-synthesis, novel-building-templates, organize-folders, source-first-research, the-naming-room, prompt-foundry-nexus, software-foundry, the-collaboration-charter, the-fiction-workshop and the-image-workshop. If Mux is to stay the directory ([D-006](../docs/decisions.md#d-006-mux-and-the-house-divide-the-work)), it needs these rows, and its own row needs version 0.2.0. Those are Notion writes, so the house hasn't made them.

## Duplicates and editions

- **Three skills named `instructions`**, inside Prompt Foundry System, Master Constraint Generator and the Pandoc converter. All three came from ChatGPT's GPT-to-plugin conversion. They're harmless here, because each lives in its own plugin folder, but a host that indexes skills by name would collide on them. Rename each at its next revision.
- **Two editions of Mux.** The Claude skill is the original directory keeper. The ChatGPT plugin, 0.2.0, is newer and broader: readiness checks, recovery, a schema contract and an operation protocol. Held as two entries ([D-015](../docs/decisions.md#d-015-editions-of-the-same-plug-in-are-separate-entries)).
- **Two editions of The Stacks.** The Claude skill runs 128 lines, and the one inside The Fiction Workshop runs 58. Which is current is the founder's call.
- **Two editions of the Brainstorming System**, with different files (skill v0.4 against v0.3).

## Where the skills crowd each other

These clusters are inferred from names, descriptions and the packages' own statements, not from testing. They're where assessment should look first.

- **Prompt and instruction design.** The family is complete now: Prompt Foundry System, Master Constraint Generator, Constraint Architect, PLIA, and Prompt Foundry Nexus, which says it synthesizes the other four. Casey Calder covers personas. The Laboratory's first question after the naming pilot: does Nexus do the everyday job of the four it draws on, or do they still earn separate places? Retire nothing until that's tested.
- **Markdown and conversion.** clean-markdown, the GFM Converter and the Pandoc converter. Each has its own checker or contract tests, so they can be compared on the same inputs cheaply, without model calls.
- **Research.** Research Architect for scholarship, source-first-research for web questions, The Stacks for creative reading, and Software Foundry for engineering resources. These look complementary, but their triggers will compete.
- **Coordination, now partly settled by the founder's own design.** Mux 0.2.0 gives the ecosystem a division of labor. Mux owns navigation and directory evidence, the Collaboration Charter owns how plug-ins work together, and the Plugin Intelligence Agent owns assessment evidence. That leaves two overlaps for the house to resolve. One is with its own crew model, which should defer to the Charter whenever plug-ins rather than house roles are being convened. The other is with the Fiction Workshop's cognitive orchestration.
- **Assessment.** The Plugin Intelligence Agent analyzes packages, classifies capabilities, scores quality and writes reports to Notion. That is most of what the house's Anatomist and part of what its Evaluator do. The difference worth keeping: PIA judges a package as it stands, and the Evaluator measures whether a skill beats a baseline on frozen tasks. The cleanest next step is for the Anatomist's first dossier to be on PIA itself, an owned and fully authorized source, before the house builds its own method any further.
- **Notes and handoffs.** Everett's SMEN modules, Continuity Fix, multi-file-synthesis and the folder organizer touch the same material from different sides. Continuity Fix and multi-file-synthesis are closest: both reconcile claims across files.

## Phase 2 exit check

The exit criteria are that the inventory reconciles with its sources and that unclear licenses are quarantined. Both are met, and every known plug-in is held. Phase 2 is closed ([D-016](../docs/decisions.md#d-016-phase-2-closes)). The Claude editions, the Mux rows and the edition questions carry forward as ordinary backlog.
