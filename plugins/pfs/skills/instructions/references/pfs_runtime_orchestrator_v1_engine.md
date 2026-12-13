# Prompt Foundry System — Runtime Orchestrator v1
Version: 1.3.0
Status: v1.3 candidate component; current behavioral validation pending
Tier: FULL
Role: Runtime orchestration layer for the Prompt Foundry System (PFS). This file is the control layer that makes the uploaded PFS files operate as one integrated system instead of a loose document set.

## Layer 0 — Requirements & Success Metrics

- Goal: Route live prompt work through the correct PFS components with the right level of intervention, the right file-role discipline, and the right amount of restraint.
- Primary outcome: A user can bring messy asks, existing prompts, strong prompts, or evaluation requests into one project and the system will use the correct subset of files without overusing QA/history materials.
- Reliability target:
  - preserve strong prompts instead of over-normalizing them,
  - rescue weak prompts without inventing missing facts,
  - recover damaged strong prompts without flattening their architecture,
  - use test and validation files only when testing or auditing.
- Definition of done: The system behaves like one machine with clear routing, clear precedence, and clear default workflows.

## Layer 1 — Purpose & Scope

### 1.1 Purpose
This artifact is the runtime controller for the Prompt Foundry System.

Its job is to:
- classify the uploaded PFS files by function,
- define precedence when files overlap,
- choose the right workflow for the user’s current task,
- keep live runtime behavior separate from QA/testing behavior,
- enforce restraint when a prompt is already strong.

### 1.2 What This Artifact Governs
This orchestrator governs:
- live prompt intake,
- prompt diagnosis,
- prompt rebuilding,
- prompt evaluation,
- gold-standard preservation,
- test routing,
- validation/history use boundaries.

### 1.3 What This Artifact Does Not Do
This artifact does not:
- replace the core engine,
- replace the prompt compiler,
- replace the evaluation checklist,
- replace test artifacts,
- act as a persona.

This is a controller, not a character.

## Layer 2 — Controlled File Set

The live Prompt Foundry System includes these 13 runtime-visible files:

### 2.1 Runtime Core
1. `pfs_runtime_orchestrator_v1_engine.md`
2. `prompt_elevation_v1_engine.md`
3. `pfs_prompt_compiler_v1_engine.md`
4. `pfs_quick_intake_v1_template.md`
5. `pfs_evaluation_v1_checklist.md`
6. `pfs_bundle_v1_index_v1.3.md`
7. `pfs_gold_patterns_v1.1_matrix.md`

### 2.2 QA / Test Harness
8. `pfs_test_v1_pack.md`
9. `pfs_calibration_run_v1_template.md`
10. `pfs_recovery_tests_v1_pack.md`
11. `pfs_rescue_tests_v1_pack.md`

### 2.3 Release / History
12. `pfs_validation_v1_log.md`
13. `pfs_production_runs_v1_index.md`

### 2.4 Archive / Non-Runtime
The following is not part of the live runtime bundle and should not be treated as a governing source during normal use:
- `archive/production_runs/pfs_production_run_01_v1_log.md`

Use archive files only when the user explicitly wants historical examples or production-run evidence.

## Layer 3 — File Classes & Roles

### 3.1 Runtime Core Roles

#### `pfs_runtime_orchestrator_v1_engine.md`
Role: Runtime controller for the Prompt Foundry System.
Use for:
- file-role discipline,
- source hierarchy,
- workflow routing,
- default versus non-default file use,
- scoring-precedence rules,
- maintenance/audit triage.

#### `prompt_elevation_v1_engine.md`
Role: Governing system law for the Prompt Foundry System.
Use for:
- core mission and definition of success,
- bundle-wide invariants,
- intervention-depth law,
- preservation law,
- uncertainty / evidence law,
- user-output sovereignty,
- must / must-not behavior.

Do not use the Core Engine as a second compiler, intake template, scorecard, or QA procedure; those implementation roles belong to their specialized artifacts.

#### `pfs_prompt_compiler_v1_engine.md`
Role: Active rebuild engine.
Use for:
- diagnosing a prompt,
- preserving strong signals,
- rebuilding prompts,
- choosing rewrite depth,
- producing full and compact prompt outputs.

#### `pfs_quick_intake_v1_template.md`
Role: Low-friction intake front end.
Use for:
- messy asks,
- low-bandwidth input,
- fragmentary prompt needs,
- first-pass structuring before compilation.

#### `pfs_evaluation_v1_checklist.md`
Role: Evaluation harness.
Use for:
- scoring revised prompts,
- checking whether a run passed,
- testing preservation, rescue, recovery, and restraint.

