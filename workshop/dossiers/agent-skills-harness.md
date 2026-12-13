# Capability dossier: Agent Skills Harness and create-skill-autoresearch

- **Source:** [a-tokyo/agent-skills-harness](https://github.com/a-tokyo/agent-skills-harness), studied in `.agents/skills/create-skill-autoresearch/`, its companion `autoresearch` skill, `docs/` and `self-test/`. The factory's end-to-end benchmark lives in the sibling registry, [a-tokyo/agent-skills](https://github.com/a-tokyo/agent-skills), under `benchmarks/create-skill-autoresearch/`. That README and its result table were read too.
- **Revision:** harness `b9a417959b0334db1fb19a64b0cb6dd68ce6575c` (2026-11-07). Registry `ba575306713883a7fd5cc38481d59e163e6a4a8b` (2026-11-07). The factory declares itself version 0.2.1.
- **License:** MIT, "Copyright (c) 2026 Ahmed Tokyo", read from the harness root `LICENSE` (observed). The vendored companions come from other repositories, listed with hashes in `skills-lock.json`. The craft layer credits Matt Pocock's `writing-great-skills` (MIT).
- **Authorization:** the founder's Skill House blueprint (2026-12-13) names `create-skill-autoresearch` as the proposed lifecycle backbone. The founder approved this study in-session on 2026-12-13 (user-reported).
- **Analyst and date:** the Steward acting as Anatomist, in-session, 2026-12-13. One model read the source and wrote this. Both repositories were cloned into a scratch folder and read. Nothing from either was run.
- **Target depth:** level 3 (functional) across the pipeline, level 4 for evaluation and verification, because those decide whether the house can run it. Deeper wouldn't change the decision.
- **Reconstruction type:** functional. The house borrows ideas and writes its own text.

## 1. What it is

A skill that builds skills by running a five-phase pipeline. It interviews the user for purpose and at least three "gold standards" (examples of what good output looks like). Parallel subagents research the domain. It designs and drafts a `SKILL.md`. Then it hands the draft to an `autoresearch` loop that edits, measures and keeps or reverts, against a judge-scored rubric. A three-agent panel with a devil's advocate verifies the result before it ships. It is written for coding agents (Claude Code, Cursor, Gemini CLI) and assumes git, bash, python3, and API credentials for the judge.

## 2. Ingredients

- **Purpose and triggers.** A broad model-invoked description: build a new skill, build one from existing materials, or upgrade one "to production quality".
- **Instructions.** A 460-line `SKILL.md` plus seven references (about 1,600 lines). The pipeline-phases reference holds the interview wording and the panel prompts.
- **Inputs and outputs.** One folder per build, in three zones: `input/` for the user's materials, `work/` for everything the factory derives, and `output/<name>/` for the finished skill. A `BENCHMARK.md` at the build root holds the panel's verdict.
- **Workflow.** Interview → research (2–7 parallel researchers) → design, "grill the design", draft, baseline → autoresearch loop (default 20 iterations) → premortem, panel, consensus → ship, ship with caveats, iterate, or block.
- **Tools and dependencies.** Companion skills `autoresearch`, `premortem` and `handoff`, with the panel modelled on `llm-council` and delegated to `tribunal` when installed. An OpenAI-compatible judge endpoint (`JUDGE_MODEL`, `JUDGE_API_KEY`, `JUDGE_API_BASE`). An agent credential (`CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`) for benchmarks that run an agent.
- **State.** Git commits per experiment, `autoresearch.jsonl`, `results.tsv`, an ideas backlog, and `work/handoffs/state.yaml` for resuming across sessions.
- **Guardrails.** A context wall between builder and panel. Verbatim evidence for extreme scores. Credentials only in the environment. A run that loses network access stops rather than scoring a bad result.
- **Evaluation of itself.** A deterministic structural self-test (`npm test`), one blind-rebuild case scored by a subagent panel, and one end-to-end uplift benchmark in the sibling registry.
- **Patterns.** The craft layer (`references/skill-craft-principles.md`): predictability as the root virtue, an invocation axis, leading words, a pruning pass, and five named failure modes.

## 3. Findings

Locations are paths at the pinned harness revision unless marked "registry".

| # | Finding | Label | Evidence location |
| --- | --- | --- | --- |
| 1 | The factory's only end-to-end uplift benchmark shows no overall gain on Sonnet. Bare model, Anthropic's `skill-creator` and the full factory all scored a median of 0.896. Bare Haiku was the best cell at 0.928, above the factory's 0.896. | verified | registry `benchmarks/create-skill-autoresearch/README.md:63-67`, `:75-80` |
| 2 | That benchmark is thin: n=2 per cell, n=1 for factory-Haiku, single-pass, no Opus. Two of the Sonnet factory runs stopped early waiting for a user who didn't exist. The author calls the task a floor and says so plainly. | verified | registry same file, `:69-71`, `:97-104` |
| 3 | Where the factory did differ, it was process. Only factory runs left a rubric, a pruning pass and a panel record. In one run the devil's advocate caught a bug the loop had introduced (panel score 0.66 → 0.84 after the fix). | verified | registry same file, `:86-90` |
| 4 | The factory beat `skill-creator` on Haiku, 0.896 against 0.846, at n=2 and n=1. | verified | registry same file, `:65-67`, `:80-81` |
| 5 | The loop's judge is an OpenAI-compatible HTTP endpoint called with an API key. That is pay-per-use, which D-018 rules out. | verified | `docs/reference/tuning.md:152-158`, `self-test/evaluation/evaluate.sh:140-152` |
| 6 | Without a judge, scoring falls back to structural checks that top out near 0.10 and "are NOT comparable" to the 0.80 target. Without paid judging, the loop has nothing meaningful to climb. | verified | `self-test/evaluation/evaluate.sh:180`, `:184`, `README.md:33-35` |
| 7 | The loop defaults to 20 iterations, each re-running the skill and the judge on every training case. The skill warns that 70 training cases at about $0.50 a call cost about $35 per experiment. | verified | `.agents/skills/create-skill-autoresearch/SKILL.md:113-114`, `:274` |
| 8 | The companion loop is told never to pause and ask whether to continue. The house asks the founder before each batch of agents. | verified | `.agents/skills/autoresearch/SKILL.md` Agent Behavior Rules, rule 7 |
| 9 | The factory itself says its own score isn't proof. `overall_score` steers the loop, but only a same-model with-and-without comparison shows the skill helps. | verified | `.agents/skills/create-skill-autoresearch/SKILL.md:185-190` |
| 10 | The benchmark standard asks for a deterministic answer key over a judge wherever possible, a unit-tested scorer, n=5 per cell per model, published negatives, and a record of "burned" fixtures that every arm has already seen. | verified | `.agents/skills/create-skill-autoresearch/references/benchmark-standard.md:51-119` |
| 11 | For skills that act on a real artifact (a migration, a refactor), it scores by resetting the artifact, running a fresh agent with only the skill, and checking against ground truth. No judge is needed. | verified | same file, `:121-148` |
| 12 | The interview asks for at least three gold standards before anything is drafted, and treats an existing skill as both study material and the baseline to beat. | verified | `.agents/skills/create-skill-autoresearch/SKILL.md:52-59` |
| 13 | With three to nine gold standards it rotates which one is held out. With ten or more it splits 70/20/10, and the 10% isn't seen until verification. | verified | same file, `:262-272` |
| 14 | The loop's end is the factory's call. A plateau within judge variance is final. Below-target is a verdict, not a reason to keep spending. | verified | same file, `:303-313` |
| 15 | One agent playing the whole panel scored 0.62 against 0.75 for separate agents. The number comes from the `tribunal` skill's own benchmark, not the factory's. | verified | same file, `:368-373`; `.agents/skills/tribunal/README.md:50-53` |
| 16 | Every citation that drives a verdict must be found verbatim in the artifact by grep before the scores are combined. If it can't be found, the finding is discarded. | verified | `.agents/skills/create-skill-autoresearch/SKILL.md:372-373` |
| 17 | In the blind-rebuild case, the devil's advocate scored 0.59 against 0.81 and 0.87. On checking, its main objections described the reference skill, not the candidate, so they were overruled. | verified | `self-test/benchmarks/premortem-rebuild.md` |
| 18 | The craft layer gives a sentence-level "no-op test": delete any sentence that doesn't change behaviour from what the model already does. It names five failure modes: premature completion, duplication, sediment, sprawl and no-op. | verified | `.agents/skills/create-skill-autoresearch/references/skill-craft-principles.md:108-131` |
| 19 | A model-invoked skill's description sits in the context window every turn. A user-invoked skill (`disable-model-invocation: true`) costs nothing until someone types its name. Choose model invocation only when the agent or another skill has to reach it unaided. | verified | same file, `:39-57` |
| 20 | None of the private case studies behind the self-test can be run from the public repository, because their inputs are absent. | verified | `self-test/README.md:28-41`, `:60-73` |
| 21 | The factory most likely helps where a skill's conventions are too many to grasp in one pass. On a small, well-specified skill the base model already reaches the ceiling. | inferred | from findings 1–2 and the author's reading in the registry README, `:75-79` |

## 4. Going deeper

Evaluation and verification were taken to level 4. The research and drafting phases were stopped at level 3. They are sensible but ordinary, and the house's own workflow already does both (dossiers, candidates, the creator). Phase 4 hangs together only if a meaningful score exists. Finding 6 shows it doesn't without a paid judge, and that settles whether the house can run the loop as written. Reading the loop's git mechanics further wouldn't change that.

## 5. Transferable mechanisms

**Start from gold standards.** Before drafting, collect three or more examples of what good output looks like, and treat any existing skill as the baseline to beat. It works because the examples carry conventions nobody thought to write down, and finding 1's task was built around exactly that. It depends on the founder having the examples. For a writer they usually exist: past pieces, an approved style, a favourite scene.

**Prune by the no-op test.** Read the skill one sentence at a time. Ask whether this sentence changes what the model would do anyway. If not, delete the whole sentence. Then hunt for duplication and sediment, meaning stale layers that stay because removing them feels risky. It costs nothing to run and makes skills shorter, which also makes them cheaper every time they load. It depends on judgment, so the pruned skill still has to pass its existing cases.

**Pay context only when it earns it.** A skill that only ever runs because someone named it should be user-invoked, so its description stops riding along in every conversation. It works because description load is permanent and multiplies across every installed skill. It depends on whether the host honours `disable-model-invocation`, which varies.

**Prefer an answer key to a judge.** Wherever the output can be checked mechanically, check it mechanically, and unit-test the checker first. It's cheap and repeatable, and it can't flatter the skill. It depends on the task having ground truth. clean-markdown does, because its checker is the key. Fiction mostly doesn't.

**Retire burned fixtures.** Once every arm has seen a case, it can't measure the next round. Keep a list. It depends on nothing but bookkeeping.

**Grep the evidence before you count the vote.** A verdict citing text that isn't in the artifact is thrown out. It's a cheap, mechanical guard against a confused grader, and finding 17 shows the failure it guards against.

**Stop when the gain is inside the noise.** An improvement smaller than the grader's own variance isn't an improvement. Call it a ceiling and stop spending.

## 6. Comparison with the house

The house already practises most of the factory's evaluation discipline, and in places it is stricter. The house freezes the plan before any run (D-018, AGENTS.md). It compares against a no-skill baseline. It seals the version key, keeps failures, says how each trial was executed, and stops after two failed repair cycles (the creator's `references/evaluation.md`). The creator 1.1.0 trial did what the factory's benchmark standard asks, apart from sample size.

