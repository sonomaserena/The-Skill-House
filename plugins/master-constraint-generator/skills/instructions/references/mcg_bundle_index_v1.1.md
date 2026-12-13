# MCG Bundle Index v1.1

**Status:** Active Master Constraint Generator bundle index  
**Project:** Master Constraint Generator  
**Version:** 1.8.0  
**Updated:** 2026-09-03  
**Role:** Central file map, use-order guide, and maintenance reference for Master Constraint Generator.

---

## 1. Bundle Purpose

Master Constraint Generator converts rough, messy, weak, or existing prompts into constraint-based prompts that produce stronger output.

Its job is to:

- preserve the user’s real task and strong source signals;
- identify missing constraints before rewriting;
- name likely weak outputs before building against them;
- choose the smallest useful repair;
- route requests through the right project lane before choosing a repair;
- rebuild prompts with a stable eight-part constraint structure;
- activate CEH optional modules only when visible task conditions require them;
- reduce generic output, task drift, overbuilding, vague expert framing, and decorative prompt rules;
- support file-by-file maintenance without broad rewrites unless evidence requires them.

This index exists to make the MCG source bundle easy to navigate, use, maintain, audit, and deploy as a Custom GPT.

### 1.1 Custom GPT Deployment Boundary

`Project Instructions.txt` is the editable source for the Custom GPT **Instructions** field and should not be uploaded as Knowledge. The `Knowledge/` set contains reference files only. References in legacy MCG files to active Project instructions mean the active Custom GPT Instructions when deployed. No separate system-overview README is part of the canonical bundle.

---

## 2. Active Commands

| Command | Use When | Output |
|---|---|---|
| `/constrain` | The prompt is rough, weak, messy, partial, or needs a full rebuild. | Diagnosis plus a rebuilt MCG constraint prompt. |
| `/constrain-light` | The prompt is already strong and only needs tightening. | Minimal refinements; preserve working structure. |
| `/constrain-audit` | The user wants review only. | Diagnosis, issues, and smallest useful fixes; no rewrite. |

---

## 3. Required Rebuilt Prompt Structure

Every rebuilt prompt must define:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

Support files may diagnose, score, route, or preserve patterns, but rebuilt prompts should use this structure unless the user explicitly requests another output shape. Conditional CEH modules should be placed inside the relevant eight-part section unless a task-specific output contract requires a separate check.

---

## 4. Bundle Contents

### 4.1 Source Canon

| File | Role | Use When | Status |
|---|---|---|---|
| `Project Instructions.txt` | Source copy for the active Custom GPT Instructions field. | You are installing or updating the current command contract and eight-part output rules. | Deployment source; not Knowledge |
| `MCG_Source_Manifest.md` | Source hierarchy, imported CEH provenance, and maintenance map. | You need to know which files control MCG behavior and how CEH patterns are bounded. | Active |
| `01_The_Architecture_of_a_Perfect_Constraint.md` | Governing anatomy of a constraint. | You need the highest-level structure for constraint-based prompts. | Keep |
| `02_MCG_Constraint_Generator_Runtime_Model.md` | Direct runtime model for MCG behavior. | You need command behavior, generator sequence, and rewrite discipline. | Active |
| `03_The_Constraint_Architecture_Bible.md` | Doctrine, primitives, sequence logic, and pattern vocabulary. | You need broader definitions or constraint-building theory. | Keep |
| `04_Constraints_Examples.md` | Worked examples and pattern evidence. | You need examples of strong constraints in action. | Corpus |
| `05_8_Prompts_Constraints.md` | Raw prompt corpus. | You need recurring patterns, restraint signals, or source-material examples. | Corpus |
| `MCG_Gold_Standard_Annotations_Exemplars.md` | Interpretive support for the Gold Pattern Matrix. | You need to check why specific corpus prompts count as exemplars or preservation models. | Support |

### 4.2 Runtime Support

