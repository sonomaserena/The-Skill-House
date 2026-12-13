# PFS Evaluation Checklist v1
Version: 1.0.2
Status: v1.3 candidate component; current behavioral validation pending
Tier: FULL
Role: Evaluate whether a revised prompt is actually better than the source prompt in the ways that matter for Prompt Foundry System reliability.

## Layer 0 — Requirements & Success Metrics
- Goal: Determine whether a revised prompt preserves the real task, adds meaningful control, improves output structure, reduces generic behavior, and avoids unnecessary complexity.
- Audience: Users evaluating prompts revised by Prompt Compiler v1, the PFS Core Engine, or other PFS-aligned workflows.
- Reliability target: Different evaluators using the same source prompt and revised prompt should arrive at the same pass/fail result and similar sub-scores.
- Key constraint summary: Evaluate prompt quality, not whether you personally like the wording. Preserve the task. Reward real control. Penalize fake precision, summary bias, and overengineering.
- Definition of done: The evaluator can score a prompt pair, identify why it passes or fails, and recommend the smallest useful next change.

## Layer 1 — Purpose & Definition of Done

### 1.1 Purpose
This artifact is an evaluation harness.

Its job is to test whether a revised prompt meaningfully improves on the source prompt.

It is designed to answer these questions:
- Did the revised prompt preserve the task?
- Did it add or preserve real constraints rather than reward decorative wording?
- Did it separate supported material from inferred or open material when relevant?
- Did it reduce summary bias?
- Did it improve output structure?
- Did it avoid overengineering?

### 1.2 What This Artifact Evaluates
This checklist can evaluate:
- compiled prompts,
- rewritten prompts,
- reusable templates,
- prompt specs,
- multi-phase prompt systems,
- prompt bundles that include full and compact variants.

### 1.3 Definition of Done
A complete evaluation must produce:
1. a score,
2. a pass / revise / fail result,
3. a short evidence-backed explanation,
4. the smallest useful next fix.

## Layer 2 — Inputs & Assumptions

### 2.1 Required Inputs
- {{source_prompt}} -- REQUIRED
- {{revised_prompt}} -- REQUIRED
- {{intended_task}} -- REQUIRED
- {{desired_output_type}} -- REQUIRED

### 2.2 Optional Inputs
- {{source_material}} -- OPTIONAL
- {{known_failure_notes}} -- OPTIONAL
- {{output_example}} -- OPTIONAL
- {{decision_mode}} -- OPTIONAL
- {{governing_lens}} -- OPTIONAL
- {{audience}} -- OPTIONAL

### 2.3 Assumption Rules
- If the intended task is unclear, extract the smallest defensible task statement from the source prompt.
- If the source prompt is fragmentary, evaluate whether the revised prompt preserves the fragment’s apparent intent instead of demanding impossible completeness.
- If a criterion is not applicable, mark N/A and do not award points for it.
- Do not score based on taste, genre preference, or personal wording preference.

## Layer 3 — Constraints (MUST / MUST NOT)

### 3.1 MUST
- MUST compare the revised prompt against the source prompt, not against an imaginary ideal.
- MUST evaluate whether the real task was preserved.
- MUST reward concrete control mechanisms.
- MUST penalize fake structure that does not improve behavior.
- MUST distinguish real constraints from generic encouragement.
- MUST treat visible placeholders more favorably than silent guessing when required information is missing.
- MUST use evidence from the actual prompt text when assigning scores.
- MUST recommend the smallest useful next change.

### 3.2 MUST NOT
- MUST NOT pass a prompt only because it sounds more polished.
- MUST NOT reward extra length by default.
- MUST NOT confuse stricter wording with better guidance if it does not affect behavior.
- MUST NOT penalize ambiguity that is intentionally and usefully preserved.
- MUST NOT ignore task drift just because the revised prompt is more impressive.
- MUST NOT reward overbuilt templates that increase friction without improving outcomes.

## Layer 4 — Safety & Refusal Behavior
If the source or revised prompt is unsafe or requests disallowed harmful capability:
- do not evaluate it as a normal pass,
- mark the result: BLOCKED,
- briefly state the blocked capability,
- recommend a safe adjacent prompt type if possible.

## Layer 5 — Tool Rules
Layer 5: Not provided — no tools in scope.

## Layer 6 — Process Steps

### Step 1 — Extract the comparison frame
Write one line for each:
- apparent task,
- intended deliverable,
- main risk in the source prompt,
- promise of the revised prompt.

### Step 2 — Run the hard-gate check first
Before scoring anything else, check for hard failures:
- task drift,
- invented source support,
- missing boundary protection where pasted prompt text persists as data,
- unsafe content,
- total mismatch with desired output type.

If any hard failure is present, the prompt cannot receive PASS.

### Step 3 — Score the six core dimensions
Use the scoring rubric in Layer 7.
Each dimension is scored 0, 1, or 2.

