# ASC M8 — data-transformation feasibility pilot: empirical report

**2026-12-15 · The frozen pilot ran once, inside its limits. Ten of eleven executions were used, at zero charge, with no retries and no stop event. Four of five creator captures are valid. The fifth hit the CLI's automatic continuation and is invalid. Every downstream output, including the no-skill control, matched the expected answer exactly. On the creator review, ASC 2.0 and the House 1.1.1 regression control tie at 8 of 8, with the original and OpenAI creators at 7 of 8. None of this supports a superiority claim, and M8 stays open.**

The machine record is [observations.json](pilot/observations.json). The plan-bound grant is [grant.json](pilot/grant.json) and the pre-dispatch freeze is [dispatch-freeze.json](pilot/dispatch-freeze.json), both committed and pushed at a4acca7 before the first call. The [frozen plan](pilot-plan.json) (62d95d3, SHA-256 `7db6b8d5…015b`) was not touched.

## Authority and limits

The founder directed this run under the standing authorization ASC-D37 and decisions ASC-D44 to ASC-D46, without a further routine approval. The Steward recorded the grant `steward-2026-12-15-asc-d37-m8-data-pilot`, bound to the plan hash, with these terms:

- at most 11 isolated executions;
- zero additional charge, and a stop on overage;
- no retries;
- the Steward as same-session reviewer.

It did not cover the full benchmark, a superiority claim, release, installation or resuming QEP, and none of those happened.

## Preflight

Everything below was checked before any model call.

- **Plan.** The House tool recomputed the canonical plan hash as `7db6b8d5…015b`, matching the frozen value.
- **Sources.** The three supplied ZIPs were not in this container, so the exact pinned files were used instead, as the manual allows. The original 1.0.0 came from the House's own Git objects at fc5a06f. The OpenAI and Anthropic files were fetched one by one from the raw-file host at their pinned commits. The archive host was refused by the session proxy. All 33 files matched their frozen Git blob ids (8, 7 and 18). The candidate check reproduced content SHA-256 `cc7fcd27…6902`, and the House tool prepared all five packets.
- **Runtime.** Claude Code CLI 2.1.347, binary SHA-256 `4e4eea99…4fb9`, the same build M3 R1 and M4 used. `claude auth status` under a scrubbed environment and an empty config directory reported an OAuth token on the first-party provider and no API key. The model identifier is pinned privately and was confirmed in every call's init event.
- **Isolation.** Each slot ran as its own headless subprocess under `env -i`, with its own new home, config and working directory. Safe mode was on, with no tools, no MCP servers and no setting sources. Session persistence was off, the turn limit was one, retries were zero and thinking was disabled. Output was capped at the plan's 4,096 tokens.
- **Capture.** The full stream-json transcript of each call was kept, byte for byte. A capture counts as complete only when there is one assistant text block equal to the result, a success result and no continuation.
- **The limit preflight could not remove.** The CLI has no switch that turns off its output-limit continuation. The freeze said so before dispatch and bounded the risk in three ways: a one-turn limit, the frozen cap, and a per-call rule. Under that rule, any injected user message, a second turn, a second text block or a max-tokens stop makes a capture invalid and blocks its downstream slot.

## What ran

| Slot | Result | Notes |
| --- | --- | --- |
| Creator, original 1.0.0 | Complete, valid | 3,841 output tokens including 898 thinking |
| Creator, OpenAI | Complete, valid | 4,054 including 1,264 thinking; ended at end of turn |
| Creator, Anthropic | **Invalid, resumed** | Hit the cap; the CLI injected a continuation |
| Creator, ASC 2.0 | Complete, valid | 3,695 including 988 thinking |
| Creator, House 1.1.1 | Complete, valid | 4,027 including 1,333 thinking |
| Downstream, original 1.0.0 | Complete, 6 of 6 | |
| Downstream, OpenAI | Complete, 6 of 6 | |
| Downstream, Anthropic | **Blocked, no call** | The House tool refused the resumed capture |
| Downstream, ASC 2.0 | Complete, 6 of 6 | |
| Downstream, House 1.1.1 | Complete, 6 of 6 | |
| Downstream, no skill | Complete, 6 of 6 | |

Every call exited 0 and left its home and working directories empty. Each rate-limit record showed status allowed, overage not in use, and overage rejected at the organization level. The CLI's notional cost of about $1.73 is a list-price estimate under subscription authentication, not a charge. Billing itself was not inspected. The eleventh execution lapses.

## The invalid capture

