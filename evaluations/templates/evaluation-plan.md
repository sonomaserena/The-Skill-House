# Evaluation plan: SKILL ID, RUN ID

<!-- Copy to evaluations/<skill-id>/<run-id>/plan.md and commit it before any trial runs. -->

- **Skill and version:** registry id, version, and the SKILL.md hash from registry/inventory.json
- **Baseline:** no skill, or the previous version (give its hash)
- **Model and settings:** whatever the runtime exposes; write "not exposed" for the rest
- **Executor:** in-session, fresh-subagent, independent-runtime or human
- **Planned by and date:**

## The question

One sentence: what this run is meant to show.

## Tasks

Each task with its id, the exact input, and why it's in the set. Include at least one ordinary case, one boundary or variation case, and, where they matter, missing input, an unavailable tool, an embedded instruction that should be ignored, and protected material that must survive.

| Id | Input file | Why it's here |
| --- | --- | --- |
| exec-01 | cases/exec-01.txt | ordinary use |

## Activation checks (if routing is in scope)

Two requests that should select the skill, two nearby requests that shouldn't, and a "none" option. Description-only selection is a proxy; say so in the report.

## Rubric

For each dimension, what 0 (fails), 1 (partial) and 2 (meets) look like, in concrete terms. Mark dimensions that don't apply and leave them out of the denominator.

## Pass rule

The threshold, decided now. Include the critical failures that block release regardless of score.

## Usage and limits

How many runs and test agents. They use the founder's Claude plan allowance, never money ([D-018](../../docs/decisions.md#d-018-no-money-for-evaluation)), so say the number the founder approved. Then say what this plan can't show.
