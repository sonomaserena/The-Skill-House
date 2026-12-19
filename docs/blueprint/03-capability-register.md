# Institutional Capability Register v1.0 — consolidated working edition

Source: SH-CR-001, December 17, 2026. Approved in the planning conversation. These baseline ratings are provisional assessments of scoped evidence, not new qualification or deployment claims.

A capability is an institutional outcome; an instrument contributes to it. M0 proposed, M1 available, M2 understood, M3 integrated, M4 verified under stated conditions, M5 operational in its intended environment. This maturity scale is separate from historical milestone numbers and package lifecycle status.

| ID | Capability | Baseline |
| --- | --- | --- |
| STW-01 | Assignment interpretation | M3 |
| STW-02 | Intent and requirements engineering | M3 |
| STW-03 | Specialist coordination | M3 |
| STW-04 | Institutional continuity | M3 |
| STW-05 | Unified conversational access | M0 |
| RES-01 | Capability discovery | M3 |
| RES-02 | Source investigation and provenance | M4 |
| RES-03 | Functional reverse engineering | M4, bounded |
| RES-04 | Architectural reconstruction | M2 |
| RES-05 | Requirements recovery | M1 |
| RES-06 | Transferable mechanism extraction | M4, bounded |
| RES-07 | Knowledge-to-skill transformation | M4, bounded |
| RES-08 | Cross-domain methodological synthesis | M3 |
| WKS-01 | Original skill creation | M4, bounded |
| WKS-02 | Skill reconstruction | M3 |
| WKS-03 | Skill adaptation | M4, bounded |
| WKS-04 | Capability synthesis | M3 |
| WKS-05 | Targeted repair | M4, bounded |
| WKS-06 | Creative and intellectual fidelity | M3 |
| WKS-07 | Supporting script development | M4 |
| WKS-08 | Experience-to-skill codification | M3 |
| LAB-01 | Structural validation | M4 |
| LAB-02 | Comparative behavioral evaluation | M4, bounded |
| LAB-03 | Activation and routing assessment | M4, bounded |
| LAB-04 | Failure reproduction and regression testing | M4, bounded |
| LAB-05 | Creative quality assessment | M3 |
| LAB-06 | Experimental evidence management | M4, bounded |
| LAB-07 | Independent comparative qualification | M3, incomplete |
| LAB-08 | Host and connector diagnostics | M3 |
| LIB-01 | Canonical package preservation | M4 |
| LIB-02 | Provenance and version management | M4 |
| LIB-03 | Capability inventory | M4 |
| LIB-04 | Foundational resource preservation | M1 |
| LIB-05 | Dependency and edition reconciliation | M3 |
| LIB-06 | Institutional knowledge management | M3 |
| LIB-07 | Experience-based knowledge retrieval | M2 |
| LIB-08 | Ecosystem knowledge discovery | M3 |
| QUA-01 | Structural and packaging standards | M4 |
| QUA-02 | Plugin assessment | M3 |
| QUA-03 | Formal qualification | M3, suspended |
| QUA-04 | Evidence-grounded remediation | M3, suspended |
| QUA-05 | Security, provenance and rights review | M3 |
| QUA-06 | Release eligibility governance | M3, enforcement incomplete |
| DIS-01 | Reproducible package construction | M4 |
| DIS-02 | Versioned release preparation | M3 |
| DIS-03 | Platform-specific adaptation | M3 |
| DIS-04 | Native installation and activation verification | M3, limited evidence |
| DIS-05 | Deployment reconciliation | M3 |
| DIS-06 | Verified cross-platform distribution | M3, incomplete |
| SWI-01 | Repository compilation and inventory | M4 |
| SWI-02 | Structured repository discovery | M4, bounded |
| SWI-03 | Syntax-aware source analysis | M1 |
| SWI-04 | Semantic symbol and dependency mapping | M1 |
| SWI-05 | Context-efficient repository investigation | M2 |

Evidence basis: [handoff](../HANDOFF.md), [inventory](../../registry/inventory.json), [Workshop](../../workshop/README.md), [QEP audit](../../qualification/OPERATIONAL-READINESS-AUDIT.md), [M0 reconciliation](M0-reconciliation.md), and the founder's foundational collection. The ratings must be reconciled against actual evidence, scope, prerequisites and host availability before being elevated.

## Foundational instruments

| Instrument | Primary use |
| --- | --- |
| Universal Reverse Engineering | Evidence-based investigation |
| Reverse Spec | Behavioral specification reconstruction |
| Software Architecture Analysis | Architecture and boundaries |
| Reverse Requirements Engineering | Requirements and intent recovery |
| Skill Learning | Knowledge extraction and integration |
| Content to Skill | Experience and content transformation |
| Skill Seekers | Knowledge acquisition and skill generation research |
| OpenAI Skill Creator | Portable skill construction |
| Anthropic Skill Creator | Iterative engineering and evaluation |
| Skill Creator Pro | Lifecycle and development practices |
| Superpowers | Structured development methodologies |
| Repository Compiler | Repository compilation and intelligence |
| Tree-sitter | Syntax-aware analysis |
| Aider | Repository mapping and contextual retrieval |
| SCIP | Semantic relationships |
| Promptfoo | Comparative evaluation and assertions |
| Langfuse | Observations and traces |
| MCP Inspector | Integration diagnostics |
| Yao Meta Skill OS | Governance and lifecycle research |
| Agent Skills | Portable packaging standard |

The House cultivates expertise in discovery, reverse engineering, skill architecture, instruction design, knowledge acquisition, software intelligence, creative development, experimental evaluation, governance and cross-platform interoperability.

Essential gaps: unified conversational access, coherent reverse-engineering methodology, foundational resource reconciliation and adoption, discovery-to-development workflow, cross-platform delivery and activation, experience retrieval. Conditional: additional formal qualification infrastructure and advanced software indexing. Deferred: autonomous research and monitoring, dedicated departmental applications and runtimes.

For each material update record capability ID, owner, supporting instruments, demonstrated maturity, evidence and limits, remaining requirements, permissions and dependencies. Do not confuse possessed instruments with demonstrated institutional behavior. External contributors including Felix remain conditional on verified integration and authority.

## Updates since the baseline

The baseline table above is kept as approved. Later changes are recorded here, each with its evidence and what it still needs.

| Date | Capability | Owner | Was | Now | Evidence and limits | Still needed |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-19 | STW-05 Unified conversational access | Steward | M0 | M1 | [Steward skill](../../skills/skill-house-steward/SKILL.md) 0.1.0 exists, passes the validator and its tests, and loads from `.claude/skills/` by convention. Not behaviour-tested or host-activated. | ChatGPT edition, host load checks, a routing check |
| 2026-12-19 | LIB-07 Experience-based knowledge retrieval | Librarian | M2 | M3 | [Learning collection](../learning/README.md) with sixteen lessons and a retrieval script, wired into the validator and the Steward. Retrieval tested on synthetic and real records in unit tests only. | A fresh session that retrieves a lesson and does better because of it |
| 2026-12-19 | STW-05 Unified conversational access | Steward | M1 | M1 | ChatGPT edition [plugins/skill-house-steward](../../plugins/skill-house-steward/plugin.json) built and drift-tested against the Claude edition. Not loaded in any host, so maturity doesn't move. | Host load checks in ChatGPT and Claude Code, a routing check |