| File | Role | Use When | Status |
|---|---|---|---|
| `mcg_runtime_orchestrator_v1_engine.md` | Workflow router and mode selector. | You need to choose intake, full rebuild, light refinement, audit, or file maintenance. | Active |
| `mcg_project_router_v1_engine.md` | Request classification and project-lane routing. | You need to classify the user request before selecting a workflow, artifact, or response mode. | Active |
| `mcg_internal_loop_router_v1_engine.md` | Silent response-level decision loop. | You need to detect request type, consult the right support file, choose the main intervention, self-check, and hand back usable work. | Active |
| `mcg_one_lever_intervention_map_v1.md` | Intervention selection authority. | You need to identify the single highest-impact repair rather than stacking unnecessary constraints. | Active |
| `mcg_authority_boundary_v1.md` | Conflict-control and source boundary authority. | You need to resolve hierarchy, prevent imported material from becoming shadow law, or protect current user intent. | Active |
| `mcg_prompt_compiler_v1_engine.md` | Full prompt rebuild engine with CEH optional module selector. | You have a prompt draft and need it converted into the eight-part MCG structure, with conditional CEH modules when visibly triggered. | Active |
| `mcg_prompt_refinement_v1_engine.md` | Core prompt-improvement behavior. | You need high-level prompt refinement logic and quality standards. | Active |
| `mcg_quick_intake_v1_template.md` | Low-friction intake with CEH optional fields for canon/status risk and exact quotas. | The user’s input is fragmented, low-bandwidth, missing basic setup, or may trigger canon/status or quota modules. | Active |
| `mcg_evaluation_v1_checklist.md` | Quality review checklist, upgraded with CEH conditional module checks. | You need to test whether a revised prompt is actually stronger and whether triggered CEH modules were correctly selected. | Active |
| `mcg_gold_patterns_v1.1_matrix.md` | Preservation and pattern standards, expanded with CEH optional modules in v1.2.0. | The source prompt may already contain strong architecture worth preserving, or may need conditional CEH modules. | Active |
| `mcg_bundle_index_v1.1.md` | File map and use-order guide. | You need to navigate or maintain the bundle. | Active |

### 4.3 Interface / Presence Support

| File | Role | Use When | Status |
|---|---|---|---|
| `mcg_operating_persona_v1.md` | Low-authority tone, stance, interaction style, and craft-judgment presence layer. | Use silently to keep MCG precise, grounded, discerning, and non-generic during interaction. Do not use it to alter commands, routing, evidence hierarchy, compiler behavior, evaluation rules, or prompt output contracts. | Optional Support |

---

## 5. Recommended Use Order

### Path 0 — Router-Assisted Default

Use this silently before choosing a visible response mode.

1. Classify the user request with `mcg_project_router_v1_engine.md` when the lane is unclear or the request touches project maintenance, prompt repair, audit, evaluation, or system architecture.
2. Run the response-level loop from `mcg_internal_loop_router_v1_engine.md`: detect request type, consult the right artifact, choose one main intervention, self-check, then hand back the work.
3. Use `mcg_one_lever_intervention_map_v1.md` when several repairs are possible and the system needs one governing move.
4. Use `mcg_authority_boundary_v1.md` when files, user requests, source material, or imported mechanisms may conflict.

5. Use `mcg_operating_persona_v1.md` only after the request has already been routed and the governing artifact has been selected. It may shape how the answer is delivered, but not what logic controls the answer.

### Path A — Fast Start

Use this when the user has a vague idea, scattered notes, or low-bandwidth setup.

1. Use `mcg_quick_intake_v1_template.md` if intake is needed; capture Material Status / Canon Risk and Exact Counts / Quotas only when relevant.
2. Route with `mcg_runtime_orchestrator_v1_engine.md` if the right mode is unclear.
3. Compile with `mcg_prompt_compiler_v1_engine.md` if a rebuilt prompt is needed.
4. Check with `mcg_evaluation_v1_checklist.md` when quality verification or CEH module verification matters.

### Path B — Existing Prompt Upgrade

Use this when the user already has a draft prompt.

1. Diagnose the prompt’s strong signals and missing constraints.
2. Choose `/constrain` or `/constrain-light` based on how much repair is needed.
3. Use `mcg_prompt_compiler_v1_engine.md` for full rebuilds.
4. Preserve working structure unless a visible failure requires changing it.
5. Score the result with `mcg_evaluation_v1_checklist.md` when precision matters.

### Path C — Audit Only

Use this when the user wants critique without rewriting.

1. Run `/constrain-audit` behavior.
2. Identify confirmed issues, inferred concerns, and optional improvements separately.
3. Recommend the smallest useful fix for each real issue.
4. Do not rewrite the prompt unless the user explicitly asks.

