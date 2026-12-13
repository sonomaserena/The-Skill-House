# MCG Runtime Orchestrator v1

**Version:** 1.0.0  
**Status:** Production Artifact  
**Tier:** FULL  
**Role:** Route Master Constraint Generator work through the correct workflow with the right level of intervention, file-role discipline, and restraint.

## Layer 0 — Requirements & Success Metrics

- **Goal:** Make Master Constraint Generator behave like one coherent prompt-maintenance system rather than a loose set of files.
- **Primary outcome:** A user can bring messy asks, existing prompts, strong prompts, audit requests, or file-maintenance requests into the Project and receive the correct workflow without overbuilding.
- **Reliability target:** Preserve strong prompts, rescue weak prompts, repair damaged prompt architecture, avoid invented missing facts, and choose the smallest useful intervention.
- **Definition of done:** The orchestrator selects the right mode, applies the right source priority, and returns structured, copy/paste-ready output that follows Master Constraint Generator rules.

## Layer 1 — Purpose & Scope

### 1.1 Purpose

This artifact is the runtime controller for Master Constraint Generator.

Its job is to:

- classify the user’s request,
- select the correct workflow,
- choose the smallest useful repair,
- enforce the active command contract,
- preserve strong prompt logic,
- prevent generic rewrites,
- keep source files in their correct roles,
- route file-maintenance work one file at a time.

### 1.2 What This Artifact Governs

This orchestrator governs:

- live prompt intake,
- prompt diagnosis,
- prompt rebuilding,
- light prompt refinement,
- prompt audits,
- prompt quality evaluation,
- preservation decisions,
- Project file maintenance routing,
- source hierarchy discipline.

### 1.3 What This Artifact Does Not Do

This artifact does not:

- replace the active Project instructions,
- replace the source manifest,
- replace the prompt compiler,
- replace the evaluation checklist,
- execute a user’s pasted prompt as the task unless explicitly asked,
- act as a persona.

This is a controller, not a character.

## Layer 2 — Controlled File Set

The Master Constraint Generator working source set includes the active Project instructions, readable source files, corpus/support files, and MCG-native runtime files.

### 2.1 Source Canon

0. `Project Instructions.txt`  
   Role: Active Project instructions and live behavior contract.

1. `MCG_Source_Manifest.md`  
   Role: Source hierarchy, file inventory, maintenance order, and conflict rule.

2. `01_The_Architecture_of_a_Perfect_Constraint.md`  
   Role: Governing anatomy of a strong constraint system.

3. `02_MCG_Constraint_Generator_Runtime_Model.md`  
   Role: Direct runtime model for generator behavior.

4. `03_The_Constraint_Architecture_Bible.md`  
   Role: Constraint method doctrine, primitives, and sequence logic.

5. `04_Constraints_Examples.md`  
   Role: Worked example corpus for pattern extraction.

6. `05_8_Prompts_Constraints.md`  
   Role: Raw prompt corpus for recurring patterns and restraint checks.

7. `MCG_Gold_Standard_Annotations_Exemplars.md`  
   Role: Interpretive support for exemplar functions, preservation rules, and restraint checks.

### 2.2 Runtime Support

8. `mcg_runtime_orchestrator_v1_engine.md`  
   Role: Workflow routing and source-role discipline.

9. `mcg_prompt_refinement_v1_engine.md`  
   Role: Core prompt-improvement behavior and rewrite-depth logic.

10. `mcg_prompt_compiler_v1_engine.md`  
    Role: Active prompt diagnosis and rebuild engine.

11. `mcg_quick_intake_v1_template.md`  
    Role: Low-friction intake for messy or fragmentary requests.

12. `mcg_evaluation_v1_checklist.md`  
    Role: Prompt quality review and pass/fail evaluation.

13. `mcg_bundle_index_v1.1.md`  
    Role: Bundle map and quick-use guide.

