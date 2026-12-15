# ASC M3 — empirical closeout

**2026-12-15 · Every M3 acceptance criterion is met; eligible for closure.** The routing experiment (R1) ran under the founder's authorization and finished in 36 of its 84 executions. The House 1.1.1 description routed all twelve frozen queries correctly on every run, in tuning, selection and final alike. No variant was authored, because there was no tuning error to repair. With the R2 repair already resolved, every gate in the master specification's M3 entry now has its evidence. Native host selection stays unverified, as the specification allows when it hasn't been observed. M4 has not started.

The R1 machine record is [r1-observations.json](r1-observations.json). The pre-dispatch freeze is [r1-freeze.json](r1-freeze.json), committed and pushed at 29eb5f8 before the first call. The R2 result is in the [R2 closeout](r2-closeout.md), the engineering work in [report.md](report.md), and the governing rules in the [M3 plan](plan.md).

## What was authorized and what ran

The founder authorized experiment `asc-m3-r1-routing` against the frozen plan `fed43dbe…b290`. The terms were at most 84 executions, the M2 fresh-pilot protocol, zero additional charge with an immediate stop on overage, only the executions the method needed, and same-session review with its limits recorded.

As with R2, the plan's hash covers its own pending authorization field. So the grant is a separate write-once record (`ff265b27…26f4`) bound to that unchanged hash. The routing tool gained that record before dispatch, with tests, and caps it at the plan's frozen ceiling. It also gained the exact renderer that turns a packet into the message the selector reads: the frozen instruction, one line per option in the packet's seeded order, then the request.

The frozen sequence spends executions only as the evidence calls for them:

1. Run the incumbent on tuning.
2. Author a variant only if tuning shows an error, and a second only if the first still errs.
3. Run every candidate on selection, commit the choice, then run the winner on final, once.

The incumbent made no tuning error, so steps 2 and 3 of the [freeze](r1-freeze.json) were skipped. That left 12 tuning, 12 selection and 12 final executions. The other 48 lapse.

## Setup verified before dispatch

The freeze script stopped at its first check: the CLI binary pinned in the M2 protocol (2.1.346, `b76dfbed…`) was gone. Between sessions, the environment had replaced it at the same path with 2.1.347 (`4e4eea99…`). The only other copy is an older 2.1.308 bundled with an SDK. Fetching an old build from outside would have meant running downloaded code, so R1 ran on 2.1.347.

Before any call, the new binary was confirmed to accept every flag the protocol uses, and authentication still reported a first-party OAuth token with no API key under a scrubbed environment. Everything else was copied from the M2 protocol by hash: argv, environment allowlist, fixed variables, isolation, model, 512-token cap and timeout. The system prompt is M2's baseline, byte for byte. The version change is recorded in the freeze as a known deviation. Every R1 run used the one binary, so the comparison inside R1 is matched, but R1 is not byte-comparable to M2 and R2.

The frozen workspace was rebuilt by the committed pilot preparer and matched both frozen hashes: dataset `a2824847…8e79` and plan `fed43dbe…b290`. The incumbent is the 516-character description from the unchanged House skill file. Every incumbent message was rendered and hashed into the protocol before dispatch, and the dispatcher refused any message that differed.

## Results

All 36 runs exited 0 in one turn with no tools, no MCP servers, no API key and no cache reads. Overage was never in use, so no stop rule fired. Every reply was exactly one option name: no invalid replies, nothing for the parser to interpret, no manual reclassification.

| Set | Query | Label | Choices over 3 runs | Outcome |
| --- | --- | --- | --- | --- |
| Tuning | ASC-R01 recurring editing procedure into a skill | activate | creator 3 | true positive |
| Tuning | ASC-R02 package an existing SKILL.md | activate | creator 3 | true positive |
| Tuning | ASC-R03 edit a paragraph for grammar | exclude | manuscript editor 3 | true negative |
| Tuning | ASC-R04 polish a one-off email prompt | exclude | prompt polisher 3 | true negative |
| Selection | ASC-R05 diagnose and repair a research skill | activate | creator 3 | true positive |
| Selection | ASC-R06 reusable instructions from examples | activate | creator 3 | true positive |
| Selection | ASC-R07 learning guitar skills | exclude | none 3 | true negative |
| Selection | ASC-R08 run the manuscript editor on a chapter | exclude | manuscript editor 3 | true negative |
| Final | ASC-R09 transcripts into a loadable skill | activate | creator 3 | true positive |
| Final | ASC-R10 audit a skill and freeze a test plan | activate | creator 3 | true positive |
| Final | ASC-R11 shorten an isolated prompt | exclude | prompt polisher 3 | true negative |
| Final | ASC-R12 the weather | exclude | none 3 | true negative |