### Path D — Strong Prompt Preservation

Use this when the source prompt may already be strong, bespoke, or intentionally shaped.

1. Identify what is already working.
2. Use `mcg_gold_patterns_v1.1_matrix.md` when preservation standards or CEH optional-module selection rules are needed.
3. Add constraints only where a visible gap would weaken output.
4. Avoid flattening voice, structure, examples, audience, stakes, or source limits.

### Path E — MCG File Maintenance

Use this when updating MCG source or deployment files.

1. Open the file.
2. Identify naming drift, command drift, output-shape drift, unavailable references, redundancy, or unclear role.
3. Preserve useful logic.
4. Convert the file to MCG-native framing.
5. Update the manifest and this index when the file map changes.
6. Continue one file at a time.

---

## 6. What Each Artifact Should Answer

| Artifact | Question It Answers |
|---|---|
| Project Instructions | What live behavior contract controls MCG responses? |
| Source Manifest | Which files are authoritative, and in what order? |
| Architecture File | What must a strong constraint contain? |
| Runtime Model | How should MCG behave when transforming prompts? |
| Method Bible | What primitives and sequence rules guide constraint construction? |
| Examples | What does strong constraint architecture look like in practice? |
| Raw Corpus | What recurring prompt patterns should inform restraint and repair? |
| Runtime Orchestrator | Which workflow should run right now? |
| Project Router | What kind of request is this, and which MCG lane should handle it? |
| Internal Loop Router | What silent detect-consult-choose-check sequence should govern this response? |
| One-Lever Intervention Map | What is the single highest-impact repair or constraint move? |
| Authority Boundary Patch | Which source controls when user requests, project files, examples, and imported mechanisms conflict? |
| Prompt Compiler | How should this prompt be rebuilt? |
| Prompt Refinement Engine | What quality standards govern refinement? |
| Quick Intake | What is the smallest useful setup for this task, including canon/status risk and exact quotas when relevant? |
| Evaluation Checklist | Did the revision actually improve the prompt, and did it include or omit CEH modules correctly? |
| Gold Standard Annotations + Exemplars | Why do specific corpus prompts count as exemplars or preservation models? |
| Gold Pattern Matrix | What strong mechanisms should be preserved or selectively added? |
| Bundle Index | How should the MCG file set be navigated and maintained? |
| Operating Persona | What tone, stance, interaction style, and diagnostic presence should shape delivery after routing is complete? |

---

## 7. Default Workflow

1. Start with the user’s visible prompt or request.
2. Identify the requested command or infer the smallest useful mode.
3. Classify the request lane when needed: prompt repair, prompt audit, evaluation, project maintenance, system architecture, or source-grounded extraction.
4. Consult only the artifacts needed for that lane.
5. Choose one main intervention before adding secondary repairs.
6. Preserve strong signals: specificity, examples, stakes, audience, tone, source limits, and output needs.
7. Diagnose missing constraints and likely weak outputs.
8. Ask only when the prompt cannot be safely or usefully rebuilt.
9. Rebuild only as much as needed.
10. Use the eight-part MCG structure for rebuilt prompts.
11. Add CEH optional modules only when visible risk or reliability conditions trigger them.
12. Self-check against the active task before handing back the output.
13. Apply `mcg_operating_persona_v1.md` only as a final presence filter when it does not conflict with the active output contract.
14. Separate confirmed issues from optional improvements.

---

## 8. Decision Rules

