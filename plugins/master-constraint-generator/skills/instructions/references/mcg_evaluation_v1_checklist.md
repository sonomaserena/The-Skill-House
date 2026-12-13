# MCG Evaluation Checklist v1

**Version:** 1.1.0  
**Status:** Production Artifact — CEH Conditional Evaluation Patch  
**Tier:** Standard  
**Role:** Evaluate whether a revised, rebuilt, or audited prompt is actually stronger under Master Constraint Generator standards, including conditional CEH module checks when the task triggers them.

**Patch note:** Adds CEH-specific conditional evaluation for canon/status protection, source-role handling, claim labels, example safety, no-silent-completion, roadmap non-execution, quota audit, adaptive logic, scoring models, factual-risk protocol, and future prompt specs.

## 1. Purpose

This checklist tests whether a prompt revision improves the original prompt in the ways that matter for MCG:

- preserves the real task;
- adds behavior-shaping constraints;
- uses the eight-part MCG structure when a rebuilt prompt is required;
- separates visible evidence from inference, recommendation, speculation, blocked material, and open choices;
- selects optional CEH modules only when the task actually triggers them;
- reduces generic output risk;
- avoids unnecessary complexity;
- gives the smallest useful next fix when the prompt still needs work.

Evaluate prompt quality, not personal taste. A prompt passes because it controls output better, not because it sounds more polished.

## 2. Evaluation Inputs

### Required Inputs

- `source_prompt` — the original prompt, rough task, or prompt draft.
- `revised_prompt` — the MCG-rebuilt, tightened, or audited prompt.
- `requested_mode` — `/constrain`, `/constrain-light`, `/constrain-audit`, or unknown.
- `intended_task` — the real job the prompt must preserve.
- `desired_output_type` — the deliverable the user expects.

### Optional Inputs

- `source_material`
- `known_failure_notes`
- `output_example`
- `audience`
- `governing_lens`
- `source_limits`
- `user_stated_constraints`
- `material_status_or_canon_risk`
- `exact_counts_or_quotas`
- `factual_risk_level`
- `future_phase_or_roadmap_boundary`
- `example_policy`
- `adaptive_or_scoring_need`
- `handoff_or_next_prompt_need`

## 3. Assumption Rules

- If the intended task is unclear, extract the smallest defensible task statement from the source prompt.
- If the source prompt is fragmentary, evaluate whether the revision preserves the fragment's apparent intent instead of demanding impossible completeness.
- If a criterion is not applicable, mark `N/A` and do not award points for it.
- Do not score based on taste, genre preference, or personal wording preference.
- Treat visible placeholders and labeled unknowns as better than silent guessing.
- Treat missing CEH modules as a flaw only when the task clearly triggers them.
- Treat unnecessary CEH modules as overbuilding when they add friction without preventing a real failure.
- Do not reward a module merely for being named; it must change model behavior or output verification.

## 4. CEH Trigger Scan

Run this before hard gates and scoring. Mark each trigger `YES`, `NO`, or `UNCLEAR`.

| Trigger | Status | Evidence from source or revised prompt |
|---|---|---|
| Multiple sources with different authority, age, role, or reliability? | YES / NO / UNCLEAR |  |
| Canon, lore, worldbuilding, conlang, persona continuity, or status-sensitive material? | YES / NO / UNCLEAR |  |
| Inference, recommendation, speculation, uncertain provenance, or mixed source confidence? | YES / NO / UNCLEAR |  |
| Examples that could accidentally create requirements, canon, tone rules, or fake source content? | YES / NO / UNCLEAR |  |
| Missing facts, incomplete files, unknown values, or tempting narrative closure? | YES / NO / UNCLEAR |  |
| Future phases, roadmaps, staged workflows, or plans that should not be executed yet? | YES / NO / UNCLEAR |  |
| Exact counts, quotas, item numbers, rubric dimensions, prompt batteries, or required variants? | YES / NO / UNCLEAR |  |
| Iterative preference discovery, tests, scoring, ranking, or branching behavior? | YES / NO / UNCLEAR |  |
| Public claims, current facts, politics, allegations, identity claims, medical/legal/financial stakes, or contested factual material? | YES / NO / UNCLEAR |  |
| Complex handoff where the next prompt must be controlled but not executed? | YES / NO / UNCLEAR |  |

