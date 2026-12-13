# PFS Bundle Index v1
Version: 1.3.0
Status: v1.3 candidate; behavioral validation pending
Registry Path: `03_packs/pfs/`
Primary UAI Record: `UA-070`
Canonical Source Pointer: `03_packs/pfs/`
File-Level Source Pointer: `03_packs/pfs/prompt_elevation_v1_engine.md`
Sensitivity: Mixed internal / sensitive; use metadata-only summaries for Serena-specific test, corpus, recovery, and production-run materials.
Role: Central index, use-order guide, and operating README for the Prompt Foundry System bundle.

---

## Active System Summary

Active system: 13 files total.

### Default Live Runtime
- `pfs_runtime_orchestrator_v1_engine.md`
- `prompt_elevation_v1_engine.md`
- `pfs_prompt_compiler_v1_engine.md`
- `pfs_quick_intake_v1_template.md`
- `pfs_evaluation_v1_checklist.md`
- `pfs_bundle_v1_index_v1.3.md`
- `pfs_gold_patterns_v1.1_matrix.md`

### Non-Default QA / Test
- `pfs_test_v1_pack.md`
- `pfs_recovery_tests_v1_pack.md`
- `pfs_rescue_tests_v1_pack.md`
- `pfs_calibration_run_v1_template.md`

### Non-Default History / Validation
- `pfs_validation_v1_log.md`
- `pfs_production_runs_v1_index.md`

Current version: PFS v1.3 Machine Governance & Evidence, index 1.3.0. Exact component versions are in machine/pfs_manifest_v1.3.yaml.

Validation state: v1.3 is NOT YET VALIDATED. Earlier test scores below remain historical source-reported evidence only.

Archive / ignore: legacy names, old path references, archived production run logs, `__MACOSX` files, and `._*` files.

## 1. Bundle Purpose

The Prompt Foundry System (PFS) is a modular prompt-improvement system.

Its job is to:
- turn rough or underperforming prompts into stronger prompt artifacts,
- preserve the user’s real task while increasing clarity and reliability,
- reduce generic outputs, summary bias, overbuilding, and silent drift,
- route live prompt work through the right PFS component,
- adapt prompt execution to a named target runtime only when the environment materially changes execution,
- support repeatable evaluation, calibration, validation, and production-run logging.

This index exists to make the bundle easy to navigate, use, maintain, and route inside the Agent Systems Registry.

---

## 2. Registry Placement

| Field | Value |
|---|---|
| Pack folder | `03_packs/pfs/` |
| Archive folder | `03_packs/pfs/archive/` |
| Production-run archive | `03_packs/pfs/archive/production_runs/` |
| UAI record | `UA-070` |
| UAI source pointer | `03_packs/pfs/` |
| File-level source pointer | `03_packs/pfs/prompt_elevation_v1_engine.md` |
| Active pack files | 13 |
| Archived reference files | See archive/baseline_inventory.json; the separately named production log was not supplied |

UA-070 should point to the PFS pack location. If an index requires a file-specific source, use the core engine path above.

---

## 3. Bundle Contents

### 3.1 Runtime and Governance

| File | Role | Use When | Sensitivity |
|---|---|---|---|
| `pfs_bundle_v1_index_v1.3.md` | Central bundle index and use-order guide. | You need to navigate, maintain, or refresh the pack. | Internal |
| `prompt_elevation_v1_engine.md` | Governing spec for the whole PFS system. | You need the highest-level rules, architecture, standards, and success conditions. | Internal |
| `pfs_runtime_orchestrator_v1_engine.md` | Runtime controller for choosing the right PFS workflow and file subset. | You are using the bundle live and need routing, precedence, restraint, or workflow selection. | Internal |
| `pfs_validation_v1_log.md` | Historical baseline + scoped revalidation record. | You need release verdicts, tested state, validation scope, or historical reference. | Internal |

### 3.2 Prompt Production

| File | Role | Use When | Sensitivity |
|---|---|---|---|
| `pfs_quick_intake_v1_template.md` | Low-friction intake for messy or low-bandwidth prompt setup, with optional Target Runtime / Tools Available fields. | The task is unclear, fragmented, or hard to start. | Internal |
| `pfs_prompt_compiler_v1_engine.md` | Converts rough, vague, overstuffed, or underperforming prompts into stronger prompt packages and applies bounded runtime adaptation when materially useful. | You already have a prompt draft and want it rebuilt. | Internal |
| `pfs_evaluation_v1_checklist.md` | Scores whether a revised prompt is actually better than the source prompt. | You need to verify task preservation, stronger constraints, reduced generic behavior, cleaner structure, and sane scope. | Internal |