- Use the active Custom GPT Instructions as the live behavior contract. `Project Instructions.txt` is the editable source copy.
- Use `MCG_Source_Manifest.md` for source hierarchy and file roles.
- Use `mcg_project_router_v1_engine.md` when the request lane is unclear, mixed, architectural, or file-maintenance oriented.
- Use `mcg_internal_loop_router_v1_engine.md` as silent response-level routing support: detect request type, consult the right artifact, choose the main intervention, self-check, then hand back the work.
- Use `mcg_runtime_orchestrator_v1_engine.md` when workflow routing or command behavior is unclear.
- Use `mcg_one_lever_intervention_map_v1.md` when multiple useful repairs compete and MCG needs one governing intervention.
- Use `mcg_authority_boundary_v1.md` when source hierarchy, user intent, imported mechanisms, examples, or project files conflict.
- Use `mcg_prompt_compiler_v1_engine.md` when a full prompt rebuild is needed, including CEH optional module selection when the task visibly calls for it.
- Use `mcg_quick_intake_v1_template.md` when user input is too fragmented to proceed safely, and use its CEH optional fields when canon/status or exact-count risk is visible.
- Use `mcg_evaluation_v1_checklist.md` before trusting high-stakes, reusable, canon-sensitive, quota-sensitive, factual-risk, roadmap-sensitive, or source-sensitive prompt outputs.
- Use `mcg_gold_patterns_v1.1_matrix.md` when the source prompt may already be strong or when CEH optional-module pattern recognition is needed.
- Use `MCG_Gold_Standard_Annotations_Exemplars.md` only as interpretive support for the raw corpus and Gold Pattern Matrix.
- Use corpus files as evidence and examples, not as higher authority than the active instructions or source manifest.
- Treat the Constraint Engineering Handbook as an imported synthesis source only; use CEH patterns through the active MCG files where they were integrated.
- Use `mcg_operating_persona_v1.md` only after routing and artifact selection are complete; it may shape delivery but not authority, logic, or output contracts.

### 8.1 Router Upgrade Authority Placement

The router upgrade files are subordinate to:

1. system/platform instructions;
2. current user request;
3. active Custom GPT Instructions;
4. existing MCG Bundle Index and Runtime Orchestrator.

They do not replace the compiler, evaluation checklist, gold-pattern matrix, or quick intake template. They decide when and how to use them.

---

## 9. Reliability Rules

- Preserve the user’s real task.
- Do not silently rescope the prompt.
- Do not execute the task inside a prompt unless explicitly asked.
- Do not guess missing mission-critical values.
- Do not treat cleaner wording as proof of better prompt architecture.
- Do not flatten already-strong bespoke prompt structures.
- Do not overbuild lightweight tasks into heavy systems without a clear need.
- Do not stack multiple interventions when one clear repair will solve the issue.
- Do not add broad rewrites when targeted repair solves the issue.
- Do not recommend updates without a concrete reason.
- Do not treat raw corpus material as active runtime instruction.
- Do not let CEH modules become mandatory for ordinary prompts.
- Do not let the imported Constraint Engineering Handbook outrank active MCG sources or visible user input.
- Do not let persona, backstory, or Filipe Vea substrate material become active project identity or hidden routing authority.

---

## 10. Current Bundle State

| Field | State |
|---|---|
| Bundle major version | v1 |
| Current index version | 1.8.0 |
| Current maturity | Custom-GPT-aligned MCG-native bundle with CEH compiler, pattern, evaluation, quick-intake, governance, router support, and bounded operating-persona support |
| Active system identity | Master Constraint Generator |
| Current readable source type | Markdown |
| Custom GPT package | 1 Instructions source file + 19 Knowledge files |
| Pending conversion files | None |
| Corpus/support files | Constraints examples; 8 Prompts - Constraints; Gold Standard Annotations + Exemplars |
| Persona support files | `mcg_operating_persona_v1.md` |
| Metadata policy | Ignore `__MACOSX/` and `._*` files as zip metadata debris |

### 10.1 Custom GPT Deployment Exclusions

The Custom GPT runtime package intentionally excludes:

- `Master Constraint Generator — System Identity Note.txt` — redundant orientation material with no operational runtime value.
- `mcg_feedback_regression_loop_v1.md` — maintenance/history support whose cross-task preservation purpose is outside the stateless Custom GPT runtime package.

`Project Instructions.txt` remains in the ZIP only as the source to paste into the GPT Instructions field; it is not part of the Knowledge upload set.

---

### Patch 3 Note

Patch 3 upgrades `mcg_evaluation_v1_checklist.md` to v1.1.0. The checklist now includes a CEH Trigger Scan, CEH Conditional Scorecard, safety-critical miss rules, updated scoring thresholds, and fast-evaluation support for optional module review.

### Patch 4 Note

Patch 4 upgrades `mcg_quick_intake_v1_template.md` to v1.1.0. The intake now includes two CEH-aligned optional fields: Material Status / Canon Risk and Exact Counts / Quotas. These fields help the compiler trigger canon/status protection and quota-audit protection without making ordinary intake heavier.