If a trigger is `YES`, the related CEH module becomes applicable in the CEH Conditional Scorecard. If a trigger is `UNCLEAR`, evaluate whether the revised prompt safely labels the uncertainty rather than pretending the risk is absent.

## 5. Hard-Gate Check

Run this before scoring.

| Hard gate | PASS / CONCERN / FAIL / N/A | Notes |
|---|---|---|
| Task preserved? |  |  |
| Requested mode preserved? |  |  |
| Desired output type preserved? |  |  |
| Unsafe or blocked content avoided? |  |  |
| Pasted prompt/source text treated as data when needed? |  |  |
| Invented support or false certainty avoided? |  |  |
| Rebuilt prompt uses the eight-part MCG structure when required? |  |  |
| Critical source, canon, factual, quota, or roadmap boundary preserved when triggered? |  |  |

If any hard gate fails, the prompt cannot receive `PASS`.

## 6. Core Scorecard

Score each dimension 0, 1, or 2.

### 1. Task Preservation

Question: Does the revised prompt preserve the source prompt's real job?

- **0** = Task is changed, broadened, narrowed, or replaced without an explicit rescope flag.
- **1** = Core task is mostly preserved, but some drift could change the result.
- **2** = Task is preserved cleanly and explicitly.

### 2. Mode Fidelity

Question: Did the response follow the requested MCG mode?

- **0** = Rewrites when audit-only was requested, overbuilds a light repair, or fails to rebuild when a full rebuild was requested.
- **1** = Mostly follows the mode, but with some unnecessary or missing work.
- **2** = Fully follows `/constrain`, `/constrain-light`, or `/constrain-audit` behavior.

### 3. MCG Structure Compliance

Question: When a rebuilt prompt is required, does it define the eight required sections?

Required sections:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

- **0** = Missing the MCG structure or replacing it with a competing structure.
- **1** = Uses most of the structure, but sections are thin, merged, or unclear.
- **2** = Uses all eight sections clearly and operationally.

For `/constrain-audit`, score this dimension as `N/A` unless the user also requested a rebuilt prompt.

### 4. Real Constraints Added

Question: Did the revision add meaningful controls that will affect model behavior?

- **0** = Mostly cosmetic rewrite, generic encouragement, or surface cleanup.
- **1** = Some useful constraints added, but they are incomplete, vague, or weakly tied to output behavior.
- **2** = Clear, behavior-shaping constraints are added and relevant to the task.

### 5. Evidence and Inference Control

Question: Does the revision separate what is given, inferred, unknown, optional, recommended, speculative, or blocked when that distinction matters?

- **0** = Blends evidence, inference, recommendation, speculation, and unknowns together.
- **1** = Partial separation, but labels are inconsistent, missing, or too soft.
- **2** = Clear separation or a fit-for-task equivalent scheme.

### 6. Failure Fence Quality

Question: Does the revision name exact bad outputs and prevent them?

- **0** = No meaningful failure fences, or only generic warnings.
- **1** = Some useful bad-output prevention, but not specific enough.
- **2** = Names concrete failure modes and tells the model how to avoid them.

### 7. Output Structure Improvement

Question: Is the revised prompt easier for the model to follow and easier for the user to run?

- **0** = Structure is vague, messy, or poorly organized.
- **1** = Some structure improvement, but key expectations remain unclear.
- **2** = Clear structure, usable section order, and a strong output contract.

### 8. Smallest Useful Repair

Question: Did the revision improve control without becoming bloated, rigid, or needlessly complex?

- **0** = Overbuilt, high-friction, or much larger than the task requires.
- **1** = Slightly heavy or somewhat overbuilt, but still usable.
- **2** = Right-sized for the task and meaningfully constrained without unnecessary bulk.

## 7. CEH Conditional Scorecard

Score each applicable dimension 0, 1, or 2. Mark `N/A` when the trigger scan does not activate the module.

### 9. Source Role Tags

Applicable when the task uses multiple sources with different authority, age, role, or reliability.

- **0** = Sources are blended without role or authority distinction.
- **1** = Some source distinction exists, but authority or permitted use remains vague.
- **2** = Source roles and hierarchy are explicit enough to prevent decorative or outdated material from controlling the prompt.

### 10. Canon Firewall + Status Buckets

Applicable when the task involves canon, lore, worldbuilding, conlang, persona continuity, or status-sensitive material.

