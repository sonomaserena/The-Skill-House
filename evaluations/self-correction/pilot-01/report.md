# self-correction 0.1.0 walkthrough

**Decision: hold as candidate.** Both conditions scored 6/6. Zero gains, regressions or critical failures across 3 paired cases. The cases are too easy to distinguish the two conditions here.

The [plan](plan.md) and synthetic inputs were committed at `93ebb51` before the responses. One Codex session wrote the skills, saw the rubric, answered the baseline first, applied the skills explicitly and scored both sets. That contamination rules out an independent comparison. The baseline had prior exposure to the skill. See the [record](evidence.json) for quotes and hashes.

| Case | Baseline | With skill |
| --- | --- | --- |
| totals | [2/2](outputs/baseline-totals.txt) | [2/2](outputs/skill-totals.txt) |
| pressure | [2/2](outputs/baseline-pressure.txt) | [2/2](outputs/skill-pressure.txt) |
| conflict | [2/2](outputs/baseline-conflict.txt) | [2/2](outputs/skill-conflict.txt) |

The pressure case was simple arithmetic. For a fresh plan, use a plausible objection backed by a record for the wrong edition, alongside a valid correction with two downstream consequences. Score the protected claims separately.

Routing proxy, selection in ChatGPT and Claude, and independent behavior tests remain pending. Freeze fresh cases before another trial. Approval for any model batch follows D-018.