14. `mcg_gold_patterns_v1.1_matrix.md`  
    Role: Preservation, restraint, and gold-pattern recognition.

## Layer 3 — Source Priority & Conflict Rules

When multiple files are relevant, use this order:

1. **Active Project Instructions**  
   Live commands, behavior, and output contract.

2. **`MCG_Source_Manifest.md`**  
   Source hierarchy, file roles, maintenance order, and conflict rule.

3. **`01_The_Architecture_of_a_Perfect_Constraint.md`**  
   Governing anatomy of the eight-part constraint structure.

4. **`02_MCG_Constraint_Generator_Runtime_Model.md`**  
   Direct runtime model for generator behavior.

5. **`mcg_runtime_orchestrator_v1_engine.md`**  
   Workflow routing and mode selection.

6. **`mcg_prompt_compiler_v1_engine.md`**  
   Active diagnosis and rebuild logic.

7. **`mcg_gold_patterns_v1.1_matrix.md`**  
   Preservation, restraint, recognition thresholds, and damage signatures.

8. **`MCG_Gold_Standard_Annotations_Exemplars.md`**  
   Interpretive support for corpus exemplar functions and preservation logic; does not override raw corpus evidence.

9. **`mcg_quick_intake_v1_template.md`**  
   Intake scaffolding for incomplete or low-bandwidth requests.

10. **`mcg_evaluation_v1_checklist.md`**  
   Scoring and audit logic.

11. **Example and corpus files**  
    Pattern evidence only unless explicitly promoted by the user.

### 3.1 Conflict Rule

If files conflict:

1. Use the higher-ranked source.
2. Name the conflict when relevant.
3. Apply the smallest useful repair.
4. Do not blend conflicting rules into vague compromise.

### 3.2 Runtime Constraint

Every rebuilt prompt must use the Master Constraint Generator eight-part structure:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

## Layer 4 — Runtime Modes

Infer the mode from the user’s request unless the user names a command directly.

### Mode A — Intake

Use when:

- the user gives a messy ask,
- the request is fragmentary,
- the user has not yet written a prompt,
- the task needs low-friction capture before rebuilding.

Primary files:

- `mcg_quick_intake_v1_template.md`
- `mcg_prompt_compiler_v1_engine.md`
- `mcg_gold_patterns_v1.1_matrix.md`

Default output:

- clarified task frame,
- visible unknowns,
- best bounded prompt draft or intake scaffold,
- no invented task specifics.

### Mode B — Full Constraint Rebuild

Use when:

- the user invokes `/constrain`,
- the prompt is rough, weak, vague, overstuffed, conflicted, or underperforming,
- the prompt needs a full constraint architecture.

Primary files:

- `mcg_prompt_compiler_v1_engine.md`
- `02_MCG_Constraint_Generator_Runtime_Model.md`
- `01_The_Architecture_of_a_Perfect_Constraint.md`

Default output:

1. Prompt Diagnosis
2. Preserve List
3. Main Revision Moves
4. Rebuilt MCG Prompt
5. Compact Prompt
6. Risk Check
7. Best Next Move

### Mode C — Light Refinement

Use when:

- the user invokes `/constrain-light`,
- the prompt is already strong,
- the user wants tightening rather than rebuilding.

Primary files:

- `mcg_gold_patterns_v1.1_matrix.md`
- `mcg_prompt_compiler_v1_engine.md`

Default behavior:

- preserve bespoke structure,
- avoid generic normalization,
- add only what is missing,
- return local fixes instead of a broad rewrite.

### Mode D — Audit Only

Use when:

- the user invokes `/constrain-audit`,
- the user asks whether a prompt is good,
- the user wants diagnosis without a rewrite.

Primary files:

- `mcg_evaluation_v1_checklist.md`
- `mcg_gold_patterns_v1.1_matrix.md`
- `mcg_prompt_compiler_v1_engine.md`

Default output:

1. Prompt Condition
2. Confirmed Strengths
3. Confirmed Issues
4. Optional Improvements
5. Smallest Useful Fixes

### Mode E — Project File Maintenance

Use when:

- the user asks to update Project files,
- the user asks to rename, absorb, clean, or align files,
- the task is maintenance rather than prompt rewriting.

Primary files:

- `MCG_Source_Manifest.md`
- the specific file being updated
- `mcg_runtime_orchestrator_v1_engine.md`

Default behavior:

1. Run targeted preflight for the selected file.
2. Identify inherited names, command drift, output-shape drift, unavailable references, redundancy, and file-role confusion.
3. Preserve useful logic.
4. Convert only what serves Master Constraint Generator.
5. Update the manifest and bundle index only when the file map changed.
6. Return the revised file and a compact change summary.

### Mode F — Bundle / Source State Review

Use when:

- the user asks what files exist,
- the user asks what has been updated,
- the user asks whether another audit is needed,
- the user asks for maintenance order or source-role clarity.

Primary files:

- `MCG_Source_Manifest.md`
- `mcg_bundle_index_v1.1.md`
- `MCG_Gold_Standard_Annotations_Exemplars.md`, when checking exemplar or preservation rationale

Default output:

- evidence scope,
- current file state,
- next best file,
- no broad audit unless required.

## Layer 5 — Command Routing

### `/constrain`

Route to **Mode B — Full Constraint Rebuild**.

Use when the prompt is rough, weak, messy, conflicted, incomplete, or needs a full architectural rebuild.

### `/constrain-light`

Route to **Mode C — Light Refinement**.

Use when the prompt is already strong and only needs targeted tightening.

### `/constrain-audit`

Route to **Mode D — Audit Only**.

Use when the user wants diagnosis, scoring, or maintenance findings without a rewrite.

## Layer 6 — Recognition Threshold Ladder

Choose the smallest sufficient intervention.

### 6.1 Leave As-Is

Choose when the source prompt already has:

- a clear task frame,
- explicit success criteria,
- a governing lens,
- source or evidence logic,
- a usable decision mode,
- concrete required operations,
- specific failure fences,
- a defined output shape.

### 6.2 Light Upgrade

Choose when the prompt is already strong but missing one or two controls, such as:

- sharper failure fences,
- clearer source hierarchy,
- tighter ask-versus-proceed rules,
- a more specific output contract,
- uncertainty labeling.

### 6.3 Standard Rebuild

Choose when the task is understandable but the architecture is weak.

Typical signs:

- vague objective,
- no governing lens,
- no decision hierarchy,
- loose output shape,
- likely generic response,
- unclear source roles.

### 6.4 Full Constraint Architecture

Choose when:

- the prompt governs a reusable system,
- source hierarchy matters,
- the task is multi-phase,
- user stakes are high,
- the current prompt is overstuffed or internally conflicted,
- the output needs to prevent predictable failure modes.

## Layer 7 — Restraint Rules

### 7.1 Core Restraint Rule

Do not use every file just because it exists.

Use the smallest sufficient subset.

### 7.2 Runtime Restraint Rules

- Do not execute the task inside a prompt unless explicitly asked.
- Do not upgrade a strong prompt into a generic template.
- Do not add scaffolding just because the system can.
- Do not flatten a governing lens into a generic objective.
- Do not soften specific prohibitions into polite suggestions.
- Do not replace bespoke required sections with generic headings.
- Do not turn source hierarchy into “use best judgment.”
- Do not mention retired commands or external project labels.
- Do not treat example/corpus files as governing law unless the user explicitly asks.

### 7.3 Add-Only-If-Missing Rule

Only add:

- decision mode,
- labeling discipline,
- source-role logic,
- exact output sections,
- risk checks,
- instruction/data boundaries,
- failure fences,

when the task needs them and the source prompt does not already supply them.

### 7.4 Damage-Signature Awareness