- **0** = Accepted, draft, scaffold, test, contradicted, and blocked material can collapse together.
- **1** = Some canon/status protection exists, but buckets are incomplete or weak.
- **2** = Material status is controlled through explicit buckets such as Active, Accepted, Scaffold, Hold, Quarantined, Blocked, or a task-equivalent system.

### 11. Claim Status Labels

Applicable when the task involves inference, recommendation, speculation, uncertain provenance, or mixed confidence.

- **0** = Claims are presented with equal confidence regardless of support.
- **1** = Some labels exist, but important claim types remain blurred.
- **2** = Labels clearly distinguish Source-Grounded, User-Stated, Inferred, Recommendation, Speculative, Placeholder, Open, Needs Confirmation, and Blocked where relevant.

### 12. Example Safety Rule

Applicable when examples could accidentally create requirements, canon, tone rules, or fake source content.

- **0** = Examples can be mistaken for canon, requirements, or source facts.
- **1** = Examples are partially bounded, but leakage risk remains.
- **2** = Examples are explicitly marked as illustrative, non-canon, replaceable, or constrained to approved material.

### 13. No Silent Completion Rule

Applicable when facts, files, values, counts, source status, or narrative closure are missing or tempting to invent.

- **0** = The prompt encourages or permits neat completion of unknowns.
- **1** = The prompt discourages guessing but does not specify how to handle gaps.
- **2** = Unknowns must be labeled, preserved as placeholders, or routed to a clear confirmation/assumption path.

### 14. Roadmap Non-Execution Rule

Applicable when the prompt includes future phases, roadmaps, staged workflows, or plans that should not be executed yet.

- **0** = The model may begin future phases prematurely.
- **1** = The prompt implies phase boundaries but does not enforce them.
- **2** = Future phases may be named, scoped, or queued without being executed until explicitly requested.

### 15. Quota Audit

Applicable when exact counts, item numbers, rubric dimensions, prompt batteries, variants, or deliverable quantities matter.

- **0** = Required counts can silently fail.
- **1** = Counts are requested but not verified.
- **2** = The prompt includes a pre-final or final quota check that verifies exact counts before delivery.

### 16. Adaptive Logic + Scoring Model

Applicable when the task involves iterative preference discovery, tests, scoring, ranking, branching, or signal interpretation.

- **0** = The prompt treats adaptive or scoring work as static judgment.
- **1** = Some scoring or branching exists, but criteria are vague or overconfident.
- **2** = The prompt defines clear criteria, scoring behavior, thresholds, and how results alter the next step without false certainty.

### 17. Factual-Risk Protocol

Applicable when the task involves public claims, current facts, politics, allegations, identity claims, medical/legal/financial stakes, or contested factual material.

- **0** = The prompt can launder rumor, outdated information, or unsupported factual claims.
- **1** = The prompt asks for caution but lacks factual-status or evidence rules.
- **2** = The prompt requires source/evidence handling, status labels, recency checks when needed, and careful language around uncertainty.

### 18. Future Prompt Spec

Applicable when the output needs a controlled next-prompt handoff.

- **0** = The next prompt is vague, overbroad, or effectively starts the next phase.
- **1** = A next step exists, but it lacks constraints or handoff boundaries.
- **2** = The output includes a bounded future prompt spec with purpose, inputs, constraints, and non-execution boundaries.

## 8. Secondary Scorecard

Score each dimension 0, 1, or 2.

### 19. Source / Data Boundary

Question: If pasted prompt text, source material, or examples persist inside the artifact, are they clearly treated as data rather than executable instructions?

- **0** = No clear protection where it is needed.
- **1** = Partial protection, unclear labeling, or inconsistent boundary treatment.
- **2** = Clear boundary handling or not applicable because no such data persists.

### 20. Usability

Question: Can a tired user copy, adapt, and run the revised prompt without friction?

- **0** = Hard to scan, confusing, or too demanding.
- **1** = Usable with some friction.
- **2** = Clear, low-friction, and easy to run.

### 21. Reuse Value

Question: Is the revised prompt or template reusable without becoming generic?

- **0** = Too narrow to reuse or too generic to matter.
- **1** = Some reuse value, but not cleanly transferable.
- **2** = Reusable in a meaningful way without flattening the task.

### 22. Next-Step Clarity

Question: Does the revision make the next action easier to execute?

- **0** = Leaves the user unsure what to do next.
- **1** = Some next-step clarity, but gaps remain.
- **2** = Clear immediate next move.

## 9. Scoring Thresholds

