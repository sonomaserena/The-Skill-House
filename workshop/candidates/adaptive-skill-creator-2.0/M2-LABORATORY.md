# ASC M2 — Empirical Evaluation Laboratory

This is an offline engineering subsystem of the existing Laboratory. [laboratory.py](../../../scripts/asc/laboratory.py) implements the M0 dataset and normalized run contracts. The original ASC v1 evidence checker and frozen M0 cases remain unchanged. A real evaluation needs a separately authorized execution surface; the local interface deliberately does not call models, spawn agents, run bundled scripts, install skills, or write QEP records.

## Workflow and records

Use an isolated, owner-controlled directory outside the public House checkout. Freeze a dataset with exact assertion text, unique case IDs, 0/1/2 anchors, vetoes, split, timestamp, access and retention. Freeze a plan with dataset hash, exact condition package SHA-256 hashes (or the reserved no-skill identity), input SHA-256, stage, attempt, runtime, settings, permitted tools/materials, cost ceiling and pair roster. Use the same input and settings on both sides; no paid calls are allowed in this milestone. Preserve the initial failed or blocked record rather than rewriting it; a rerun needs a separately identified planned attempt or new frozen experiment.

```bash
python -m scripts.asc.laboratory probe
python -m scripts.asc.laboratory freeze-dataset DATASET_DRAFT.json DATASET.json
python -m scripts.asc.laboratory freeze-plan DATASET.json PLAN_DRAFT.json PLAN.json
python -m scripts.asc.laboratory initialize DATASET.json PLAN.json INPUT_DIR NEW_WORKSPACE --packages PACKAGE_DIR
python -m scripts.asc.laboratory packet WORKSPACE PAIR baseline
python -m scripts.asc.laboratory packet WORKSPACE PAIR candidate
```

Input files are named CASE_ID.txt; condition packages are named by exact archive SHA-256 followed by .bin. The no-skill arm has no supplied skill bytes. A real packet refuses missing or changed package bytes. The packet contains task, input, configuration and relevant condition package reference, never the assertions, other arm or expected answers. The authorized human operator retrieves only that condition's package and input. Record the actual executor/model, permissions, model settings, output and transcript; save unedited bytes. The import flag attests consent; it does not authenticate runtime or grant authority. Do not transfer private inputs to an unapproved runtime. No automated provider adapter is implemented.

```bash
python -m scripts.asc.laboratory block WORKSPACE PAIR baseline "Runtime unavailable"
python -m scripts.asc.laboratory import-capture WORKSPACE PAIR candidate METADATA.json OUTPUT TRANSCRIPT --authorized-import
python -m scripts.asc.laboratory grade WORKSPACE PAIR candidate REVIEW.json
python -m scripts.asc.laboratory aggregate WORKSPACE
python -m scripts.asc.laboratory export WORKSPACE
```

Capture metadata must include plan_hash, candidate_hash, input_hash, mode, runtime, settings, permissions, authorization, executor, cost, duration_ms and tokens. Null metrics mean unknown. Fresh-external means a separately executed fresh session with no prior exposure to the rubric or competing output; a human's attestation does not prove this. Same-session is contaminated; synthetic is fixture-only. The code refuses to combine these modes in one experiment.

## Three evaluation roles

Use role methods within an authorized session or manually operated review; no independent agent is created.

- **Grader:** inspect actual outputs and transcript, check each frozen assertion using 0 fail, 1 partial, 2 meets, and address every veto as clear, violated or unknown. Provide a real supporting quote and reason, reviewer, review mode and limitations; record critique of weak assertions separately in feedback. Each score uses id (A1, A2 and so on), value, artifact (output or transcript), quote and reason. Veto IDs are the frozen text. No score can override a violated veto. A missing or unknown veto blocks an all-pass judgment. A quote match proves the text exists, not the correctness of the judgment.
- **Comparator:** use the blind packet and the pre-existing rubric, not a new rubric invented after reading outputs. Record A/B/tie/inconclusive, reasons, quotes from both outputs, reviewer and independence limitation. Keep the private key and condition workspaces away from the reviewer; packet masking does not guarantee blindness if outputs reveal identity. Commit the comparison before reveal.
- **Analyzer:** after reveal, examine both traces, compare assertion-level differences and equal/non-discriminating checks, retain grader feedback and note contradictions with the comparison. Findings support later repair proposals, not causal certainty or an automatic patch.

