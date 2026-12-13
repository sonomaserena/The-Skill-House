# Capability dossier: Anthropic's skill-creator

- **Source:** [anthropics/skills](https://github.com/anthropics/skills), studied in `skills/skill-creator/`. The other skills in the repository were listed and not studied.
- **Revision:** `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04)
- **License:** Apache 2.0, from the first lines of `skills/skill-creator/LICENSE.txt` (observed, full terms not reviewed). The repository has no root license file. Each skill carries its own `LICENSE.txt`.
- **Authorization:** the founder's master plan names this repository as a priority inspection, and the founder approved starting this study on 2026-12-13 (user-reported).
- **Analyst and date:** the Steward acting as Anatomist, in-session, 2026-12-13. One model read the source and wrote this. Nothing from the source was run.
- **Target depth:** level 3 (functional), going to level 4 for the testing loop only, because that loop is where the house's method has gaps. Deeper wouldn't change what gets built.
- **Reconstruction type:** functional. The house borrows ideas and writes its own text. It copies no files.

## 1. What it is

Anthropic's own skill for making skills. It walks a person from "I want a skill that does X" through a draft, test runs with and without the skill, human review in a browser, revision, and finally a tuning loop for the skill's description, which is the text that decides whether Claude reaches for it. It is written for Claude Code, with notes on what to drop in Claude.ai and Cowork.

## 2. Ingredients

- **Purpose and triggers.** One frontmatter description, deliberately broad (create, edit, test, benchmark, tune triggering).
- **Instructions.** A 485-line `SKILL.md`. It is chatty, explains its reasons, and repeats the core loop at the end for emphasis.
- **Workflow.** Capture intent, interview, draft, write 2–3 test prompts, run each with and without the skill in parallel, draft assertions while the runs happen, grade, aggregate, human review, revise, repeat, then tune the description.
- **Helper roles.** Three agent briefs: a grader, a blind comparator, and a post-hoc analyzer that also has a benchmark mode.
- **Scripts.** `run_eval.py` and `run_loop.py` test and tune triggering by calling `claude -p`. `improve_description.py` asks Claude for a better description. `aggregate_benchmark.py` computes means and spreads. `generate_review.py` builds the review page. `quick_validate.py` and `package_skill.py` handle checking and packaging.
- **State.** A workspace folder per skill, with one folder per iteration and one per test case. Human feedback is saved as `feedback.json` and carried into the next iteration.
- **Guardrails.** A "principle of lack of surprise" against malicious or misleading skills. The test scripts spend model calls through the user's own Claude login.
- **Evaluation of itself.** None shipped. The method tests other skills, and nothing in the folder tests the creator.

## 3. Findings

Locations are paths inside `skills/skill-creator/` at the pinned revision.

| # | Finding | Label | Evidence location |
| --- | --- | --- | --- |
| 1 | Every test case runs twice in the same turn, once with the skill and once without (or against the old version when improving). Both start together so neither benefits from timing. | verified | `SKILL.md:169-186` |
| 2 | Triggering is tested on about 20 realistic queries, half that should fire the skill and half near-misses that shouldn't. Easy negatives are called out as worthless. | verified | `SKILL.md:339-358` |
| 3 | Each trigger query runs 3 times by default and passes on a trigger rate, with 0.5 as the threshold, instead of on a single yes or no. | verified | `scripts/run_eval.py:191`, `:227-234`, `:266-267` |
| 4 | The tuning loop holds back 40% of the queries, split evenly between should-fire and shouldn't-fire. The model that rewrites the description never sees the held-back scores. | verified | `scripts/run_loop.py:24-44`, `:193-197`, `:254` |
| 5 | The winning description is chosen by held-back score, not by the score on the queries it was tuned against. | verified | `scripts/run_loop.py:216-222` |
| 6 | Because several candidates are compared on the same held-back queries and the best is kept, the reported held-back score is somewhat flattering. It has been used for selection, so it is no longer an untouched test. | inferred | from finding 5 and an 8-query held-back set at the defaults |
| 7 | The rewriter is told to generalize instead of listing cases, to stay around 100–200 words, and to keep under the 1024-character limit. A second call shortens anything over the limit. | verified | `scripts/improve_description.py:127-132`, `:158-174` |
| 8 | Triggering is detected by registering the description as a temporary slash command and watching whether Claude calls the Skill or Read tool with the name. That is closer to real activation than a description-only guess, but it isn't an installed skill. | verified | `scripts/run_eval.py:53-79`, `:140-168` |
| 9 | The detection has two blind spots. It matches the skill's name as a substring, so reading any file whose path contains the name counts as a trigger. And it scores a run as "didn't fire" as soon as Claude's first tool call is something other than Skill or Read, even if it would have reached the skill a step later. | inferred | `scripts/run_eval.py:133-141`, `:147-152`, `:164-166` |
| 10 | The grader puts the burden of proof on passing. A check passes only on cited evidence of real work. A right filename with wrong contents fails, and so does meeting a check by coincidence. | verified | `agents/grader.md:38-41`, `:85-100` |
| 11 | The grader also pulls out the claims an output makes (facts, process, quality) and checks them, catching problems no planned check covered. | verified | `agents/grader.md:43-59` |
| 12 | The grader critiques the checks themselves, flagging any that would pass for a clearly wrong output. | verified | `agents/grader.md:68-79` |
| 13 | A benchmark analyst looks for checks that pass with and without the skill alike, since those can't show the skill's value. It also looks for checks that fail either way, results that swing widely, and costs in time and tokens. | verified | `agents/analyzer.md:211-218`, `:227-232` |
| 14 | Revision advice: read the transcripts, not just the outputs. If every test run wrote the same helper script, bundle that script into the skill. | verified | `SKILL.md:300`, `:304` |
| 15 | Revision advice: explain why instead of writing MUST and NEVER in capitals, and resist fixes that only work for the test examples. | verified | `SKILL.md:139`, `:298`, `:302` |
| 16 | It tells authors to make descriptions "a little bit pushy" because Claude tends to under-use skills. | verified | `SKILL.md:67` |
| 17 | Whether pushy descriptions help in general, or only on the models and hosts Anthropic tested, isn't shown anywhere in the folder. | unknown | no evidence shipped |
| 18 | In Claude.ai it drops baselines and benchmarks and has the same model write, run and judge, and it says plainly that this is less rigorous. | verified | `SKILL.md:424-428` |
| 19 | The spread across runs is a sample standard deviation over at most a handful of runs, so it is shown but too small to support claims of significance. | verified, with the inference marked | `scripts/aggregate_benchmark.py:46-61` |

## 4. Going deeper

Only the testing and tuning loop was taken to level 4. The parts connect in one direction. The grader writes `grading.json`, the aggregator turns many of those into `benchmark.json`, the analyst writes notes on the benchmark, and the review page shows outputs, grades and notes to a person, whose comments go into the next iteration. Description tuning is a separate loop with no human in the middle until the end. I stopped there: the review page and the packaging script are tooling for Anthropic's hosts, and knowing more about them wouldn't change what the house builds.

## 5. Transferable mechanisms

**Measure triggering as a rate.** One run of "did it fire?" is a coin toss you've flipped once. Three runs per query, judged against a threshold, turns a flaky skill into a visible one. It depends on being able to run the real host repeatedly, which costs model calls.

**Hide the exam from the student.** Tune the description on one set of queries and judge it on another that the rewriter never sees. The same idea fits any skill revision: keep some test cases back from whoever is doing the repairing. It depends on having enough cases to split. Below about ten it gets thin.

**Keep one set nobody touches.** This is the house's addition, from finding 6. Choosing the best of several versions by held-back score uses that set up. A third, small set should be run once, at the end, to report the real result.

**Make a check prove it can tell.** A check that passes with and without the skill measures nothing. Run every planned check against the baseline too, and retire or sharpen the ones that can't tell the difference. This costs nothing extra when baselines are already being run.

**Burden of proof on passing.** When the grader isn't sure, it fails. A check met by coincidence or on the surface fails too. This is cheap, and it guards against the commonest way evaluations flatter a skill.

**Mine the transcripts for repeated work.** If every test run builds the same helper by hand, that helper belongs in the skill as a script. This tells you what to build next from evidence rather than from guesswork.

## 6. Comparison with the house

The founder's [Adaptive Skill Creator](../../skills/adaptive-skill-creator/SKILL.md) already covers most of this, and goes further in places. It freezes checks before any run. It protects the author's voice and content, which Anthropic's creator never mentions. It separates structural validity, behavior tested, routing proxy and host activation as different claims, keeps failures, and stops after two failed repair cycles instead of weakening the criteria. Its own reference already says to "distinguish tuned from held-out results" ([evaluation](../../skills/adaptive-skill-creator/references/evaluation.md)).

What it doesn't have is the machinery for that last sentence:

- It records each routing decision once and gives no rule for repeated runs or a trigger rate.
- It says to distinguish tuned from held-out results but doesn't say how to split the cases, who may see which, or how to pick the winner without wearing out the held-out set.
- It doesn't ask whether a check can tell the skill from the baseline.
- It doesn't tell the repairer to read transcripts for repeated work.

The grader's burden-of-proof rule and claim checking belong more naturally to the house's [Evaluator](../../agents/evaluator.md) than to the creator.

Nothing else in the inventory covers skill testing. The Plugin Intelligence Agent assesses a package as it stands and doesn't run it against a baseline.

## 7. Proposed candidates

1. **`adaptive-skill-creator`, scoped upgrade: trigger tuning and test hygiene** (proposed). Add the four missing mechanisms above to the creator's evaluation reference, in the founder's voice and format, and teach its evidence checker the new fields. Full proposal: [the candidate](../candidates/adaptive-skill-creator-trigger-tuning.md). Test: the upgraded creator against the current one on the same three skill-building tasks, with a description-tuning run on one of them.
2. **The Evaluator adopts the grader's rules** (proposed). Burden of proof on passing, claim checking, and critiquing the checks themselves, added to [agents/evaluator.md](../../agents/evaluator.md) with credit to the source. This is a change to a house role, not a skill. It is cheap and can ride along with the first candidate's build.
3. **Not proposed:** a second skill creator, the browser review page, or "pushy" descriptions as a rule. The first two would duplicate the founder's own tools. The third rests on a claim the source doesn't support with evidence (finding 17). It is worth testing once in the Laboratory, not adopting.

## 8. Gaps and open questions

- The other 17 skills in the repository weren't studied. The document skills (docx, pdf, pptx, xlsx) and `mcp-builder` are the next most likely to teach the house something about bundling scripts.
- Nothing here shows how well the tuning loop works in practice. The source ships no results.
- Whether the slash-command shim behaves like an installed skill on the current Claude Code is unknown. The house should check before relying on that detection.
- The full Apache 2.0 terms weren't reviewed. Because the house copies no text, attribution in the candidate is enough. If text is ever adapted directly, the notice has to travel with it.
