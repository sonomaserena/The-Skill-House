# ASC M3 — engineering closeout and open empirical gates

The [M3 plan](plan.md) was frozen at eb13680 (SHA-256 `8b402600c4712bd8260eb9f75a2316af80793b640bfca1b92eaf7613f1bfc785`), before any M3 code and before any M3 model execution. The same commit closed M2 (ASC-D26) and set the rule that every further execution needs its own founder authorization (ASC-D27). No model was called in M3. The [observations](observations.json) record the pilot identities and test results.

> **Addendum, 2026-12-14.** The founder authorized R2, and it ran and resolved in one cycle; see the [R2 closeout](r2-closeout.md) and ASC-D30. On 2026-12-15 the founder authorized R1, and it ran; see the [M3 empirical closeout](empirical-closeout.md) and ASC-D31. The text below records the disposition at engineering closeout.

## What was built

[activation.py](../../../scripts/asc/activation.py) runs description-only routing experiments. Its datasets pit the target skill against named neighbors and an explicit `none`, across tuning, selection and final sets. It scores every query as a true or false positive or negative, and it keeps the repairer's view to the tuning set. [repair.py](../../../scripts/asc/repair.py) keeps root-cause repair records: it checks that a successor's diff stays in scope, binds every retest result to the successor, and stops after two cycles. [m3_pilot.py](../../../scripts/asc/m3_pilot.py) prepares both empirical gates from frozen material and leaves them waiting for authorization. The [operating manual](../../../workshop/candidates/adaptive-skill-creator-2.0/M3-ACTIVATION-REPAIR.md) and [source review](../../../workshop/candidates/adaptive-skill-creator-2.0/provenance/M3-SOURCE-REVIEW.md) explain how each piece works and where its methods came from.

## Gate

| Specification M3 gate | Evidence and status |
| --- | --- |
| Neighbor-aware datasets with an explicit `none` | Engineering pass (A01, A02). Frozen datasets reject a missing `none`, competitor name clashes, single-label splits, descriptions over 1,024 characters and any prompt repeated across sets, even after case and punctuation are normalized. |
| Confusion metrics with false-positive, false-negative and zero-denominator tests | Engineering pass (A03). Fixtures cover every cell of the confusion table, null precision, recall and accuracy, the two-of-three threshold, and invalid replies that leave a query undetermined instead of scoring as an exclusion. |
| Development and holdout partition isolation | Engineering pass (A04). Repairs see tuning results only. Candidates freeze at the first selection result. Selection is spent once. Final runs only for the winner, only after selection, and only once. |
| Bounded description tuning | Engineering pass (A04). At most the frozen number of variants, each under 1,024 characters. A variant containing any frozen query is rejected. |
| Root-cause repair records | Engineering pass (A06, A07). Records pass the M0 `repair_record` contract. The scoped diff refuses changes outside scope and the loss of protected text. |
| Targeted retest including protected checks | Engineering pass (A08). Every affected test and protected regression needs a result bound to the successor hash. A protected regression failure makes the cycle unsuccessful. A pending or blocked result makes it blocked. |
| Two-cycle stop fixture | Engineering pass (A09). A third proposal is refused, and a narrowed-claim record preserves the first failure and both cycles with the criteria unchanged. |
| Actual authorized routing experiment | **Met 2026-12-15** by the authorized R1 run; see the [M3 empirical closeout](empirical-closeout.md). The incumbent routed all twelve queries correctly on every run, using 36 of 84 executions, a tuned pilot only. |
| Reproduced failure and targeted retest | **Met 2026-12-14** by the authorized [R2 run](r2-closeout.md). The failure reproduced on 3 of 3 parent runs, and the successor passed the affected test and both protected regressions in one cycle. Twelve of eighteen authorized executions were used, with same-session review labeled as such. |
| Native host selection | Unverified, as the specification expects without an observed trace. Every M3 result is `routing_proxy` evidence, and the legacy export carries a pending host-activation case. |

## Prepared pilots

`python -m scripts.asc.m3_pilot WORKSPACE` produced the same identities in two fresh workspaces:

- **R1 routing.** Dataset `a2824847e2bb55662421c664a42120d539bb3e8c88f46cbcaa6be216a31f8e79` and plan `fed43dbefa7c57c9648a82dcfc2da250062825a50e0c58cbef2b40f9d114b290`. It holds the twelve M0 queries, the House 1.1.1 incumbent description, the two frozen competitors and `none`. Ceiling 84 executions, 0 recorded.
- **R2 repair.** Parent `dd981979dc00488f011803c41367393623295244039ea47ad8f4547a2af1a27f` (the M1 meeting-notes skill), case `6bc1010fdc7f65fd97453c3456e378f233af5085aa04f0779d66bcaf1d074b5d`, successor 0.1.1 `9820098bee57bbd1f11838183e11913572d2bc88596c115ef48951bc4a29070e`, diff `96ffccbe0b1375d32dbb7d5819891014521f818290f2ef23243d68c1ff40c805`. The change is one body line. It adds that only confirmed decisions go under Decisions, and anything drafted, proposed, unconfirmed or unknown goes under Questions, worded as supplied. The disposition is `proposed`, because a hypothesis cannot be retested until the failure is reproduced. Ceiling 18 executions against the unchanged M2 Laboratory dataset `4c5511546620309e9a69ff2a02571084866bf3e5a828f69a0e361ec6561e0852`.

## Checks

At the documented candidate, `python3 scripts/validate.py` reported no structural errors and `python3 -m unittest discover -s tests` passed all 122 tests. Seventeen of them are new M3 methods. Four deliberately planted defects were each caught and then reverted:

- counting an invalid reply as an exclusion;
- accepting final results before selection;
- raising the cycle limit to three;
- letting a pending retest result resolve a cycle.

The last of these came from a review against the frozen plan, which found that the first draft refused pending retest results where A08 says they block the cycle. The code was brought into line with the plan before closeout. The M0 seed, the M2 evidence and the frozen M2 rubric are byte-for-byte unchanged.

## Limitations

These fixtures test how the software keeps its books, not how well any model routes or repairs. The plan came before the code, but the executable tests were written afterward, so a full test-first red and green cycle is not claimed. With twelve queries and four in the final set, R1 can only ever report a tuned pilot, never reliable routing. A description-only selector is a proxy: it shows which description a model prefers, not what a host does with an installed skill. The R2 root cause is a hypothesis until reproduction and retest. Write-once files and hashes guard a workspace against accidents, not against a determined operator.

## Milestone disposition

Engineering-verified. Both empirical gates are open and need separate founder authorization (ASC-D29). M4 has not started. QEP operational restrictions, the original ASC packages, M0 frozen cases, M1 artifacts, M2 evidence, the inventory and existing workflows are unchanged. No agents, automations, paid calls, native installation or QEP writes.
