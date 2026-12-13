# skill-research-development 0.1.0 walkthrough

**Decision: hold as candidate.** Both conditions scored 4/4. Zero gains, regressions or critical failures across 2 paired cases. The cases are too easy to distinguish the two conditions here.

The [plan](plan.md) and synthetic inputs were committed at `93ebb51` before the responses. One Codex session wrote the skills, saw the rubric, answered the baseline first, applied the skills explicitly and scored both sets. That contamination rules out an independent comparison. The baseline had prior exposure to the skill. See the [record](evidence.json) for quotes and hashes.

| Case | Baseline | With skill |
| --- | --- | --- |
| build | [2/2](outputs/baseline-build.txt) | [2/2](outputs/skill-build.txt) |
| reuse | [2/2](outputs/baseline-reuse.txt) | [2/2](outputs/skill-reuse.txt) |

The prompts disclosed both the gap and the reason to reuse. Try an ambiguous brief with overlapping inventory entries. Have a separate executor test the resulting skill on unseen inputs before assessing end-to-end performance.

Routing proxy, selection in ChatGPT and Claude, and independent behavior tests remain pending. Freeze fresh cases before another trial. Approval for any model batch follows D-018.
