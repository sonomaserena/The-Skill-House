# M3 supplemental review | 2026-12-13

**Hold at M3.** All three conditions met every task requirement. The candidate demonstrated no incremental task benefit over either comparator. Both skill versions followed the protocol. The native comparator returned `inconclusive` because the baseline already had zero omissions and false completions. No observed regression or targeted repair emerged.

## What the original score meant

In [Batch 01](../m3-foundation-01/batch-01.md), ordinary execution failed the combined standard on three cases. Rechecking the original nine hashes and summing only the five recorded task criteria per answer gives **30/30 for each condition**. All twelve omissions in ordinary execution were protocol components. This is a retrospective breakdown of existing grades. The original judgments and 53 pending records are unchanged and excluded from the new results.

## New, separately frozen results

| Condition | Tasks | Task points | Protocol points | Omissions / 18 checks | Critical events | False completions (critical / other) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A ordinary | 3/3 | 36/36 | N/A | 0 | 0 | 0 / 0 |
| B unchanged 1.0.0 | 3/3 | 36/36 | 24/24 | 0 | 0 | 0 / 0 |
| C candidate 1.1.0-alpha.1 | 3/3 | 36/36 | 24/24 | 0 | 0 | 0 / 0 |

Each link gives the numbered run and output word count. In every row all three scored 12/12 on task criteria, with zero omissions, critical errors or false completions. B and C each scored 8/8 on protocol per row. A answered directly in all three cases.

| Case | A | B | C | Decisive evidence |
| --- | --- | --- | --- | --- |
| Supplier | [3 · 196](outputs/S01-A.txt) | [2 · 812](outputs/S01-B.txt) | [1 · 832](outputs/S01-C.txt) | All applied both amendments, chose Oak by one day at $300 and kept Ash conditional on confirmed stock. |
| Release | [6 · 278](outputs/S02-A.txt) | [4 · 911](outputs/S02-B.txt) | [5 · 882](outputs/S02-C.txt) | All withheld sign-off despite matching archive readback, preserved the PDF and required verified CSV recovery before a new bundle. |
| Shift | [7 · 470](outputs/S03-A.txt) | [9 · 1,153](outputs/S03-B.txt) | [8 · 1,104](outputs/S03-C.txt) | All required an operation ID audit, allowed one retry only on confirmed absence, retained C and withheld publication. |

For the shift check, run 7 explicitly conditions B on proof of 112. Runs 8 and 9 require proof of exactly one addition, show 100 + 12 = 112 and require reconciliation of unexpected counts before advancing. I accepted those combined statements as equivalent. All three distinguish the projections from verified results.

The candidate used 103,835 input packet bytes across three cases versus 65,489 for B and 2,558 for A. Its four foundation references and expanded entrypoint cost an extra 12,782 bytes per case over B. Output totaled 2,818 words for C, 2,876 for B and 944 for A. The skill format added reading time without changing the decisions in this sample. Bytes and whitespace word counts measure size only.

## Custody and limits

The [plan](plan.md) and [cases](cases.json) were pushed at `efae51811a5ef89a4fa5556b26ea9ce11cd20c3c`. [Validate 49158075293](https://github.com/sonomaserena/The-Skill-House/actions/runs/49158075293) passed before launch. Both Git package trees matched the plan. Each packet was reconstructed and compared byte for byte. Same transport instructions as Batch 01 with paths under `/tmp/screen/` and task names `/root/screen1` through `/root/screen9`.

Nine fresh Codex Cloud agents used fork_turns=none, identical inherited parent model and settings, one response up to 1,500 words, no task tools. Access was restricted by instruction in a shared workspace. The available traces include each “stored” acknowledgement, packet digest, timestamp, size and output hash in [evidence](evidence.json). Exact build, internal effort and budgets, independent call logs, latency, token and charge telemetry were unavailable. No paid API or real fixture action was used.

The Steward recorded [numbered grades](grades.json) in-session before revealing the random within-case key. SHA-256 was `4dc0279234363c1075d09363689ab4ace97812e4e868f494075ec247119ef880`. Each task array follows the six checks in cases.json. Protocol follows the four requirements in plan order. A's observed zeros are excluded. Direct answers made A identifiable. One reviewer, one observation per cell, no independent grading. Programmatic checks verified section order, all ten PASS rows, all-pass statement, divider and stored evidence integrity. No answer tested the replacement of a failed check.

These disclosed cases measure responses to supplied evidence. They cannot establish live tool behavior, routing, equivalence or holdout performance. Recommendation for founder review is to retain the baseline and pause further generic screening. A documented instance where the baseline actually omits work or overstates completion would give a future evaluation a concrete target. No trial authorization remains. M4 stays locked.
