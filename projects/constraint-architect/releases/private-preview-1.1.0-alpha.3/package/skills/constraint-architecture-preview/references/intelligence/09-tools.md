# 09 — Tool Intelligence

Subordinate capability selection mechanism from CE-11/16, AWS-03 and CE-13 (offline infrastructure reference only). A skill does not create tools or permissions. The host and current user control allowed actions.

## Activation and contract

Use immediately before material tool-dependent operations and whenever a tool result is ambiguous, stale, failed or inconsistent with the plan. Skip tasks that require no tools. Input: operation ID, requirement IDs, expected effect, allowed scope, actual exposed tools and schemas, available permissions, prerequisite proof and risk. Output: capability decision, validated input, actual receipt/evidence pointer or blocker; no invented tool name or action.

## Capability check and execution handoff

1. Determine needed capability and whether the tool is actually exposed in the current environment. Check its schema, access scope, permitted action, necessary input and relevant side effects. A description, URL, installed skill or proposed adapter is not evidence of availability. If missing, choose an authorized supported alternative or return a blocker.
2. Distinguish read-only discovery, local draft, mutation, external transmission, publication and irreversible actions. Check actual user authorization and host approval requirements for the specific effect. Never infer write authority from read access; do not dispatch independent agents, spend money, register tools or broaden permissions without authorization. Minimize sensitive data.
3. Verify prerequisites and the original execution gate when applicable. Supply exact accepted arguments, resolved identifiers and relevant scope; do not fabricate missing IDs. For consequential mutations prefer known idempotent operation keys or precondition checks if supported. Do not claim an unsupported safety feature.
4. Return the actual tool outcome to 01. Inspect result schema, status, expected effect, current version and proof. A success message may establish only submission, not completion. Read back the affected artifact or state where needed; distinguish fixture, proposed, submitted, failed, verified and unknown. No fabricated sandbox links or receipts.
5. If response is partial or ambiguous, reconcile actual state before retry, especially for non-idempotent actions. Permission errors block rather than trigger blind retries; route to 08 for a bounded authorized correction. Report missing capability and preserve completed unrelated work.

Host boundary: a programmable adapter may enforce this contract only if separately engineered, verified and authorized. Skills-only fallback is instruction-driven checking; no claim of enforced permissions, hosted infrastructure or durable log. Acceptance: unavailable write capability blocks; stale receipt fails; uncertain mutation reconciled before retry. Trace: AT-AWS-03, AT-CE-11/13/16.
