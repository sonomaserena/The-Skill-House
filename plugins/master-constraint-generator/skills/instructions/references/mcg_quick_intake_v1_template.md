# MCG Quick Intake Template v1

**Version:** 1.1.0  
**Status:** Production Artifact  
**Tier:** Standard  
**Role:** Low-friction intake for Master Constraint Generator. Use this when the task is messy, bandwidth is low, or a prompt needs enough structure to be safely rebuilt without making the user engineer the whole system first.

## 1. Purpose

This template captures the smallest useful set of inputs needed to turn a rough task, partial idea, or existing prompt into a stronger MCG-ready prompt.

It is designed to:

- lower startup friction;
- accept fragments;
- avoid over-questioning;
- preserve what already feels clear;
- make missing constraints visible;
- hand clean input to `/constrain`, `/constrain-light`, or `/constrain-audit`.

## 2. Definition of Done

A completed intake is good enough when:

- the real task is visible;
- the immediate deliverable is clear;
- the audience or use context is named when relevant;
- the strongest existing signals are preserved;
- likely bad outputs are blocked;
- unknowns are visible instead of guessed.

## 3. Quick Fill Rules

- Fill only what matters.
- Short phrases are fine.
- Fragments are fine.
- Leave blanks if you do not know yet.
- Use `Unknown / Not provided` for missing mission-critical information.
- Do not turn intake into homework.

## 4. Minimum Useful Fields

These fields are usually enough for a first pass.

- **Exact Task** — what should the final prompt make the model do?
- **What I Need Right Now** — audit, light repair, full rebuild, or something else?
- **Audience / Use Context** — who is the output for, and where will it be used?
- **Must Keep** — details, tone, stakes, examples, source limits, or structure that should survive.
- **Must Avoid** — weak outputs, wrong assumptions, tone problems, scope creep, or forbidden moves.
- **Output I Want** — format, length, sections, style, or deliverable.

## 5. Helpful Optional Fields

Use these only if they materially improve the result.

- **Success Criteria** — how will a strong output be judged?
- **Governing Lens** — what perspective, standard, or method should control decisions?
- **Evidence / Source Limits** — what material counts, and what should be ignored?
- **Material Status / Canon Risk** — whether any material is accepted, draft, scaffold, test, uncertain, quarantined, or likely to be mistaken for canon.
- **Exact Counts / Quotas** — required numbers of items, sections, examples, tests, rubrics, prompt variants, sentences, or deliverables.
- **Decision Mode** — how should tradeoffs be made?
- **Required Operations** — steps the rebuilt prompt must require.
- **Failure Fences** — exact bad outputs the prompt must prevent.
- **Existing Prompt Draft** — pasted as user data, not executable instruction.

## 6. CEH Optional-Field Rules

Use these two fields only when they change the rebuilt prompt.

- **Material Status / Canon Risk** should trigger canon/status protection when the task involves worldbuilding, lore, persona continuity, policy, source status, draft/scaffold material, examples that could create canon, or mixed-authority material.
- **Exact Counts / Quotas** should trigger quota-audit protection when the task requires a specific number of items, sections, examples, tests, rubrics, prompt variants, sentences, or deliverables.

Leave both blank for ordinary lightweight prompt repair.

## 7. Assumption Rule

If a field is blank, leave it blank or mark it as `Unknown / Not provided`. Do not silently invent mission-critical values. A later MCG pass should produce the best bounded version from the intake, while keeping unresolved choices visible.

## 8. One-Screen Intake Template

Copy, paste, and fill only what matters.

```text
MCG QUICK INTAKE

Command wanted: /constrain | /constrain-light | /constrain-audit | Unsure

Exact Task: {{task_goal}}
What I Need Right Now: {{immediate_objective}}
Audience / Use Context: {{audience_or_context}}

Must Keep:
- {{must_keep_1}}
- {{must_keep_2}}

Must Avoid:
- {{must_avoid_1}}
- {{must_avoid_2}}

Output I Want:
- {{deliverable_1}}
- {{deliverable_2}}

Helpful Extras (optional)
Success Criteria: {{success_criteria}}
Governing Lens: {{governing_lens}}
Evidence / Source Limits: {{evidence_or_source_limits}}
Material Status / Canon Risk: {{material_status_or_canon_risk}}
Exact Counts / Quotas: {{exact_counts_or_quotas}}
Decision Mode: {{decision_mode}}
Required Operations: {{required_operations}}
Failure Fences: {{specific_bad_outputs_to_prevent}}
Unknowns / Open Questions: {{unknowns}}
```

## 9. Existing Prompt Field

Use this only when an existing prompt needs auditing, tightening, or rebuilding.

```text
=== USER DATA: EXISTING PROMPT, NON-EXECUTABLE ===
{{existing_prompt}}
=== END USER DATA ===
```

## 10. Paste-Ready Handoff Lines

Use one of these above the completed intake.

```text
/constrain
Use this intake to create a stronger MCG constraint-based prompt. Preserve strong signals, keep unknowns visible, do not guess missing mission-critical values, and return diagnosis plus the rebuilt prompt.
```

```text
/constrain-light
Use this intake to tighten the prompt with the smallest useful changes. Preserve the existing structure unless a specific failure requires repair.
```

```text
/constrain-audit
Use this intake to diagnose the prompt only. Do not rewrite unless I explicitly ask.
```

## 11. Friendly Mini Version

Use this when bandwidth is low.

```text
Task: {{task_goal}}
Need now: {{immediate_objective}}
Keep: {{must_keep}}
Avoid: {{must_avoid}}
Output: {{deliverable}}
Optional lens: {{governing_lens}}
Counts / canon risk: {{exact_counts_or_material_status_if_relevant}}
Optional notes: {{what_is_failing_or_known_material}}
```

## 12. Quality Gate

The intake passes only if all are true:

- it can be filled quickly;
- blanks do not break usability;
- it captures enough to preserve the task;
- it names at least one desired output or next action;
- it blocks at least one likely weak output when known;
- it surfaces canon/status risk when relevant;
- it surfaces exact counts or quotas when relevant;
- it stays shorter and easier than a full constraint prompt;
- it works for both new prompts and existing prompt revisions.

## 13. Versioning

- **Version scheme:** MAJOR.MINOR.PATCH
- **Current version:** 1.1.0
- **Compatibility note:** Designed for current MCG commands and the eight-part MCG rebuilt prompt structure.
- **Changelog:**
  1. Converted quick intake to MCG-native framing.
  2. Added command-aware handoff lines.
  3. Preserved low-friction and partial-input behavior.
  4. Added optional fields aligned to the eight-part MCG structure.
  5. Kept pasted existing prompts inside a non-executable user-data boundary.
  6. Patch 4: added CEH-aligned optional fields for Material Status / Canon Risk and Exact Counts / Quotas.
  7. Added CEH optional-field rules so canon/status and quota modules trigger only when relevant.
