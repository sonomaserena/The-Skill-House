# QEP progress register

Date: 2026-12-14. **Owner-directed freeze at M4.** M0 complete. M1–M4 core implementations validated; operational acceptance remains partial. M5 and M6 suspended pending owner review of the [Operational Readiness & Root Cause Audit](OPERATIONAL-READINESS-AUDIT.md).

| Milestone | Disposition |
| --- | --- |
| M0 | Complete — specification and contract validated |
| M1 | Partial — real automatic new discovery and repeat dedupe verified; controlled provenance and notification disposition open |
| M2 | Partial — real blocked profile-inspection intake verified; authorized consumer, profile resolution and actual assessment outstanding |
| M3 | Core candidate validated; automatic synthetic remediation dossier verified in private D1; live collaboration and targeted repair outstanding |
| M4 | Core candidate validated; CI event emission, private event intake and decision guards verified; automatic private delivery and installed adoption outstanding |
| M5–M6 | Suspended — owner-directed progression freeze |

## M0 deliverable traceability

| Task | Artifact |
| --- | --- |
| M0.01 | [Master Specification v1.0](MASTER-SPECIFICATION.md) |
| M0.02 | [Rubric](standards/qualification-rubric.md) |
| M0.03 | [Profiles](standards/assessment-profiles/README.md) |
| M0.04 | [Evidence](standards/evidence-standard.md), [release policy](standards/release-policy.md) |
| M0.05 | [Registry contract](schemas/README.md), [schema](schemas/registry.schema.json) |
| M0.06 | Master specification ownership and registry access matrix |
| M0.07 | Master specification consolidation section; QEP-D001 |

## Existing Ecosystem Sentinel pilot — first recorded scheduled discovery

2026-12-14 UTC. Existing hourly, read-only task is active; first recorded scheduled execution completed. Schedule occurrence 08:55:37 UTC, actual start 09:25:26 UTC, completion 09:25:41 UTC. Source: authorized automation run history and its first result, verified as a recorded completed run; inventory outcomes are reported by the scheduled executor, not an independent replay. Aggregate public-safe summary: 33 personal plugins checked, 33/33 identity/release baseline matched, 0 new plugins and 0 changed releases. No external assets modified according to the report. Raw task IDs, baseline IDs and result remain private in the authorized automation surface; no duplicate task created.

| M1 task | Evidence or remaining work |
| --- | --- |
| M1.01 | Initial baseline and 33/33 match reported; transfer/reconcile into private durable registry still needed. |
| M1.02 | Skill inventory source not connected. |
| M1.03 | Active hourly configuration and first scheduled reconciliation recorded; keep existing task. |
| M1.04 | Release identifier comparison reported; real changed/new detection untested. |
| M1.05 | Durable checkpoints and duplicate prevention unverified. |
| M1.06 | Scheduled personal-plugin access reported; workspace plugins and standalone skills outside pilot; other sources unverified. |
| M1.07 | Exception policy present in pilot; actionable failure delivery not tested. |
| M1.08 | Controlled creation/update and repeat-run dedupe not yet demonstrated. |

This is pilot feasibility evidence only. No assessment scores, live private registry, remediation routing, native creation webhook or delivery guarantee established.

## Validation history

- Candidate `a8c9477`: GitHub Validate run 49258023548 passed structural validation (0 errors, 11 existing advisories) and all 37 tests, including three M0 contract tests. Markdown failed on an extra blank line in the house decision register; corrected in follow-up. Added QEP-specific Markdown/link checks to the existing unit-test suite.

- Follow-up `6449953`: structural validation passed; added documentation test exposed spacing in the roadmap and changelog. Corrected heading/list spacing and paragraph breaks; no policy changes.

- Candidate `b58535d`: GitHub Validate run 49258246040 passed all steps, including house structural validation, 38 unit tests (four QEP tests), house Markdown and QEP Markdown/link checks. M0 acceptance criteria met; no runtime capability claimed.

## Milestone closeout