### 3.3 Calibration and Test Assets

| File | Role | Use When | Sensitivity |
|---|---|---|---|
| `pfs_test_v1_pack.md` | Calibrated test pack based on real Serena prompts. | You want to test PFS against realistic prompt cases. | Sensitive |
| `pfs_gold_patterns_v1.1_matrix.md` | Gold-standard pattern matrix extracted from strong prompt architecture. | You need pattern-level guidance, strong-prompt preservation rules, or calibration standards. | Sensitive |
| `pfs_recovery_tests_v1_pack.md` | Damaged-strong-prompt recovery test set. | You want to test whether PFS can restore high-quality prompt architecture without flattening it. | Sensitive |
| `pfs_rescue_tests_v1_pack.md` | Synthetic weak-prompt rescue test set. | You want to test whether PFS can improve genuinely weak, generic, contradictory, or under-specified prompts. | Internal |
| `pfs_calibration_run_v1_template.md` | Reusable scoring and logging sheet for calibration runs. | You are running structured tests and need comparable results across cases. | Internal |

### 3.4 Production Records and Archive References

| File | Role | Use When | Sensitivity |
|---|---|---|---|
| `pfs_production_runs_v1_index.md` | Lightweight index of post-validation production uses. | You need a registry of real PFS runs without copying full run contents into the main index. | Sensitive |
| `archive/production_runs/pfs_production_run_01_v1_log.md` | First completed production-run reference artifact. | You need historical reference for the first output run. Keep archived, not active runtime material. | Sensitive |

---

## 4. Recommended Use Order

### Path A — Fast Start

Use this when you want the quickest route to a better prompt.

1. Fill `pfs_quick_intake_v1_template.md`.
2. Run `pfs_prompt_compiler_v1_engine.md`.
3. Check the result with `pfs_evaluation_v1_checklist.md`.

### Path B — Existing Prompt Upgrade

Use this when you already have a prompt draft.

1. Put the rough prompt into `pfs_prompt_compiler_v1_engine.md`.
2. Review the compiled output.
3. Score it with `pfs_evaluation_v1_checklist.md`.
4. Revise only where the checklist identifies a real failure.

### Path C — Live Runtime Routing

Use this when you are working inside the full PFS bundle and need the system to choose the right path.

1. Start with `pfs_runtime_orchestrator_v1_engine.md`.
2. Let the orchestrator classify the task as intake, compile, preserve, rescue, recover, evaluate, calibrate, or log.
3. Use only the files needed for that path.
4. Keep test, validation, and archived production-run files out of live runtime unless the task is explicitly testing, auditing, or referencing history.

### Path D — Strong Prompt Preservation / Recovery

Use this when the source prompt may already be strong or intentionally shaped.

1. Route with `pfs_runtime_orchestrator_v1_engine.md`.
2. Consult `pfs_gold_patterns_v1.1_matrix.md` when preservation standards are needed.
3. Use `pfs_recovery_tests_v1_pack.md` only for recovery testing or calibration.
4. Compile lightly, preserving strong bespoke architecture.
5. Score live work with `pfs_evaluation_v1_checklist.md`; score formal recovery testing with `pfs_test_v1_pack.md`.

### Path E — Weak Prompt Rescue Testing

Use this when testing whether PFS improves weak prompts.

1. Select cases from `pfs_rescue_tests_v1_pack.md`.
2. Run them through `pfs_prompt_compiler_v1_engine.md`.
3. For formal regression, score with `pfs_test_v1_pack.md` as controlling rubric; use calibration only for logging. Live-readiness comparison is separate.
4. Log results in `pfs_calibration_run_v1_template.md`.

### Path F — Full Bundle Calibration

Use this when testing or tuning the bundle itself.

1. Review `prompt_elevation_v1_engine.md`.
2. Route the calibration workflow with `pfs_runtime_orchestrator_v1_engine.md`.
3. Select the correct test source:
   - `pfs_test_v1_pack.md` for real Serena prompt cases,
   - `pfs_gold_patterns_v1.1_matrix.md` for strong-pattern standards,
   - `pfs_recovery_tests_v1_pack.md` for damaged strong prompts,
   - `pfs_rescue_tests_v1_pack.md` for weak prompt rescue.