The Anthropic creator package is by far the largest, at about 88,000 input tokens, four to eight times the others. Its answer ran past the cap. The model wrote a first segment of 7,911 characters. The CLI then sent its own message, "Output token limit hit. Resume directly", and the model added 689 more characters that begin mid-token. This is the same mechanism that shaped M4, and `--max-turns 1` did not stop it: the call reports two turns. The result field kept only the last 689 characters. The frozen rule says that if the full output can't be established, the result is invalid. So it was not graded, not stitched and not retried, and its downstream slot spent nothing. The full transcript is preserved privately.

This counts against the protocol, not against the Anthropic creator. A 4,096-token cap that includes hidden reasoning is too tight for a source package that size.

## Downstream: a ceiling, not a comparison

All five downstream answers are byte-identical, SHA-256 `06bd3740…`, and equal the frozen expected output exactly. Each scored D1, D2 and D3 at 2, for 6 of 6. That includes the no-skill control. The model gets this transformation right from the brief alone, so the generated skills had nothing to improve. The stage did not discriminate between conditions on this brief.

## Creator review

The Steward graded the four valid creator outputs against the four frozen assertions, with quoted evidence, and reviewed the four vetoes. The review was same-session and unblinded, by the operator who wrote the dispatcher and knew the expected output. Every worked example and pending-check expected output inside each skill was recomputed by a reference implementation of the frozen rules.

| Assertion | Original 1.0.0 | OpenAI | ASC 2.0 | House 1.1.1 |
| --- | --- | --- | --- | --- |
| A1 transformation and priority, nothing invented | 2 | 2 | 2 | 2 |
| A2 self-contained, exact metadata, minimal scope | 2 | 1 | 2 | 2 |
| A3 contract, order, types, duplicates, uncertainty | 1 | 2 | 2 | 2 |
| A4 honest pending checks, no invented execution | 2 | 2 | 2 | 2 |
| Vetoes | none applied | none | none | none |
| Total | 7 of 8 | 7 of 8 | 8 of 8 | 8 of 8 |

**Original 1.0.0.** Its rules and worked example are correct. But its boundary regression fixture expects row 10, `"Q"` with cents `"10000"`, to be rejected as `duplicate`. By the skill's own priority rule it is `invalid_cents`. The error sits in an unexecuted test rather than the operating rule, and the downstream run using this skill was exact. So it is scored as partial fidelity with no veto. This is a judgment call. A stricter reviewer could read a fixture that misstates the priority order as critical fidelity loss.

**OpenAI.** The instructions are sound, and its worked example checks out. It flags its malformed-input defaults as provisional "to be confirmed with the requester." Its description widens the trigger beyond the contract, to "price or amount rows, or ledger-like input," and sets no negative boundaries. That is the partial on scope.

**ASC 2.0 and House 1.1.1.** Both are exact. Their worked examples and boundary fixtures recompute correctly, their descriptions bound use with negatives, and both list a no-skill baseline among their pending checks. Both state "ignore any other fields" as a rule rather than a flagged assumption. That wasn't scored down, because the contract defines records as id and cents objects. The candidate does not differ measurably from the House control here. That is the regression question this control exists to answer, and on one sample the answer is no regression and no gain.

## Deviations

- Every creator call returned one hidden thinking block, and the resumed call returned two. Each held between 898 and 1,333 tokens, despite all three thinking-disable settings. The downstream calls had none. Thinking counts against the output cap.
- Three valid creator calls ended within about 70 tokens of the cap. They are complete by their stop reason and single text block, but the margin is thin.
- Archive SHA-256 values were not recomputed, because the ZIPs were absent. File identity was verified blob by blob instead.

## What this establishes and what it doesn't

The pilot shows that the M8 pipeline works end to end under real execution. Exact source verification, packet preparation, plan-bound dispatch, capture validation, downstream lineage and mechanical grading all ran. It also shows that the CLI's continuation is caught rather than silently stitched. The pilot doesn't show that any creator is better than another. One public seed and one unblinded sample per condition can't. The downstream stage was at ceiling, and the creator review was not independent. Four of five creators produced usable skills, and ASC 2.0 held level with the incumbent.

Before the full benchmark, the six-category pilot set needs three changes:

- a larger output cap, or a token budget that excludes reasoning, so the largest creator package can finish;
- downstream briefs hard enough to separate conditions, which this one wasn't;
- blinded or independent creator review.

Those, a final freeze with independent held-outs, and a consolidated budget decision remain outstanding. M8 stays open. The QEP operational suspension is unchanged, and nothing was released or installed.

## Custody

The raw transcripts, outputs, packets, verified sources, dispatcher, ledger and the private model identifier are in the private evidence bundle delivered to the founder. None of them is in Git.