M0 / 2026-12-14: Complete. Evidence: validated candidate `b58535d` and [CI run](https://github.com/sonomaserena/The-Skill-House/actions/runs/49258246040). Remaining limitations: no live registry, no assessment engine, physical Factory migration remains separate; M1 pilot is partial. Next: M1 remaining discovery, storage and deduplication work.

## M1 implementation and direct verification — 2026-12-14

Private D1 registry provisioned in the authorized account; no public endpoint and no live records in Git. Imported the original pilot baseline and independently compared all 33 personal plugin IDs/releases (33 matched). Integrated 14 founder-owned standalone skills from a pinned main commit and complete Git tree. Direct repeat snapshots yielded zero new/changed items and zero live notifications. Registry checkpoints persisted across separate calls (plugin revision 3, skill revision 2). Existing hourly task updated in place to use the same runbook; schedule preserved and no run triggered.

| Task | Disposition and evidence |
| --- | --- |
| M1.01 | Verified — 33/33 pilot releases matched direct personal enumeration; private baseline persisted. |
| M1.02 | Verified — 14 founder-owned standalone skills ingested; Git tree SHA identifies each package revision. |
| M1.03 | Verified configuration and prior recorded run; existing task updated, cadence unchanged. |
| M1.04 | Verified directly — isolated synthetic creation and same-version release change generated one new and one changed result. |
| M1.05 | Verified directly — repeated snapshot produced zero new/changed events, two unique release outbox rows, durable checkpoint and rejected stale write. |
| M1.06 | Partial — original scheduled personal access evidenced; new D1/GitHub scheduled access unverified. Workspace and uncatalogued skills excluded. |
| M1.07 | Partial — blocked run retained checkpoint, repeated failure produced one outbox row, atomic claim yielded 1 then 0; external delivery unverified. |
| M1.08 | Partial — controlled synthetic changes verified directly and automatically exercised by existing push CI; no real changed artifact witnessed by automatic monitoring. |

Branch implementation candidate 407f13c: [Validate run 49262234736](https://github.com/sonomaserena/The-Skill-House/actions/runs/49262234736) passed house validation, unit tests and Markdown checks. Private D1 schema executed successfully, including migration to bind creation to the unique run ID; same-timestamp replay yielded zero changes. No plugin, real skill package, schedule or release modified.

M1 core is suitable for integration under D-014. Formal M1 completion criterion remains open: automatic discovery of a real controlled change with repeat notification suppression, authenticated scheduled access to the new backend, and observed exception delivery. M2 intake promotion, full schema-qualified assessment records, and profile inspection are not implemented. Private account authentication verified; service-role isolation, backup and retention review remain open.

## Next action

Use the [Sentinel runbook](sentinel/README.md) for direct discovery whenever requested. Do not add or depend on scheduled runs to advance implementation. Obtain automatic changed-artifact and delivery evidence through an authorized normal development event and/or the existing pilot when available; record the exact evidence before declaring M1 complete. M1 evidence remains open. Owner subsequently authorized proceeding to M2.

## M2 implementation and direct verification — 2026-12-14

Owner authorized M2 while preserving the M1 operational evidence gap. The [qualification engine candidate](engine/README.md) implements the fixed QEP rubric, profile/risk check matrix, immutable evidence, exact-release case identity, matched comparator plan, independent assessment gate, critical override, schema validation, append-only case history and private D1 storage/statement bridge. No live package was modified or rated, and no agent or scheduled task was launched.

| Task | Disposition and evidence |
| --- | --- |
| M2.01 | Candidate integration — PIA QEP mode documented separately; installed release and existing PIA policy unchanged pending authorized release. |
| M2.02 | Adapter verified against fixture; actual Plugin Development Preflight CLI/source inspected at exact release; archive download blocked by runtime, actual script execution remains unverified. |
| M2.03 | Verified in synthetic tests — standalone, skills-only and MCP-risk profiles plus escalation by risk; unresolved metadata blocks classification. |
| M2.04 | Verified in synthetic tests — evidence binding, nine ratings, score bands, independence, critical and structural veto, immutable history, blocked-case resume. D1 rejects unsupported qualification. |
| M2.05 | Matched artifact/ordinary-model plan and independent comparison gate implemented and tested; no empirical model comparison or independent judgment run. |
| M2.06 | Verified — initial case unique per immutable Sentinel release and standard; private evidence/plan links and optimistic revision guard. |
| M2.07 | Verified directly in D1 — automatic intake trigger creates a blocked case for resolved profile and blocked profile-inspection gate for unknown profile. Repeat discovery produced no duplicate; historical intake backfilled without scoring. |

CI candidate 1f5b822 failed five tests due to a comparator ID mismatch; corrected in 55a9719 (run 49265656473 passed). Candidate ee934e0 passed run 49265935772; added final-score storage guard and blocked-case continuation. Candidate df84673 passed [Validate run 49266264717](https://github.com/sonomaserena/The-Skill-House/actions/runs/49266264717) including 51 total unit tests, house validator and Markdown. Synthetic tests only; no scores in production.

Private D1 migration succeeded. Isolated synthetic discovery: one new plugin and one changed skill, then zero on replay; two blocked gates, one known-profile case, one unresolved profile. Historical synthetic intake backfill brought total to four synthetic gates and three known-profile cases. Direct synthetic forged 100-point qualification rejected by D1; case remained blocked with null score. Direct current live inventory: 33 plugins and 14 founder-owned skills, zero new or changed, no production cases. D1 bridge verified against the same SQL locally in CI, not exercised with a scored live record.

Engineering acceptance demonstrated for controlled automatic blocked intake. Full M2 operational acceptance remains open: real changed-release intake, actual pinned Preflight execution, installed PIA integration under owner release gate, authorized independent comparison, and production D1 write/readback of validated assessment. M1 operational acceptance remains open. Do not claim qualification or operational release; no historical portfolio assessment. Service-role isolation and retention/backup review remain outstanding.

## M2 continuation

Use the engine runbook for authorized exact-release assessments. Next development milestone is M3 remediation, subject to owner direction; retain both M1 and M2 operational evidence gaps for qualification and M5.

## M3 implementation and direct verification — 2026-12-14

Owner authorized M3 while preserving M1 and M2 operational acceptance requirements. [Remediation engine](remediation/README.md) adds transactional deficiency routing, reviewed generic resource mappings, private four-part dossiers, immutable scoped directives, explicit repair approval and same-artifact successor links. A Common Place's public-safe qualification discovery route was added on main at a4fe0af. No real artifact changed, no independent agents, and no new automation.

| Task | Disposition and evidence |
| --- | --- |
| M3.01 | Implemented — public-safe qualification discovery route in A Common Place, taxonomy-only adapter and progressive primary-source retrieval protocol. Public catalog documentation/link verified; no applicable push CI on the documentation branch. |
| M3.02 | Verified — deficient, critical and evidence-acquisition routes, severity precedence, unsupported diagnosis and qualified-release exclusion. |
| M3.03 | Verified — all nine rubric criteria mapped to relevant candidate mechanisms; resource prescription requires a finding with supported failed evidence. |
| M3.04 | Verified for initial mapping — inspected five Superpowers primary skill entrypoints and archived MIT LICENSE at immutable A Common Place snapshot 68842e8. Exact paths, provenance, mechanism, compatibility and verification recorded. No efficacy claim or upstream execution. |
| M3.05 | Candidate integration — reviewed actual PFN and Intent Refinery instruction contracts; deterministic draft and frozen scope implement preserve, approval, Must/Default/Open and bounded change. Installed collaborators not invoked or modified. |
| M3.06 | Verified — automatic four-part private dossier, schema-compatible remediation reference, one dossier per final case revision; immutable directive scope and approval. |
| M3.07 | Candidate verified — targeted retest/carry-candidate planner and same-artifact successor guard; no score carry, required independent successor evidence remains. Actual owner-approved repair, carry-forward evidence adjudication and final reassessment remain open. |

Candidate 1a55523 passed Validate run 49268150766. Candidate 2da8fb3 passed [Validate run 49268960910](https://github.com/sonomaserena/The-Skill-House/actions/runs/49268960910), including the new nine remediation tests. Private D1 migrations succeeded. A synthetic 80-point deficient case automatically produced a proposed targeted-patch dossier with one MIT-licensed reviewed method, exact source path and four required sections. Replay produced no changes or duplicate dossier. Unapproved successor link and approval without frozen scope rejected. An isolated synthetic approval and frozen scope linked a subsequently observed new release of the same artifact; new case remained blocked with null score; duplicate link rejected. Zero live dossiers. Synthetic fixture judgments and approvals are not genuine independent assessments or owner decisions.

M3 engineering acceptance demonstrated by automatic synthetic deficient-case dossier in the actual private registry. Full operational acceptance remains open for a live evidence-supported deficient artifact, actual PFN/Intent Refinery collaboration, authorized substantive repair, targeted successor assessment and evidence-grounded result. M1 and M2 outstanding acceptance requirements remain unchanged. No platform release, no historical bulk assessment, no paid calls or scheduled executions. Service-role isolation and backup/retention review remain open.

## M3 continuation

Next development milestone M4 is subject to owner direction. Preserve outstanding operational requirements for M1–M3; M5 remains the end-to-end release gate.

## M4 implementation and direct verification — 2026-12-14

Owner authorized M4 while preserving all M1–M3 operational acceptance requirements. [Lifecycle runbook](lifecycle/README.md) adds universal development obligations, exact-release events, existing-workflow candidate detection, transactional private intake, read-only status projection, structural-plus-owner release gating and bounded exceptions. Existing Sentinel remains the reconciliation backstop. No new scheduled automation, agents, paid calls, installed plugin changes or production approval.

| Task | Disposition and evidence |
| --- | --- |
| M4.01 | Implemented at canonical governance source — CIE-QEP-001 universal amendment added in the private CIE repository; linked from Charter candidate while preserving original roster, ranks, leads and source snapshots. Canonical main confirmed at 36fb8dc; installed adoption pending. |
| M4.02 | Implemented — AGENTS.md and CLAUDE.md require exact-release intake in normal development, private evidence, owner gate and Sentinel fallback. Corrected outdated repository visibility guidance to the verified public status; no visibility change. |
| M4.03 | Verified — existing Validate workflow emits public-safe package tree change manifest on push/PR and uploads it; real temporary Git repository fixture detects same-version content change. No private CI credential or consumer; automatic push-to-D1 delivery remains outstanding. |
| M4.04 | Candidate implemented — actual installed Preflight v1.0.0 source inspected at current release; additive extension contract, deterministic gate and normal development event handoff. Installed source unchanged; actual Preflight execution remains open. |
| M4.05 | Candidate implemented — exact identity/release read-only status projection, named D1-row compatibility and Mux candidate contract in canonical CIE. No name-based joins, directory writes or installed Mux invocation. |
| M4.06 | Verified supported local gate logic — read-only release-check command and shared D1 query/decision service require structural pass, supported qualification and release-specific owner decision. Existing CI check remains; no GitHub branch protection change or native Plugin Creator interception asserted. |
| M4.07 | Verified synthetic — immutable decisions bound to exact case revision and release, separate approval, noncritical time-bounded override, critical/missing-evidence veto, expiry/withdrawal and stale-release rejection. Caller verifies owner identity; production service-role isolation remains outstanding. |

Initial candidate 86f5832 emitted the CI manifest successfully but failed one override-validation test; corrected in d3bc4ac (Validate 49280400642 passed). Candidate 257de4a passed Validate 49280649067, including 69 total tests. Candidate 930a88c passed [Validate 49280949183](https://github.com/sonomaserena/The-Skill-House/actions/runs/49280949183), adding named D1-row support. CIE candidate files were compared against the exact base: original contents preserved with additive links/amendment and readiness contract; both new reference files read back; no applicable CIE push CI. CIE main verified.

Private D1 migration succeeded. Isolated synthetic event submitted twice yielded one intake event and blocked case; no complete checkpoint advanced. Unsupported blocked-case approval rejected. A synthetic qualified case had zero approval before explicit synthetic decision, then recorded approval and withdrawal; decision mutation rejected. Zero live release decisions. Synthetic judgments and decisions are test records only, not actual independent assessments or owner approvals. Unit tests additionally exercise override expiry, missing/critical evidence, stale current identity, wrong owner, structural verdict and actual Git tree comparison. The M4 CLI checks a supplied observed static verdict; it does not run the real Preflight or independently authorize a release.

Engineering acceptance demonstrated for development-event production, direct private intake and release-decision guards. Full M4 operational acceptance remains open: automatic authenticated event transfer from public CI/native creation workflows, installed Charter/Mux/Preflight adoption and live gate enforcement. Existing Sentinel coverage/notification evidence remains M1 work. Preserve M2 actual Preflight, independent matched comparison, installed PIA and production assessment readback; preserve M3 actual PFN/Intent Refinery collaboration, authorized live repair and independent targeted successor assessment. No credential provisioning, private records in Git, external platform release or historical bulk assessment. Service-role isolation and backup/retention review remain outstanding.

## M4 continuation

Next development milestone M5 is subject to owner direction. Establish actual end-to-end evidence using proportionate, authorized representative artifacts before declaring QEP operational. Do not treat synthetic CI success, repository governance amendments or a candidate adapter as installed behavior. Resolve outstanding M1–M4 evidence; M5 remains the release gate.

## Operational readiness intervention — 2026-12-14

Owner suspended progression and authorized read-only audit only. See [audit v1.0](OPERATIONAL-READINESS-AUDIT.md) for all 29 task dispositions, ten root causes and proposed dependency-ordered R0–R6 corrective actions. Main M4 Validate run 49281265210 subsequently completed successfully. Actual scheduled reconciliation and direct private readback show 34 personal plugins and 14 standalone skills, one real new artifact detected, subsequent repeat zero new/changed, one live blocked gate awaiting profile inspection, no live case or plan, no live dossier, no live release decision and zero live development-event rows. One qualification notification claimed but delivery unknown; one earlier inventory-failure exception pending and unclaimed. Existing scheduled access to D1/GitHub/personal plugin enumeration now corroborated. Controlled creation provenance and confirmed actionable delivery remain open. M2 literal blocked outcome verified; assessment consumer and remaining tasks open.

Current installed PIA instructions explicitly require separately authorized production submissions and writes, forbid autonomous portfolio discovery and exclude Charter from ordinary production assessment. Installed Preflight source script is directly readable; actual execution remains unverified. Current installed collaborator entrypoints do not contain QEP integration. M4 candidate manifest lacks authenticated consumer and release gate lacks proven source freshness and exact report binding. No actual unsafe approval observed. No code, private registry, installed plugin, schedule, permission or artifact mutation performed during audit. Historical implementation evidence remains valid within its scope.

**Stop condition:** no M5/M6, substantive corrective changes, new automations, independent agents or external releases until owner reviews the audit and authorizes a bounded recovery action. Existing read-only Sentinel remains unchanged. Original acceptance criteria preserved.
