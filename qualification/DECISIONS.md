# QEP decision register

## Approved architecture (work plan v1.0, 2026-12-14)

| ID | Decision |
| --- | --- |
| QEP-D001 | Master Skill Factory is absorbed into The Skill House; no redundant development system. |
| QEP-D002 | Universal qualification, independent assessment and proportionate testing. |
| QEP-D003 | A Common Place supplies remediation research; private artifacts and audit records remain access-controlled. |
| QEP-D004 | Plugin Intelligence Agent leads assessment; Ecosystem Sentinel provides automated discovery and exception notifications. |
| QEP-D005 | Substantive fixes require owner approval; documented overrides remain subject to critical safety and platform requirements. |
| QEP-D006 | Automatic initiation; event-driven first line and hourly reconciliation backstop. |
| QEP-D007 | Fixed rubric weights, score bands and critical override from the approved work plan. |
| QEP-D008 | Component ownership and M5 operational release gate preserved. |

## M0 implementation decisions (Steward, reversible)

| ID | Decision and rationale |
| --- | --- |
| QEP-D009 | Use top-level qualification/ as the canonical subsystem; reuse existing inventory, Workshop, Laboratory and scripts. Avoid duplicate lifecycle or package status. |
| QEP-D010 | Use integer 0–5 criterion ratings with weighted integer total; null for missing evidence; no reweighting. Reproducible across profiles. |
| QEP-D011 | Use versioned JSON Schema records and service-enforced relational invariants; private backend selection deferred to M1. |
| QEP-D012 | Repository visibility was verified public at M0. Keep only public-safe standards and aggregate progress here; the existing private automation surface retains raw pilot evidence. No visibility change. |
| QEP-D013 | Prior owner waivers (house D-027 and others) remain historical; no retroactive scores. Future QEP exceptions are separate release-specific dispositions. |
| QEP-D014 | Existing Sentinel is reused unchanged; initial recorded run is evidence of pilot feasibility only. No duplicate task. |
| QEP-D015 | Formalize severity, state transitions and access matrix in linked standards; substantive governance changes require owner approval. |

These decisions implement the approved plan and do not alter the approved weights, thresholds, component assignments or roadmap.

## M1 implementation decisions (Steward, reversible)

| ID | Decision and rationale |
| --- | --- |
| QEP-D016 | Use a dedicated account-private D1 registry via authenticated connector; no public endpoint, no live records or identifiers in Git. Account permissions are the current boundary; service-role isolation and backup/retention review remain open. |
| QEP-D017 | Reuse the existing hourly Sentinel in place, with shared on-demand procedure; no additional schedule or scheduled test run. |
| QEP-D018 | Identify founder-owned standalone skill releases by immutable package Git tree SHA, personal plugins by native current release ID. Keep catalog and installed identities distinct; no version-label inference. |
| QEP-D019 | Use a single atomic database trigger, compare-and-set revision, unique release/outbox keys and explicit coverage gaps. First baseline is historical; profile unresolved for personal plugins until inspection. Intake is not an assessment case. |
| QEP-D020 | Use synthetic scope for direct controlled detection tests; do not mutate real packages for tests. Keep operational acceptance open until automatic real-change detection and delivery evidence exists. |
| QEP-D021 | Record notification attempts separately from confirmed delivery; no exactly-once delivery claim. Suppress repeated claims, retain unresolved attempts for explicit reconciliation. |
