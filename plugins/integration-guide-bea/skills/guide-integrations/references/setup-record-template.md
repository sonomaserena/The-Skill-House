# Integration Setup Record Template

Create a separate external record for each integration. Keep this bundled template unchanged. Fill unknown fields with Unknown and inapplicable fields with Not applicable. Keep the latest snapshot at the top and append dated history. Exclude all secret values.

## Current snapshot

- Integration and purpose:
- Target app/client and environment:
- Updated at (date, time, timezone):
- Relevant chat or record reference (if available):
- Desired first action and success criterion:
- Selected route and reason:
- Status: planning / configuring / testing / working / blocked / paused
- Last verified stage, date, and evidence:
- Current blocker and exact redacted error:
- Next single action, location, and expected result:
- Pending checks and assumptions:

## Configuration worksheet

Record each value with its configuration location, evidence label, and last verification date. Record only fields relevant to this integration.

| Field | Nonsecret value | Location / evidence / date |
| --- | --- | --- |
| Source repository, branch, commit or version | Unknown | Unknown |
| Host, service, runtime and dependency versions | Unknown | Unknown |
| MCP endpoint and transport | Unknown | Unknown |
| API base URL and provider | Unknown | Unknown |
| Authentication method at each layer | Unknown | Unknown |
| Resource identifier and expected audience | Unknown | Unknown |
| Issuer and discovery URLs | Unknown | Unknown |
| Client registration method and nonsecret client ID | Unknown | Unknown |
| Actual callback URL | Unknown | Unknown |
| Scopes, roles, application grants and access limits | Unknown | Unknown |
| Provider documentation, quotas and cost constraints | Unknown | Unknown |
| Credential variable names and trusted storage locations | Unknown | Unknown |
| Intended plugin and connection mapping | Unknown | Unknown |
| Known working rollback point | Unknown | Unknown |

## Verification ledger

| Applicable stage | Status | Test and actual result | Evidence / date |
| --- | --- | --- | --- |
| Upstream API request | Pending | | |
| Local tool and server startup | Pending | | |
| Deployed startup | Pending | | |
| Authentication and metadata | Pending | | |
| Relevant denied-access tests | Pending | | |
| Target client connection and tool discovery | Pending | | |
| Real task execution | Pending | | |
| Combined plugin workflow | Pending | | |

Use Verified, Reported, Failed, Pending, or Not applicable with a reason. A recorded result proves only its stated test.

## Change and error history

| Date / stage | Error or change | Diagnosis and evidence | Fix / rollback | Retest result / next action |
| --- | --- | --- | --- | --- |
| | | | | |

Retain unsuccessful attempts and why they failed so another session does not repeat them without new evidence.

## Pause / resume checkpoint

```text
Integration and target app:
Date and timezone:
Source version or deployed commit:
Last verified stage and evidence:
Last change and current redacted error:
Unknowns or pending checks:
Next single action and expected result:
Secret locations only:
Known working rollback point:
Record location and save status: Saved / Not saved
```

Update the actual record only with available authorized tools. Otherwise return a copyable checkpoint labeled Not saved. Never claim that future conversations can access this record unless it is actually available there.
