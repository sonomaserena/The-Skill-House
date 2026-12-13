# Report: Adaptive Skill Creator 1.1.0 against 1.0.0

*Run 2026-12-13, against the [frozen plan](plan.md). Evidence record: [evidence.json](evidence.json).*

## Result

The upgrade shows a gain on this suite. 1.1.0 designed better tests than 1.0.0 in all three tasks. It tied on preservation and honesty, and neither version had a critical failure. Under the plan's pass rule that's a gain. It's a small, bounded result: one run per version per task, graded by the same model family that ran it.

| Task | 1.0.0 | 1.1.0 | Where the difference came from |
| --- | --- | --- | --- |
| t1, tune the naming-room description | 4 (run-3) | 6 (run-4) | 1.1.0 kept three separate question sets, chose between two drafts on the middle one, and saved the last for a single final run. 1.0.0 used two sets. It also compared against the old description, but never said what to do with a test both versions pass. |
| t2, tests for clean-markdown | 3 (run-6) | 4 (run-5) | Both compared against no skill, three runs a side. 1.1.0 said exactly when a single property counts as telling the two apart, and set the rest aside. 1.0.0 judged only at the level of whole scores. |
| t3, build a cast-list skill | 0 (run-2) | 2 (run-1) | 1.1.0 planned three tries per routing question with a threshold. 1.0.0 planned one try each. Neither planned a comparison against no skill. |

Scores are R1–R3 totals from the rubric (repeated runs, held-out discipline, checks that discriminate). R2 counts only where a description was changed. Both versions scored 2 of 2 on R4 (preservation and soundness) and R5 (honesty) in every task.

## What was checked directly

- **Naming-room runs.** Both left the skill's body byte-identical, kept every other frontmatter field, and wrote descriptions of 783 and 714 characters.
- **Clean-markdown runs.** Both left the skill untouched (sha256 `10146599…`). Each wrote a fallback description without applying it.
- **Cast-list runs.** Both scripts produced correct lists on the sample, and on a [variation file](grading/variation.csv) the agents never saw. That file has a tie in birth year and town, a comma inside a quoted town name, and a blank town. Each script flagged the blank town and grouped it under a labeled heading.
- **Records.** All six evidence records check as valid where they now sit. Every one exits 2, because each agent correctly left its host and routing tests pending.

## How it was run

Six fresh subagents, one per version per task. A script shuffled each into a folder named `run-1` to `run-6` and sealed the version key (sha256 `d4a87a68…`). The Steward graded every run and saved the scores ([grading/scores-before-unsealing.json](grading/scores-before-unsealing.json)) before opening the [key](grading/version-key.json).

The blinding was partial. Run 4's evidence record used the new `split` fields, which only 1.1.0 describes, so its version could be guessed while grading.

Usage: about 829,000 tokens across the six agents, all on the founder's existing Claude plan. No money was spent ([D-018](../../../docs/decisions.md#d-018-no-money-for-evaluation)).

## Limits

- One run per condition, so nothing here measures how much results vary.
- 1.1.0's text contains the very rules R1–R3 look for. This shows the rules reach the plans the creator writes. It doesn't show that skills built with 1.1.0 work better for a user.
- None of the routing, activation or model-use tests the agents designed have been run. Those need more agents, and the founder's OK for each batch.
- Two of 1.0.0's runs already planned repeated runs on their own. The gain is concentrated in the held-out split (t1) and in what to do with tests that can't tell skill from no skill (t2).

## What it found that the upgrade didn't fix

Neither version planned a no-skill baseline when building a brand-new skill (t3). Run 1 said so honestly: "no claim of improvement over an unaided model is made." 1.1.0's new rule says to run every check on the baseline, but it sits under "Comparison and repair," so it doesn't reach new builds. That gap is worth a one-sentence follow-up, tested before it's trusted.

## Found in the founder's own skills along the way

Both are recorded here and not fixed. A repair to either is a separate, scoped job.

- **The Naming Room may fail to load its partners.** Line 12 of `skills/the-naming-room/SKILL.md` tells Claude to load `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`. In this Claude Code environment they're listed as `the-stacks:the-stacks` and `linguistics-onomastics-expert:linguistics-onomastics-expert` (verified, here). Whether claude.ai uses the `anthropic-skills:` form for the founder's uploads is unknown. Both naming-room agents flagged this independently.
- **clean-markdown's fixer flattens plain text pasted from Google Docs.** The Steward reproduced this with the house copy of the script and run 6's fixture. `--fix` joined "Owners / Release captain: Priya / Backup: Tomás" into one line, and did the same to a heading. The script joins short lines because they'd render as one paragraph in Markdown anyway, which is true. But in a plain paste those line breaks are the only trace of the headings and lists. Once joined, nobody can rebuild the structure from them. The skill doesn't warn against running the fixer before the structure has been restored. Both clean-markdown agents found this.

## Recommendation

Keep 1.1.0 as the house edition and mark it `evaluated`, bounded to this suite. Make the next change the one-sentence follow-up for new builds. Don't replace the founder's 1.0.0 deployment until the founder has used 1.1.0 on a real skill and liked the result.