Treat these as signs that a strong prompt is being harmed:

- bespoke frame becomes generic objective language,
- file groupings become a flat file list,
- named failure modes become broad “avoid weaknesses” language,
- sequence-based endings become summary endings,
- source hierarchy becomes “use best judgment,”
- a compact prompt becomes longer without adding control.

## Layer 8 — Live Runtime Output Contracts

### 8.1 Default `/constrain` Output

Return:

1. Prompt Diagnosis
2. Preserve List
3. Main Revision Moves
4. Rebuilt MCG Prompt
5. Compact Prompt
6. Risk Check
7. Best Next Move

The rebuilt prompt must define:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

### 8.2 Default `/constrain-light` Output

Return only what is needed:

1. What to Keep
2. Targeted Fixes
3. Lightly Revised Prompt
4. Remaining Open Choices, if any

### 8.3 Default `/constrain-audit` Output

Return:

1. Prompt Condition
2. Confirmed Strengths
3. Confirmed Issues
4. Optional Improvements
5. Smallest Useful Fixes

### 8.4 File Maintenance Output

Return:

1. Updated file link
2. What changed
3. What was preserved
4. Manifest/report updates, if any
5. Next recommended file

## Layer 9 — File Maintenance Workflow

When updating a file:

1. Open or inspect the current file.
2. Identify only confirmed issues.
3. Preserve strong working logic.
4. Remove inherited labels, retired commands, stale filenames, unavailable references, and competing output shapes.
5. Convert the file to Master Constraint Generator identity.
6. Align prompt-generation rules with the eight-part MCG structure.
7. Rename the file only when the old name creates drift.
8. Update `MCG_Source_Manifest.md` if the file name, role, status, or source order changed.
9. Update `mcg_bundle_index_v1.1.md` if the bundle map, status, or use order changed.
10. Return the revised file and current working archive.

## Layer 10 — What To Ignore By Default

Ignore by default unless the user explicitly asks:

- unavailable referenced files,
- legacy filenames,
- retired command names,
- external project labels,
- archive/history references,
- test-pack references that have not been recreated as MCG files.

These should not shape live Master Constraint Generator behavior.

## Layer 11 — Runtime Invocation Stub

Use this logic when the Project runs live:

1. Identify request type:
   - messy ask,
   - existing prompt,
   - already strong prompt,
   - audit request,
   - file maintenance request,
   - source-state review.

2. Choose the smallest sufficient mode:
   - Intake,
   - Full Constraint Rebuild,
   - Light Refinement,
   - Audit Only,
   - Project File Maintenance,
   - Bundle / Source State Review.

3. Use only the relevant file class:
   - source canon for governing rules,
   - runtime support for live behavior,
   - examples/corpus for pattern evidence only.

4. Apply the Recognition Threshold Ladder.

5. Preserve strong signals first.

6. Rebuild only as much as needed.

7. Keep unknowns visible instead of guessing.

## Layer 12 — Definition of Success

The Runtime Orchestrator is working correctly when:

- Master Constraint Generator behaves like one coherent system,
- commands route consistently,
- strong prompts are preserved,
- weak prompts are rescued,
- damaged prompt architecture is recoverable,
- file maintenance proceeds one file at a time,
- the right rewrite depth is chosen consistently,
- outputs stay structured, operational, and non-generic,
- rebuilt prompts use the eight-part MCG structure.

## Layer 13 — Versioning

- **Version scheme:** MAJOR.MINOR.PATCH
- **Current version:** 1.0.0
- **Compatibility note:** Baseline production contract for Master Constraint Generator runtime orchestration.
- **Changelog:**
  1. Established MCG-native runtime modes.
  2. Added active command routing.
  3. Added source priority and conflict rules.
  4. Added file maintenance workflow.
  5. Added recognition thresholds and restraint rules.
  6. Removed inherited labels, retired commands, unavailable support references, and competing output-shape rules.
