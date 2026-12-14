# Candidate: Intent Refinery (formerly Master Constraint Generator)

- **Proposed id:** `intent-refinery`
- **Kind:** scoped rebuild of an existing founder skill, Master Constraint Generator 0.2.1, as version 2.0 under a new name
- **Proposed by and date:** the founder, 2026-12-13. Name chosen 2026-12-14.
- **Provenance:** the baseline is `plugins/master-constraint-generator`, pinned in the [inventory](../../registry/inventory.json) at archive SHA-256 `2bbb9fd2…7274`. The governing design is the founder-approved [unified specification v1.0](intent-refinery/MCG_2.0_Unified_Master_Specification.pdf), 19 pages, SHA-256 `89623a62bd5f4d001595bf6ac5cb1c439bcf1b860ff1136e8e3f04a23ff61baf`, with the amendments below. Source skills were collected in PR #1, merged at `d4dbda0`. Method lessons come from the [Agent Skills Harness dossier](../dossiers/agent-skills-harness.md).

## The job

Intent Refinery reads a prompt and decides which instructions change what the model does, and how strongly each should govern. Every constraint gets one of three strengths: Must, Default or Open. It tightens what needs tightening and gives room back where a prompt is fencing in work that should breathe. When a prompt already works, it leaves the prompt alone.

Example request: "This worldbuilding prompt keeps getting me stiff, dutiful scenes. `/loosen` it, but keep the canon about the mill family."

## When it should and shouldn't activate

Should: "This prompt is too rigid, what's choking it?" and "Here's a scene I loved, give me a prompt that gets more like it."

Shouldn't: "Make me a prompt for a cover letter", which is general prompt creation and belongs to Prompt Foundry Nexus. Also "Run `/architect` on this task", which belongs to Constraint Architect.

## What must be preserved

Specification decisions D01–D05: the eight capabilities as functions, the conditional CEH modules, the gold corpus with its provenance, the One-Lever Intervention Map, and the authority boundaries. Explicit user requirements are never silently demoted. The existing commands `/constrain`, `/constrain-light` and `/constrain-audit` keep working.

## Amendments to the specification

The founder approved these on 2026-12-14. Where an amendment and the specification disagree, the amendment governs. Numbering continues the specification's own register.