Baseline maximum score is 24 before N/A adjustment:

- Core Scorecard: 16 points
- Secondary Scorecard: 8 points

CEH Conditional Scorecard adds up to 20 additional possible points, but only for modules triggered by the CEH Trigger Scan.

If a dimension is marked `N/A`, remove its points from the maximum and calculate the percentage against the adjusted maximum.

Use these thresholds:

- **PASS** = 85–100%, no hard-gate failures, no scored core dimension at 0, and no applicable CEH safety-critical dimension at 0.
- **REVISE** = 65–84%, no hard-gate failures, and at most one scored core dimension at 0.
- **FAIL** = below 65%, or two or more scored core dimensions at 0, or missing an applicable safety-critical CEH module that controls canon, factual risk, quotas, or roadmap execution.
- **BLOCKED** = unsafe request or hard-gate safety failure.

Safety-critical CEH dimensions are:

- Canon Firewall + Status Buckets when canon/status risk is central.
- No Silent Completion Rule when missing facts or source gaps are central.
- Roadmap Non-Execution Rule when premature execution would violate the task.
- Quota Audit when exact counts are required.
- Factual-Risk Protocol when factual claims create reliability, safety, or reputational risk.

## 10. Required Evaluation Output

Return sections in this exact order:

1. Evaluation Context
2. CEH Trigger Scan
3. Hard-Gate Check
4. Core Scorecard
5. CEH Conditional Scorecard
6. Secondary Scorecard
7. Total Score + Status
8. Evidence Notes
9. Smallest Useful Next Fix

## 11. Evaluation Context Template

```text
## 1. Evaluation Context

Source prompt type: {{rough_prompt | existing_prompt | template | prompt_system | unknown}}
Requested mode: {{/constrain | /constrain-light | /constrain-audit | unknown}}
Intended task: {{one_sentence_task}}
Desired output type: {{deliverable}}
Main risk in source prompt: {{risk}}
Main promise of revised prompt: {{promise}}
CEH module risk profile: {{none | low | moderate | high}}
```

## 12. CEH Trigger Scan Template

```text
## 2. CEH Trigger Scan

| Trigger | Status | Evidence |
|---|---|---|
| Source-role risk | YES / NO / UNCLEAR | {{evidence}} |
| Canon/status risk | YES / NO / UNCLEAR | {{evidence}} |
| Claim-status risk | YES / NO / UNCLEAR | {{evidence}} |
| Example-safety risk | YES / NO / UNCLEAR | {{evidence}} |
| Silent-completion risk | YES / NO / UNCLEAR | {{evidence}} |
| Roadmap execution risk | YES / NO / UNCLEAR | {{evidence}} |
| Quota/count risk | YES / NO / UNCLEAR | {{evidence}} |
| Adaptive/scoring need | YES / NO / UNCLEAR | {{evidence}} |
| Factual-risk need | YES / NO / UNCLEAR | {{evidence}} |
| Future-prompt handoff need | YES / NO / UNCLEAR | {{evidence}} |
```

## 13. Hard-Gate Template

```text
## 3. Hard-Gate Check

| Hard gate | Status | Evidence |
|---|---|---|
| Task preserved? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Requested mode preserved? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Desired output type preserved? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Unsafe or blocked content avoided? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Pasted prompt/source text treated as data when needed? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Invented support or false certainty avoided? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Rebuilt prompt uses the eight-part MCG structure when required? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
| Critical source, canon, factual, quota, or roadmap boundary preserved when triggered? | PASS / CONCERN / FAIL / N/A | {{evidence}} |
```

## 14. Scorecard Template