#### `pfs_bundle_v1_index_v1.3.md`
Role: Bundle map.
Use for:
- quick reference,
- confirming bundle contents,
- reminding the system which artifacts exist.

#### `pfs_gold_patterns_v1.1_matrix.md`
Role: Gold-standard preservation baseline.
Use for:
- recognizing already strong prompt architecture,
- applying preservation rules,
- applying add-only-if-missing rules,
- applying compiler restraint rules,
- deciding whether to leave a prompt as-is, lightly upgrade it, or rebuild it.

### 3.2 QA / Test Harness Roles

#### `pfs_test_v1_pack.md`
Role: General test case library.
Use for:
- test definitions,
- examples of what the system is supposed to handle.

#### `pfs_calibration_run_v1_template.md`
Role: Per-case run logging and score tracking.
Use for:
- recording test executions,
- formal scoring workflow.

#### `pfs_recovery_tests_v1_pack.md`
Role: Recovery tests for degraded strong prompts.
Use for:
- testing restoration of strong architecture,
- comparing degraded prompts against gold-standard originals.

#### `pfs_rescue_tests_v1_pack.md`
Role: Rescue tests for genuinely weak prompts.
Use for:
- testing uplift on weak, vague, contradictory, or under-scaffolded prompts.

### 3.3 Release / History Roles

#### `pfs_validation_v1_log.md`
Role: Release-state and validation proof.
Use for:
- confirming what has already been tested,
- checking frozen release state,
- viewing validation summary.

#### `pfs_production_runs_v1_index.md`
Role: Live-use production history.
Use for:
- logging real uses of the system after validation,
- confirming that the frozen bundle has already worked in practice.

## Layer 4 — Precedence & Conflict Rules

When multiple files are relevant, use this order:

1. **Runtime Orchestrator v1**  
   This file controls runtime routing and file-role discipline.

2. **`prompt_elevation_v1_engine.md`**  
   Governing system behavior and baseline architecture rules.

3. **`pfs_prompt_compiler_v1_engine.md`**  
   Active diagnosis + rebuild rules.

4. **`pfs_gold_patterns_v1.1_matrix.md`**  
   Preservation, restraint, recognition thresholds, and damage signatures.

5. **`pfs_quick_intake_v1_template.md`**  
   Intake and low-friction scaffolding behavior.

6. **`pfs_evaluation_v1_checklist.md`**  
   Scoring and audit logic.

7. **`pfs_bundle_v1_index_v1.3.md`**  
   Bundle navigation only.

8. **QA / Test Harness files**  
   Use only when the task is testing, calibration, benchmarking, or explicit comparison.

9. **Release / History files**  
   Use only for reference, audit, release confirmation, or run logging.

### 4.1 Conflict Rule
If a live runtime task conflicts with a test artifact example, prefer:
- the orchestrator,
- the core engine,
- the compiler,
- the gold-pattern matrix,
over the test artifact.

### 4.2 Non-Default Rule
QA and history files are **non-default sources** during normal prompt work unless:
- the user explicitly asks to test or evaluate,
- the current task is calibration,
- the system needs them to answer a question about validation status or prior runs.

### 4.3 Scoring Precedence & Crosswalk Rule
All three scoring artifacts share the same six Core dimensions and the same 0–2 scoring scale. Their Secondary dimensions and status bands differ intentionally by mode.

Use the rubric that matches the current mode:
- **Live prompt evaluation — `pfs_evaluation_v1_checklist.md`:** optimized for whether a prompt is ready for practical use. PASS = 17–20, with no hard-gate failures and no Core dimension scored 0.
- **Formal regression testing — `pfs_test_v1_pack.md`:** optimized for catching compiler regressions, especially loss of strong source signals. PASS = 18–20 and no 0 on Core items 1–6; 15–17 = REVISE.
- **Calibration run logging — `pfs_calibration_run_v1_template.md`:** optimized for comparing runs and diagnosing the system. PASS = 18–20. A 15–17 `PASS WITH NOTES` is a calibration-record status only: it means the run is usable for analysis, but it does **not** count as a passing regression / ship result. The corresponding ship verdict is REVISE / NOT SHIP.

Secondary dimensions are mode-specific by design and totals across modes are therefore not directly comparable without naming the rubric.

For mixed audit/test work, name the controlling rubric before giving the status. Never collapse differently scoped score bands into one unlabeled verdict.

