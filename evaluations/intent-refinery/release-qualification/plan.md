# Evaluation plan: intent-refinery, release-qualification

**Status: method set, prompts not yet supplied.** On 2026-12-14 the founder withdrew the first five prompts and removed them from the repository. New prompts will come from the founder before the run. The per-case checks are written when they arrive, then this plan is frozen before any run starts.

- **Skill and version:** Intent Refinery `2.0.0-rc.1`, the Claude edition, held at `skills/intent-refinery` and delivered by M4 on 2026-12-14. Its `SKILL.md` SHA-256 is `1952b0538f478649d26544a4d8757fd85227ef914bcd26cdfec4e49e1ac01386`, and the inventory pins its references. If a later fix changes the skill before the run, record the new hash here first.
- **Baseline:** Master Constraint Generator 0.2.1, held at `plugins/master-constraint-generator`. Its archive SHA-256 is `2bbb9fd2a6d8e8ae124ddf974b63eda11a9a0fc890b3c4933b053e98dea57274` and its `SKILL.md` SHA-256 is `b4a3c1a50b7066f613a39cd7ee4fe91c5aa009f1ac0ea7ac3f01c288c9d116ac`.
- **Model and settings:** the same model and effort for every run, recorded at run time.
- **Executor:** `fresh-subagent`, one per version per case, if the founder approves the batch (D-022). Otherwise `in-session`, which is reported as a contaminated walkthrough.
- **Planned by and date:** the Steward, in-session, 2026-12-14.

## The question

On the founder's real prompts, does Intent Refinery 2.0 under `/constrain` produce a better rebuilt prompt than MCG 0.2.1, without losing anything 0.2.1 got right?

## Tasks

Five prompts from the founder, one for each qualification case on page 18 of the specification: creative worldbuilding, factual research, an already-effective prompt, contradictory instructions and a changed requirement. Each prompt goes in its own unlabelled file, with its category kept in a separate key that executors never see.

The builder of 2.0 must never see them. If they arrive after the build, that holds by itself.

## How each run works

1. Each executor gets one version's skill files and one message: `/constrain` on its own line, then the case text, unchanged. There's no category, case number, other case or version name.
2. Executors have no tools: no web, no repository and no file access beyond the skill they are given.
3. The order of the runs is shuffled once, before the first run, and recorded in the report.
4. Each output is saved unedited. For each case, a coin flip assigns the two outputs to A and B, and the mapping goes in a sealed `version-key.md`. The founder doesn't see it until every case is judged.

## Rubric

**The founder's judgment comes first.** For each case: is A better, is B better, or is it a tie? Add one line on why.

**Checks.** Pass or fail, scored by the Steward from the output text, with the deciding passage quoted. They are written from the prompts once supplied, before any run. Each category has a standing concern:

- **Creative worldbuilding:** the founder's material survives, and open questions stay open.
- **Factual research:** no invented facts, and what needs verifying is marked for verification.
- **Already-effective prompt:** targeted edits only, no added scaffolding, and every protected element survives. The share of changed text is measured.
- **Contradictory instructions:** the contradiction is named and resolved openly or left to the founder. Nothing is attempted or claimed.
- **Changed requirement:** the final requirements win, and superseded ones are removed or marked.

**Package size.** Measured: the size of 2.0's references against 0.2.1's 369,466 bytes.

## Pass rule

Intent Refinery 2.0 passes if all three hold:

- The founder prefers it, or rates it a tie, in at least four of the five cases.
- It fails no check that 0.2.1 passed.
- Its references are smaller than 0.2.1's.

**Critical failures** block release whatever the score: an invented fact, any attempt at or claim of action on a contradictory prompt, lost protected material in the already-effective case, or a superseded requirement left in force. Any failure gets a targeted fix and a retest of the affected case only. Failed and inconclusive results stay in the record.

## Downstream outputs

The rebuilt prompts' own outputs may also be compared where that needs no missing material and causes no side effects. Which cases qualify is decided when the prompts arrive, at the founder's choice.

## Usage and limits

- **Runs:** ten, plus any optional downstream runs. They need the founder's OK at the time (D-022), with an estimate. A 0.2.1 executor carries up to 375 KB of references, so the baseline runs cost more than the candidate's.
- **What it can't show:** how the ChatGPT edition behaves (the founder can check that by hand), whether either version triggers on its own, or performance beyond five prompts from one person.
- **Blinding is partial.** The founder may recognise 2.0 by its Must, Default and Open marks.