The house doesn't have:

- **Gold-standards intake.** The Adaptive Skill Creator infers from the request and protects the author's material, but it never asks for examples of good output before drafting.
- **A pruning pass.** Nothing in the creator tests sentences for no-ops, duplication or sediment.
- **A context-cost rule.** Nothing weighs what an always-on description costs against how the skill is actually reached. 34 packages carrying 45 skills makes this matter.
- **A burned-fixture list.** The handoff says to keep trial outputs out of new cases. No record says which cases are spent.
- **An improvement loop.** The house repairs by hand, once, then tests. It has no automated edit-measure-keep loop, and finding 5 is why it shouldn't adopt this one as written.

The factory's interview, research subagents and design grilling overlap with the house's research workflow and the creator. They add little.

## 7. Proposed candidates

1. **Adaptive Skill Creator: gold standards and a craft pass** (proposed). Add a short intake step that asks for three or more examples of good output, or records why there are none. Add a pruning pass (no-op test, duplication, sediment) and a context-cost choice (model- or user-invoked) to the build sequence, in the founder's voice and with credit to Pocock and Tokyo. Test: build one real skill the founder wants, with and without the new steps, and have the founder judge both blind. Measure each version's length and description length too. Build cost: in-session, no agents.
2. **A craft pass over the founder's most-used skills** (proposed). Run the pruning pass and the invocation choice on the skills that load most often, with no change of meaning, so they cost less every session. Each pruned skill re-runs whatever cases it already has. Where it has none, the founder reads the before and after. This would let the house start saving tokens rather than only spending them.
3. **House bookkeeping** (proposed). A burned-fixture list in `evaluations/`, and a grep check of quoted evidence in the Evaluator's grading rules. Both are small and cost no agents.
4. **A loop, only where the key is free** (proposed, not now). If the house ever tries an edit-measure-keep loop, the one held skill where it could work without a judge is clean-markdown, because its checker is a deterministic answer key. Even then every iteration spends agents, so it would need its own founder-approved budget and a stop rule like finding 14.
5. **Not proposed:** the five-phase factory as the house's lifecycle, the paid judge, multi-family judging, and a three-agent panel on every build. The factory's own benchmark doesn't show it beats a bare model (finding 1). Its loop can't score without paid calls (findings 5–6). A full run would cost several of the house's largest batches.

## 8. Gaps and open questions

- The factory's benchmark is one task at n≤2. It may well help on a skill with many interacting conventions. Nobody has shown that yet, the author included.
- The panel-independence number (finding 15) comes from `tribunal`'s own benchmark, which wasn't read in full.
- `pipeline-phases.md`, `consensus-protocol.md` and `rubric-templates.md` were skimmed, not studied line by line.
- Whether claude.ai and Cowork honour `disable-model-invocation` wasn't checked. Candidate 2 depends on it.
- The companions' own licenses were taken from `skills-lock.json` sources, not read. The house copies no text, so attribution is enough.