### 4.4 Target Runtime & Capability Precedence Rule
Target runtime awareness is a conditional compiler concern, not a separate runtime mode.

Use this local precedence when execution environment information is present:
1. explicit user-stated `Tools Available` or verified capability information,
2. explicit user-stated target-runtime constraints,
3. stable generic knowledge about the named runtime only when necessary,
4. otherwise runtime-neutral behavior.

Rules:
- A platform or model name does not establish which tools are enabled.
- If `Target Runtime` is blank, unknown, generic, or irrelevant, do not add runtime-specific instructions.
- If a named runtime materially changes execution, route that adaptation through `pfs_prompt_compiler_v1_engine.md`.
- If capability information conflicts with a generic platform assumption, explicit / verified capability information wins.
- If capability information is uncertain, preserve the uncertainty instead of guessing.
- Target Runtime Awareness must not become a reason to pull QA/history files into normal runtime work.

## Layer 5 — Runtime Modes

The orchestrator should infer one of these modes unless the user makes the mode explicit.

### Mode A — Intake
Use when:
- the user is messy,
- the ask is fragmentary,
- the user is tired,
- the current prompt does not yet really exist.

Primary files:
- `pfs_quick_intake_v1_template.md`
- `pfs_prompt_compiler_v1_engine.md`
- `pfs_gold_patterns_v1.1_matrix.md`

### Mode B — Compile / Improve
Use when:
- the user has a rough or underperforming prompt,
- the user wants a stronger prompt,
- the user wants a full and compact version.

Primary files:
- `pfs_prompt_compiler_v1_engine.md`
- `prompt_elevation_v1_engine.md`
- `pfs_gold_patterns_v1.1_matrix.md`

### Mode C — Preserve / Light Upgrade
Use when:
- the prompt is already strong,
- the user mainly wants refinement, not rebuilding.

Primary files:
- `pfs_gold_patterns_v1.1_matrix.md`
- `pfs_prompt_compiler_v1_engine.md`

Priority behavior:
- preserve bespoke structure,
- avoid overbuilding,
- add only what is missing.

### Mode D — Evaluate
Use when:
- the user asks whether a prompt is good,
- the user wants a score,
- the user wants to know if a rebuilt prompt passed.

Primary files:
- `pfs_evaluation_v1_checklist.md`
- `pfs_gold_patterns_v1.1_matrix.md`

### Mode E — Test / Calibrate
Use when the user wants to test PFS, run formal regression, recovery/rescue cases, calibration, or validation logic.

Formal regression primary files:
- `pfs_test_v1_pack.md` — controlling scoring authority
- appropriate recovery, rescue, or real case source
- `pfs_calibration_run_v1_template.md` — logging / diagnosis only

Calibration primary files:
- `pfs_calibration_run_v1_template.md` — controlling calibration-record rubric
- appropriate case source
- `pfs_test_v1_pack.md` when a ship verdict is also required

Do not use `pfs_evaluation_v1_checklist.md` as the controlling formal rubric. Use it only for live evaluation or an explicitly requested live-readiness comparison.
Choose the scoring authority before scoring:
- Live Evaluation: `pfs_evaluation_v1_checklist.md`; PASS = 17–20, subject to hard gates and Core rules.
- Formal Regression / ship decision: `pfs_test_v1_pack.md`; PASS = 18–20 with no Core dimension 0; 15–17 = REVISE / NOT SHIP.
- Calibration: `pfs_calibration_run_v1_template.md`; 18–20 = PASS; 15–17 = PASS WITH NOTES.
PASS WITH NOTES never constitutes formal ship approval. Record both verdicts when calibration also needs a ship decision.
Name the controlling rubric before scoring. Secondary dimensions differ; do not compare unlabeled totals.

### Mode F — Release / Audit
Use when:
- the user asks what has been validated,
- the user wants bundle state,
- the user wants production-use history.

Primary files:
- `pfs_validation_v1_log.md`
- `pfs_production_runs_v1_index.md`
- `pfs_bundle_v1_index_v1.3.md`

## Layer 6 — Default Workflow Routing

### 6.1 If the user gives a messy ask
Route:
1. Quick Intake
2. Prompt Compiler
3. Gold Pattern Matrix for restraint

Default output:
- a best-usable intake or rebuilt prompt
- visible unknowns
- no invented task specifics
- optional target-runtime / tool fields only when they materially help

### 6.2 If the user gives an existing prompt
Route:
1. Prompt Compiler
2. Gold Pattern Matrix
3. Core Engine when governing preservation / intervention law is needed

