# Evaluation

The checker verifies records; executors and evaluators still perform and assess the task.

## Freeze checks

Before trials, save prompts, required properties, fail conditions, scoring anchors, and release threshold. Derive them from user requirements and source behavior. Keep expected answers separate from builders. Record candidate version/hash and retain earlier snapshots after repairs.

Ordinary generated skills: at least two execution cases (normal and meaningful variation/boundary), two description-positive cases, and two nearby negatives. Add absent-source, embedded-command, unavailable-connector, or preservation cases when relevant. Narrow repairs need changed and preserved behavior. Drafts may carry pending checks; they cannot be called behaviorally verified. For a new skill, plan a no-skill baseline on the same execution cases; without one, report absolute quality only and claim no improvement.

## Test a creator at two levels

1. Run the creator on rough requests, examples, or existing skills. Retain its response/files. Count unnecessary questions separately from necessary ones.
2. Give a fresh executor the generated skill and new input. Retain its actual output. Withhold source creator, expected results, planned fixes, and competing outputs.
3. Evaluate completion, source preservation, warranted inference, style fit, capability truthfulness, and appropriate scope. Use 0 (fails), 1 (partial), 2 (meets) with concrete anchors per applicable dimension. Exclude explicitly inapplicable dimensions from denominators.

Use different categories before broad claims: creative generation, scoped editing, exact data transformation. Label synthetic fixtures. They are not user acceptance or production use. Record observable model/runtime settings; use “not exposed” when unavailable.

## Description-only routing proxy

Give an independent selector only names/descriptions and task prompts, plus a none option. Include clear/paraphrased positives, adjacent excluded work, and misleading keyword matches. Withhold bodies and expected labels. Record each decision and TP, FP, TN, FN, precision, recall; zero-denominator metrics are undefined. Record competitor set and full versus shortened description.

If an original source has no frontmatter description, do not silently invent one. Report unavailable, or label a prose-scope proxy and its extraction rule. Actual descriptions of generated skills can still be compared fairly.

Host activation requires a fresh intended-client conversation with the installed candidate available, an untagged task, and observed selection if exposed. Repeat a nearby negative. Explicit tagging tests invocation, not implicit activation. If selection cannot be observed, mark unverified.

## Trigger tuning

One selection is one sample. Where the host can be run repeatedly, run each routing or activation query at least three times; record `runs` and `hits` and judge against a rate threshold frozen in advance. Where it cannot, record a single run and say so. Inspect the detector before trusting it: a trace that counts any mention of the skill name, or stops at the first unrelated tool call, misreports selection.

Before tuning a description, freeze three disjoint sets, each mixing positives with nearby negatives: tuning, selection, final. The repairer sees tuning results only. Choose among candidate descriptions by selection results; that choice spends the set. Run final once, after the choice, and report it as the result. With fewer than about ten cases, skip the split, label results as tuned, and add cases before claiming reliable routing. Generalize failures into categories of intent; listing failed queries in the description is overfitting. Stay well under 1024 characters.

## Comparison and repair

Use identical tasks, material access, tool allowance, and comparable budgets. Report missing baseline resources, shared models, nonblind grading, and other asymmetries. Comparing as-supplied files does not compare inaccessible full installations.

Before execution, set superiority criteria: absolute quality, material paired advantage, no protected-boundary failure, and no unacceptable downstream/routing regression. An independent evaluator owns criteria where available. File quantity and length are not quality. Preserve initial failures; rerun affected cases after targeted repairs and distinguish tuned from held-out results.

Run every frozen check on the baseline too. A check that passes, or fails, with and without the skill cannot show the skill's effect: report it as non-discriminating, exclude it from any claimed gain, and sharpen it in the next frozen plan. Read executor transcripts, not only outputs. Work every run repeats by hand, such as the same helper script or lookup, is a candidate bundled script; steps that consistently waste effort are candidates for removal.

Routine release rule: all required properties pass chosen cases; zero critical fidelity/authority/false-evidence defects; structural checks pass. A routing failure blocks a reliable-routing claim and needs a description repair, while explicitly labeled explicit-invocation use may remain appropriate. Higher stakes need stronger evidence. Stop after two unsuccessful local repair cycles with a specific limitation; never weaken criteria to manufacture success.

## Evidence record

Keep one JSON record outside the runtime bundle. Paths are relative to its directory and must remain inside it. `run` describes the trial, not verified model identity.

```json
{
  "schema_version": 1,
  "run": "descriptive-run-id",
  "cases": [
    {
      "id": "exec-01",
      "level": "execution",
      "status": "passed",
      "method": "fresh subagent",
      "observation": "Actual observation and judgment basis.",
      "input": "cases/input.txt",
      "output": "outputs/response.txt",
      "output_sha256": "replace-with-actual-file-sha256"
    },
    {
      "id": "route-04",
      "level": "routing_proxy",
      "status": "passed",
      "method": "fresh selector, three runs",
      "observation": "Selected in 3 of 3 runs; threshold 2 of 3.",
      "split": "selection",
      "runs": 3,
      "hits": 3,
      "input": "cases/route-04.txt",
      "output": "outputs/route-04.json",
      "output_sha256": "replace-with-actual-file-sha256"
    },
    {
      "id": "host-01",
      "level": "host_activation",
      "status": "pending",
      "method": "fresh intended client",
      "observation": "No selection trace available."
    }
  ]
}
```

REQUIRED root fields: integer `schema_version` (1), nonblank `run`, nonempty array `cases`. REQUIRED case fields: unique nonblank `id`, `level`, `status`, nonblank `method` and `observation`. Levels: `structure`, `execution`, `routing_proxy`, `host_activation`. Statuses: `passed`, `failed`, `pending`, `blocked`. Completed cases (`passed`/`failed`) additionally REQUIRE existing nonempty `input` and `output` files and actual `output_sha256`. Pending/blocked cases may omit those three. OPTIONAL rate fields: integer `runs` (at least 1) and integer `hits` (0 to `runs`), always together. OPTIONAL `split`: `tuning`, `selection`, or `final`; list cases in run order, because a tuning or selection case after a final case is rejected. Other fields are OPTIONAL evaluator metadata; the checker does not validate their meaning.

Run `python scripts/check_evidence.py /absolute/path/to/evidence.json` from the skill directory or resolve the script's absolute path. Exit 0: record internally consistent and all cases marked passed. Exit 1: malformed/missing evidence. Exit 2: valid record includes failed, pending, or blocked cases. When splits are recorded, the output totals cases, runs, and hits per split. No exit code proves judgments true, model identity, permission, or host activation. Review outputs/traces separately. Keep the record and referenced files together.

## Report

State version, executed tasks/denominators, gains/regressions, critical failures, proxy versus host evidence, actual save status, and remaining uncertainty. Another same-model evaluator is a separate assessment, not statistical independence. A checklist of authored rules cannot replace results.