| ID | Amends | Decision |
| --- | --- | --- |
| D25 | D22, pages 1, 15 and 16 | **Rename now.** The 2.0 release is Intent Refinery. This reverses D22. The skill id, plugin folder and frontmatter `name` are `intent-refinery`, replacing `master-constraint-generator` in the folder tree and naming rule on page 15. The title, the diagram on page 16 and the ownership table read Intent Refinery. |
| D26 | Description and triggering | **Keep the jobs apart in the description.** It leads with constraint strength, loosening and prompts that are over-rigid or drifting, and it includes "formerly Master Constraint Generator". It does not claim general prompt creation or intent routing, which the ownership table gives to PFN. The founder kept the word "intent" in the name, so the description carries the distinction. |
| D27 | Baseline custody | **Two folders, one lineage.** MCG 0.2.1 stays at `plugins/master-constraint-generator` unchanged, as the rollback copy. The 2.0 build gets its own folder and inventory entry, added when it is built and marked as superseding 0.2.1. |
| D28 | M1, M5 | **Freeze the founder's prompts first.** During M1 the founder supplies five real prompts, one per qualification case on page 18, with a bad output where the founder has one. They are frozen in `evaluations/intent-refinery/` before M2 begins, so the build can't be tuned to the cases that will judge it. |
| D29 | Source adoption, pages 8 and 19 | **Agent Context Audit doesn't block anything.** `/loosen` is built from that source's functional goals, Prompt Improving and the house's own reasoning, with no text copied. The build doesn't wait for its rights to clear. |
| D30 | Pages 8–9 | **The fourteen sources are a menu, not an obligation.** A source is used only where it supplies a behaviour the package lacks, and each behaviour still has one owner. Continuity Fix and Source-First Research are expected to add little now that Conflict Patterns and Requirements Analysis are collected. That is an expectation, not a finding. |
| D31 | Page 15 | **Test fixtures stay outside the package.** `evaluation-corpus.md` moves out of `references/` into `evaluations/intent-refinery/`. The shipped package has four references. |
| D32 | Pages 15 and 18 | **The host is a founder decision (settled by D34):** ChatGPT, Claude or both. It decides how the five commands are registered and where the metadata lives. M2's method can be written host-neutrally, but packaging waits for the answer. |
| D33 | Page 9, source custody | **Correction of fact.** The Validate workflow passed on the PR #1 merge commit `d4dbda0` on `main`. This was checked through the GitHub API on 2026-12-14. |
| D34 | D32 | **Both hosts, two editions** (founder, 2026-12-14; [D-023](../../docs/decisions.md#d-023-intent-refinery-ships-in-two-editions)). The ChatGPT edition is a self-contained plugin. The Claude edition is a standalone skill that carries its core method and hands work to installed house skills only when they are present, saying so when one is missing. Packaging details, such as how the five commands are registered on each host, are settled at M4. |
| D35 | D28 | **Prompts come later, unseen by the builder** (founder, 2026-12-14). The founder withdrew the first five prompts, which were removed from the repository, and will supply new ones before the comparison. They no longer have to exist before M2: what matters is that the builder never sees them, and prompts written after the build guarantee that. The method in the [release qualification plan](../../evaluations/intent-refinery/release-qualification/plan.md) stands, and its per-case checks are written when the prompts arrive. |
| D36 | D03, M4 | **The gold corpus ships whole** (founder, 2026-12-14). Both worked deliverables stay in the shipped package with the prompts, annotations and pattern matrix. |
| D37 | Page 15 budget | **The ~123 KB reference figure is an optimization objective, not a release requirement** (founder, 2026-12-14). Missing it doesn't block release. |
| D38 | Page 15, M4 | **Selective loading before removal** (founder, 2026-12-14). Reduce what each request reads before removing anything valuable from what ships. |
| D39 | D27 | **MCG 0.2.1 stays an unchanged rollback copy** (founder, 2026-12-14), reaffirmed for release. |
| D40 | D35, M5 | **Five replacement prompts, tested verbatim** (founder, 2026-12-14). The founder supplied five new prompts, labelled T01 to T05, and asked that they be preserved exactly, with nothing refined, corrected or optimized before testing. They are frozen in the [release qualification plan](../../evaluations/intent-refinery/release-qualification/plan.md), one unlabelled file per case, with the category mapping kept apart in `key.md`. |
| D41 | M5, M6 | **Complete without qualification** (founder, 2026-12-14; [D-027](../../docs/decisions.md#d-027-intent-refinery-is-complete-without-qualification)). The founder declined M5's agent batch as too costly, declared Intent Refinery complete, and asked for it to be prepared for both ChatGPT plugin and Claude skill development. Both editions are `2.0.0`, approved with qualification waived. |

## Shape

One plugin with one governing skill, per page 15 as amended by D25 and D31. The references are `constraint-compiler.md`, `conditional-modules.md`, `conflicts-and-dependencies.md` and `gold-corpus.md`. There are five commands: `/constrain`, `/constrain-light`, `/constrain-audit`, `/constrain-from-example` and `/loosen`. The reference budget is about 123 KB, against 369.5 KB for 0.2.1. That is an optimization objective, not a release requirement (D37), and it is pursued by loading only what each request needs (D38). Two editions share the method (D34): the standalone Claude skill at `skills/intent-refinery` and the self-contained ChatGPT plugin at `plugins/intent-refinery`.

## How we'll know it works

The baseline is MCG 0.2.1. The tasks are five founder prompts, supplied before the run and never seen by the builder (D35). The founder judges each pair of downstream outputs blind to version. The acceptance criteria are those on page 18, and the package must be measurably smaller than 0.2.1. The trial report will say how it was executed, and one model writing both versions is not an independent comparison. One focused batch, then retests only of affected cases (D-018).

## Risks and costs

- **Rights:** Agent Context Audit and Compress Prompt have unverified redistribution rights. Their functional goals may be used, but not their text.
- **Overlap:** PFN already holds an MCG-derived constraint engine and failure diagnosis. Proven methods may move there later, under a separate decision (D24).
- **Plan usage:** building happens in-session. The qualification batch needs the founder's OK before it runs.
- **Triggering:** "intent" overlaps PFN's vocabulary (D26).

## Decision

Build approved: the specification on 2026-12-13, these amendments on 2026-12-14. M1 is complete: the host is settled (D34) and the [release qualification method](../../evaluations/intent-refinery/release-qualification/plan.md) is set. The test prompts come from the founder before the comparison, not before the build (D35).

## Build status

**M2 complete, 2026-12-14.** The governing skill is at [`skills/intent-refinery`](../../skills/intent-refinery/SKILL.md), version `2.0.0-m2`, built in-session by the Steward as Architect, with no agents. It implements Must, Default and Open with authority, scope, activation, priority, dependencies and failure consequence kept as separate attributes. It also carries the four mechanisms, the eight-component internal checklist, one compiler, one routing mechanism, and the four references this page names. The three existing commands work on the new method. Every file of 0.2.1 is accounted for in [the migration map](intent-refinery/migration-map.md), and the choices that shaped the build are [D-024](../../docs/decisions.md#d-024-how-intent-refinerys-m2-build-was-shaped). Nothing has been behaviour-tested.

**M3 complete, 2026-12-14.** Version `2.0.0-m3` is the functionally complete candidate the specification asks M3 to deliver (page 17), built in-session by the Steward as Architect, with no agents. All five commands are registered, and each states how far it may intervene. `/constrain-from-example` extracts transferable qualities from a sample the person values, with evidence and confidence and with the sample's content left behind. `/loosen` proposes narrowing, softening, delegation and removal, never tightens, and holds every relaxation of an explicit requirement for the person's go-ahead. `/constrain-audit` gains a diagnosis of a supplied bad output that keeps what was observed apart from what probably caused it. A change to a requirement is carried through its dependents and shown to the person. Mode selection covers all five commands. No file was added, and the gold corpus is unchanged. The record is in [the migration map](intent-refinery/migration-map.md#what-m3-added) and the choices are [D-025](../../docs/decisions.md#d-025-how-intent-refinerys-m3-build-was-shaped). Nothing has been behaviour-tested.

**M4 complete, 2026-12-14.** Both editions are release candidates at version `2.0.0-rc.1`, subject to M5 qualification, built in-session by the Steward as Architect, with no agents. The Claude edition, `skills/intent-refinery`, gains `license` and `metadata.version` in its frontmatter, a per-command loading map with search hints for the gold corpus, and portable handoffs to Prompt Foundry Nexus and Constraint Architect. The ChatGPT edition, `plugins/intent-refinery`, is self-contained. It has both manifests in the founder's current convention, `agents/openai.yaml` within the documented limits, the founder's icon carried over unchanged, and a byte-identical copy of the method that a test keeps in step. Each edition has its own inventory entry and pins. The gold corpus ships whole (D36). Each command's designed loading path reads 10–20% of the 260 KB package. The record is in [the migration map](intent-refinery/migration-map.md#what-m4-added) and the choices are [D-026](../../docs/decisions.md#d-026-how-intent-refinerys-m4-build-was-shaped). Nothing has been behaviour-tested.

**Complete, 2026-12-14 (D41).** Both editions are version `2.0.0`, approved by the founder with M5's qualification waived, so neither is behaviour-tested. M5's frozen cases and checks stay in the [plan](../../evaluations/intent-refinery/release-qualification/plan.md) for a later run. M6's deliverables are in [the release notes](intent-refinery/release-notes.md): the two install-shaped packages with their hashes, install steps for each host, rollback to MCG 0.2.1, and known limits. Nothing has been installed.