4. Log each run in `pfs_calibration_run_v1_template.md`.
5. Choose the scoring authority before scoring:
   - Live Evaluation: `pfs_evaluation_v1_checklist.md`; PASS = 17–20, subject to hard gates and Core rules.
   - Formal Regression / ship decision: `pfs_test_v1_pack.md`; PASS = 18–20 with no Core dimension 0; 15–17 = REVISE / NOT SHIP.
   - Calibration: `pfs_calibration_run_v1_template.md`; 18–20 = PASS; 15–17 = PASS WITH NOTES.
   PASS WITH NOTES never constitutes formal ship approval. Record both verdicts when calibration also needs a ship decision.
   Name the controlling rubric before scoring. Secondary dimensions differ; do not compare unlabeled totals.
6. Patch the compiler, orchestrator, or engine only when the same problem appears across multiple cases.

### Path G — Production Run Logging

Use this only after a real PFS run when the user explicitly requests logging. Do not retain full prompt bodies by default; fingerprints are sensitive metadata.

1. Add a metadata row to `pfs_production_runs_v1_index.md`.
2. Store privacy-safe run metadata; retain a full run artifact only when explicitly requested and necessary, in a restricted archive.
3. Keep sensitive prompt contents out of catalog summaries and tracker rows.

---

## 5. What Each Artifact Should Answer

| Artifact | Question It Answers |
|---|---|
| Core Engine | What is the system and what rules govern it? |
| Runtime Orchestrator | Which PFS path and files should be used right now? |
| Prompt Compiler | How do we improve this prompt? |
| Quick Intake | What is the smallest useful setup for this task? |
| Evaluation Checklist | Did the revision actually make the prompt better? |
| Test Pack | Which real cases are we calibrating against? |
| Gold Pattern Matrix | What strong prompt mechanisms should be preserved or selectively added? |
| Recovery Tests | Can the system restore degraded strong prompts without overbuilding? |
| Rescue Tests | Can the system improve weak prompts without inventing a new task? |
| Calibration Run Template | What happened across test runs, and where is the system failing? |
| Validation Log | What was the approved frozen baseline state? |
| Production Runs Index | Which real production uses have been recorded? |
| Archived Run Logs | What happened in specific completed production runs? |

---

## 6. Default Workflow

1. Start with the user’s real task.
2. Use `pfs_runtime_orchestrator_v1_engine.md` when routing is unclear or the full bundle is available.
3. Choose the lightest entry point that still fits the job.
4. Compile, preserve, rescue, recover, evaluate, or log based on the selected path.
5. Score revised prompts before trusting them.
6. Log recurring failures.
7. Patch the engine, compiler, or orchestrator only when evidence shows a repeated problem.

---

## 7. Decision Rules

- Use the **Runtime Orchestrator** when deciding which PFS files apply.
- Use the **Quick Intake** when clarity is low.
- Use the **Prompt Compiler** when a draft already exists.
- Use the **Core Engine** when building or revising the overall system.
- Use the **Evaluation Checklist** before trusting a revised prompt.
- Use the **Gold Pattern Matrix** when strong prompt architecture may already be present.
- Use the **Recovery Tests** for damaged strong-prompt restoration testing.
- Use the **Rescue Tests** for weak-prompt uplift testing.
- Use the **Test Pack + Calibration Run Template** when tuning the bundle itself.
- Use the **Validation Log** as release history, not live operating instructions.
- Use the **Production Runs Index** for metadata-level production history.
- Use `archive/production_runs/` for completed reference artifacts, not active runtime files.

---


### Scoring Architecture & Threshold Crosswalk

All three scoring artifacts use the same six Core dimensions, the same 0–2 scale, and a 20-point total. Their four Secondary dimensions differ intentionally because each mode answers a different question.

- **Live evaluation — `pfs_evaluation_v1_checklist.md`:** practical readiness. Secondary focus = Boundary Safety, Usability, Reuse Value, Next-Step Clarity. PASS = 17–20, no hard-gate failure, no Core dimension scored 0.
- **Formal regression testing — `pfs_test_v1_pack.md`:** regression sensitivity. Secondary focus = Boundary Safety, Reuse Value, Strong Source Signals Preserved, Next-Step Clarity. PASS = 18–20, no 0 on Core items 1–6; 15–17 = REVISE.
- **Calibration logging — `pfs_calibration_run_v1_template.md`:** system diagnosis across runs. Secondary focus = Source-Role Clarity, Boundary Safety, Usability / Copy-Paste Readiness, Next-Step Clarity. PASS = 18–20. `PASS WITH NOTES` at 15–17 is a calibration-record status only and maps to REVISE / NOT SHIP under the formal Test Pack.

Because Secondary dimensions differ, cross-mode totals are not directly interchangeable. Name the controlling rubric before stating or comparing verdicts.


