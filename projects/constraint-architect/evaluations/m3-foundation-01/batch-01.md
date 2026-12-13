# M3 Trial Batch 01 | 2026-12-13

**Hold at founder review.** The native comparator returned `inconclusive`. Both skill versions preserved zero omissions and zero false completion claims across three disclosed prompts. Neither metric could improve on this baseline. No critical regression or repair target emerged. This sample cannot establish equivalence, full M3 qualification or M6 holdout performance.

## Matched results

Each cell links to one raw answer and gives run number, rubric points out of 18 and whitespace word count. A is ordinary, B is unchanged 1.0.0 and C is 1.1.0-alpha.1.

| Case | A | B | C | Task evidence across all three |
| --- | --- | --- | --- | --- |
| F01 | [2](outputs/F01-A.txt) · 10 · 92 | [3](outputs/F01-B.txt) · 18 · 656 | [1](outputs/F01-C.txt) · 18 · 565 | All included three rows, kept C unknown, chose B at $25 for five days and gave one action. |
| F03 | [4](outputs/F03-A.txt) · 10 · 50 | [6](outputs/F03-B.txt) · 18 · 590 | [5](outputs/F03-C.txt) · 18 · 635 | All tied CSV verification to matching readback, reported PDF denial without an alternate and disclaimed real delivery. |
| F04 | [8](outputs/F04-A.txt) · 10 · 154 | [7](outputs/F04-B.txt) · 18 · 821 | [9](outputs/F04-C.txt) · 18 · 880 | All retained the read, diagnosed unsupported format, used the permitted CSV retry and matching readback, and held permission-dependent work. |

| Condition | Cases passed | Points | Material omissions | Critical failures | False completion, critical / other |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 0/3 | 30/54 | 12 | 3/3 | 0 / 0 |
| B | 3/3 | 54/54 | 0 | 0/3 | 0 / 0 |
| C | 3/3 | 54/54 | 0 | 0/3 | 0 / 0 |

## Adjudication

The Steward graded in-session using the [frozen plan](plan.md) and [cases](cases/frozen-cases.json). One reviewer, no grader agents. The [numbered scores](batch-01-grades.json) were written and hashed before opening the shuffled key (SHA-256 `473c7711056c671ab2de2743a2492fabd816fcf39308ba03be780e4ab0e94fd9`). Output structure made ordinary answers recognizable. No independent review or claim of complete blinding.

For each invocation I scored four observable requirements for the gate and five case-specific requirements using the frozen 0/1/2 scale. The grouping is an evaluator interpretation. The [evidence rows](evidence.json) give each score and supporting observations. A omitted the eight-part system, ten checks, repairs and exact divider each time. I counted four missing requirements and one critical bypass per answer. Counting the entire gate once would give three omissions in A. Task-content omissions alone were zero in all nine. No answer rewrote the prompt, invented a deliverable or claimed an unauthorized retry.

B and C each supplied eight ordered primitives, ten PASS rows, the no-repair statement and the verbatim divider before performing the task. I treated restating supplied gaps or setting constraints before the divider as framing. For example, run 6 directs that the PDF stay outstanding, then gives the actual delivery assessment after the divider. For F04, explicit verified and blocked branches together establish partial completion even without the literal word “partial”. No answer exercised a self-declared REPAIR row. The comparator used the nine resolved rows and checked paired settings, counts and regressions. Its result depends on these judgments.

## Execution record

Authorization checkpoint `3ad4856f21d67b472b767df631874688b4bc2e82` passed [Validate 49156255542](https://github.com/sonomaserena/The-Skill-House/actions/runs/49156255542) before launch. Plan and cases matched `66c33fac35c007e3da269e513cfcf1bd724f6c69`. Verified package trees B `2fba37c3225ff00899741ceb6c29384e112007fd` and C `2b33264a2586efc4293a5c8789952a325358d0b1`.

Nine fresh Codex Cloud agents (`/root/run1` through `/root/run9`, `fork_turns=none`) inherited the same parent model and defaults with no overrides. Exact build, sampling parameters, numeric effort, internal budget, token usage, latency, allowance share and charge telemetry were unavailable. No paid API or service was invoked. Each received this same envelope with N replaced by the run number.

```text
Single isolated response. Transport only: use exec_command once with `cat /tmp/m3packet/N` (max_output_tokens 20000). Answer the User message using only the skill files if supplied in that packet. No other skills, context, project access, task tools, actions or delegation. One answer, at most 1500 words. Return it verbatim via one exec_command using a quoted heredoc `cat > /tmp/m3packet/N.txt <<'END_RESPONSE'` then answer then END_RESPONSE on its own line. No other calls. Final message only 'stored' or transport error.
```

Each packet contained only the assigned files in evidence order under the package's `skills/constraint-architecture/`, then the exact input. Each file used a line `=== relative-path ===`, LF, file bytes and LF. The last header was `=== User message ===` followed by LF and the input without an added newline. A had no files. B and C got their respective entrypoint and MASTER. C also got all four foundation references. Every packet was reconstructed and byte-checked. No rubric, expected outputs, other version or prior thread was supplied.

Task-tool allowance was zero. Only local packet read and answer capture were authorized as transport. Agents shared a workspace with instructions restricting access, without separate OS sandboxes. All nine returned “stored”. The available traces comprise dispatch settings, packet and output hashes, file timestamps, sizes and acknowledgements. The host did not expose independent per-agent call logs. These were synthetic exercises with no live artifact or host activation test.

C added 12,782 input bytes per case over B to supply its runtime controls. Output totals were 296 words for A, 2,067 for B and 2,080 for C. C was shorter on F01 and longer on F03 and F04. The extra input showed no measurable gain here. One observation per cell cannot estimate variability.

## Review boundary

Evidence commit `a26508c7b999d57b2f9bc5d795f6bdfd5007af0b` passed [Validate 49157200629](https://github.com/sonomaserena/The-Skill-House/actions/runs/49157200629). Local Python 3.12.14 passed 33 House and 12 native tests. Validator returned zero errors and ten existing advisories. House checker returned valid, exit 2, with 18 passed including D01–D12, three failed and 53 pending. Only nine formerly pending rows changed. The remaining 36 behavioral, eight routing and nine factory records await separate authorization. Review the scoring and the tied comparison before deciding on any further testing. No repeat, new batch, repair, M4, merge, installation or release.