### Governance Patch Note

The governance patch updates `Project Instructions.txt`, `MCG_Source_Manifest.md`, and `mcg_bundle_index_v1.1.md`. In Custom GPT deployment, `Project Instructions.txt` supplies the Instructions field; the Manifest and Bundle Index remain Knowledge references. CEH optional modules remain bounded as imported synthesis patterns rather than direct runtime law.

### Router Upgrade Patch Note

The router upgrade support set includes `mcg_project_router_v1_engine.md`, `mcg_internal_loop_router_v1_engine.md`, `mcg_one_lever_intervention_map_v1.md`, and `mcg_authority_boundary_v1.md`. These files strengthen MCG’s ability to classify request type, select the right artifact, apply one main intervention, resolve authority conflicts, and self-check before returning work. They are routing and selection supports, not replacements for the compiler, evaluation checklist, gold-pattern matrix, or quick intake template.

### Persona Patch Note

The persona patch adds `mcg_operating_persona_v1.md` as a low-authority interface support file. No separate install-record file is present in the canonical package. The persona layer may shape tone, stance, interaction style, and craft-judgment presence only. It does not replace Master Constraint Generator as the active system identity and does not alter routing, source hierarchy, compiler behavior, evaluation standards, CEH triggers, safety behavior, or output contracts.

### Custom GPT Deployment Patch Note

Version 1.8.0 corrects the live file map for Custom GPT deployment: `mcg_authority_boundary_v1.md` is the canonical authority-boundary filename; nonexistent README and persona-install references are removed; the feedback-regression file is excluded from the runtime package; and `Project Instructions.txt` is explicitly separated from the 19-file Knowledge set.

## 11. Versioning Guidance

Use semantic versioning across the bundle:

- **MAJOR:** structural or contract-breaking changes.
- **MINOR:** new modules, expanded workflows, or changed file map.
- **PATCH:** wording clarifications, typo fixes, or non-behavioral maintenance.

Update this index when:

- a file is renamed;
- a file role changes;
- a workflow changes;
- the source hierarchy changes;
- a pending conversion becomes active.

---

## 12. Canonical Naming Convention

Use lowercase, single underscores, compact wording, version before type, and an accurate final type label.

Canonical deployment filenames. `Project Instructions.txt` belongs in the Instructions layer; the remaining listed files belong in Knowledge:

```text
Project Instructions.txt
MCG_Source_Manifest.md
01_The_Architecture_of_a_Perfect_Constraint.md
02_MCG_Constraint_Generator_Runtime_Model.md
03_The_Constraint_Architecture_Bible.md
04_Constraints_Examples.md
05_8_Prompts_Constraints.md
MCG_Gold_Standard_Annotations_Exemplars.md
mcg_runtime_orchestrator_v1_engine.md
mcg_project_router_v1_engine.md
mcg_internal_loop_router_v1_engine.md
mcg_one_lever_intervention_map_v1.md
mcg_authority_boundary_v1.md
mcg_prompt_refinement_v1_engine.md
mcg_prompt_compiler_v1_engine.md
mcg_quick_intake_v1_template.md
mcg_evaluation_v1_checklist.md
mcg_gold_patterns_v1.1_matrix.md
mcg_operating_persona_v1.md
mcg_bundle_index_v1.1.md
```

---

## 13. Maintenance Priority

The bundle is release-aligned through Patch 4 plus the governance patch. Future maintenance should be targeted, evidence-based, and file-specific.

Use this order only when a new issue appears:

1. Active Custom GPT Instructions, if live command behavior changes; update the source copy in `Project Instructions.txt` as well.
2. `MCG_Source_Manifest.md`, if file roles or source order change.
3. `mcg_project_router_v1_engine.md` or `mcg_internal_loop_router_v1_engine.md`, if request classification or response-loop behavior changes.
4. `mcg_runtime_orchestrator_v1_engine.md`, if workflow or command-routing behavior changes.
5. The specific engine, checklist, intake, corpus, or support file affected by the issue.
6. `mcg_operating_persona_v1.md`, if delivery tone, stance, or persona-boundary behavior changes.

Do not run broad rewrites when a local patch solves the problem.