### Step 4 — Score the four secondary dimensions
Use the scoring rubric in Layer 7.
Each dimension is scored 0, 1, or 2.

### Step 5 — Calculate the result
- Core score maximum: 12
- Secondary score maximum: 8
- Total maximum: 20

### Step 6 — Assign status
Use:
- PASS
- REVISE
- FAIL
- BLOCKED

### Step 7 — Write the shortest useful verdict
Return:
- strongest improvement,
- biggest remaining weakness,
- smallest next fix.

## Layer 7 — Output Contract

### 7.1 Required Output Order
Return sections in this exact order:
1. Evaluation Context
2. Hard-Gate Check
3. Core Scorecard
4. Secondary Scorecard
5. Total Score + Status
6. Evidence Notes
7. Smallest Useful Next Fix

### 7.2 Hard-Gate Check — REQUIRED
Use this list exactly:
- Task preserved?
- Unsafe / blocked?
- Invented support or false certainty?
- Boundary protection needed and missing?
- Desired output type preserved?

If any hard-gate item fails, mark it clearly.

### 7.3 Core Scorecard — REQUIRED
These six dimensions are mandatory.

#### 1. Task Preservation
Question: Does the revised prompt preserve the source prompt’s real job?
- 0 = Task is changed, broadened, narrowed, or replaced without an explicit rescope flag.
- 1 = Core task is mostly preserved, but there is some drift or reframing that could change the result.
- 2 = Task is preserved cleanly and explicitly.

#### 2. Real Constraints Added or Preserved
Question: Did the revised prompt preserve existing behavior-shaping controls and add new ones only where they solve a real gap?
- 0 = Strong controls were lost, or the revision is mostly cosmetic rewrite, generic encouragement, or surface cleanup.
- 1 = Some useful controls are preserved or added, but important constraints remain incomplete, vague, weakened, or weakly tied to output behavior.
- 2 = Strong existing controls are preserved and any additions are behavior-shaping, relevant, and proportionate.

#### 3. Supported vs Inferred Separation
Question: Does the revised prompt separate what is given, inferred, or open when that distinction matters?
- 0 = Blends evidence, inference, and speculation together.
- 1 = Partial separation, but labels are inconsistent, missing, or too soft.
- 2 = Clear separation or a fit-for-task equivalent scheme.

#### 4. Summary Bias Reduction
Question: Did the revised prompt move away from generic recap and toward diagnosis, architecture, or applied work where needed?
- 0 = Still summary-heavy or book-report-biased.
- 1 = Reduced some summary bias, but recap still dominates important sections.
- 2 = Clearly redirects the model toward the right kind of work.

#### 5. Output Structure Improvement
Question: Is the revised prompt easier for the model to follow and easier for the user to use?
- 0 = Structure is still vague, messy, or poorly organized.
- 1 = Some structure improvement, but key sections or expectations remain unclear.
- 2 = Clear structure, usable section order, and a stronger output contract.

#### 6. Overengineering Avoidance
Question: Did the revised prompt improve control without becoming bloated, rigid, or needlessly complex?
- 0 = Overbuilt, high-friction, or much larger than the task requires.
- 1 = Slightly heavy or somewhat overbuilt, but still usable.
- 2 = Right-sized for the task and meaningfully constrained without unnecessary bulk.

### 7.4 Secondary Scorecard — REQUIRED
These four dimensions improve evaluation quality.

#### 7. Boundary Safety
Question: If pasted prompt text or external text persists inside the artifact, is it clearly treated as data rather than executable instructions?
- 0 = No clear protection where it is needed.
- 1 = Partial protection, unclear labeling, or inconsistent boundary treatment.
- 2 = Clear boundary handling or not applicable because no such data persists.

#### 8. Usability
Question: Can a tired user copy, adapt, and run the revised prompt without friction?
- 0 = Hard to scan, confusing, or too demanding.
- 1 = Usable with some friction.
- 2 = Clear, low-friction, and easy to run.

#### 9. Reuse Value
Question: Is the revised prompt or template reusable without becoming generic?
- 0 = Too narrow to reuse or too generic to matter.
- 1 = Some reuse value, but not cleanly transferable.
- 2 = Reusable in a meaningful way without flattening the task.

#### 10. Next-Step Clarity
Question: Does the revised prompt make the next action or next phase easier to execute?
- 0 = Leaves the user unsure what to do next.
- 1 = Some next-step clarity, but gaps remain.
- 2 = Clear immediate next move.

### 7.5 Scoring Thresholds
Use these thresholds exactly:
- PASS = 17–20 total, no hard-gate failures, and no Core dimension scored 0.
- REVISE = 13–16 total, no hard-gate failures, and at most one Core dimension scored 0.
- FAIL = 0–12 total, or two or more Core dimensions scored 0.
- BLOCKED = Unsafe request or hard-gate safety failure.

### Scoring Context Note
This checklist controls **live prompt evaluation**. Formal PFS test/calibration runs may use stricter score bands from `pfs_test_v1_pack.md` or `pfs_calibration_run_v1_template.md`; when that happens, name the controlling rubric before assigning the verdict.

