# M7 — Existing roles and integration boundaries

Read-only review at House revision 3df202f778c6a14b8ae5498aa13745c53ff1c60d, using the approved ASC master specification section 10, AGENTS.md, the QEP operational-readiness audit, progress register and existing code. No upstream code imported, no private registry queried, no external integrations executed.

| Existing component | ASC boundary |
| --- | --- |
| A Common Place | Public-safe method discovery under M4. No private prompts, IDs or evidence; no autonomous library change. |
| Steward, Anatomist, Architect / Workshop | Design, build, preserve, verify and prepare exact candidate evidence. No independent qualification or owner impersonation. |
| Laboratory / Evaluator | Frozen comparisons and evidence, with independence limits; M6 views separate feedback from grades. |
| Plugin Intelligence Agent / QEP | Owns release-specific profile, assessment, case state, score and remediation. Existing QEP registry remains sole authority. |
| Plugin Development Preflight | Actual structural gate where applicable. M5 checks complement it; no claim of native Preflight execution. |
| Prompt Foundry Nexus / Intent Refinery | Optional approved implementation directive and constraints; no live invocation in M7. |
| Shadow House / Collaboration Charter | Roadmap and governance; owner retains consequential approvals. |
| Ecosystem Sentinel | Existing discovery backstop; unchanged, no new monitor. |
| Software Foundry / Mux / Kepler | Technical support, read-only status projection and evaluation as authorized; no live calls in M7. |

## Reused House contracts

- [Lifecycle service](../../../qualification/lifecycle/service.py): parameterized event identity, idempotent intake, read-only exact-release projection and release gate. The synthetic test calls the same SQLite path in memory. The existing event contract has no standard field; standard 1.0 is the current case schema's fixed standard. The local handoff request includes standard 1.0 without creating a competing case identity.
- [Development event detector](../../../scripts/qep_development_events.py): registered package Git tree identity. Workshop content-addressed artifacts are proposed separately and require future reconciliation, not fabricated native or Git identities.
- [Registry contract and ACL](../../../qualification/schemas/README.md): private authoritative storage and access matrix. Local permission checks are only local protection, not proof of live authenticated ACL.
- [Assessment engine](../../../qualification/engine/engine.py) and [storage](../../../qualification/engine/storage.py): exact case, fixed profile and scoring, independent assessment; test inputs are explicitly synthetic.
- [Remediation service](../../../qualification/remediation/service.py): frozen scope, approval and new blocked successor with targeted reassessment; M7 uses existing service in isolation, carries no scores.
- [Operational audit](../../../qualification/OPERATIONAL-READINESS-AUDIT.md) and [QEP progress](../../../qualification/PROGRESS.md): owner stop remains binding; no live delivery, assessment, remediation implementation, release or QEP progression.

No new authority is granted by packaging or handoff. No other House role is replaced.
