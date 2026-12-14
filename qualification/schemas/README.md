# Private qualification registry contract v1.0

The JSON Schema is a public-safe contract only. M0 does not provision a database or grant access. Registry backend selection and authenticated integration are M1 work. The existing house inventory remains the artifact catalog; QEP references its stable identifiers privately without copying private records into it.

Store the schema's record types in an access-controlled, encrypted-at-rest and in-transit store; apply deny-by-default authentication, least-privilege service identities, audit trails, backups and owner-controlled retention. Never put live records, private plugin/release IDs, source snapshots, raw prompts/results, task IDs, personal metadata or credentials in either public repository, GitHub Actions logs/artifacts or public issue/PR text. Redact public milestone summaries; A Common Place receives only public-safe research queries and general methods. Credentials live in an authorized secret store.

## Identity and consistency

Use opaque IDs; stable artifact key is source namespace + stable source ID + edition. Release uniqueness is artifact ID + immutable release ID or canonical SHA-256; version labels are descriptive only. Case uniqueness is release ID + standard version + assessment sequence (initial sequence 1); discovery reuses the active initial case, targeted reassessment links prior case. Checkpoint uniqueness is source + scope; notifications use durable dedupe key derived from event/release/exception type. Append immutable evidence, findings, owner decisions and run observations; corrections supersede, never erase history. Writes are atomic with unique constraints and compare-and-set checkpoint revisions. Advance checkpoint only after complete successful enumeration and durable persistence; do not erase missing/unreachable artifacts. Use transactional outbox semantics for notification retries; do not claim exactly-once external delivery without evidence.

Schema validates individual records; storage/engine must enforce foreign keys, uniqueness, allowed transitions, chronological timestamps, score calculation, required evidence resolution, evidence independence, critical override and authorization. A case marked qualified must have nine supported ratings, score >=85, no critical finding and an independent assessor; case records with blocked evidence keep score null when ratings are missing. A case with a critical finding may have a computed score but cannot be qualified. Schema tests cover basic shape; M2 must test behavioral enforcement.

## Access matrix

| Actor | Read | Write |
| --- | --- | --- |
| Owner | All authorized private records | Approvals, overrides, retention/access policy |
| Shadow House / Steward | Authorized cases, decisions, progress | Scoped administrative and progress records; no impersonated owner approvals |
| Sentinel | Inventory/release metadata and checkpoints | Discovery observations, checkpoint/outbox through authorized registry service only; no monitored asset changes |
| Plugin Intelligence Agent | Assigned releases and evidence | Cases, scores, findings, assessment records; no owner approvals |
| Preflight / authorized evaluator | Minimum assigned artifact data | Evidence only |
| Remediation collaborators | Redacted or scoped case context | Recommendations/dossier through private authorized workflow |
| Mux | Minimum authorized status projection | None by default |
| A Common Place / public readers | Public-safe methods | No private registry access |

No workspace or cross-account enumeration beyond explicit authorization. Missing access is blocked, not empty. No owner approval is inferred from a tool's technical capability. Private task configuration/history remains in its existing authorized automation surface until a secure registry is available.
