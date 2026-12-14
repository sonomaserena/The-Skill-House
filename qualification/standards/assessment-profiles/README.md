# Assessment profiles v1.0

All profiles use the same rubric and critical gate. Choose the highest applicable profile for a package and record scope. A complex standalone skill may need deeper checks than a simple plugin; intensity follows consequence, integration complexity and uncertainty, not package label alone.

| Profile key | Required checks |
| --- | --- |
| standalone_skill | SKILL.md/frontmatter/name and package validity; references and provenance; instruction scope, activation/routing (proxy labelled as such), representative core task, edge/ambiguity, ordinary model comparison, graceful failure, context burden and documentation. |
| skills_only_plugin | All relevant standalone checks for each material skill, plus manifest/package validity, dependency completeness, skill selection and overlap, cross-skill handoffs, host compatibility, installation evidence where release requires it, rollback and update integrity. Sample equivalent low-risk skills with documented rationale; cover unique high-risk behavior. |
| mcp_enabled_plugin | All applicable skills-only checks plus tool schemas and contracts, authentication/authorization, least privilege, sensitive data handling, untrusted input, read/write separation, approval gates, error/timeouts/pagination, safe retry and idempotency, integration and rollback. Exercise representative success and denied/failure paths in a sandbox or authorized non-destructive environment. |

For each profile: freeze the relevant checks and baseline, verify structure before behavioral work, record budget and approval, record independent assessment, and make missing host/tool evidence explicit. Tests with external writes require separate authorization. Never run arbitrary third-party code during discovery. Host-specific restrictions remain binding.
