# 08 — Failure Recovery

Status: subordinate foundation reference. Synthesized mechanisms from SP-03/10 and SK-09; SP-12 contributes evidence-bounded diagnostic discipline without transcript export. Governing runtime and authorized scope prevail.

## Trigger and contract

Activate only when a requirement, operation or verification check fails. Input: exact failed ID, observed error/defect, prior evidence, dependency graph, authority/capability and budget. Output: failure classification, evidence-backed cause or explicitly provisional hypothesis, affected IDs, bounded repair proposal, new attempt receipt, retest verdict and stop reason. No automatic self-modification, rollback of completed external actions, new permissions, or expansion of scope.

## Bounded sequence

1. Inspect the latest evidence. Classify missing input, permission/capability, contract mismatch, tool failure, evidence failure or output defect. Reproduce only safely and when authorized; a transcript/path that is absent is not evidence. Do not invent root cause.
2. Identify the smallest affected operation and downstream dependents. Preserve verified unrelated work. If reviewer feedback is unsupported or outside scope, record why and decline it. Do not blindly apply suggestions.
3. Choose one specific, authorized, reversible correction based on evidence; record intended test and changed assumptions. Retry only if the cause or a discriminating test justifies a different action. Default maximum two targeted repair attempts per operation, lower if task budget dictates. Repeated identical failure stops; permission denial, unsupported capability, irreversible or prohibited action is not retried by default. Never duplicate a completed side effect.
4. Retest against the original criterion with new proof for the actual attempt and revision. Invalidate stale dependent proof when prerequisite changes; preserve prior attempt records. Do not alter frozen criteria to pass. Send back to 02.
5. Stop at success, budget, repeated failure, unresolved diagnosis or approval boundary. Report what was verified, failed and blocked, what evidence or permission would resolve it, and the next permitted action.

Permitted tools: only previously authorized reversible repair and verification tools. No export of private transcripts. Acceptance: F03/F04/F08/F11/F13, D06–D08.
