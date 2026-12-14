# Release policy v1.0

## Case state machine

- discovered → pending → assessing → qualified, deficient, or blocked.
- blocked → pending when missing access/evidence is resolved; critical failures may enter remediation but remain release-blocked.
- deficient → remediation_proposed → remediation_approved (owner) → reassessing (new release case linked to original).
- reassessing → qualified, deficient, or blocked. Original release case remains historical; superseded records link to the successor.
- qualified → superseded when replaced; owner may withdraw eligibility on newly verified evidence, opening reassessment.
- An owner-approved exception is an independent disposition, not a qualified state or invented score. Record scope, reason, approver, expiry/review trigger, affected evidence and platform restrictions.

Discovery is not qualification. Qualified classification gives eligibility, never automatic deployment or approval. Existing house package statuses and deployment records are distinct. Prior documented waivers (including house D-027) remain historical and do not become passed QEP assessments. Any future waiver must be explicit and release-specific. Unknown evidence and critical failures cannot be relabelled as pass. Critical failures block QEP eligibility; no waiver may bypass critical safety/platform requirements.

## Remediation severity and route

| Severity | Trigger | Route |
| --- | --- | --- |
| critical | Core functional or security failure; mandatory safety/platform violation | Block; containment and architectural/targeted safety correction with owner decision |
| high | 0–59 or 60–74; material architectural or multi-capability deficiency | Architectural review or structured upgrade respectively |
| medium | 75–84 or bounded material deficiency | Targeted patch |
| low | Non-blocking improvement on a qualified release | Backlog; optional owner-approved enhancement |
| evidence_gap | Material evidence absent | Obtain evidence; no score-based pass |

Route by highest material severity; numerical band determines default scope when no critical override. Remediation Dossier contains assessment report, resource prescription (exact source paths, mechanism, evidence, license, compatibility), implementation directive (target, bounded changes, preserve list, validation, rollback), and requalification record (new release, targeted tests, outcome). Substantive repair requires owner approval. No automatic source or plugin modification.
