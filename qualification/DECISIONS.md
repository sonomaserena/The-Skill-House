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
