# QEP Master Specification v1.0

Date: 2026-12-14. Governing foundation derived from the approved Master Implementation Work Plan v1.0. Operational release remains M5. Normative details are in the linked standards; the roadmap is the scope authority. Existing house decisions remain binding unless explicitly amended by the owner.

## Purpose and scope

Every new or substantively updated owned standalone skill, skills-only plugin or MCP-enabled plugin is subject to qualification. Assess exact releases, identify deficiencies, recommend evidenced repairs and reassess changed capabilities. Initiation must not depend on the owner remembering. Legacy artifacts are prioritized at M6; no retroactive claim of qualification or revocation of prior approvals. A changed instruction, tool contract, dependency, permission, workflow or behavior is substantive. Metadata-only edits may be logged without full reassessment if evidenced; uncertain changes enter triage.

## Lifecycle and architecture

1. Creation/update is observed by an event or hourly Sentinel reconciliation.
2. Resolve a stable artifact identity and immutable release ID or reproducible content hash; register a case keyed by artifact, release, and standard version. Duplicate discovery updates observations without opening duplicate cases.
3. Select the applicable profile, freeze task cases and acceptance criteria, run deterministic Preflight first. Plugin Intelligence Agent leads assessment independently of the builder; use evidence vocabulary and proportionate baseline comparisons.
4. Record rubric scores, missing evidence and critical findings. Route a qualified release to eligibility; blocked releases wait for missing access/evidence; deficient releases route to diagnosis and remediation.
5. A Common Place researches public-safe resource candidates, exact source paths, mechanisms, provenance and licenses. Private problem statements must be minimized/redacted before research; private dossier remains private.
6. Produce Qualification Assessment Report, Resource Prescription, Implementation Directive and Requalification Record. Prompt Foundry Nexus writes the directive; Intent Refinery calibrates its constraints. Owner approves substantive repair and external changes; Software Foundry supports implementation.
7. Register the new release, reassess impacted capabilities plus relevant regressions, carry forward evidence only with a reason and verified unchanged scope. Never carry forward an earlier score automatically.
8. Update private records, notify actionable exceptions, and feed validated general lessons into the house at M6.

Event-driven intake and embedded instructions are primary; hourly reconciliation is a backstop. Use stable IDs, durable checkpoints, idempotent writes, exception-only notifications and explicit coverage gaps. No native plugin creation webhook is verified. Structural checks run deterministically; model execution needs authorization. No paid calls or independent agents without the specific approval required by house D-018 and D-022.

## Ownership and boundaries

| Component | Responsibility |
| --- | --- |
| The Skill House | Development home, infrastructure, skill lifecycle |
| The Shadow House | Oversight, roadmap, milestone accountability |
| The Collaboration Charter | Ecosystem governance and qualification policy |
| Ecosystem Sentinel | Discovery, reconciliation, monitoring |
| Plugin Intelligence Agent | Assessment, scoring, diagnosis |
| Plugin Development Preflight | Structural and technical validation |
| A Common Place | Remediation research and resource discovery |
| Prompt Foundry Nexus | Implementation directive generation |
| Intent Refinery | Directive precision and constraint calibration |
| Software Foundry | Technical implementation support |
| Mux | Artifact navigation and qualification status |
| Kepler | Complex evaluation and uncertain decision support |

These are architectural assignments, not assertions of live integration. The owner retains approval for substantive patches, platform release, external mutation, paid work and agent batches. Sentinel is read-only with respect to monitored assets. Assessors may write evidence and cases only in authorized private storage; builders do not adjudicate their own qualification. The Steward can make reversible implementation decisions and record them; validated repository merges follow house D-014. Owner overrides are governed by [release policy](standards/release-policy.md). No override can waive a critical safety/platform requirement.

## Standards and contracts

- [Rubric](standards/qualification-rubric.md): fixed 100-point weights, exact thresholds, critical precedence.
- [Assessment profiles](standards/assessment-profiles/README.md): required checks by artifact and risk.
- [Evidence](standards/evidence-standard.md): provenance, independence, missing evidence, targeted reassessment.
- [Release policy](standards/release-policy.md): case states, severity, authorization and release gates.
- [Registry](schemas/README.md): data and access contracts; no private data in Git.

## Consolidation

Master Skill Factory is being absorbed into The Skill House as approved. Reuse the house inventory, research workflow, Adaptive Skill Creator, Workshop and Laboratory. The Factory has no separate strategic authority or parallel engine. Physical migration remains a separate preserve/inventory/reconcile/absorb/validate/dissolve operation; do not delete or archive the source before preservation, validation and owner approval. QEP does not perform that migration at M0.

## Development discipline and release

Complete one milestone against its documented acceptance criteria. Maintain decisions, progress and handoffs for ChatGPT, Claude, Codex and Claude Code. Prefer targeted, deterministic checks; avoid generic agent batches. Record what is verified, observed, reported, inferred and unknown. M0 establishes standards and schemas; M1 establishes monitoring; M2 assessment; M3 remediation; M4 lifecycle integration; M5 operational release; M6 institutional learning. Preserve prior approved behavior and backlogged features. See [roadmap](ROADMAP.md).