```bash
python -m scripts.asc.laboratory blind WORKSPACE PAIR
python -m scripts.asc.laboratory compare WORKSPACE PAIR COMPARISON.json
python -m scripts.asc.laboratory reveal WORKSPACE PAIR
python -m scripts.asc.laboratory analyze WORKSPACE PAIR
```

Comparison JSON fields: reviewer, review_mode, winner, reason, quotes (A and B), limitations. Grade JSON fields: reviewer, review_mode, scores, vetoes, limitations, feedback. Valid review modes are synthetic, same-session, external-human and external-model. The review and comparison are created once; keep disagreements rather than overwrite. The hashes are integrity checks relative to a trusted frozen plan and retained files, not tamper-proof storage or authenticated review signatures. Independently retain/pin the initial plan and evidence. The blind key is local, not encrypted; don't share the workspace with a blinded reviewer.

## Aggregation, lineage and compatibility

The paired summary records planned, missing, blocked, pending, captured, reviewed and passed/failed counts per condition; unknown cost/timing remains null. Only pairs with both reviewed, resolved-veto sides enter descriptive paired differences. Critical violations remain visible regardless of points. Equal assertions are listed as non-discriminating; equality is no demonstrated gain. Reports separate stage and split. Sample standard deviation is undefined for fewer than two pairs. No statistical superiority, qualification or causal inference is manufactured.

For a creator-stage pair, import each actual generated package with the additional generated option. A downstream pair references that prior creator pair and uses distinct input. Its exact candidate hash comes from that side's captured package, after the creator-stage frozen review passes. The engine binds bytes, but cannot validate their semantic content or prove that a host loaded them. An unbound downstream task remains blocked; no fabricated digest. The exported normalized records use M0 shape when a genuine condition identity exists; legacy evidence includes all planned sides, including pending/unbound/blocked. Export once after captures/reviews are settled, or use a new snapshot of the workspace for later exports. Original v1 checker exits retain their meaning.

## Reproducible pending pilot

The [frozen M2 plan](../../../evaluations/adaptive-skill-creator/2.0-m2/plan.md) defines a narrow matched downstream pilot. It compares no supplied skill against the exact M1 meeting-notes skill archive; this is not a four-creator benchmark or proof of ASC 2.0 superiority. [m2_pilot.py](../../../scripts/asc/m2_pilot.py) reproduces and verifies that archive, freezes the two public seed notes and records the unavailable-runtime path. Run from the House root using the existing dependencies.

```bash
python -m scripts.asc.m2_pilot NEW_BLOCKED_WORKSPACE
python -m scripts.asc.m2_pilot NEW_FRESH_WORKSPACE --runtime ACTUAL_RUNTIME --model ACTUAL_MODEL
```

The first command creates four blocked sides and no outputs or scores. The second prepares a new plan without dispatching anything; specify actual model, tools and budget as supported by the chosen fresh runtime, and use the plan API for any different settings. A real fresh pilot needs founder-authorized execution in separate fresh contexts and exact transcripts/output artifacts for both conditions. If the runtime cannot honor the frozen configuration, do not import it as matched. The authorized fresh run used a headless Claude Code CLI subprocess per side, operated outside this repository; its protocol, evidence and limitations are in the [fresh pilot closeout](../../../evaluations/adaptive-skill-creator/2.0-m2/fresh-pilot.md). No provider adapter was added to the Laboratory. No independent model, native activation or comparative qualification is claimed in M2. Source review and provenance are in [M2 source review](provenance/M2-SOURCE-REVIEW.md).
