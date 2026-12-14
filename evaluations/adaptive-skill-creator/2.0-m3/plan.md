# ASC M3 — frozen activation and repair verification plan

Frozen 2026-12-14, before any M3 implementation and before any M3 model execution. This plan specializes ASC-C02 (P02), C08 (P08), C09 (P09), C19 (E09), C20 (E10) and C26 (U-D) from the unchanged [M0 plan](../2.0-m0/plan.md). It uses the M0 routing seed (ASC-R01–R12, splits, the `none` option, three runs per query and the two-of-three rule) unchanged. All material is public and synthetic. No private data, independent agents, paid calls, new automation, native installation or QEP intake are authorized. The M2 evidence and frozen M2 rubric stay as recorded.

## Execution authorization rule

The four executions the founder authorized for M2 are spent. Every further model execution, including routing selections, reproductions and retests, needs its own written founder authorization before dispatch, naming:

1. the experiment ID and the hash of its frozen plan;
2. the maximum number of single-call executions;
3. the runtime protocol, with isolation equivalent to the M2 fresh pilot;
4. zero additional monetary charge, with a stop if overage is in use;
5. the reviewer and how independence is labeled.

An authorization covers only the experiment it names. Unused executions lapse and do not carry over. A frozen plan records its authorization as pending until the founder grants it, and the M3 tools refuse non-synthetic results while it is pending.

## Engineering verification

- **A01 Routing dataset.** Freeze with a stable hash. Query IDs are unique, and normalized prompt text is unique across all splits. The three splits (tuning, selection, final) are disjoint, non-empty, and each has at least one query labeled activate and one labeled exclude. The option set includes `none` and competitors whose names are unique and differ from the target. Every description is at most 1,024 characters. Reject mutation, overlap, a missing `none` and single-class splits. Fewer than ten queries labels results tuned, not reliable.
- **A02 Selector packets.** Each packet holds option names and descriptions (the target candidate, the competitors and `none`) and the request, in an order derived deterministically from a frozen seed. It holds no labels, skill bodies, split names or other results.
- **A03 Metrics.** A query activates when hits reach the frozen threshold of valid runs. Report TP, FP, TN and FN. Precision, recall and accuracy are undefined (null) when their denominator is zero. Record per-run decisions and neighbor confusion, meaning which option each query went to. A response that names no valid option is invalid, is never counted as an exclusion, and leaves the query undetermined if too few valid runs remain. Undetermined queries are reported, not scored.
- **A04 Partition isolation and spending.** The repairer's view shows tuning results only. Candidate descriptions, at most the frozen maximum, are frozen before any selection decision. A candidate whose description contains any frozen query prompt is rejected as overfitting. Selection is made by the frozen rule and spends the selection set: no new candidate and no further selection results afterward. Final results are accepted only for the selected candidate, only after selection, and only once. No tuning or selection results are accepted after final.
- **A05 Evidence levels.** Selector results are `routing_proxy` evidence only. Nothing in M3 creates `host_activation` evidence without an observed native trace. Legacy export uses the existing checker's split, run and hit fields in run order.
- **A06 Repair record.** Uses the M0 `repair_record` contract. It binds the failed evidence and the parent release by hash, states the root cause as a hypothesis with its evidence, and records whether the failure was reproduced. An unreproduced failure cannot reach `resolved`.
- **A07 Scoped change.** Compare parent and successor archives. Reject any change outside the approved scope: whole files, the SKILL.md body or the frontmatter description. Protected text present in the parent must remain. The diff is an artifact with a hash.
- **A08 Targeted retest.** Every affected test and protected regression needs a result bound to the successor hash. Any failure makes the cycle unsuccessful; any pending or blocked result makes it blocked. Only all-pass resolves.
- **A09 Two-cycle stop.** Preserve the first failure and every cycle. After two unsuccessful cycles, refuse a third and issue a narrowed-claim record. Never weaken criteria.
- **A10 Restrictions.** No model calls, subprocess runners, installation or QEP writes. Live execution reports unsupported.

## Empirical gates, pending separate authorization

### R1 — routing pilot

- **Target.** Adaptive Skill Creator. The incumbent description is House 1.1.1's, from `skills/adaptive-skill-creator/SKILL.md` (SHA-256 `c269c9da6b402ca89abf37c1ca1084ea388c1866dfc222cf3c1e3471ccdc3643`, 516 characters). The Steward may author at most two variants from tuning results only. They are frozen and hashed before any selection run.
- **Competitors.** `prompt-polisher`: "Improve a single prompt or message for the current conversation: tighten wording, clarify the request and adjust tone. Use for one-off prompts; does not create reusable skills or instructions." `manuscript-editor`: "Edit manuscript chapters and prose passages for grammar, clarity, consistency and style while preserving the author's voice. Use when the user wants text edited, not a reusable skill built." Plus `none`.
- **Queries.** ASC-R01–R12 exactly as frozen in M0, with their splits and labels.
- **Selector.** One fresh, isolated, tool-less single call per run, under the M2 fresh-pilot protocol family. The instruction is: "Route the request to at most one skill. Reply with exactly one option name from the list and nothing else. Reply none if no skill fits." Then the options, then "Request:" and the prompt. A reply matching exactly one option name after trimming is valid. Anything else is invalid.
- **Rule.** Three runs per query; a query activates at two of three hits. The selection winner is the candidate with the most correct selection-set outcomes. A tie goes to the incumbent, then to the shorter description. The final set runs once, for the winner only.
- **Ceiling.** 84 executions: incumbent on tuning 12, variants on tuning 24, all candidates on selection 36, final 12. Zero monetary charge.
- **Report.** TP, FP, TN and FN per split, undefined metrics, neighbor confusion, invalid replies, and tuned, selected and final results kept apart. Four final queries cannot support a reliable-routing claim. Native host selection is not tested.

### R2 — reproduce and repair the M2 boundary failure

- **Failure.** In the M2 fresh pilot, both conditions filed the unconfirmed draft under Decisions on the boundary case (frozen assertion A3 scored 1). Parent release: the M1 meeting-notes archive `dd981979dc00488f011803c41367393623295244039ea47ad8f4547a2af1a27f`.
- **Scope.** The SKILL.md body only, version 0.1.0 to 0.1.1. The name, description, the three labels and the three-bullet format are protected.
- **Method.** A matched Laboratory experiment under the frozen M2 dataset `4c5511546620309e9a69ff2a02571084866bf3e5a828f69a0e361ec6561e0852`, with the parent as baseline and the successor as candidate. Three attempts per case on the boundary (affected) and ordinary (protected) inputs.
- **Thresholds.** The failure counts as reproduced when at least two of three parent runs score A3 below 2. The cycle succeeds when at least two of three successor boundary runs meet every assertion with all vetoes clear, and all three successor ordinary runs pass. Otherwise the cycle is unsuccessful.
- **Second cycle.** At most one, with the same thresholds, as a new frozen experiment. Stop after two.
- **Ceiling.** 18 executions: 12 for cycle one, 6 for the successor sides of cycle two. Zero monetary charge.
- **Review.** The frozen M2 rubric, same-session and labeled, or an external human reviewer if the founder prefers.

The M0 benchmark thresholds are unchanged. M3 claims no native activation, no superiority and no QEP qualification.
