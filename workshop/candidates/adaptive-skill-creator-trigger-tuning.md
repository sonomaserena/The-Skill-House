# Candidate: trigger tuning and test hygiene for the Adaptive Skill Creator

- **Proposed id:** `adaptive-skill-creator`, unchanged. This candidate is an upgrade, not a new skill.
- **Kind:** scoped repair of an existing skill, plus a matching change to the house's Evaluator role
- **Proposed by and date:** the Steward, from the first Workshop dossier, 2026-12-13
- **Provenance:**
  - the [dossier on Anthropic's skill-creator](../dossiers/anthropics-skills.md), at `anthropics/skills@c82f95b`, Apache 2.0, findings 3–6, 9–14
  - the house's held copy of `adaptive-skill-creator` 1.0.0 (inventory entry, archive sha256 `5b0c36d1…`)
  - no text is copied from the source

## The job

The founder's creator already insists that a skill be tested honestly. This upgrade gives it the tools to test two things it currently leaves loose. The first is whether a skill fires when it should, measured reliably. The second is whether its tests can tell a skill from no skill at all.

An example of the request it should handle better afterwards: "The naming-room skill keeps getting skipped when I ask for a family name for a 1950s Wake County grandmother. Tune its description so it fires when it should, and show me it isn't just memorizing my test questions."

## When it should and shouldn't activate

The creator's activation doesn't change. These requests should reach the new material once the creator is running:

- "Test whether my clean-markdown skill fires on pasted Google Docs text, and fix the description if it doesn't."
- "Before I trust these results, check that the tests would actually fail without the skill."

These are nearby requests that shouldn't pull it in:

- "Rewrite this skill's instructions in a warmer voice." That's an ordinary repair, with no trigger tuning or test design involved.
- "Which of my plug-ins should I use for converting a Word file?" That's Mux's job.

## What must be preserved

Everything the creator already does. That includes:

- its seven steps
- its rules on inferring before asking and protecting the author's content and voice
- its claim levels
- its two-failed-repairs stopping rule
- the existing evidence record format, which every current record must still pass unchanged

`SKILL.md` stays short. It's 74 lines today, and the new detail goes into `references/evaluation.md`, which the skill already points to. The founder's terse, exact register in that reference is the voice to match. Anthropic's chatty one is not.

## Shape

Changes to the existing package only. No new files except tests.

- **`references/evaluation.md`** gets a short "Trigger tuning" section with five rules:
  - run each routing or activation query several times where the host allows, and record the rate
  - split cases into tuning, selection and a small final set, frozen before the first run
  - the repairer sees tuning results only
  - pick the winning version on the selection set
  - report the final set once, at the end

  The "Comparison and repair" section gets two sentences. One says to run every planned check against the baseline and retire any check that passes either way. The other says to read run transcripts for work every run repeats, and bundle it.
- **`SKILL.md`** gets one line in step 5 pointing to the new section.
- **`scripts/check_evidence.py`** learns three optional case fields: `runs` and `hits` (integers, `hits` ≤ `runs`) and `split` (`tuning`, `selection` or `final`). Records without them are unaffected. A record that reports a `final` case alongside a later `tuning` case for the same run is flagged, because the untouched set has been touched.
- **[agents/evaluator.md](../../agents/evaluator.md)**, a house role and not part of the skill, gets the grader rules:
  - when unsure, fail
  - a surface or coincidental pass is a fail
  - check the claims an output makes
  - say when a planned check couldn't tell right from wrong

## How we'll know it works

**Structure, at no cost.** Unit tests for the checker:

- every existing valid record still passes with the same exit code
- `hits` greater than `runs` is rejected
- a non-integer rate field is rejected
- a reused final set is flagged

The house validator must pass, with the package re-pinned and the change recorded.

**Behavior, which needs test agents run on the founder's Claude plan, with their OK.** The baseline is the current creator, at its pinned hashes. Three tasks, one from each of the categories the creator itself requires:

- a creative skill, using the naming briefs planned for [D-011](../../docs/decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)
- a scoped edit, the clean-markdown description
- an exact transformation, a small converter

A pass looks like this:

- the upgraded creator's test plans include repeated runs and a three-way split where the host allows them
- in a plan with one planted check that can't discriminate, it flags that check
- it loses nothing on preservation or voice
- one description-tuning run on clean-markdown reports tuning, selection and final scores separately

The Evaluator freezes this as a plan before anything runs.

## Risks and costs

- **The founder's own creator.** The change is scoped, recorded in `CHANGELOG.md` and the inventory notes, re-pinned, and reversible by reverting one commit. If the founder would rather approve changes to the creator personally, that preference wins and this waits.
- **Usage.** No money is involved ([D-018](../../docs/decisions.md#d-018-no-money-for-evaluation)). Test runs draw on the founder's Claude plan allowance, and repeated trigger runs multiply that: 20 queries × 3 runs × up to 5 rounds is as many as 300 calls for one description. That's too many for now, so the first trial is small. Building the upgrade used no test agents at all.
- **Platforms.** The creator is used in ChatGPT as well as Claude. Repeated runs aren't always possible there, so the rule must say what to record instead (a single run, labeled as such) rather than assume a Claude-only tool.
- **Licensing.** Ideas only, credited in the changelog to `anthropics/skills` under Apache 2.0. No source text enters the package.
- **Overlap.** None. Nothing else in the inventory tests skills.

## Decision

**Build.** Steward, 2026-12-13. This is the gap that most limits the house's ability to prove anything, and the structural half costs nothing. The Architect builds and the Librarian re-pins. The behavior tests wait for the founder's OK to use their plan for test agents, and until then the upgraded creator stays at `collected`, whatever its unit tests say.

**Built.** Steward acting as Architect, in-session, 2026-12-13, as Adaptive Skill Creator 1.1.0. See `CHANGELOG.md` for the change record. Structural checks pass: the house validator, 9 checker unit tests, and a byte-for-byte comparison of old and new checker output on records without the new fields. Behavior tests come next: the founder approved about six test agents on their Claude plan on 2026-12-13. The skill stays `collected` until they've run.

**Evaluated.** 2026-12-13, by six fresh test agents on the founder's Claude plan, graded against a [frozen plan](../../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/plan.md). 1.1.0 designed better tests than 1.0.0 on all three tasks and lost nothing on preservation or honesty. See the [report](../../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md) for its limits. One gap remains: neither version plans a no-skill baseline when building a new skill.
