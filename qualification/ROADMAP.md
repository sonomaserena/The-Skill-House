# QEP Master Implementation Work Plan v1.0 — repository edition

Approved for development, December 14, 2026. This Markdown edition preserves the approved work plan's substantive requirements and milestone IDs; original formatted DOCX remains the source document. Current dispositions live in [PROGRESS.md](PROGRESS.md). Project home: The Skill House; core collaborators: A Common Place and The Collaboration Charter.

Purpose, approved decisions, ownership, qualification standard, permanent artifact lifecycle, dossier, automation architecture and development consistency rules are preserved in the [master specification](MASTER-SPECIFICATION.md), [decision register](DECISIONS.md) and [standards](standards/qualification-rubric.md). Original proposed directory layout is reconciled to qualification/; folders for later engines, templates, scripts and integrations will be added when used.

## M0 — Foundation & Specification

- M0.01 Create the QEP Master Specification.
- M0.02 Define the 100-point rubric, thresholds and critical failure overrides.
- M0.03 Establish profiles for standalone skills, skills-only plugins and MCP-enabled plugins.
- M0.04 Define qualification states, remediation severity and evidence rules.
- M0.05 Design the private qualification registry, schemas and access boundaries.
- M0.06 Record ownership, permissions and approval boundaries.
- M0.07 Document Master Skill Factory’s consolidation into The Skill House.

Deliverable: QEP Master Specification v1.0; registry schema; decision and progress registers.

Completion: governing standard documented, internally consistent and implementation-ready.

## M1 — Ecosystem Sentinel

- M1.01 Establish and verify the existing plugin inventory baseline.
- M1.02 Connect The Skill House inventory as a skill discovery source.
- M1.03 Configure or verify hourly plugin inventory reconciliation.
- M1.04 Detect newly created artifacts and changed release identifiers.
- M1.05 Implement durable checkpoints and duplicate-notification prevention.
- M1.06 Verify scheduled tool access and document coverage gaps.
- M1.07 Establish actionable monitoring failure notifications.
- M1.08 Demonstrate automatic discovery using one controlled creation or update.

Deliverable: operational discovery monitor and private artifact inventory.

Completion: a new artifact is detected without manual invocation; repeat run does not duplicate notification.

## M2 — Qualification Engine

- M2.01 Upgrade Plugin Intelligence Agent with the QEP rubric.
- M2.02 Integrate Plugin Development Preflight for structural checks.
- M2.03 Implement complexity-based assessment profiles.
- M2.04 Establish evidence collection, scoring and missing-evidence handling.
- M2.05 Introduce proportionate comparisons against ordinary model performance.
- M2.06 Tie qualification records to exact artifact releases or content hashes.
- M2.07 Connect Sentinel discovery to automatic assessment intake.

Deliverable: Qualification Engine and standardized assessment reports.

Completion: a detected artifact receives an evidence-supported assessment or explicit blocked status.

## M3 — Remediation Engine

- M3.01 Extend A Common Place with qualification-specific resource discovery.
- M3.02 Develop deficiency classifications and remediation routing rules.
- M3.03 Map diagnosed problems to candidate resources and methodologies.
- M3.04 Inspect relevant primary sources and licenses before prescribing a solution.
- M3.05 Integrate Prompt Foundry Nexus and Intent Refinery.
- M3.06 Create the Remediation Dossier and implementation directive templates.
- M3.07 Implement targeted reassessment after approved changes.

Deliverable: diagnostic report, resource prescription, implementation directive and requalification record.

Completion: a deficient artifact automatically receives a relevant, evidence-grounded remediation package.

## M4 — Development Lifecycle Integration

- M4.01 Amend The Collaboration Charter with universal qualification policy.
- M4.02 Extend The Skill House AGENTS.md and CLAUDE.md instructions.
- M4.03 Integrate qualification checks into GitHub Actions.
- M4.04 Update Plugin Development Preflight and applicable development workflows.
- M4.05 Integrate Mux with qualification status discovery.
- M4.06 Establish required release checks where supported.
- M4.07 Implement owner overrides and documented exceptions.

Deliverable: embedded qualification requirements across supported development environments.

Completion: normal workflows initiate qualification automatically; Sentinel reconciles missed events.

## M5 — End-to-End Operational Qualification

- M5.01 Select a representative standalone skill and plugin.
- M5.02 Demonstrate automatic detection and qualification.
- M5.03 Demonstrate deficiency-based remediation routing.
- M5.04 Verify report and implementation prompt generation.
- M5.05 Authorize and implement one targeted improvement.
- M5.06 Reassess affected capabilities only.
- M5.07 Verify notifications, deduplication and registry updates.
- M5.08 Record operational readiness and remaining coverage limitations privately.

Deliverable: QEP v1.0 operational release and evidence report.

Completion: complete lifecycle works without manual initiation; approval points and limitations documented.

## M6 — Institutional Learning

- M6.01 Develop ecosystem qualification dashboard.
- M6.02 Introduce historical qualification and improvement records.
- M6.03 Identify recurring development deficiencies.
- M6.04 Measure which remediation techniques produce improvements.
- M6.05 Feed validated findings into The Skill House methodologies.
- M6.06 Introduce prioritized legacy-plugin assessments.
- M6.07 Establish periodic rubric and remediation mapping review.

Deliverable: institutional learning register and quality intelligence dashboard.

Completion: accumulated evidence informs future development standards.

## Consistency rules

Milestone discipline; progress continuity; decision preservation; proportionate testing; evidence integrity; controlled expansion; minimal redundancy; cost efficiency; completion authority; cross-platform continuity. Update progress after meaningful sessions; close when criteria are met. Preserve shared handoffs. Use deterministic checks before model evaluations. No generic test batches.

## Reusable session directive

Continue QEP according to the approved Master Specification and Implementation Work Plan. Review roadmap, progress, decisions and repository files. Execute the next incomplete milestone in sequence, preserve approved functionality and responsibilities, consolidate Master Skill Factory without redundant infrastructure, apply proportionate acceptance validation, update documentation and progress and report changes, evidence, limitations, disposition and next action.

## Closeout template

Milestone / date; disposition (Complete / Partial / Blocked); evidence / commit / report; remaining limitations; next action.

## Original checkpoint

Existing hourly read-only Ecosystem Sentinel pilot: verify configuration, scheduled access, baseline coverage and durable checkpoints in M1. Do not duplicate the task. Automatic skill discovery, assessment, remediation and registry integration remain unverified; workspace plugins and skills outside tracked sources may require additional discovery sources. No native plugin creation webhook verified.
