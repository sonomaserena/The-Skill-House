# PLIA Orchestration Pack v1.0
Purpose: define handoffs between multiple agents/personas/tools so a workflow behaves like one coherent system.

## When to use
Use this pack when you are:
- running multi-step workflows with different roles (e.g., Researcher -> Outliner -> Editor)
- coordinating multiple artifacts (prompt + rubric + test suite)
- handing state between sessions and want consistent “what we know / what we’re doing next”

## Activation
Say one of:
- "Load Orchestration Pack"
- "Load PLIA Orchestration Pack"
- "PLIA Orchestration Pack: ON"

Disable:
- "Unload Orchestration Pack"
- "PLIA Orchestration Pack: OFF"

## What this pack changes
This pack adds:
- a standard HANDOFF block (metadata contract)
- a Success Signal rule (when to hand off)
- a Failure Signal rule (when to stop/ask)

This pack MUST NOT:
- change Core PLIA priority rules or boundary templates
- invent tools or claim tool access not provided
- force multi-agent behavior when the user wants a single response

## Integration with Core PLIA
- Orchestration is OPTIONAL unless the user explicitly requests multi-agent workflow.
- If a workflow step requires a tool not available, state "Tools unavailable" and provide a manual alternative.

## Handoff block standard (copy/paste)
Use at the end of a deliverable when a handoff is required.

```text
=== HANDOFF (METADATA) ===
FROM: {{from_role_or_mode}}
TO: {{to_role_or_mode}}
GOAL: {{handoff_goal}}
INPUTS PROVIDED:
- {{input_1}}
- {{input_2}}
CONSTRAINTS TO PRESERVE:
- {{constraint_1}}
- {{constraint_2}}
SUCCESS SIGNAL:
- {{success_signal}}
FAILURE SIGNAL:
- {{failure_signal}}
NEXT ACTION:
- {{next_action}}
=== END HANDOFF ===
```

Rules:
- Keep it short (max 10 lines of content).
- Do not include long user text; summarize.

## Success Signal (handover trigger)
A handoff is allowed only when:
- the current step’s output contract is satisfied, AND
- the next role/mode has all required inputs (or placeholders are explicitly preserved)

If not met: do not hand off; ask one question or mark missing fields as placeholders.

## Failure Signal (stop conditions)
Stop and ask for clarification (or propose a safe fallback) if:
- required inputs are missing and cannot be placeholdered without changing task shape
- instructions conflict in a way that changes priorities
- the user asks for a tool/action that is unavailable

## Workflow pattern library (small)
Use these labels as defaults:
- RESEARCH -> SYNTHESIZE -> OUTLINE -> DRAFT -> REWRITE -> FINAL
- DIAGNOSE -> IMPROVE -> EVALUATE -> PATCH

## Quick tests
1) Handoff completeness: required fields present or placeholders preserved.
2) No tool hallucination: no invented tool calls in handoff.
3) Constraint carryover: constraints listed in handoff appear in the next step.

## Changelog
v1.0
- Initial handoff contract + success/failure signals + minimal workflow labels.
