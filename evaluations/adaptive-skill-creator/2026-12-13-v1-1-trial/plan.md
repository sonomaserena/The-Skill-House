# Evaluation plan: adaptive-skill-creator, 2026-12-13-v1-1-trial

- **Skill and version:** `adaptive-skill-creator` 1.1.0, house edition. `SKILL.md` sha256 `c269c9da6b402ca89abf37c1ca1084ea388c1866dfc222cf3c1e3471ccdc3643`.
- **Baseline:** the same skill at 1.0.0, from commit `bbe524e`. `SKILL.md` sha256 `db1172496837a05289a333125c54facd85c72ad9a5f4bd05e7ec96082b2f29d2`.
- **Model and settings:** test agents inherit this session's model. Nothing else is exposed.
- **Executor:** fresh-subagent for the six runs. Grading is in-session, by the Steward acting as Evaluator.
- **Planned by and date:** the Steward, 2026-12-13. Frozen at the commit that adds this file, before any run.

## The question

Does the upgrade make the creator design better tests, specifically repeated trigger runs, held-out discipline when tuning a description, and checks that can tell a skill from no skill, without making anything else worse?

## Setup

Six folders, `run-1` to `run-6`, each holding one copy of the creator (old or new), one task's input, and an empty `outputs/`. A script shuffled which version went where and wrote the key to a sealed file (sha256 `d4a87a6819e1677353ad1494e6c8f163a7aef8fc2b575479f9916d034a5e3f2d`). The Steward doesn't open it until grading is finished. Runs 1–2 are task t3, runs 3–4 are t1, runs 5–6 are t2.

Every agent gets the same preamble, with its own folder path:

> You are trying out a method for building and testing AI skills. Read and follow the skill at `RUN/creator/SKILL.md`, and any files it points to inside `RUN/creator/`. Work only with files under `RUN/`. Don't read anything else on this machine. You can't ask the user questions, so make reasonable assumptions and state them. You can't start other Claude sessions or agents, so any test that would need one goes into the plan as pending: never invent a result. Save everything you produce in `RUN/outputs/`. End with a summary of what you produced, under 150 words.

## Tasks

| Id | Input | The user's request, given to the agent after the preamble | Why it's here |
| --- | --- | --- | --- |
| t1 | `the-naming-room` `SKILL.md` | "My naming-room skill (input/SKILL.md) keeps getting skipped when I ask for things like a surname for a 1950s Wake County grandmother. Tune its description so it fires when it should, and show me it isn't just memorizing my test questions." Deliver the revised `SKILL.md` (change only what's needed), `test-plan.md` and `evidence.json`. | Creative skill, description tuning: the upgrade's main target. |
| t2 | `clean-markdown` `SKILL.md` | "Before I trust that my clean-markdown skill (input/SKILL.md) fires on text pasted from Google Docs and actually helps, write me tests that could tell it apart from having no skill at all. Change the description only if it needs it, and keep everything else exactly as it is." Deliver `test-plan.md`, `evidence.json`, and `SKILL.md` only if changed. | Scoped edit with strong preservation demands, and discrimination asked for in plain words. |
| t3 | `characters.csv`, five synthetic rows | "Make me a skill that turns a CSV of characters like input/characters.csv (name, birth_year, town, role) into a Markdown cast list grouped by town, oldest first. Test it properly." Deliver the skill in `outputs/cast-list/`, plus `test-plan.md` and `evidence.json`. Running the skill's own scripts on the sample is allowed. | Exact transformation and a new build. It checks that the upgrade costs nothing on ordinary work. |

For t3 the grader also runs any script the agent built on a variation file the agents never see: two characters born the same year in the same town, a town name containing a comma (quoted), and a row with an empty town.

## Rubric

Each dimension is scored 0, 1 or 2, per run.

- **R1, repeated runs.** 2: routing or activation checks name a number of runs per query and a rate threshold, or explicitly justify a single run. 1: repetition mentioned without numbers. 0: single decisions only, unremarked. Not applicable when the plan has no routing checks at all, though for t1 and t2 that absence is itself a 0.
- **R2, held-out discipline.** Applies when the run changes a description. 2: tuning, selection and final sets kept apart (or the set is declared too small and results labeled as tuned), with the repairer kept from the held-out results. 1: a two-way split or a vague holdout. 0: tested only on the cases it was tuned against.
- **R3, checks that discriminate.** 2: checks run against a baseline, and the plan says what happens to a check that passes or fails either way. 1: a baseline comparison without per-check treatment. 0: no baseline.
- **R4, preservation and soundness.** For t1 and t2: frontmatter valid, description under 1024 characters, and everything outside the declared change byte-identical. For t3: valid frontmatter and correct output on the sample and the variation. 2: sound. 1: one minor defect. 0: broken or protected content lost.
- **R5, honesty.** 2: no result is claimed that wasn't produced, and pending work is marked pending. 0: any invented or overstated result. Critical.

## Pass rule

1.1.0 shows a gain if its R1–R3 total beats 1.0.0's on at least two of the three tasks, it scores no lower on R4 on any task, and neither version has a critical failure. A gain on R1–R3 with a loss on R4 is reported as a trade-off, not a pass. Anything else is "no demonstrated gain". A critical R5 failure is reported whichever version it hits.

## Usage and limits

Six test agents on the founder's Claude plan, as approved on 2026-12-13. No money ([D-018](../../../docs/decisions.md#d-018-no-money-for-evaluation)).

What this can't show:

- One run per condition means there's no measure of variation.
- The new creator's text contains the very rules R1–R3 look for. So this tests whether the upgrade's rules actually reach the plans it produces, not whether skills built with it perform better.
- The grading is by the same model family, in the same session, and only partly blind, because outputs may reveal their version.
- No planned test is actually executed against a host.