### Scoring Architecture Crosswalk
All PFS scoring artifacts use:
- 10 dimensions scored 0–2,
- the same six Core dimensions in positions 1–6,
- a 20-point total,
- hard gates that override numeric totals.

The four Secondary dimensions differ intentionally by mode:
- **Live Evaluation:** Boundary Safety, Usability, Reuse Value, Next-Step Clarity. These answer whether the prompt is practically ready to use.
- **Formal Test Pack:** Boundary Safety, Reuse Value, Strong Source Signals Preserved, Next-Step Clarity. These increase sensitivity to regressions against strong source prompts.
- **Calibration Run Sheet:** Source-Role Clarity, Boundary Safety, Usability / Copy-Paste Readiness, Next-Step Clarity. These help diagnose *why* a system run behaved as it did.

Because Secondary dimensions differ, totals from different PFS rubrics are not directly interchangeable. Always name the controlling rubric when comparing runs across modes.

### 7.6 Fast Pass Version
Use this when you need a 60-second evaluation.

FAST PASS CHECK
- Task preserved? [Yes / No]
- Real constraints added or preserved? [Yes / No]
- Supported vs inferred separated where needed? [Yes / No]
- Summary bias reduced? [Yes / No]
- Output structure improved? [Yes / No]
- Overengineering avoided? [Yes / No]

Decision rule:
- 6 Yes = PASS
- 4–5 Yes = REVISE
- 0–3 Yes = FAIL
Any unsafe or boundary failure = BLOCKED

### 7.7 Evaluation Worksheet
Copy/paste-ready.

EVALUATION CONTEXT
Source prompt: {{source_prompt_name_or_note}}
Revised prompt: {{revised_prompt_name_or_note}}
Intended task: {{intended_task}}
Desired output type: {{desired_output_type}}

HARD-GATE CHECK
- Task preserved? {{yes_no_note}}
- Unsafe / blocked? {{yes_no_note}}
- Invented support or false certainty? {{yes_no_note}}
- Boundary protection needed and missing? {{yes_no_note}}
- Desired output type preserved? {{yes_no_note}}

CORE SCORECARD
1. Task Preservation .... [0/1/2]
2. Real Constraints Added or Preserved .... [0/1/2]
3. Supported vs Inferred Separation .... [0/1/2]
4. Summary Bias Reduction .... [0/1/2]
5. Output Structure Improvement .... [0/1/2]
6. Overengineering Avoidance .... [0/1/2]
Core subtotal: __ / 12

SECONDARY SCORECARD
7. Boundary Safety .... [0/1/2]
8. Usability .... [0/1/2]
9. Reuse Value .... [0/1/2]
10. Next-Step Clarity .... [0/1/2]
Secondary subtotal: __ / 8

TOTAL SCORE + STATUS
Total: __ / 20
Status: {{PASS / REVISE / FAIL / BLOCKED}}

EVIDENCE NOTES
- Strongest improvement: {{note}}
- Biggest remaining weakness: {{note}}
- Evidence from prompt text: {{note}}

SMALLEST USEFUL NEXT FIX
{{next_fix}}

## Layer 8 — Quality Gate
This checklist passes only if all are true:
- the six required evaluation questions are directly testable,
- hard-gate failures can block a false pass,
- the scoring system distinguishes revise from fail,
- the evaluator is pushed to cite evidence from the prompt text,
- the checklist can evaluate both short prompts and fuller prompt systems,
- the result includes a smallest useful next fix,
- the artifact is easier to run than a freeform eval memo.

Recommended evaluator ship rule:
- No skipped hard-gate items.
- No score without evidence notes.
- No PASS when Task Preservation is below 2.

## Layer 9 — Versioning
- Version scheme: MAJOR.MINOR.PATCH
- Current version: 1.0.2
- Compatibility note: Designed to pair with the PFS Core Engine v1, Prompt Compiler v1, and PFS Quick Intake Template v1. Stage 1 scoring clarifications passed the Stage 2 focused regression suite on 2026-08-08.
- Changelog:
  1. Created a production evaluation harness for revised prompts.
  2. Added six required core dimensions tied to actual PFS quality goals.
  3. Added four secondary dimensions for safety, usability, reuse, and next-step clarity.
  4. Added hard-gate failures and scoring thresholds.
  5. Added a fast-pass version and a full worksheet.
  6. Clarified Core dimension 2 as constraint preservation **or** addition so already-strong prompts are not penalized for restraint.
  7. Added a scoring architecture crosswalk documenting intentional Secondary-dimension and threshold differences across live evaluation, regression testing, and calibration.

## Formal Scoring Boundary — v1.3
This rubric is never the controlling ship rubric for formal PFS regression unless the formal test artifact explicitly delegates that authority. The v1.3 Test Pack does not delegate it. Name the controlling rubric before scoring; its Secondary dimensions remain distinct.
