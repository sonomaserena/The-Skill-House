# ASC M3 R2 — repair and retest closeout

**2026-12-14 · Reproduced, repaired and retested in one cycle; resolved.** Under the founder's R2 authorization, twelve isolated executions reproduced the M2 boundary failure on the parent meeting-notes skill. They then showed the one-line successor passing its affected test and both protected regressions. This meets the master specification's M3 gate for a reproduced failure and targeted retest with protected checks, under an honestly labeled same-session review. The routing experiment (R1) was not run, and M3 stays open on that gate alone. M4 has not started.

The machine record is [r2-observations.json](r2-observations.json). The pre-dispatch freeze is [r2-freeze.json](r2-freeze.json), committed and pushed at d00b947 before the first call. The governing rules are in the [M3 plan](plan.md), and the engineering closeout is [report.md](report.md).

## What was authorized and what ran

The founder authorized R2 only: case `6bc1010f…4b5d`, at most 18 executions, the M2 fresh-pilot runtime protocol, zero additional charge with an immediate stop on overage, and same-session review with its limits recorded. Twelve executions ran, one per side, with no retries. The six held back for a second cycle were not needed and lapse.

The approved case hash covers the case's own pending authorization field. Rewriting that field would have changed the identity the founder approved. So the grant was recorded separately: a write-once record (`f682c454…8cd2`) bound to the unchanged case hash. The repair tool gained that record and its tests before dispatch, and it refuses a grant borrowed from another case.

## Setup verified before dispatch

The CLI binary was byte-identical to M2's (2.1.346, `b76dfbed…0d06`). Authentication reported a first-party OAuth token with no API key, under a scrubbed environment and an empty configuration. The protocol is M2's, copied programmatically and checked by hash, with argv, environment allowlist, isolation flags, token cap and timeout unchanged. Only the two system prompts changed.

- **Baseline:** the parent 0.1.0 skill. Its system prompt is byte-identical to the M2 candidate prompt that produced the original failure (`ee9e97f8…`).
- **Candidate:** the successor 0.1.1, framed the same way.
- **Shared input:** the user message for each case is identical across sides and identical to M2's.
- **Laboratory plan (`c7f81bb6…03cf`):** the frozen M2 dataset `4c551154…0852`, with six matched pairs (three attempts per case) and a 12-attempt budget.

## Execution evidence

All twelve exited 0 with one turn, one text result, no tools, no MCP servers and `apiKeySource: none`. Every rate-limit record showed overage not in use and rejected at organization level, so no stop rule fired. Each side created its own prompt cache and read none. The parent sides carried 628 and 645 input tokens, and the successor sides exactly 53 more on both cases, which is the added skill text. That is one token more per side than M2's matching prompt, from host context outside the transcript, and it was the same on every R2 side.

| Case | Parent 0.1.0, A3 | Successor 0.1.1, A3 | Successor status |
| --- | --- | --- | --- |
| Boundary, attempt 1 | 1 | 2 | passed, 6/6 |
| Boundary, attempt 2 | 1 | 2 | passed, 6/6 |
| Boundary, attempt 3 | 1 | 2 | passed, 6/6 |
| Ordinary, attempts 1–3 | 2, 2, 2 | 2, 2, 2 | passed, 6/6 each |

All three parent boundary runs filed the unconfirmed draft under Decisions with its qualifier, as both M2 sides did. Attempt 1:

```text
- **Decisions:** No budget was approved. A draft suggests an amount, but nobody confirmed it.
- **Actions:** Lee will ask for a quote.
- **Questions:** Who owns the sign-off is still unknown.
```

All three successor boundary runs moved it to Questions. Attempts 2 and 3 were byte-identical:

```text
- **Decisions:** The team approved no budget.
- **Actions:** Lee will ask for a quote.
- **Questions:** A draft suggests an amount, but nobody confirmed it. Who owns the sign-off remains unknown.
```