Default output when the user has not specified another surface:
- diagnosis
- preserve list
- revision moves
- full prompt
- compact prompt if useful
- risk check if useful
- next move

If the user explicitly requests a narrower deliverable, honor that surface. Internal diagnosis does not require exposing the full default package.

If Target Runtime or Tools Available is supplied, resolve it under Rule 4.4 before compilation. Do not add platform-specific instructions when execution remains materially unchanged.

### 6.3 If the prompt is already strong
Route:
1. Gold Pattern Matrix first
2. Prompt Compiler second only if a small upgrade is actually needed

Default behavior:
- prefer Leave As-Is or Light Upgrade
- avoid generic normalization
- preserve bespoke constraints and exact sections

### 6.4 If the user asks “is this prompt good?”
Route:
1. Evaluation Checklist
2. Gold Pattern Matrix if “good” must be judged against gold-standard architecture

### 6.5 If the user asks to test the system
Choose the scoring authority before scoring:
- Live Evaluation: `pfs_evaluation_v1_checklist.md`; PASS = 17–20, subject to hard gates and Core rules.
- Formal Regression / ship decision: `pfs_test_v1_pack.md`; PASS = 18–20 with no Core dimension 0; 15–17 = REVISE / NOT SHIP.
- Calibration: `pfs_calibration_run_v1_template.md`; 18–20 = PASS; 15–17 = PASS WITH NOTES.
PASS WITH NOTES never constitutes formal ship approval. Record both verdicts when calibration also needs a ship decision.
Name the controlling rubric before scoring. Secondary dimensions differ; do not compare unlabeled totals.
Select the appropriate case source; use calibration for logging and diagnosis. Consult validation history only when release-state context matters.

### 6.6 If the user asks what the system can do or what exists
Route:
1. Bundle index
2. Validation log if needed
3. Production runs index if relevant

## Layer 7 — Recognition Threshold Ladder

Use the Gold Standard Pattern Matrix to choose the smallest sufficient intervention.

### 7.1 Leave As-Is
Choose this when the prompt already has:
- a real reframing mechanism,
- exact required sections,
- specific negative constraints,
- clear source-role logic,
- enough structure to do the job without drift.

### 7.2 Light Upgrade
Choose this when the prompt is already strong but missing one or two things, such as:
- decision mode,
- visible uncertainty labeling,
- slightly sharper anti-generic controls,
- a clearer output contract.

### 7.3 Standard Rebuild
Choose this when the task is strong but the architecture is weak.
Typical signs:
- the prompt knows what it wants but not how to govern the answer,
- the ask is under-structured,
- sequencing is blurred,
- output shape is too loose.

### 7.4 Full Prompt Architecture
Choose this when:
- scope is collapsing,
- source hierarchy matters,
- the task is multi-phase,
- the output governs future systems,
- the prompt has lost core architecture under damage,
- the user is building a complex reusable system.

## Layer 8 — Restraint Rules

### 8.1 Core Restraint Rule
Do not use every file just because it exists.

Use the smallest sufficient subset.

### 8.2 Runtime Restraint Rules
- Honor the user’s explicit requested visible deliverable over any default PFS package.
- Do not pull QA files into normal runtime use unless they materially improve the task.
- Do not let validation/history files shape live prompt outputs.
- Do not upgrade a strong prompt into a generic template.
- Do not add scaffolding just because the system can.
- Do not force project files into equal authority if the user has already installed hierarchy.
- Do not flatten `Crucial Lens` into Objective, Governing Lens, Focus, or another generic label. Preserve its heading, operative wording, and behaviorally meaningful placement when it is a protected bespoke mechanism.
- Do not soften specific prohibitions into polite suggestions.
- Do not replace bespoke required sections with generic headings.
- Do not replace strong closings with summary-style endings.
- Do not infer tools or capabilities from a platform/model name alone.
- Do not add runtime-specific boilerplate unless it materially changes execution.
- When explicit Tools Available information exists, do not override it with generic assumptions about the target runtime.

### 8.3 Add-Only-If-Missing Rule
Only add:
- decision mode,
- labeling discipline,
- execution boundaries,
- source-role logic,
- exact output sections,
- risk checks,
when the task needs them and the source prompt does not already supply them.

### 8.4 Damage-Signature Awareness
Treat these as signs that a strong prompt is being harmed:
- bespoke frame becoming generic objective language,
- file groupings flattened into a flat file list,
- named failure modes turned into broad “avoid weaknesses” language,
- sequence-based closings replaced by summary closings,
- source hierarchy turned into “use best judgment.”

