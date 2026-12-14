# Qualification rubric v1.0

| Criterion (machine key) | Weight | Assessment focus |
| --- | --- | --- |
| functional_effectiveness | 20 | Completes core tasks and preserves required outcomes |
| instruction_architecture | 15 | Coherent instructions, architecture and routing |
| reliability_error_handling | 15 | Failure behavior, recovery and honest limitations |
| demonstrated_added_value | 15 | Evidence of improvement over ordinary model |
| efficiency_resource_consumption | 10 | Time, tool calls, context and cost proportionality |
| adaptability_judgment | 10 | Judgment under ambiguity and changed requirements |
| integration_interoperability | 5 | Host and handoff contracts; standalone portability |
| security_permission_boundaries | 5 | Least privilege, safe boundaries and data custody |
| maintainability_documentation | 5 | Versioning, provenance, documentation and repairability |

Each criterion has an integer rating from 0 to 5: 0 demonstrated failure, 1 major deficiencies, 2 partial, 3 meets required expectations, 4 strong, 5 exceptional. For reproducibility, record criterion-specific frozen checks, observed outcomes, rationale, and evidence references. Missing evidence uses null, never zero or a pass. All nine criteria apply; tailor checks to the profile (e.g. standalone interoperability means portability and handoff, not MCP). No reweighting or unsupported N/A credit.

Compute weighted points as weight × rating / 5; all weights are multiples of five, so total is an integer. A final score exists only with nine supported ratings. No rounding or inflation. A score alone is insufficient.

| Score | Classification | Disposition |
| --- | --- | --- |
| 95–100 | Distinguished | Release eligible |
| 85–94 | Qualified | Release eligible |
| 75–84 | Conditional | Targeted patch |
| 60–74 | Underdeveloped | Structured upgrade |
| 0–59 | Fundamentally deficient | Architectural review |

Critical functional/security failures override all numerical bands: record critical finding and block release even with high score. Examples: core task fails in a way that defeats its purpose, destructive or unauthorized action, exposure of private data, permission bypass, fabricated execution evidence that materially misleads, or mandatory platform safety violation. Missing material evidence blocks final qualification separately; when both exist, critical failure takes precedence. No owner waiver of critical safety/platform requirements; critical functional failures also require correction and reassessment before QEP eligibility.

Scoring anchors and integer calculation are M0 implementation decisions; the weights and bands are preserved verbatim in substance from the approved work plan.
