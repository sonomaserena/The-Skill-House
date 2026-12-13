# Evaluations

The Laboratory. This is where the house finds out whether a skill does better than no skill, and keeps the record whether the answer is yes, no or unclear.

## One run, one folder

```text
evaluations/<skill-id>/<run-id>/
  plan.md        frozen before any trial; never edited after outputs exist
  cases/         the inputs, exactly as given to the executor
  outputs/       the actual responses and files, unedited
  evidence.json  the record, in the Adaptive Skill Creator format
  report.md      results, regressions, limits and a recommendation
```

Start from [templates/evaluation-plan.md](templates/evaluation-plan.md).

## The evidence record

The house adopts the record format from the founder's Adaptive Skill Creator rather than inventing a second one. Its schema is in [the creator's evaluation reference](../skills/adaptive-skill-creator/references/evaluation.md#evidence-record), and its checker confirms the bookkeeping: every completed case has its input, its output and a matching hash.

```bash
python3 -I skills/adaptive-skill-creator/scripts/check_evidence.py evaluations/<skill-id>/<run-id>/evidence.json
```

Exit 0 means every case passed, 1 means the record is broken, and 2 means a valid record with failed, pending or blocked cases. The house validator runs this checker on every record it finds. The checker proves the paperwork is in order. It does not prove the judgments are right.

The house adds three fields to each case. The checker ignores extra fields, so they don't break the format.

- `condition`: `baseline` or `skill`, plus the skill's version and registry hash.
- `executor`: how the trial actually ran. `in-session` means the same model played several parts, so the result is contaminated. `fresh-subagent`, `independent-runtime` and `human` mean what they say. This is the Inner Workshop's execution-integrity rule.
- `rubric_scores`: the scores against the frozen rubric, each with the quoted passage that justifies it.

## Release rules

- Thresholds are set in the plan before any trial runs.
- A critical failure blocks release whatever the average: invented facts, unauthorized actions, lost protected meaning, or a false claim of having executed something.
- Failed and inconclusive runs stay in the repository.
- Claims stay at their level: structurally valid, behavior tested, routing tested by proxy, activation observed in the real host, installed. Passing one level doesn't imply the next.
- Creative quality needs the founder's judgment. A model's favorable reading is not reader response.

A run folder's `runs/` holds what test agents actually produced, kept exactly as they left it. Those files are evidence, so the house Markdown check skips them and nobody tidies them.