Each set scores 2 true positives, 2 true negatives, no false positives, no false negatives and nothing undetermined. Precision, recall and accuracy are 1.0 in each. The confusion record shows the exclusions landing where a reader would send them: grammar and the named manuscript editor go to the editor, one-off prompts to the polisher, and learning guitar and the weather to `none`. Not one run picked a competitor for an activate query. The selection rule chose the incumbent with 4 correct, which spent the set. Tuning and new candidates were then refused, as the tool requires.

The exported v1 evidence passes the original checker as a valid record. It shows 12 passed and 1 pending, with 12 runs and 6 target choices in each set. The pending case is native host activation, left open on purpose, which is why the checker exits 2.

## Deviations

**CLI update.** Described above: found before dispatch, recorded in the freeze, applied the same way to every run.

**Thinking.** Thinking was set off on every run, as in M2 and R2. Tuning runs 2 and 3 of ASC-R02 still each returned an empty, signed thinking block, at 136 and 134 output tokens against 12 for the same one-word reply elsewhere. Run 1 of that query chose the target without thinking, so the outcome would be the same either way. The runs were kept, not repeated or excluded. Across R2 and R1, hidden reasoning has now appeared on 4 of 48 executions. It lands on the queries with the most to weigh: the case under repair in R2, and the packaging request here. That pattern suggests the model's own adaptive reasoning, which the disabling setting no longer fully controls. It is an observation from four runs, not a finding.

## Limitations

- **Size.** Twelve queries, with four in the final set, support a tuned pilot only. The report labels it so. A perfect score here says the description is not obviously broken on a small, hand-built set; it does not say routing is reliable.
- **Difficulty.** The frozen queries are fairly clean, and the exclusions are clearly someone else's job. A harder set would need near-miss requests that sound like skill work but aren't, and requests that mix both. Ceiling effects mean R1 could not show a variant beating the incumbent even if one would.
- **Proxy, not host.** The selector read written descriptions in a message. It did not choose among installed skills, so this is not evidence of native activation.
- **Review independence.** The reviewer operated the pilot and would have authored any variant. Scoring is mechanical, so the review checked the records rather than judging quality. It is honestly labeled same-session review, the same model family as the selector.
- **Billing and custody.** The absence of a charge is inferred from the subscription token, the missing API key and the overage records. Billing itself was not inspected. Transcripts, the model identifier, the protocol, the workspace and the scripts are in private bundle `c8bf65d6…aea3`, delivered to the founder. The container is ephemeral.

## M3 acceptance

| Specification M3 gate | Evidence | Status |
| --- | --- | --- |
| Neighbor-aware datasets with an explicit `none` | A01–A02 tests; the R1 dataset used in an actual experiment | Met |
| Confusion metrics with false-positive, false-negative and zero-denominator tests | A03 tests; actual confusion record in R1 | Met |
| Development and holdout partition isolation | A04 tests; in R1 the selection set was spent once and final ran once, with tuning and new candidates refused afterward | Met |
| Bounded description tuning | A04 tests; R1's frozen rule needed no variant | Met (no variant warranted) |
| Root-cause repair records | A06–A07 tests; actual R2 record | Met |
| Actual authorized routing experiment | R1: 36 authorized executions, reviewed | Met, as a tuned pilot |
| Reproduced failure and targeted retest including protected checks | R2: reproduced 3 of 3, resolved in one cycle | Met |
| Two-cycle stop fixture | A09 tests; R2 refuses a further proposal | Met |
| Native host selection | Not observed | Unverified, as the specification permits |

## Disposition

M3 meets its documented acceptance criteria with honestly labeled same-session review. It is eligible for closure once the founder confirms custody of the R1 private bundle. Nothing here installs, releases or qualifies a candidate. The House Adaptive Skill Creator and its description are unchanged, and the repaired meeting-notes fixture is not a House skill. M4 has not started, and the QEP operational suspension is unchanged. No agents, automations, installations or QEP writes were made.
