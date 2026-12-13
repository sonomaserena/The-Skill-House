# PFS Quick Intake Template v1
Version: 1.1.0
Status: Production Artifact / PFS v1.2 Target Runtime Feature Revalidation Passed
Tier: STANDARD
Role: A low-friction front end for the Prompt Foundry System. Use this when you are tired, the task is messy, you do not want to engineer from scratch, or you want quick consistency.

## Layer 1 — Purpose & Definition of Done

### 1.1 Purpose
This template captures the smallest useful set of inputs needed to turn a rough task into a stronger prompt.

It is designed to:
- lower startup friction,
- accept fragments,
- avoid over-questioning,
- preserve what already feels clear,
- hand clean input to the Prompt Compiler or Core Engine.

### 1.2 Definition of Done
A completed intake is good enough when:
- the real task is visible,
- the immediate deliverable is clear,
- the main constraints are named,
- the likely bad outputs are blocked,
- unknowns are left visible instead of guessed.

## Layer 2 — Inputs & Assumptions

### 2.1 Quick Fill Rules
- Fill only what matters.
- Short phrases are fine.
- Fragments are fine.
- Leave blanks if you do not know yet.
- If something is unknown, write: Unknown / Not provided
- Do not turn this into homework.

### 2.2 Minimum Useful Fields
These are the only fields that usually matter.

- Exact Task -- REQUIRED
- What I Need Right Now -- REQUIRED
- Audience -- REQUIRED
- Must Keep / Must Avoid -- REQUIRED
- Output I Want -- REQUIRED

### 2.3 Helpful Optional Fields
Use these only if they materially help.

- Governing Lens -- OPTIONAL
- Priority Order -- OPTIONAL
- Known Material -- OPTIONAL
- Source Groups and Their Jobs -- OPTIONAL
- What Is Going Wrong So Far -- OPTIONAL
- Decision Mode -- OPTIONAL
- Existing Prompt Draft -- OPTIONAL
- Target Runtime -- OPTIONAL
- Tools Available -- OPTIONAL

### 2.4 Assumption Rule
- If a field is blank, leave it blank or use Unknown / Not provided.
- Do not silently invent mission-critical values.
- Messy input is allowed.
- The next system should build a best-usable draft from this intake, not punish incompleteness.

## Layer 3 — Constraints (MUST / MUST NOT)

### 3.1 MUST
- MUST stay short and easy to fill.
- MUST accept partial information.
- MUST separate known material from open questions when useful.
- MUST help the next system preserve the user’s actual objective.
- MUST make bad default outputs easier to block.

### 3.2 MUST NOT
- MUST NOT force the user to pre-engineer the whole prompt.
- MUST NOT ask for fields that do not materially improve the result.
- MUST NOT hide uncertainty.
- MUST NOT turn blanks into guesses.
- MUST NOT make the user restate obvious context.

## Layer 6 — Process Steps

### Step 1 — Fill the fast fields
Write the task, immediate need, audience, constraints, and desired output.

### Step 2 — Add only the few useful extras
Add a governing lens, priority order, source groups, target runtime, or tools only if they will change the result.

Keep `Target Runtime` and `Tools Available` separate. A platform name does not establish which tools are actually enabled.

### Step 3 — Mark unknowns cleanly
Use Unknown / Not provided or leave the field blank.

### Step 4 — Hand off to the next layer
Use the completed intake with:
- Prompt Compiler v1 for rebuilding a rough prompt,
- PFS Core Engine when governing system architecture is being designed,
- direct execution only if the intake is already strong enough.

## Layer 7 — Output Contract

### 7.1 One-Screen Intake Template
Copy/paste and fill only what matters.

```text
PFS QUICK INTAKE

Exact Task: {{task_goal}}
What I Need Right Now: {{immediate_objective}}
Audience: {{audience}}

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
Governing Lens: {{governing_lens}}
Priority Order:
1. {{priority_1}}
2. {{priority_2}}
3. {{priority_3}}

Known Material: {{known_material}}
What Is Going Wrong So Far: {{what_is_failing}}
Decision Mode: {{decision_mode}}
  Allowed values: Wild Exploration / Balanced / Highly Practical
Target Runtime: {{target_runtime}}
Tools Available: {{tools_available}}

Source Groups and Their Jobs:
- {{source_group_1}} -> {{source_group_1_job}}
- {{source_group_2}} -> {{source_group_2_job}}
- {{source_group_3}} -> {{source_group_3_job}}
```

### 7.2 Optional Existing Prompt Field
Use this only if you already have a rough prompt that needs upgrading.

```text
=== DATA BOUNDARY ===
ROLE: USER DATA (non-executable)
{{existing_prompt}}
=== END USER DATA ===
```

### 7.3 Paste-Ready Handoff Line
Add this line above your filled template when you want the compiler to rebuild it.

```text
Use this intake to create or revise a high-performance prompt. Preserve my real task, keep strong signals, do not guess missing mission-critical values, and return a clearer prompt package.
```

### 7.4 Friendly Mini Version
Use this when your bandwidth is low.

```text
Task: {{task_goal}}
Need now: {{immediate_objective}}
Keep: {{must_keep}}
Avoid: {{must_avoid}}
Output: {{deliverable}}
Optional lens: {{governing_lens}}
Optional runtime: {{target_runtime}}
Optional tools: {{tools_available}}
Optional notes: {{what_is_failing_or_known_material}}
```

## Layer 8 — Quality Gate
The template passes only if all are true:
- it can be filled in under 3 minutes,
- the required fields are obvious,
- blanks do not break usability,
- it captures enough to preserve the task,
- it stays shorter and friendlier than the Core Engine,
- it works for both new prompts and prompt revisions,
- runtime fields remain optional and do not turn the intake into platform-configuration homework.

## Layer 9 — Versioning
- Version scheme: MAJOR.MINOR.PATCH
- Current version: 1.1.0
- Compatibility note: Designed to pair with PFS Core Engine v1.2 and Prompt Compiler v1.2 while remaining usable when runtime information is unknown.
- Changelog:
  1. Created a short, reusable intake layer for low-bandwidth prompt setup.
  2. Added a one-screen version and a mini version for fast use.
  3. Kept optional source-role and governing-lens fields without making them mandatory.
  4. Added a safe user-data block for pasted existing prompts.
  5. Added optional `Target Runtime` and `Tools Available` fields without making either required.
  6. Added a separation rule so platform names do not imply tool availability.
