# M1 synthetic delivery rule investigation

- Source: [owned fixture](../../evaluations/reverse-engineering/m1/fixture.py), pinned with this branch's Git history.
- Authority: founder's bounded M1 approval. No third-party source code executed or copied.
- Depth: functional and reconstruction. The source is small enough that a syntax index is unnecessary.
- Executor: one ChatGPT session; no independent assessment claimed.

## Evidence and candidate mapping

| Claim | Source range | Status | Reusable rule and test |
| --- | --- | --- | --- |
| Negative subtotals raise an error | fixture.py:4-5 | observed in source | Record invalid inputs; exercise rejection. |
| Ordinary threshold is 50, member threshold is 40 | fixture.py:7-8 | observed in source | Check competing threshold explanations; test 39/40 and 49/50. |
| Remote surcharge is added after the discount | fixture.py:9-10 | observed in source | Trace decision order; test waived and unwaived remote cases. |
| Membership always waives the base charge | stale description; fixture.py:7-8 contradicts it | unsupported | Withhold the assertion; test a member subtotal of 39. |

The threshold claim's intentionally incorrect initial citation at lines 4-5 refers to validation, not membership. The planned mechanical check uses a fixture-specific expression at lines 7-8. The recovery test retains the original citation and allows one correction. The claim's correctness depends on the content of the corrected span, not only the file identity.

## Handoff

Candidate: [reverse engineering](../candidates/reverse-engineering/SKILL.md). Original reconstruction: [delivery rule](../../evaluations/reverse-engineering/m1/reconstruction.py). Frozen [plan](../../evaluations/reverse-engineering/m1/plan.md). Test results remain pending until observed in the execution environment. The next action is to inspect mechanical CI, then separately freeze and authorize the paired held-out behavioral evaluation. No external runtime, agent, install or release is required for the mechanical portion.
