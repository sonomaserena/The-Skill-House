# QEP Operational Readiness & Root Cause Audit v1.0

Date: 2026-12-14. Owner-directed stop at M4. Disposition: partial operational readiness; corrective action requires owner review. M5 and M6 suspended. Audit baseline: Skill House main b728025; prior main Validate run 49281265210 passed. This public-safe report contains no private release identifiers, artifact identities, credentials, raw private records, or individual ratings. Existing implementation remains intact. No new automation, agent, substantive fix, test artifact creation, assessment, production decision or platform release was authorized or performed.

## Executive verdict

The architecture is not wholly broken. The live discovery and private database intake are working in the presently supported sources. The main operational defect is the missing authorized executable handoff from a discovered plugin into assessment and evidence collection. A second independent defect is the missing authenticated consumer of repository development events. Repository-side integration contracts are not deployed integrations. The prior milestones were advanced with owner-directed continuation but without satisfying all original operational exit criteria; this was a governance/evidence discipline failure. A green synthetic suite proves component contracts, not end-to-end operation.

Do not conflate the following: legitimate blocked qualification outcome, incomplete implementation, unavailable platform capability, missing authorization, and a failed test. M2's explicit blocked outcome is valid under the original completion wording, but M2's individual operational integration requirements are not closed. No need to manufacture a deficiency or a passing score.

## Evidence and scope

