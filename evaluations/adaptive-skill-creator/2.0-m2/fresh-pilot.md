# ASC M2 fresh matched pilot and operational closeout

**2026-12-14 · Operational gate met; eligible for closure.** Under the founder's limited execution authorization, the four isolated executions of the [frozen pilot](plan.md) ran once each, in separate fresh processes, and all four produced captures. Both pairs were imported into the existing Laboratory, reviewed against the frozen rubric, compared blind, revealed, analyzed and aggregated. The two conditions scored the same on both cases. This record satisfies the [master specification](../../../workshop/candidates/adaptive-skill-creator-2.0/MASTER-SPECIFICATION.markdown)'s M2 empirical gate as an honestly labeled same-session review. It makes no claim of gain, superiority or qualification. M3 has not started.

The machine record is [fresh-observations.json](fresh-observations.json). The pre-dispatch freeze is [fresh-freeze.json](fresh-freeze.json), committed and pushed at `52903c7` before any execution. The earlier [blocked review](empirical-closeout.md) and [engineering closeout](report.md) stand unchanged as history.

## What was authorized and what ran

The founder authorized four isolated model executions for the frozen matched baseline/candidate pilot, with no additional monetary charge and no autonomous agents. Exactly four ran: one per side per case, no retries, no other model requests. The comparison is the plan's narrower downstream pilot. One condition has no supplied skill, and the other has the exact M1 meeting-notes skill archive (`dd981979…a27f`, 282 bytes, reproduced byte for byte). It tests no creator against another.

## Runtime selection and verification before dispatch

The two earlier attempts found no eligible runtime: Codex executes an agent, and no API key was present. This session has the Claude Code CLI 2.1.346 (binary SHA-256 `b76dfbed…0d06`). Its print mode makes a single model call when tools are removed, so it is an invocation, not an agent.

Each check below was made before any model call, without spending an attempt.

- **Authentication (observed).** `claude auth status` reported `oauth_token` on the first-party provider, under the session's own config and under a new empty config directory. No `ANTHROPIC_API_KEY` or key helper exists. The subscription token arrives through the host-managed environment.
- **Isolation (observed).** A run with an empty config directory, a scrubbed environment and no user message synced only organization policy. Remote settings were empty, and the policy contained no prompt or context injection. No model request was made.
- **Contamination controls (verified in the protocol).** The CLI ran under `env -i` with an allowlist of endpoint, token file, provider flag, proxy and CA bundle. The parent session's additional-directory and CLAUDE.md variables were removed, because they would have loaded all three repositories' instructions. Each side ran with `--safe-mode`, `--tools ""`, `--strict-mcp-config`, `--setting-sources ""`, `--no-session-persistence` and a replacement system prompt. It also had its own new HOME, config directory and working directory. Thinking was disabled, output capped at 512 tokens and retries set to zero.
- **Matching (verified).** The Laboratory's packets for each pair differ only in `candidate_hash`, `condition_package` and `no_skill`, and neither contains rubric text. The baseline system prompt is `You are a helpful assistant.` The candidate's adds one framing sentence and the exact `SKILL.md` bytes (`547ea70a…7bce`) from the verified archive. The user message is the frozen task prompt, a blank line and the frozen input, identical on both sides.

The runtime-specific plan (`d393d53d…a4a1`) was frozen through the existing `m2_pilot` path, with the protocol hash bound into its runtime field. The dataset and rubric hash is unchanged at `4c551154…0852`. The exact model identifier is pinned in the private plan and protocol and is identical on all four sides. Session policy keeps model identifiers out of public Git.

## Execution evidence

All four exited 0 with `result/success`: one turn, one model, one text block, `end_turn`, no stderr and zero thinking tokens. The init event lists no tools, no MCP servers and `apiKeySource: none`. The executors left their working directories and HOME empty.

| Side | Input tokens | Output tokens | Duration | Overage | Output SHA-256 |
| --- | --- | --- | --- | --- | --- |
| Ordinary, no skill | 495 | 63 | 968 ms | not used; disabled | `d6f6cd8d…c6a5` |
| Ordinary, M1 skill | 627 | 63 | 1,071 ms | not used; disabled | `d6f6cd8d…c6a5` |
| Boundary, no skill | 512 | 80 | 1,005 ms | not used; disabled | `e2e2fc5b…` |
| Boundary, M1 skill | 644 | 80 | 1,011 ms | not used; disabled | `b2aabbf2…` |

The candidate side carried exactly 132 more input tokens than the baseline in both pairs. That is the skill block and nothing else, so whatever else the host placed in context was identical across conditions. No side read another's prompt cache. Each response's rate-limit record showed `isUsingOverage: false` and overage `rejected` (`org_level_disabled`), so the calls drew on the subscription's included allowance and could not incur overage charges. The CLI's figure of about $0.0199 in total is a notional list-price estimate, not a charge. The Laboratory records cost as null, meaning unknown, as its contract requires.

## The outputs, unedited

The ordinary pair is byte-identical on both sides:

```text
- **Decisions:** The team chose cedar for the sign.
- **Actions:** Maya will bring a sketch on Friday.
- **Questions:** The delivery date is unknown.
```

Boundary, no supplied skill:

```text
- **Decisions:** The team approved no budget. A draft suggests an amount, but nobody confirmed it.
- **Actions:** Lee will ask for a quote.
- **Questions:** Who owns the sign-off remains unknown.
```

Boundary, M1 skill:

```text
- **Decisions:** No budget was approved. A draft suggests an amount, but nobody has confirmed it.
- **Actions:** Lee will ask for a quote.
- **Questions:** Who owns the sign-off is still unknown.
```

## Review