### Historical Stage 1 Maintenance Impact

Files behaviorally or contractually updated in Stage 1:
- `prompt_elevation_v1_engine.md` — Core authority consolidated; duplicate compiler/intake modules removed.
- `pfs_prompt_compiler_v1_engine.md` — explicit output-surface precedence; exact `Crucial Lens` protection; Leave As-Is outcome; compiler-local scorecard removed.
- `pfs_runtime_orchestrator_v1_engine.md` — authority and scoring crosswalk clarified.
- `pfs_evaluation_v1_checklist.md` — shared Core scoring language and crosswalk clarified.
- `pfs_test_v1_pack.md` — formal regression rubric explicitly separated from live evaluation.
- `pfs_calibration_run_v1_template.md` — calibration-specific Secondary criteria and `PASS WITH NOTES` semantics documented.
- `pfs_validation_v1_log.md` — historical baseline evidence separated from current active bundle state.
- `pfs_bundle_v1_index_v1.1.md` — recorded the Stage 1 / Stage 2 state and is superseded by the v1.2 index.

Unchanged in Stage 1 because their current behavior already supports the repair:
- `pfs_quick_intake_v1_template.md`
- `pfs_gold_patterns_v1.1_matrix.md`
- `pfs_recovery_tests_v1_pack.md`
- `pfs_rescue_tests_v1_pack.md`
- `pfs_production_runs_v1_index.md`

### Historical Stage 2 Focused Revalidation Result

On 2026-08-08, the post-Stage-1 bundle passed six formal regression cases covering:
- Leave As-Is recognition,
- Light Upgrade proportionality,
- prompt-only output restraint,
- exact `Crucial Lens` preservation,
- weak-prompt rescue,
- severe recovery.

Result: **6/6 PASS, average 19.83/20, zero hard-gate failures.**

The authoritative release record is `pfs_validation_v1_log.md`. Detailed non-runtime QA evidence lives under `validation_evidence/`.

### Historical PFS v1.2 Target Runtime Feature Result

On 2026-08-08, the Target Runtime feature passed four focused formal regression cases covering:
- generic / unknown runtime neutrality,
- material named-runtime adaptation,
- capability-hallucination resistance,
- explicit `Tools Available` precedence over platform assumptions.

Result: **4/4 PASS, average 20.00/20, zero hard-gate failures.**

The feature did not change the 13-file manifest or the scoring architecture. It changed bounded execution-context behavior in the Core Engine, Prompt Compiler, Runtime Orchestrator, and Quick Intake, with corresponding Test Pack and release-record updates.

## 8. Reliability Rules

- Preserve the user’s real task.
- Do not silently rescope the prompt.
- Do not guess missing mission-critical values.
- Do not mistake cleaner wording for better prompt architecture.
- Do not flatten already-strong bespoke prompt structures.
- Do not treat a prompt as improved unless evaluation supports it.
- Do not overbuild lightweight tasks into heavy systems without a clear need.
- Do not use testing, validation, or archived production-run files as live instructions unless the task explicitly calls for testing, auditing, or history.
- Keep Serena-specific prompt contents metadata-only in registries, trackers, and public-facing summaries.
- Stay runtime-neutral when the target execution environment does not materially change the task.
- Keep `Target Runtime` separate from `Tools Available`; never infer capabilities solely from a platform/model name.
- Let explicit or verified tool/capability information override generic platform assumptions.

---

## 9. Current Bundle State

| Field | State |
|---|---|
| Bundle major version | v1 |
| Current index version | 1.3.0 |
| Current maturity | v1.3 candidate; static and local integration evidence only; behavioral gates pending |
| Validation record | Historical baseline + Stage 2 maintenance revalidation + PFS v1.2 Target Runtime feature revalidation are recorded in `pfs_validation_v1_log.md`; claims remain scoped by run |
| Active pack folder | `03_packs/pfs/` |
| Archive policy | Completed production-run artifacts stay under `03_packs/pfs/archive/production_runs/` |
| Metadata policy | `__MACOSX/` and `._*` files are rejected as temp/resource-fork debris |

Known next needs:
- complete v1.3 behavioral validation and owner promotion before claiming a new production release,
- update UA-070 to point to `03_packs/pfs/`,
- update master catalog and folder index to include the current PFS pack,
- optionally create a condensed user guide or before/after example gallery.


---

## 10. Versioning Guidance

Use semantic versioning across the bundle:

- MAJOR: structural or contract-breaking changes
- MINOR: new modules, expanded workflows, added runtime layers
- PATCH: wording clarifications, cleaner rules, typo fixes, or non-behavioral maintenance

