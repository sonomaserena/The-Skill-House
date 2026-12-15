# ASC M7 — frozen integration verification plan

Date 2026-12-15. Base 3df202f778c6a14b8ae5498aa13745c53ff1c60d. M6 post-merge Validate 49545042083 passed. ASC-D37 authorizes local engineering; QEP operational stop under ASC-D08 remains binding. Freeze before implementation.

## Boundary

Use existing M0 release_handoff and M5 compiler/manifest contracts, QEP lifecycle event_statement/intake/status, assessment and remediation services. No new registry, external transport, live connector, QEP changes, release, automation or native install. A compiler artifact is a Workshop candidate, not a registered Git tree or native release. Prepare a local pending handoff bound to verified canonical source, content and archive bytes, stable artifact identity, target edition, standard 1.0, limitations, scope, provenance and rollback. The proposed content-addressed namespace is explicitly pending QEP reconciliation; never substitute an archive/content hash for a native ID or registered Git tree. Existing registered House events remain the existing CI detector's responsibility. Do not assign QEP case IDs, ratings or qualification. Compute a local request identity including namespace/scope/stable identity/edition/exact release/standard; existing QEP service determines its real case key. Private source/evidence stays in an external restricted local directory, not Git. Reverify bytes and exact binding before using a handoff; export only structural records as builder evidence, no inferred behavioral evidence.

Synthetic-only integration uses existing SQL/services in a new in-memory SQLite database, with fixed synthetic namespace and explicit synthetic fixture marker/role. No function accepts a live database, transport, secret, or arbitrary SQL. Simulate repeat intake and readback, blocked status, exact release separation and denied roles/actions; actual delivery always pending/blocked, irrespective of user-supplied flags. Distinguish local filesystem protection from untested production identity/ACL. For remediation, exercise existing dossier/scope/approval and reassessment service in isolated fixtures. Verify exact parent and distinct successor content, stable identity/edition, bounded changed paths, rollback and affected/protected retests, no inherited score. Scope/proof requests are proposals; QEP retains approval and assessment authority. Do not implement real repairs or modify the held skill.

## Frozen checks

| ID | Acceptance |
| --- | --- |
| H01 | Map existing roles, services and source boundaries; exact local release handoff uses unchanged M0 schema and verified M5 artifacts, with content/target/standard identity and independent assessment request. |
| H02 | Tampered artifacts, candidate identity, scope, profile, release or evidence references rejected; no same-version collision or cross-target conflation. No native ID or Git tree substitution. |
| H03 | Existing in-memory QEP intake replay produces one event and one exact-release case; separate successor gets separate case, blocked/unscored; no checkpoint changes. |
| H04 | Unauthorized actions, non-synthetic roles, live destination/transport and unsafe paths denied. Local private output only; no external permissions claims. |
| H05 | Synthetic remediation scope binds exact parent, stable artifact and distinct successor; only approved paths change; preserve outside scope, require targeted/protected checks and rollback; no carried score. Existing service enforces approval/reassessment and cross-artifact denial. |
| H06 | Actual deterministic integration tests and CI results, source/role map, operator manual, registers, protected diff. No real registry writes or QEP milestone progression. |

Engineering acceptance is distinct from operational acceptance, which remains blocked until owner resolves QEP readiness. No M8 execution in this milestone. No model calls.