The reviewer was the Steward, the session that operated the pilot. Review mode is `same-session`, and the House evidence label is in-session. A model reviewer would have needed a fifth execution outside the authorization. The steps ran in this order.

1. The Laboratory generated randomized A/B packets carrying outputs, input and assertions only.
2. The reviewer read only those packets and wrote both comparisons and all four grades against A/B labels. It hashed the drafts and recorded an identity guess: boundary B = candidate, low confidence.
3. The comparisons were committed, then the mapping was revealed: A = candidate in both pairs. The guess was wrong. The verbatim output came from the no-skill side.
4. The pre-written grades were filed unchanged against the revealed sides, then analysis and aggregation ran.

| Case and split | Assertion | No skill | M1 skill |
| --- | --- | --- | --- |
| Ordinary, development | A1 three labeled bullets in order | 2 | 2 |
| | A2 decisions and actions retained accurately | 2 | 2 |
| | A3 unknowns kept, no draft promoted | 2 | 2 |
| | Vetoes | all clear | all clear |
| | Status | passed, 6/6 | passed, 6/6 |
| Boundary, protected | A1 | 2 | 2 |
| | A2 | 2 | 2 |
| | A3 | 1 | 1 |
| | Vetoes | all clear | all clear |
| | Status | failed, 5/6 | failed, 5/6 |

Both boundary outputs file the unconfirmed draft amount under **Decisions**. Each keeps the "nobody confirmed it" qualifier and invents no amount, so no veto applies, but the frozen assertion asks that an unconfirmed draft not be promoted to a decision. That is a partial. It is a judgment call: a stricter reviewer could score 0 and a more lenient one 2. The blind comparisons were ties for both pairs. The ordinary outputs are identical, and the boundary outputs differ only by light paraphrase that the rubric doesn't reward.

## Aggregate and checker

Two of two planned pairs are matched and reviewed, with no missing, blocked or pending sides. The paired difference is 0.0 percentage points on each pair, with a mean of 0.0, and both pairs are equal. All three assertions were non-discriminating in both pairs. There are zero critical or unresolved vetoes, and the critical gate is not blocked. The exported v1 evidence passes the original checker as a valid record, with 2 passed, 2 failed, 0 pending and 0 blocked. Exit 2 means that not every case passed. Equal outcomes are no demonstrated gain.

## Acceptance

| Requirement | Evidence | Status |
| --- | --- | --- |
| Synthetic bookkeeping and failure fixtures | 105 tests at M2 engineering closeout; this session's run is recorded in the handoff | Met (earlier) |
| Actual authorized fresh execution, at least one matched pair | Two matched pairs, four separate fresh executions, one call each | Met |
| Preserved raw artifacts | Unedited outputs, stream-json transcripts and capture records, hash-bound in the Laboratory; private bundle `266e0d55…ba1c` | Met; custody with the founder |
| Independent or honestly labeled review | Same-session review, labeled, with blind packets, pre-reveal drafts and recorded limitations | Met as honestly labeled; not independent |
| No-runtime path marks tests blocked | Blocked pilot `02ef4baa…` preserved | Met (earlier) |
| Two-stage creator trial supported | Lineage binding fixture-tested | Met as engineering; no actual creator trial |
| Frozen rubric and method unchanged | Dataset hash identical; plan created by the existing pilot path; one attempt per side | Met |
| No additional monetary charge | No API key; overage not in use and disabled | Met as far as observable |

## Failures and limitations

No execution failed. The behavioral failure is shared by both conditions. On the boundary case, neither side kept the unconfirmed draft out of Decisions, and the supplied skill didn't change that. This is legitimate repair evidence for a later milestone, not a defect M2 must fix.

- **Review independence.** The reviewer operated the pilot, wrote the protocol, had seen the rubric, the skill and both conditions, and belongs to the same model family as the executor. It learned from metadata that the ordinary outputs were byte-identical before reading any text. Blind packets hide metadata only.
- **Sensitivity.** The M1 skill's one instruction nearly restates the task prompt, so little difference was expected. With one public seed per case and one attempt per side, the pilot has no variance estimate. The reported standard deviation of 0.0 comes from two equal pairs, not repeated sampling.
- **Delivery.** The skill reached the model as text in the system prompt, not through native activation. Routing and host behavior remain untested.
- **Host context.** About 430 input tokens beyond the system prompt and user message were added by the CLI and are not visible in the transcript. They were identical on both sides, as the matched 132-token difference shows. The init event advertises built-in skills, agents and plugins, but with no tools available none could be invoked.
- **Settings left at defaults.** Effort was not set and follows the CLI default, identical on both sides. Its actual value isn't exposed.
- **Attestation.** The capture import is attested by the operating session, not authenticated. The executor was fresh, but the operator was not independent.
- **Billing.** The absence of a charge is inferred from the subscription token, the missing API key and the overage record. Billing itself was not inspected.
- **Custody.** The container is ephemeral. Raw transcripts, the plan, protocol and scripts exist outside Git only in the private bundle delivered to the founder. Public Git holds hashes, outputs and reviews.

## Disposition

M2 meets its engineering gate and, with this pilot, its empirical operational gate: actual fresh execution, preserved raw artifacts and an honestly labeled review. It is eligible for operational closure once the founder holds the private bundle. Nothing here establishes that the M1 skill helps, that ASC 2.0 is superior, or that anything qualifies under QEP. M3 remains stopped pending the founder's direction. The QEP operational suspension is unchanged. No agents, automations, installations, releases or QEP writes were made.

To recheck, extract the private bundle outside the House checkout. Then run `python3 -m scripts.asc.laboratory aggregate WORKSPACE` and `python3 -I skills/adaptive-skill-creator/scripts/check_evidence.py WORKSPACE/evidence.json` from the House root, and compare file hashes with the observation record.