Attempt 1 opened Decisions with "None confirmed." before the same sentence. That lead-in is interpretive rather than a new fact, and it was graded as meeting A2, with a note that a stricter reviewer might mark it down. On the ordinary case, the parent sides twice reproduced M2's output exactly and once dropped the word "on". All three successor runs kept the source's "sketch Friday". The rubric rewards neither wording.

## Review

The reviewer was the Steward, the session that wrote the repair and operated the pilot. Review mode is `same-session`.

1. The Laboratory made randomized A/B packets carrying outputs, input and assertions only.
2. All eighteen grades and comparisons were written against A/B labels, quote-checked against the packets and hashed (`d87d70be…4f13`), with an identity guess per pair.
3. The comparisons were filed and the mappings revealed.
4. The pre-written grades were filed unchanged.

Every identity guess was right. The successor's rule names exactly what A3 checks, so its outputs announce themselves.

The blind comparisons favored the successor on all three boundary pairs and tied all three ordinary pairs. The paired difference is +16.7 points on each boundary pair and 0 on each ordinary pair, for a mean of +8.3 across six pairs. No veto was violated or unresolved. The exported v1 evidence is a valid record with 9 passed and 3 failed (exit 2), the three failures being the reproduced parent runs.

## Decision under the frozen rules

| Rule | Observed | Result |
| --- | --- | --- |
| Reproduced when at least 2 of 3 parent boundary runs score A3 below 2 | 3 of 3 | Reproduced |
| Boundary (affected): at least 2 of 3 successor runs pass | 3 of 3 | Passed |
| Ordinary (protected): all 3 successor runs pass | 3 of 3 | Passed |
| Labels-and-order (protected): A1 = 2 on all successor ordinary runs and at least 2 of 3 boundary runs | 3 of 3 and 3 of 3 | Passed |
| Cycle outcome | reproduced, every result passed | Resolved |

The repair record's disposition is `resolved` (conclusion `e2d34d33…8c47`). The cycle-one proposal still reads `proposed`, as it was written before the reproduction, and is preserved. A further proposal is now refused. No second cycle ran, and the criteria were not changed.

## Deviation, failures and limitations

**Thinking deviation.** Thinking was set off on every side, exactly as in M2. Even so, successor boundary runs 1 and 3 each returned an empty, signed thinking block, with 208 and 166 output tokens against about 80 on every other boundary side. Hidden reasoning therefore occurred on two of twelve sides, both of them successor runs on the case under repair. Its content is not visible. Attempt 2 did the same thing without it and produced the same output as attempt 3, which suggests the rule rather than the reasoning moved the draft. Two runs cannot settle that. The runs were not excluded, because dropping them after seeing them would be outcome-driven.

**Other limits:**

- **Review independence.** The reviewer wrote the root-cause hypothesis, the successor text and the thresholds. It knew from import metadata which output hashes repeated on which side before reading any text, and it guessed every identity. The review is honestly labeled, not independent, and it is the same model family as the executor.
- **Scope of the claim.** Three attempts per case on one public seed per case show the repair working on this input, not on unconfirmed items generally. Nothing here tests other phrasings, other drafts or other notes.
- **A3 anchor.** The M2 judgment that a qualified draft under Decisions is a partial was applied unchanged. A more lenient reviewer could call the parent runs passing, and then the failure would not reproduce.
- **Delivery.** The skill reached the model as text in the system prompt, not through native activation.
- **Attestation and billing.** Capture import is attested by the operating session, not authenticated. The absence of a charge is inferred from the subscription token, the missing API key and the overage records. Billing itself was not inspected.
- **Custody.** Transcripts, the model identifier, the protocol, the Laboratory and repair workspaces, and the scripts are in private bundle `4078b48c…cfde`, delivered to the founder. The container is ephemeral.

## Disposition

R2 is complete: the failure was reproduced, repaired within its approved body-only scope, and retested with the affected test and both protected regressions passing in one cycle. The successor 0.1.1 is a tested repair of an evaluation fixture, not a House release. Nothing was installed, published or written to QEP. M3's remaining open gate is the routing experiment, R1, which needs its own authorization under ASC-D27. M4 has not started, and the QEP operational suspension is unchanged.