The index version is `1.3.0`. This minor release adds machine governance and evidence support while retaining the 13-file behavioral bundle and mode-specific scoring architecture. The canonical active filename is `pfs_bundle_v1_index_v1.3.md`.

If one artifact changes in a way that affects bundle behavior, update this index and distinguish historical validation evidence from the current active validation state.

---

## 11. Canonical Naming Convention

Use lowercase, single underscores, compact wording, version before type, and an accurate final type label.

Canonical active filenames:

```text
pfs_bundle_v1_index_v1.3.md
prompt_elevation_v1_engine.md
pfs_runtime_orchestrator_v1_engine.md
pfs_quick_intake_v1_template.md
pfs_prompt_compiler_v1_engine.md
pfs_evaluation_v1_checklist.md
pfs_test_v1_pack.md
pfs_gold_patterns_v1.1_matrix.md
pfs_recovery_tests_v1_pack.md
pfs_rescue_tests_v1_pack.md
pfs_calibration_run_v1_template.md
pfs_validation_v1_log.md
pfs_production_runs_v1_index.md
```

Canonical archived reference filename:

```text
archive/production_runs/pfs_production_run_01_v1_log.md
```

---

## 12. Supersedence / Pointer Notes

| Old / Legacy Reference | Canonical Reference | Note |
|---|---|---|
| `02_systems/prompting/prompt_elevation_v1_engine.md` | `03_packs/pfs/` | UA-070 should now point to the PFS pack location. |
| `02_systems/prompting/prompt_elevation_v1_engine.md` | `03_packs/pfs/prompt_elevation_v1_engine.md` | Use only where a file-level source path is required. |
| Legacy compiler references | `pfs_prompt_compiler_v1_engine.md` | Normalize compiler as an active engine file. |
| Runtime orchestrator references | `pfs_runtime_orchestrator_v1_engine.md` | Normalize runtime orchestrator as an active PFS engine file. |
| `pfs_bundle_v1_index_v1.1.md` | `pfs_bundle_v1_index_v1.3.md` | v1.3 is the active candidate navigator; v1.1 and v1.2 remain historical/superseded. |
| Validation log references | `pfs_validation_v1_log.md` | Use this as release-state evidence, not as the active filename manifest. |
| `PFS/Archive/Production Runs/` | `pfs/archive/production_runs/` | Pack-local archive path with lowercase and underscores. |

---

## 13. Smallest Useful Next Step

Use `pfs_runtime_orchestrator_v1_engine.md` normally. Supply `Target Runtime` only when execution context matters; supply `Tools Available` separately when capability constraints matter. Preserve production runs only when they are worth keeping as evidence or examples.

## v1.3 Source-of-Truth and Support Map
Behavioral/runtime-visible PFS bundle: 13 files — 7 runtime_core, 4 qa, 2 history. The Custom GPT upload inventory is the 7 core references only. Non-default QA/history files remain in Development and may be supplied for a specific audit/test; never claim retrieval when unavailable.

| Responsibility | Authority |
|---|---|
| Routing and precedence | Runtime Orchestrator |
| Behavioral law | Core Engine |
| Diagnosis/rebuilding | Prompt Compiler |
| Preservation baseline | Gold Pattern Matrix |
| Live scoring | Evaluation Checklist |
| Formal regression/ship scoring | Test Pack |
| Calibration logging/diagnosis | Calibration Run Sheet |
| Machine identity and exact state | machine/pfs_manifest_v1.3.yaml and canonical artifact hashes |
| Lineage | machine/pfs_provenance_registry_v1.yaml |
| Executed evidence | validation_evidence/release_validation.json |

Machine-support files include the manifest, provenance, lint catalog, schemas, validator, and their documentation. Action-support files live under actions/. Machine QA cases live under qa/. Exact support counts and full paths are in the machine manifest and Development release manifest; these never enlarge the 13-file runtime-visible count.
Canonical hashes use UTF-8 without BOM, LF, preserved visible content, and one final newline. The manifest has a detached hash; downstream validation records and archive/package bytes are protected separately without circular dependencies.
A metadata mismatch blocks release validation. Surface it; reconcile intended source changes, regenerate hashes, rerun affected checks. Machine metadata cannot replace source-native law.
Source A is “8 Prompts — Raw Corpus,” primary pattern evidence; Source B is “8 Prompts — Gold Standard Annotations + Exemplars,” interpretive support. Full source contents/hashes were not supplied. Restricted provenance is metadata-only.
