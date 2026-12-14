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

## M2 implementation decisions (Steward, reversible)

| ID | Decision and rationale |
| --- | --- |
| QEP-D022 | Owner authorized M2 development despite open M1 operational evidence; preserve both acceptance gates. |
| QEP-D023 | Preserve the installed PIA and legacy registry restrictions; build a separate QEP mode candidate with existing rubric and explicit release boundary. |
| QEP-D024 | Reuse the actual Plugin Development Preflight CLI via a separately reviewed SHA-256-pinned adapter. Use existing house validation for standalone skills; static evidence is not runtime evidence. |
| QEP-D025 | Auto-promote discovery into a blocked case when profile is known; unresolved plugin profiles remain explicit blocked gates until exact package inspection. No fabricated rating or automatic model call. |
| QEP-D026 | Freeze matched comparator task, model/settings/tools and independent judge; missing evidence is blocked, and critical findings override numeric bands. |
| QEP-D027 | Store case revisions, plans, evidence and findings privately in D1; use shared SQLite-compatible guards and validated parameterized statement bridge. Do not hand-write production scores or claim independent identity from an attestation alone. |
| QEP-D028 | Calibrate on synthetic fixtures only; no real package changes, agent batch, historical assessment, new automation or release. Actual Preflight execution and live independent assessment remain open. |

## M3 implementation decisions (Steward, reversible)

| ID | Decision and rationale |
| --- | --- |
| QEP-D029 | Owner authorized M3 while M1 and M2 operational acceptance remains open; preserve the outstanding requirements. |
| QEP-D030 | Extend A Common Place through a public-safe taxonomy-only discovery route; private cases, evidence, scopes and dossiers remain in D1. |
| QEP-D031 | Seed nine criterion-specific method mappings from five inspected Superpowers primary sources and their archived MIT license at a pinned commit. Treat adaptations as hypotheses until tested; no third-party execution. |
| QEP-D032 | Automatically materialize an immutable dossier in the final assessment transaction. Evidence-only blocks receive acquisition tasks; unsupported diagnosis blocks prescription; critical findings take precedence. |
| QEP-D033 | Use repository-side PFN and Intent Refinery contract adapters; freeze exact target paths, root cause, preserve list, rollback, acceptance and impact scope before explicit owner repair approval. No installed plugin modification. |
| QEP-D034 | Keep assessment records immutable and link separately recorded remediation lifecycle and successor. Same artifact, new release after approval, no prior score transfer; unchanged-scope proof produces only a carry candidate pending independent validation. |
| QEP-D035 | Direct synthetic database and CI tests establish engineering evidence; actual collaborator calls, live repair and targeted independent reassessment remain open. No agents, schedules or paid calls. |

## M4 implementation decisions (Steward, reversible)

| ID | Decision and rationale |
| --- | --- |
| QEP-D036 | Owner authorized M4 while retaining all M1–M3 operational acceptance requirements; M5 remains the release gate. |
| QEP-D037 | Amend canonical private CIE Charter and Mux candidate sources additively; preserve roster, ranks, installed releases and existing no-auto-sync boundaries. |
| QEP-D038 | Reuse the existing push/PR Validate workflow for public-safe immutable Git tree candidate manifests. No private credential, new workflow schedule or branch protection change. Authenticated private delivery remains a separate acceptance requirement. |
| QEP-D039 | Keep repository plugin candidates separate from native installed releases; register exact-release development events transactionally without advancing full inventory checkpoints or overwriting existing current identity. Reconcile through Sentinel. |
| QEP-D040 | Use a read-only exact-release projection and fail-closed gate for supported release runners; require separately observed static pass and explicit release-specific owner decision. No native host interception, deployment, or inferred permission. |
| QEP-D041 | Store owner decisions append-only against the current case revision; allow only time-bounded noncritical complete-evidence exceptions. Expiry, review-trigger reapproval, withdrawal, missing or critical evidence block release. Caller verifies owner identity; no historic waiver backfill. |
| QEP-D042 | Preflight extension and Mux read contract remain repository-side candidates; use synthetic D1 and CI tests without production release decisions, new automations, agents or paid calls. |

## Operational readiness intervention (owner-directed)

| ID | Decision and rationale |
| --- | --- |
| QEP-D043 | Owner suspended milestone progression at M4 and authorized a read-only M1–M4 operational audit; M5/M6 and substantive corrections are frozen pending audit review. Preserve all original acceptance criteria and prior implementation. |
| QEP-D044 | Distinguish live blocked outcome, synthetic component evidence, installed adoption, and operational completion. Real scheduled discovery/deduplication now evidenced; notification disposition and controlled provenance remain open. M2 real blocked intake is valid but unresolved. |
| QEP-D045 | Record [audit v1.0](OPERATIONAL-READINESS-AUDIT.md) and R0–R6 as proposed corrective plan, not authorization to execute. No expansion of permissions, platform release, independent agent, additional automation or architectural override. Existing Sentinel remains unchanged. Owner review required before any recovery action. |
