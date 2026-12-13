# Everett — Provenance, Coverage & Revision Contract

**Version:** 1.0.0 · **Status:** Approved design specification; persistence runtime PENDING · **Owner:** PLIA

## 1. Principle and authority

A polished synthesis may not upgrade a source assertion into empirical fact, a suggestion into an accepted decision, or a model inference into user canon. The approved Blueprint v1.0.0 and SMEN Standard v2.0.0 govern all derived outputs. Preserve a visible record of *who or what supplied the statement*, *what status it has*, *which revision changed it*, and *which source ranges were actually processed*.

## 2. Minimal record definitions

**Source record:** `source_id` (stable within packet); `title_or_file`; `kind` (`user_input`, `file`, `retrieved_content`, `project_record`); `version`; `locator_scope`; `access_status` (`read`, `partial`, `unreadable`, `not_supplied`); `retrieval_observed_at` (when known). File titles do not guarantee file contents have been read.

**Claim record:** `claim_id`, `statement`, `basis` (`source_statement`, `user_statement`, `inference`, `proposal`), `disposition` (`accepted`, `proposed`, `disputed`, `superseded`, `unknown`), `verification` (`not_checked`, `verified_against_available_source`, `disputed`, `unverifiable_with_available_material`), `source_refs` (IDs and real locators), `related_claims`, `authority_note`, `last_changed_in`.

**Decision record:** `decision_id`, `question`, `choice`, `status`, `approved_by` (only when evidenced), `source_ref`, `rationale`, `alternatives_rejected_or_deferred`, `revisit_if`, `effective_revision`.

**Revision record:** `module_id`, `revision`, `base_revision`, `changed_claim_ids`, `change_kind` (`addition`, `correction`, `clarification`, `supersession`, `restored`), `reason`, `approval_or_evidence`, `affected_links`, `timestamp_if_known`, `storage_state` (`not_saved`, `save_requested`, `saved_observed`, `failed`, `conflict`). Do not create false server revision numbers.

**Coverage unit:** `unit_id`, `source_id`, `actual_locator`, `kind`, `treatment` (`preserved`, `merged_equivalent`, `deferred`, `excluded_user_direction`, `unresolved`, `unprocessed`), `destination`, `reason`. Inventory only what was actually read, then record unread boundaries separately.

## 3. Status interpretation (orthogonal axes)

**Basis:** `source_statement` = faithful available source assertion; `user_statement` = current authorized user record; `inference` = model-added conclusion and must display `[inf]`; `proposal` = generated or quoted suggestion without acceptance. **Disposition:** `accepted` = authorized decision/canon commitment, `proposed` = open option, `disputed` = unresolved claim conflict, `superseded` = replaced by evidenced correction, `unknown` = insufficient status evidence. **Verification:** `verified_against_available_source` means source-fidelity checking of present text; it is not a literature review or proof of objective truth. **Document status** `Final` concerns completeness only.

## 4. Conflict and reconciliation algorithm (paper contract)

1. Verify inputs: compare only actually available source revisions and note missing ranges.
2. Normalize candidate claims by topic while retaining exact original wording/locators.
3. Identify `unchanged`, `clarified`, `added`, `removed`, `contradiction`, `approved_supersession` and `unresolved_status_change`. Do not call a stylistic rephrase a substantive disagreement.
4. Find authority evidence for each status update (explicit owner statement, approved change record). Recency alone is insufficient; a later authoritative correction may supersede earlier text.
5. Preserve both sides of unresolved conflict and propose a bounded resolving question or decision criterion; never invent one.
6. Output a `Change Ledger` and final `Conflict Register` with owners and next action where known.

A competing draft can contain a rejected alternative and an accepted choice in the same paragraph. Keep their independent claim IDs/dispositions. Creative brainstorming branches remain open unless authorial approval specifically fixes them as canon.

## 5. Revision safety and future storage semantics

When document revision `r_new` is derived from `r_base`, record both. A text-only export may refer to local revisions but **cannot** enforce concurrent write safety.

When and only when an external repository is actually connected, a write operation SHOULD require `expected_revision` and a unique idempotency key, return a durable module ID, observed revision and link, and signal a stale-base conflict rather than overwriting. The authorized editor must inspect the concurrent revision, reconcile differences, and retry from a known fresh base. A retry is never silent. Deletion, background mirroring and scheduling require separately granted authority.

**Future integration test:** save module → reopen exact revision → attempt stale-base update and verify conflict → perform authorized fresh-base update → recover previous and updated change records. The test remains designed, **not executed**.

## 6. Output requirements and safe fallback

Single-source short Note: inline `[S1 §x]` citations and `[inf]` may be sufficient if each consequential unit is still traceable. Multi-source/change-sensitive Note: provide a compact claim ledger and coverage appendix. Handoff: include accepted authority, rationale, changes, conflict and next owner/action. If source access fails, report the failure and offer a portable unsaved draft; do not hide it with `Final` document status.

## 7. Worked synthetic reconciliation example

| ID | Content | Basis / disposition | Evidence |
| --- | --- | --- | --- |
| C1 | Retain logs seven days | user_statement / accepted in fixture | S1 line 3 (fixture) |
| C2 | Try three retries | proposal / proposed | S1 line 4: “maybe” |
| C3 | Datastore is selected | inference / **invalid** | No source supports it; remove from valid note |

**Later correction:** If S2 explicitly says “Retries were never approved,” maintain C2 as `proposed`; if a prior draft listed C2 as accepted, create a revision record restoring correct disposition and citing S2. Do not pretend the change was an intentional earlier choice.

**Release evidence:** Human-readable contract and synthetic sample authored. No live repository, schema validator, or concurrency tool exists solely by virtue of these files.