- Governing sources: [approved roadmap](ROADMAP.md), [master specification](MASTER-SPECIFICATION.md), [release policy](standards/release-policy.md), prior [progress](PROGRESS.md) and [decisions](DECISIONS.md). Repository Markdown edition preserves original milestone IDs and completion wording. Original formatted DOCX not independently re-opened in this audit.
- Read main runbooks and implementation at b728025: [Sentinel](sentinel/README.md), [assessment](engine/README.md), [remediation](remediation/README.md), [lifecycle](lifecycle/README.md), [bridge](engine/bridge.py), [storage](engine/storage.py), [event detector](../scripts/qep_development_events.py), [release projection](lifecycle/service.py), [remediation service](remediation/service.py). Prior tests and actual private migration records remain historical evidence.
- GitHub main [Validate 49281265210](https://github.com/sonomaserena/The-Skill-House/actions/runs/49281265210) completed successfully after M4, correcting the prior pending status. Branch validation passed 70 tests, zero structural errors, 11 prior advisories. Neither result proves a real integration.
- Read existing Sentinel saved prompt and run history; did not trigger, alter or pause the monitor. Four recorded completed runs through 13:26 UTC. The latest run reported 34 personal plugins and 14 founder-owned standalone skills, no changes, no repeated qualification notification, delivery unconfirmed. Its prompt intentionally excludes assessment and remediation. Corroborated using read-only private registry aggregate queries; inspected current owned plugin enumeration (34, final cursor absent) and installed exact-current-release SKILL entrypoints for PIA, Preflight, PFN, Intent Refinery, Charter and Mux. No execution of plugin instructions or target code. Preflight's actual Python script was returned as readable UTF-8 source by the existing editable-package file API; no archive download or script run was needed for this audit.
- Observed versions: PIA 1.1.1, Preflight 1.0.0, PFN 1.0.0, Intent Refinery 2.0.1, Charter 0.2.0, Mux 0.2.0, Software Foundry 1.0.0 (metadata only for latter). None of the six inspected main skill entrypoints mentions QEP. This is evidence of entrypoint absence, not exhaustive proof about every supporting file or runtime. PFN explicitly describes a skills-only workflow, not an independent runtime. PIA explicitly requires separate production submission/write authority, prohibits autonomous portfolio discovery, and excludes Charter from ordinary production assessment. Preflight explicitly says it cannot intercept Plugin Creator.
- Available in this session: authenticated GitHub, private D1 and owned plugin source read access. Scheduled access to all three source systems is evidenced by run results and matching private checkpoints. An attempted read-only automation event-source capability lookup returned unavailable (404); no native plugin creation webhook is established. This does not prove no such capability can ever exist. Branch protection, host interception, external runtime authorization, least-privilege service identity and backup/retention have not been proven.

## Live registry snapshot

UTC December 14, 2026, as of latest observed complete run at 13:25:31. Counts are aggregate observations, not qualification scores. Private queries verified two complete source checkpoints with current inventory totaling 48, one new personal plugin detected at 12:26 UTC, repeat run zero new/changed, one live intake, one gate blocked for profile inspection with null profile, zero live assessment cases or frozen plans, zero live dossiers, zero live release decisions, and zero live development-event rows (one synthetic row). One qualification notification pending with one claimed attempt; one incomplete-inventory exception pending with zero attempts. An earlier blocked plugin inventory run did not replace the complete baseline; later complete inventory recovered. Notification delivery unknown; failure delivery not demonstrated. No public identifiers or individual results. The actual reason for the earlier incomplete inventory is not established; do not assume permissions were the cause.

## Original exit criteria and dispositions

| Milestone | Original completion criterion | Audit disposition |
| --- | --- | --- |
| M1 | A new artifact is detected without manual invocation; repeat run does not duplicate notification. | Observed in real scheduled reconciliation and one unique intake/outbox entry; original controlled creation provenance and confirmed actionable delivery still open. Major evidence improvement. |
| M2 | A detected artifact receives an evidence-supported assessment or explicit blocked status. | Literal blocked outcome verified in production registry; profile is unresolved. Full task-level acceptance remains partial; no live case, plan, comparator, or score. |
| M3 | A deficient artifact automatically receives a relevant, evidence-grounded remediation package. | Synthetic deficient route and dossier proven; no live deficiency has been adjudicated, so live criterion unproven. |
| M4 | Normal workflows initiate qualification automatically; Sentinel reconciles missed events. | Sentinel backstop observed; CI emits candidate manifests but zero live development events; authenticated first-line delivery, adoption and enforcement unproven. |

No earlier completion statement is rescinded merely because a valid qualification is blocked. M1–M4 remain partial pending original acceptance evidence; M5 is not authorized to absorb unfinished work.

## Task-by-task traceability

### M1 — Ecosystem Sentinel

| Task | Evidence and remaining requirement |
| --- | --- |
| M1.01 | Verified current personal baseline, now 34 owned personal plugins; private enumeration matches scheduled count. |
| M1.02 | Verified 14 founder-owned standalone skills from pinned inventory and tree; scheduled checkpoint now advanced. |
| M1.03 | Existing hourly task active; recorded actual scheduled reconciliations. No duplicate schedule. |
| M1.04 | Real new plugin observed; same-label changed-release path tested synthetically. Real changed-release demonstration still useful, but new discovery satisfies the literal exit condition. |
| M1.05 | Real repeated run zero new/changed, single live intake and one claimed qualification outbox row; synthetic optimistic-lock/checkpoint tests retained. |
| M1.06 | Scheduled D1, GitHub and personal plugin source access corroborated; workspace plugins and uncatalogued standalone skills excluded. Need owner-approved coverage policy for excluded sources. |
| M1.07 | Real incomplete inventory recorded and recovered, one pending unclaimed exception. Qualification notification has one claim but unconfirmed delivery. Actionable delivery and explicit failure/receipt reconciliation open. |
| M1.08 | Real automatic new discovery and duplicate suppression observed. Controlled creation/update provenance not independently established; use the existing event if provenance can be verified, avoid creating another artifact solely for proof. |

### M2 — Qualification Engine

| Task | Evidence and remaining requirement |
| --- | --- |
| M2.01 | Repository candidate exists; installed PIA 1.1.1 forbids autonomous portfolio assessment and requires explicit production authorization. No QEP entrypoint. Explicit bounded mode amendment and authorized runtime handoff needed. |
| M2.02 | Actual Preflight script source readable now via exact release file API; pinned adapter tested with fixture. Actual trusted source materialization, digest, isolated execution and evidence capture not performed. Earlier archive issue is not a categorical blocker. |
| M2.03 | Profile matrix tested. One real unknown-profile gate remains unresolved; exact package inspection and D1 profile-resolution bridge needed. |
| M2.04 | Evidence/scoring guards synthetic-tested. No live case or plan; no live scores. Real validated write/readback after evidence required. |
| M2.05 | Comparator design and independent judge requirement documented/tested; no real matched comparison. Choose separately authorized human review or independent session; no agent batch implied. |
| M2.06 | Live intake linked to exact native release; standalone tree identity and version distinction tested. Preserve identity through profile resolution. |
| M2.07 | Real automatic blocked gate verified. No case for null profile by design; missing authorized consumer and resolution path are operational gaps. |

### M3 — Remediation Engine

| Task | Evidence and remaining requirement |
| --- | --- |
| M3.01 | Generic taxonomy route committed to A Common Place; source discovery is documented, not an automatically executing research service. |
| M3.02 | Synthetic severity routing and evidence acquisition verified; no live deficient outcome exists. |
| M3.03 | Nine criterion mappings from five reviewed source methods; require actual finding-bound relevance, no fabricated prescription. |
| M3.04 | Pinned MIT source provenance reviewed previously; must recheck selected resource against actual finding and preserve license. |
| M3.05 | PFN/Intent Refinery installed instructions accessible, no QEP entrypoint; both have usable bounded design methods. Deterministic draft is not actual invocation. Need authorized portable handoff and output capture, not an assumed callable specialist service. |
| M3.06 | Private synthetic dossier generated automatically; zero live dossiers. Need authentic deficient assessment and readback. |
| M3.07 | Synthetic scoped approval/successor tests and retest planning exist. No approved real repair or independent successor assessment. M2 bridge still demands successor evidence; carry-candidate adjudication is unfinished. Do not require a fabricated repair if selected artifact qualifies. |

### M4 — Lifecycle Integration

| Task | Evidence and remaining requirement |
| --- | --- |
| M4.01 | Canonical CIE governance amendment merged at 36fb8dc; installed Charter 0.2.0 entrypoint unchanged. Candidate adoption requires exact release approval and behavioral evidence. |
| M4.02 | Shared AGENTS and CLAUDE policy implemented; no proof all host development paths load or obey it. |
| M4.03 | Existing Validate CI automatically emits candidate manifest; zero live event rows. No authenticated consumer, durable receipt or retry; retention limited to seven days. |
| M4.04 | Preflight extension candidate only; no installed lifecycle adoption, actual runner or exact report verification. |
| M4.05 | Private status projection implemented and tested; installed Mux 0.2.0 lacks QEP entrypoint. Demonstrate authorized exact-release read, unknown/stale handling and no directory mutation. |
| M4.06 | Local gate verified synthetically; no actual release runner enforcing it, no native host interception verified. Gate accepts supplied static verdict string, not bound evidence artifact. Current inventory can lag a new event. |
| M4.07 | Synthetic exact-release owner decision, expiry and veto verified; no live decision needed during audit. Caller identity is an assertion boundary, not independent authentication. Need least-privilege ownership/approval mechanism and evidence binding. |

## Root cause register

| ID | Priority / type | Evidence and diagnosis |
| --- | --- | --- |
| RC-01 | P0 process | Master Specification requires milestone completion; earlier advancement preserved unclosed exit criteria, and synthetic validation was used as a progression signal. Owner continuation authorizations did not establish operational completion. Correct acceptance discipline. |
| RC-02 | P0 integration / authorization | Sentinel intentionally excludes assessment; live gate profile_inspection_required with null profile and zero cases. No assessor consumer; installed PIA policy explicitly requires owner-authorized submissions and writes. A standing scoped QEP mode needs owner approval; preserve legacy exclusions until explicitly reconciled. |
| RC-03 | P0 implementation / runtime | Local SQLite resolve_profile and resume functions exist, but D1 bridge exposes only case/start/evidence/finding/final statements. No first-class validated D1 resolve/resume operation; no verified runnable assessment orchestrator or private transport executor across hosts. Script source availability improves Preflight path. |
| RC-04 | P0 security / implementation | Public CI generates manifests only; no authenticated consumption, acknowledgment or retry. Native Plugin Creator creation event capability unverified, so cannot assume interception. Existing Sentinel covers main founder skills and installed personal plugins, not repository plugin candidates. GitHub candidate events may expire or never reach registry. |
| RC-05 | P0 release integrity | M4 event trigger preserves existing current_release_key until reconciliation. Status projection checks that stored key but not fresh source identity, source checkpoint age or pending newer event; an old qualified release may remain apparently eligible during lag. CLI consumes a supplied static verdict string, not a validated exact-release report. This is source-inspected potential bypass, not observed misuse. Fail-closed source freshness, explicit current identity and evidence-bound verdict required before any real release. |
| RC-06 | P1 integration | M3 automatic dossier is a database materialization, not PFN/Intent Refinery execution or A Common Place live resource retrieval. No supported autonomous skills-to-skills invocation demonstrated; portable in-session method or separately authorized host invocation possible. Targeted successor carry evidence not adjudicated. |
| RC-07 | P1 operations / permission | Qualification outbox is pending after one claim; failure outbox pending with zero attempts even though recovered. Runbook deliberately avoids claiming delivery without evidence but lacks proven receipt/failure resolution workflow. Incomplete inventory root cause remains unknown. Need actionable owner-visible exception and explicit receipt or honest unknown. |
| RC-08 | P0 security / governance | D1 account-level connector permits current authorized access; least-privilege roles, caller-authenticated owner identity, private evidence retention and backup restoration unproven. No public secrets/endpoint; no grant or migration during audit. |
| RC-09 | P1 platform / scope | Installed skills are separate from repository candidates and do not automatically become global policy. Charter's ordinary assessment exclusion in PIA conflicts with universal future QEP scope; reconcile explicitly without bypassing prior governance. Workspace and out-of-catalog skills remain excluded; no proven native event hook, platform enforcement or branch rule. Coverage limits need owner-approved statement. |
| RC-10 | P1 bootstrap | Candidate qualification before release and native immutable release qualification after creation require distinct identities and explicit staging/equivalence proof. Applying release policy to QEP's own collaborator upgrades can cause a circular dependency unless a scoped non-production test/adoption path is approved. No blanket waiver, fabricated score or silent activation. |

P0 blocks safe operational progression; P1 blocks full acceptance or requires documented bounded coverage. Several P0 findings are security design issues identified by inspection; no exploit, credential misuse or incorrect production approval observed. Do not declare them fixed from this report.

## Proposed recovery plan (awaiting review)

Use existing infrastructure first. No new automation, agent, paid execution, broad portfolio assessment or external plugin update is proposed as an automatic action. Keep the existing discovery-only monitor enabled and unchanged unless owner separately directs otherwise. Explicit permissions are prerequisites, not presumed.

| Order | Work package / owner | Acceptance evidence |
| --- | --- | --- |
| R0 | Steward / owner: maintain freeze, review this audit, agree supported host/source coverage and bounded live qualification authorization. | Owner approval of scope and recovery plan; no change to rubric, original milestones or prior scores. |
| R1 | Sentinel / Steward: close M1 evidence with existing real event; verify controlled provenance privately if available; investigate incomplete-inventory run; reconcile pending qualification/failure notification with explicit owner-visible receipt or documented failure/unknown. | Correlated scheduled run, exact private intake, repeat dedupe, real failure disposition, both source access and notification outcome. If provenance unavailable, owner authorizes one minimal representative change separately; no forced plugin mutation. |
| R2 | Steward / PIA / Preflight: define one private authorized assessment consumer and exact-release profile resolution. Prefer one current-session runner using existing authenticated connector, reviewed source and validated D1 statements; then establish normal-workflow invocation. Add missing profile/resume bridge only after review. Execute actual pinned Preflight in isolated directory without executing target plugin; materialize reviewed readable script from exact plugin files, hash it, record stdout/JSON and target package hash; missing binaries or incomplete source remain blocked. | Existing live gate promoted to schema-valid blocked case with verified profile; frozen plan, actual structural evidence, exact identity and D1 readback; no mock report substituted. |
| R3 | Owner / PIA / Kepler: choose smallest representative matched comparison and genuinely independent human or separately approved model review. Reconcile PIA's scoped QEP authority with legacy exclusions and authorize exact-release writes; keep owner release approval separate. | Actual independent evidence and validated assessment or justified block, no fabricated pass; audited role/authority checks. |
| R4 | A Common Place / PFN / Intent Refinery / Software Foundry: if real deficiency established, produce reviewed resource prescription and directive using bounded methods; record actual invocation mode. Review owner repair scope before patch; reassess successor impact and required regressions, adjudicate carry evidence. | Automatic live dossier, relevant evidence and exact licensed source, owner-approved bounded repair if needed, independent successor result. If no actual deficiency, select separately authorized real case rather than fabricate failure. |
| R5 | Steward / Charter / Mux: close M4 event transport and release integrity. Use existing CI artifact and authenticated consumer in existing development path; evaluate existing Sentinel for missed events after review. Add durable acknowledgments and retries, trusted event source/current identity verification and evidence-bound release gate; establish actual supported release runner. Prepare versioned collaborator adoption with rollback and specific owner approval, no forced native host interception. | Real normal workflow automatically registers one release; replay dedupes, missed event recovered; current-release/freshness and report-binding negative tests; Mux exact-read on adopted host; authorized release gate blocks unsupported cases. |
| R6 | Steward / owner: private access, evidence lifecycle and acceptance closure. Design least-privilege transport, owner identity enforcement, evidence retention/backup/restore and negative permissions; verify actual host limitations and remaining exclusions. Reconcile all 29 task dispositions, preserve baseline and record evidence. | Explicit security/access evidence and signed acceptance review for M1–M4; only owner can lift freeze and authorize M5. |

R2–R4 can use a single existing real intake as far as evidence and permissions permit; R5 security design must be reviewed before any live external release. R1 and read-only R2 source inspection can be performed without new infrastructure after recovery approval. R5 may require owner choice if native host constraints prevent universal enforcement: adopt explicit supported-path policy or approve a secure event transport. Do not redefine the original acceptance criteria silently.

### Architecture decision options (not approved)

- Preferred minimum: existing authenticated development-session runner submits private event as part of normal authorized development, existing Sentinel catches misses, existing public CI emits safe manifests. This avoids a new server or schedule, but fully automatic cross-host delivery must be demonstrated; session instructions alone are insufficient.
- If first-line delivery requires machine transport independent of chat: evaluate an existing trusted private runner or scoped service identity with authenticated receipt, minimal event fields, idempotency and revocation. Do not place broad account credentials or private records in public CI; no new paid service or endpoint assumed. Verify feasibility and owner approval before implementation.
- Where native creation/upload interception is unavailable, document a supported controlled staging/adoption path and explicit limitations. Do not claim every manual external host action is interceptable.

### Non-negotiable recovery protections

Preserve existing installed versions, current registry/history, original rubric/weights, source provenance, case separation and approval rules. Do not disable critical veto, replace real evidence with synthetic results, grant unbounded portfolio access, backfill legacy ratings, or treat an owner-approved exception as qualification. No additional automation or independent agent. No substantive changes until owner reviews this report. The freeze concerns milestone progression and corrective implementation, not the existing read-only Sentinel's normal discovery cadence.

## Audit acceptance and next action

This audit itself is complete as a read-only investigation of the available evidence and a proposed recovery plan. Operational verification remains partial. Owner review is required before executing R1–R6, changing schedules, approving an assessment scope, modifying packages or progressing to M5. No need to approve all proposed architecture options at once; authorize R0/R1 and the smallest next action. Record evidence and disposition for each recovery work package before moving to the next.
