# ASC M3 — activation and repair

M3 adds two offline subsystems beside the M2 Laboratory. [activation.py](../../../scripts/asc/activation.py) runs description-only routing experiments. [repair.py](../../../scripts/asc/repair.py) keeps root-cause repair records. Neither calls a model, spawns a runner, installs anything or writes to QEP. Both refuse non-synthetic results until the founder has granted the separate execution authorization ASC-D27 requires. Workspaces live outside the House checkout.

## Routing experiments

A routing dataset names the target skill, competing skills with their descriptions, and an explicit `none` option. It holds queries labeled activate or exclude across three disjoint sets: tuning, selection and final. Each set needs both labels, and no prompt may repeat across sets, even with different case or punctuation. Each query runs a frozen number of times, and it activates when the target is chosen at least the frozen threshold of times.

```bash
python -m scripts.asc.activation freeze-dataset DRAFT.json DATASET.json
python -m scripts.asc.activation freeze-plan DATASET.json PLAN_DRAFT.json PLAN.json
python -m scripts.asc.activation initialize DATASET.json PLAN.json NEW_WORKSPACE
python -m scripts.asc.activation packet WORKSPACE tuning incumbent ASC-R01 1
python -m scripts.asc.activation record WORKSPACE tuning incumbent ASC-R01 1 REPLY.txt TRANSCRIPT.bin EXECUTOR --authorization REF
```

`activation.render` turns a packet into the exact selector message: the instruction, one line per option in packet order, then the request. When a frozen plan still reads authorization pending, `Routing.grant` records the founder's authorization as a separate write-once record bound to the unchanged plan hash and capped at its frozen ceiling.

A packet carries only the instruction, the option names and descriptions in a seeded order, and the request. A selector reply counts only if it names exactly one option. Anything else is recorded as invalid, never as a correct exclusion. A query without enough valid runs to decide is undetermined and reported apart from the confusion counts. Precision, recall and accuracy are null when their denominator is zero.

The sequence enforces the S01 protocol:

1. **Tune.** Record tuning runs for the incumbent. The repairer reads `repair-view`, which shows tuning results only, and may add at most the frozen number of variants with `add-candidate`. A variant that repeats any frozen query is rejected.
2. **Select.** Record selection runs for every candidate. Candidates freeze at the first selection result. `select` applies the frozen rule (most correct outcomes, ties to the incumbent, then to the shorter description) and spends the set: no further tuning, selection or candidates.
3. **Final.** Record final runs for the selected candidate only, once.
4. **Report.** `report` keeps tuned, selected and final results apart and labels small sets as a tuned pilot. `export` writes a v1 evidence record in run order, which the original checker accepts.

Every result is `routing_proxy` evidence. It is never native host selection or downstream execution, and the export carries a pending host-activation case to say so.

## Repair cases

A repair case opens on a failed result. It holds the failure evidence, the parent release archive, the approved scope (whole files, the SKILL.md body or the frontmatter description), protected text, affected tests and protected regressions. Each step writes once.

- `grant` records the founder's authorization for a case that was frozen with authorization pending. It is a separate write-once record bound to the unchanged case hash, so the approved identity is the one that runs, and a grant from another case is refused.
- `reproduce` records whether the parent failure recurred. An unreproduced or untried failure can never resolve.
- `propose` accepts a successor archive only if every change falls inside the scope and every protected text survives. It writes a unified diff and an M0 `repair_record`, with the root cause stated as a hypothesis.
- `retest` needs exactly one result for every affected test and protected regression, bound to that successor's hash. Any failure makes the cycle unsuccessful. Otherwise a pending or blocked result, or an unreproduced failure, makes it blocked. Only a reproduced failure with every result passed resolves.
- After two cycles without resolution, the case stops with a narrowed-claim record that preserves the first failure and both cycles. A third proposal is refused, because a blocked cycle still counts toward the limit.

```bash
python -m scripts.asc.repair probe
python -m scripts.asc.repair status WORKSPACE
```

## Prepared pilots

[m3_pilot.py](../../../scripts/asc/m3_pilot.py) prepares both empirical gates from frozen material, with authorization pending and zero executions. R1 is the M0 routing seed against the House 1.1.1 description and two competitors. R2 is the M2 boundary failure on the M1 meeting-notes skill, with a body-only successor proposed for cycle one.

```bash
python -m scripts.asc.m3_pilot NEW_WORKSPACE
```

Dispatching either needs the founder's authorization under ASC-D27, an isolated runtime protocol frozen before dispatch, and the plan's ceiling. See the [M3 plan](../../../evaluations/adaptive-skill-creator/2.0-m3/plan.md) and [closeout](../../../evaluations/adaptive-skill-creator/2.0-m3/report.md). Source boundaries are in the [M3 source review](provenance/M3-SOURCE-REVIEW.md).
