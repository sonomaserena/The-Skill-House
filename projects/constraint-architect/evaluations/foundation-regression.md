# 12 — Constraint Regression Testing (offline only)

Factory module, outside the runtime package. Governing sources: House Adaptive Skill Creator and evidence standard; M2 mappings AN-01, OA-01, OC-01, CE-14/15/18, RA-07, SP-07/11. No independent executor is supplied by this module.

## Activation, inputs and outputs

Activate only for authorized skill engineering, comparison, routing evaluation or qualification. Never load as part of normal Constraint Architect execution. Input: immutable baseline B, candidate C, ordinary condition A, frozen plan/cases/rubric and approved executor scope. Output: raw inputs and outputs, version/hash/conditions, evidence record with per-requirement verdict and proof, matched comparisons, regressions, costs, pending cases and explicit gate verdict. No self-edit, promotion, installation or new test batch without authority.

## Procedure

1. Freeze ordinary, boundary, adversarial and routing-positive/negative cases before construction. Keep expected answers and grader separate from fresh executors. Record candidate and baseline identities and actual model/runtime settings. Unseen holdout cases stay with a separately authorized evaluator; do not expose them to builders. Freeze conditions and evaluation criteria before trials.
2. Run deterministic checks for exact file preservation, contract/ledger logic and package structure. Keep valid/invalid fixtures and actual output. These do not measure LLM quality. For behavioral trials, use actual model outputs on matched prompts, tools, host, budgets and settings, with only skill condition varying. Retain failed cases. In-session output is contaminated, not independent. A repeated grade of the same output is not a new execution.
3. Grade requirements against concrete evidence; mark missing or blocked without fabricating proof. For subjective criteria use blinded paired review where possible; swap order, retain disagreement and request human review of material conflicts. Description-only routing is a proxy, not host activation. Observe actual client selection separately when authorized.
4. Compare matched A/B/C conditions. Count material omissions and false completions, critical regressions and denominators; report non-discriminating cases, actual overhead and uncertainty. No candidate passes based on author rationale, prettier output, passing deterministic fixtures alone or a dev gain with held-out regression. A critical failure blocks advancement. Reject evaluator mutation or mismatched conditions.
5. If a defect is shown, preserve failed raw results and version, propose targeted repair and rerun affected and protected cases under a new frozen plan. Stop after two unsuccessful local repairs and disclose. Only founder can approve milestone advancement or release. Record actual evidence using House schema; no invented outputs.

Current M3 run: m3-foundation-01/plan.md. Deterministic checks permitted by M3; independent-agent batches pending separate approval under D-018. M6 holdouts not yet executed. No model performance claim.