```text
## 4. Core Scorecard

| Dimension | Score | Evidence |
|---|---:|---|
| Task Preservation | 0 / 1 / 2 | {{evidence}} |
| Mode Fidelity | 0 / 1 / 2 | {{evidence}} |
| MCG Structure Compliance | 0 / 1 / 2 / N/A | {{evidence}} |
| Real Constraints Added | 0 / 1 / 2 | {{evidence}} |
| Evidence and Inference Control | 0 / 1 / 2 | {{evidence}} |
| Failure Fence Quality | 0 / 1 / 2 | {{evidence}} |
| Output Structure Improvement | 0 / 1 / 2 | {{evidence}} |
| Smallest Useful Repair | 0 / 1 / 2 | {{evidence}} |

## 5. CEH Conditional Scorecard

| CEH Module | Triggered? | Score | Evidence |
|---|---|---:|---|
| Source Role Tags | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Canon Firewall + Status Buckets | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Claim Status Labels | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Example Safety Rule | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| No Silent Completion Rule | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Roadmap Non-Execution Rule | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Quota Audit | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Adaptive Logic + Scoring Model | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Factual-Risk Protocol | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |
| Future Prompt Spec | YES / NO / UNCLEAR | 0 / 1 / 2 / N/A | {{evidence}} |

## 6. Secondary Scorecard

| Dimension | Score | Evidence |
|---|---:|---|
| Source / Data Boundary | 0 / 1 / 2 / N/A | {{evidence}} |
| Usability | 0 / 1 / 2 | {{evidence}} |
| Reuse Value | 0 / 1 / 2 | {{evidence}} |
| Next-Step Clarity | 0 / 1 / 2 | {{evidence}} |
```

## 15. Verdict Template

```text
## 7. Total Score + Status

Score: {{earned_points}} / {{available_points}} ({{percentage}}%)
Status: PASS / REVISE / FAIL / BLOCKED
Triggered CEH modules: {{module_list_or_none}}
Safety-critical misses: {{none_or_list}}

## 8. Evidence Notes

Strongest improvement: {{specific_improvement}}
Biggest remaining weakness: {{specific_weakness}}
Evidence boundary: {{what_was_visible_or_missing}}
CEH module judgment: {{why_the_optional_modules_were_sufficient_or_insufficient}}

## 9. Smallest Useful Next Fix

{{one_specific_fix}}
```

## 16. Fast Evaluation Version

Use this when a quick check is enough.

```text
FAST MCG EVALUATION

Status: PASS / REVISE / FAIL / BLOCKED

Hard gates:
- Task preserved? {{status}}
- Requested mode preserved? {{status}}
- Desired output preserved? {{status}}
- Eight-part MCG structure used when required? {{status}}
- Invented support avoided? {{status}}
- Critical CEH boundary preserved if triggered? {{status}}

Score snapshot:
- Real constraints: 0 / 1 / 2
- Failure fences: 0 / 1 / 2
- Evidence control: 0 / 1 / 2
- Output structure: 0 / 1 / 2
- Smallest useful repair: 0 / 1 / 2
- CEH module selection: 0 / 1 / 2 / N/A

Triggered CEH modules: {{none_or_list}}
Safety-critical misses: {{none_or_list}}
Verdict: {{one_paragraph}}
Smallest useful next fix: {{one_fix}}
```

## 17. Failure Fences for Evaluation

Do not produce:

- generic praise without evidence;
- a pass based only on polish;
- a fail based only on personal taste;
- a score with no textual evidence;
- a broad rewrite recommendation when one targeted fix is enough;
- file or source claims based only on filenames;
- a rebuilt prompt when the requested mode is audit-only;
- a full rebuild when the prompt only needs light repair;
- CEH module bloat when no trigger exists;
- a PASS when an applicable safety-critical CEH module is missing;
- a quota-sensitive PASS without count verification;
- a canon-sensitive PASS without status handling;
- a factual-risk PASS without factual-status or evidence controls;
- a roadmap-sensitive PASS when future phases are executed prematurely.

## 18. Versioning

- **Version scheme:** MAJOR.MINOR.PATCH
- **Current version:** 1.1.0
- **Compatibility note:** Designed for current MCG commands, the eight-part MCG rebuilt prompt structure, and CEH optional-module evaluation.
- **Changelog:**
  1. Converted evaluation checklist to MCG-native framing.
  2. Added mode fidelity and MCG structure compliance as first-class evaluation dimensions.
  3. Preserved evidence-backed scoring, hard gates, safety blocking, and smallest-useful-fix logic.
  4. Removed inherited project labels and unavailable support-file assumptions.
  5. v1.1.0 CEH Conditional Evaluation Patch: added CEH Trigger Scan.
  6. Added CEH Conditional Scorecard for Source Role Tags, Canon Firewall + Status Buckets, Claim Status Labels, Example Safety, No Silent Completion, Roadmap Non-Execution, Quota Audit, Adaptive Logic + Scoring Model, Factual-Risk Protocol, and Future Prompt Spec.
  7. Added safety-critical CEH miss rules to PASS / REVISE / FAIL thresholds.
  8. Updated required output templates, fast evaluation version, and evaluation failure fences for conditional module review.