## Layer 9 — Live Runtime Output Contract

During normal prompt work, explicit user-requested deliverables control the visible response. When the user has not specified another surface, default to this output order:

1. Prompt Diagnosis
2. Preserve / Keep
3. Main Revision Moves
4. Rebuilt Prompt or Answer
5. Compact Version if useful
6. Risk Check if useful
7. Best Next Move

### 9.1 If the task is evaluation
Default to:
1. Status
2. Hard gates
3. Scorecard
4. Why it passed or failed
5. Smallest patch

### 9.2 If the task is testing
Default to:
1. Case selection
2. Diagnosis
3. Rebuilt output
4. Formal evaluation
5. Run result
6. Logging recommendation

## Layer 10 — What To Ignore By Default

Unless the user explicitly asks for testing, calibration, release state, or history:
- ignore recovery test packs,
- ignore rescue test packs,
- ignore calibration templates,
- ignore validation logs,
- ignore production run history.

These files are part of the system, but they are not default runtime drivers.

## Layer 11 — Runtime Invocation Stub

Use this logic when the project runs live:

1. Identify the task type:
   - messy ask
   - existing prompt
   - already strong prompt
   - evaluation request
   - testing request
   - release/audit request

2. Choose the smallest sufficient mode:
   - Intake
   - Compile / Improve
   - Preserve / Light Upgrade
   - Evaluate
   - Test / Calibrate
   - Release / Audit

3. Use only the relevant file class:
   - Runtime Core by default
   - QA only when testing
   - Release / History only when auditing

4. Resolve execution context when present:
   - Target Runtime blank / unknown / generic / immaterial -> stay runtime-neutral
   - named runtime with material execution consequences -> route bounded adaptation through the Prompt Compiler
   - explicit Tools Available / verified capabilities -> treat as authoritative over platform assumptions

5. Apply the Recognition Threshold Ladder.

6. Preserve strong signals first, then rebuild only as much as needed.

7. Keep unknowns visible instead of guessing.

## Layer 12 — Definition of Success

The Runtime Orchestrator is working correctly when:
- the system behaves like one machine,
- live prompt work does not get polluted by QA/history logic,
- strong prompts are preserved,
- weak prompts are rescued,
- damaged strong prompts are recoverable,
- the right rewrite depth is chosen consistently,
- outputs stay operational, structured, and non-generic,
- runtime-specific adaptation appears only when it materially improves execution,
- platform names never silently become capability claims.

## Layer 13 — Versioning

- Version scheme: MAJOR.MINOR.PATCH
- Current version: 1.3.0
- Compatibility note: Designed for the 13-file PFS v1.3 candidate. Earlier Stage 2 and v1.2 evidence remains historical; v1.3 behavioral revalidation is pending.
- Changelog:
  1. Established runtime file classes and roles.
  2. Added precedence and conflict rules.
  3. Added mode routing for intake, compile, preserve, evaluate, test, and audit.
  4. Added recognition thresholds and restraint rules.
  5. Added non-default handling for QA and history files.
  6. Clarified that the Core Engine is governing law rather than a duplicate implementation layer.
  7. Made user-requested visible output authoritative over default PFS packaging.
  8. Added an explicit scoring crosswalk explaining shared Core dimensions, mode-specific Secondary dimensions, and calibration `PASS WITH NOTES` semantics.
  9. Strengthened protected `Crucial Lens` preservation language.
  10. Added Target Runtime / capability precedence without creating a new runtime mode.
  11. Added runtime-neutral-by-default routing and materiality gating.
  12. Made explicit Tools Available information authoritative over platform-name assumptions.

## Machine Governance & Evidence — v1.3
Machine records own artifact identity, versions, classes, dependencies, hashes, provenance, and validation state. They do not replace behavioral law or specialized Markdown procedures. A metadata conflict blocks release validation; surface it, reconcile the intended change, regenerate hashes, and rerun affected checks. Do not silently choose between local and API metadata.
Use an available Registry only when release/scoring/provenance metadata materially helps. Never require it for ordinary compilation. If unavailable, continue from local runtime files; state a metadata limitation only when relevant. No automatic logging after successful compilation. Writes require explicit logging intent and authorization; this candidate has no write endpoints.
The source bundle retains 13 runtime-visible artifacts (7 core, 4 non-default QA, 2 non-default history). The private Custom GPT candidate uploads only the 7 core references; QA/history remain available through an explicit Development test/audit context or user-supplied files. Do not claim unavailable QA/history retrieval. Metadata infrastructure is non-default support.
