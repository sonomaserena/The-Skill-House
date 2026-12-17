# Workshop

The Workshop is where outside methods and existing skills get taken apart and turned into candidate skills. It holds research leads, capability dossiers and candidate proposals. Nothing in here is a working skill yet; that lives in `skills/`.

## Start from a problem

Use [Skill Research & Development](research/README.md) when an idea or failure needs investigation. The [Self-Correction pilot](research/self-correction.md) connects a paper, an inventory comparison and a [candidate](candidates/self-correction.md) to a frozen experiment. For a single implementation, follow the protocol below.

## The Capability Mining Protocol

Every study of a source follows the same seven steps. The Anatomist owns steps 1 to 6, the Architect builds in step 7, and the Evaluator tests what the Architect builds.

1. **Intake.** Name the source and pin its revision. Record its license and confirm the founder authorized studying it.
2. **Decompose.** List what it does, what it takes in, what it puts out, and what it depends on.
3. **Verify.** Attach evidence to each finding and label it with the [house vocabulary](../docs/evidence.md).
4. **Abstract.** State the transferable mechanisms as plain principles that would work on any platform.
5. **Compare.** Check the [inventory](../registry/inventory.json) for skills that already do this, partly or wholly.
6. **Propose.** Write candidate skills with use cases, provenance and the tests that would prove them.
7. **Reconstruct.** The Architect builds permitted candidates, the Evaluator tests them, and the Steward reviews provenance and licensing.

Never run code from a source during discovery. Read it. Any later execution happens in a sandbox after a recorded decision.

## Reverse engineering investigation mode

For a reconstruction or uncertain mechanism, use the [M1 candidate](candidates/reverse-engineering/SKILL.md) as an optional extension of Capability Mining. The [synthetic pilot dossier](dossiers/reverse-engineering-m1.md) demonstrates the intended claim-to-evidence and reconstruction workflow. It does not replace the established research route, and its behavioral qualification remains pending.

## Files

- [research-register.json](research-register.json): the external sources queued for study, each pinned to a revision with its license as first observed. A row is a lead, never an approved dependency. Schema in [research-register.schema.json](research-register.schema.json).
- [templates/capability-dossier.md](templates/capability-dossier.md): the Anatomist's report for one source. Save filled copies in `workshop/dossiers/`.
- [templates/candidate-proposal.md](templates/candidate-proposal.md): one proposed skill, ready for the Architect. Save filled copies in `workshop/candidates/`.

## Work so far

| Dossier | Source | Candidate it produced | Decision |
| --- | --- | --- | --- |
| [anthropics-skills](dossiers/anthropics-skills.md) | Anthropic's skill-creator, `c82f95b` | [Trigger tuning for the Adaptive Skill Creator](candidates/adaptive-skill-creator-trigger-tuning.md) | Built as Adaptive Skill Creator 1.1.0 and [evaluated](../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md): a gain on all three tasks |

Repair candidates that came from testing rather than from a dossier:

- [The Naming Room loads its partners by whatever name the host gives them](candidates/the-naming-room-partner-loading.md). Build after the founder reads it.
- [clean-markdown restores structure before it fixes plain pasted text](candidates/clean-markdown-plain-text-fixer.md). Build after the founder reads it.

Rebuilds the founder commissioned:

- [Adaptive Skill Creator 2.0](candidates/adaptive-skill-creator-2.0/README.md). Founder-approved synthesis; M0 architecture and preservation foundation. Existing canonical ASC and QEP operational restrictions remain intact.

- [Intent Refinery, formerly Master Constraint Generator](candidates/intent-refinery.md). The founder's 2.0 specification plus approved amendments. Complete at `2.0.0`, approved by the founder with qualification waived (D-027), in two editions: the Claude skill at [`skills/intent-refinery`](../skills/intent-refinery/SKILL.md) and the ChatGPT plugin at `plugins/intent-refinery`. Install steps, package hashes and rollback are in [the release notes](candidates/intent-refinery/release-notes.md).

## Depth

A dossier declares how deep it goes before it starts, using the six levels adapted from the URESE specification. Most studies should stop at level 3 or 4. Go deeper only when the answer would change what gets built.

| Level | Name | Question |
| --- | --- | --- |
| 1 | Surface | What does it do? |
| 2 | Structural | What is it made of? |
| 3 | Functional | How does each part work? |
| 4 | Architectural | How do the parts work together? |
| 5 | Reconstruction | How would we rebuild its useful behavior? |
| 6 | Evolutionary | How would we rebuild it better? |
