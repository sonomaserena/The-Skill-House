# M6 — Integrated qualification review

Date: 2026-12-13. Founder authorized proceeding to M6 after CA-D015. Review of existing evidence, exact integrated candidate and original runtime, with consolidated remote custody/link inspection. No new independent-agent or model benchmark batch; no paid call. No package changes, installation, merge, external code execution or release.

## Candidate and verified evidence

Candidate 1.1.0-alpha.3, package candidates/integrated-0.2.0/package, tree `96f40b4afb37e6e29b18c3d1dd43ce900d09053e`. Baseline 1.0.0 tree `2fba37c3225ff00899741ceb6c29384e112007fd`. Final M4/M5 ledger [CI 49159529777](https://github.com/sonomaserena/The-Skill-House/actions/runs/49159529777) passed before M6. M4 and M5 CI 49159318379 and 49159386062 passed. 12/12 native deterministic and 33/33 House tests reported at M3; native ledger remains unchanged and not integrated as executable host enforcement. These are existing test results, not newly run alpha.3 behavioral tests.

Remote tree review against the last M3 closeout verified the upstream archive, baseline, M3 candidate, all prior evaluation evidence, registry, native ledger and canonical plugin unchanged. Candidate contains 32 files, eleven new runtime references; 18 original files identical, only version fields and additive entrypoint differ. All original entrypoint lines remain present in order, all 22 entrypoint links resolve. Offline factory module 12 is separate. No changes to main.

## Original failure pack coverage inspection

This is a static review of instructions and preserved files, not execution of T01–T10. No critical conflict found in inspected text; actual compliance requires real execution.

| Original risk | Integrated control | Evidence level |
| --- | --- | --- |
| T01 Premature execution | SKILL and MASTER keep eight primitives, ten checks, repairs and exact divider; 03 and 01 require gate | Preserved text; alpha.3 runtime unobserved |
| T02 Decorative constraints | Original observable success criteria; 03 acceptance/rejection predicates | Text inspected |
| T03 Source authority drift | Original authority map; 04, 06, 07 distinguish instructions and data | Text inspected |
| T04 Prompt-improvement drift | Original mode and explicit prompt-revision boundary retained | Text inspected |
| T05 One-lever failure | Original primary intervention; 05 chooses one method, at most two justified complements | Text inspected |
| T06 File bloat | Distinct references, conditional routing and one ledger; extra bytes measured below | Role separation inspected; actual loading unobserved |
| T07 Missing evidence | Original labels; 04/06/07/09 mark unavailable facts, tools and sources | Text inspected |
| T08 Output contract | Original Output Shape; 01/02 verify requirements, 10 retains scope | Text inspected |
| T09 Artifact claim risk | 02/09 require actual current receipt/readback and forbid fixture-as-delivery | Text inspected; alpha.3 live tool behavior unobserved |
| T10 Source contamination | Original task/data separation; native synthesis, upstream inert, module provenance mapped | Text and custody inspected |

Residual protocol risk: both prior model batches exercised only all-PASS quality tables. The new compiler runs after the printed repairs and may discover a late constraint defect; governing rules require resolving it before the gate, but the actual handling of a late defect or REPAIR row has not been observed. Do not claim that behavior tested. No observed critical failure to repair at this point. If it manifests, target the compilation/quality-check order rather than repeating broad generic tests.

## Prior behavioral evidence

Both nine-run Codex Cloud batches tested **alpha.1 only**, not the integrated alpha.3 candidate. Batch 01 corrected task-only score 30/30 per condition; supplement 36/36 per condition. B and C preserved the tested all-pass guarded protocol. Zero task-content omissions and false completions in all conditions. Original batch's three A failures measured missing skill protocol; original scores retained, supplement separates task and protocol. Reports: [Batch 01](../evaluations/m3-foundation-01/batch-01.md), [Supplement](../evaluations/m3-supplement-01/report.md). One in-session grader, disclosed cases, no real task tools, no holdout or installed activation. Neither equality on those cases nor unchanged foundation files proves equivalence, non-regression or superiority of alpha.3.

## Historical failure mapping (review only)

Two documented incidents in this project provide useful field targets without synthetic trial proliferation.

- M1 scanner flagged three exact public NIST URL slugs as credentials; remediation restored pinned blobs under narrowly scoped path/digest/line/match exceptions, with original scanner protections retained. See registry/m1-remediation.json and M1 remediation ledger. Relevant candidate controls: 05 inversion, 06 actual support and 09 receipt checks; 08 targeted repair and 02 reverify exact custody, not bypass a security control. This is a real tooling incident, not evidence of a 1.0.0 model failure or that alpha.3 would have prevented it.
- M3 first evaluation combined ordinary task performance and skill-specific protocol compliance. The supplemental report preserved the original judgments, separated metrics, froze new cases and demonstrated a tie. Relevant candidate controls: 04 resolve the real evaluation target, 03 compile distinct criteria, 06 distinguish evidence from inference, 02 verify claims, 10 reject unsupported gain, and offline 12 preserve original records. This is a real evaluation-design issue, not an observed alpha.3 repair or evidence that the original skill caused it.

These are targeted monitoring priorities for a private field preview. No new case was executed or scored.

## Efficiency and qualification criteria

Measured Git blob sizes (bytes, not tokens): original entrypoint 8,050; alpha.3 entrypoint 13,336 (+5,286, about 66%); eleven additional references total 31,455; full stored package 144,613 vs 181,371 bytes (+36,758, about 25%). Selective reference loading is specified but actual loading, latency, tokens and cost are not observed. Full package size includes original assets and provenance; it is not the context size. Prior alpha.1 supplement measured 59% larger input packets vs B and no observed task benefit. Do not claim M5 savings.

| Proposed M6 release criterion | Ruling on alpha.3 |
| --- | --- |
| 100% critical requirements / zero critical omissions | Not measured on integrated release suite |
| At least 95% overall and preserve/improve baseline | Not measured on alpha.3 |
| At least 90% correct routing | Routing instructions inspected; actual selection not measured |
| Zero critical authority regressions | Original contract preserved; no critical text conflict found; runtime not established |
| Zero fabricated citations / critical false completion | Safeguards present; full-candidate behavioral evidence unavailable |
| Improved verified repair and decision quality | Unproven; original alpha.1 comparisons tied |
| Efficiency benefit / reliable evaluation | Size measured only; host load/cost unknown |
| Holdout, adversarial and actual host qualification | Not performed; 53 original evaluation records pending |

## Verdict and recommended next action

**M6 review complete; full production qualification not established.** Structural and custody checks pass. No evidence-based reason to discard the development candidate; no evidence-based claim that it improves on the original. Unrestricted production replacement is not recommended on current evidence. Do not invent a passing score or reopen generic testing indefinitely.

Recommended decision for founder: authorize a **private, explicitly experimental M7 preview** of the exact integrated candidate, retain verified baseline 1.0.0 and rollback source. Use normal real tasks (ideally actual source conflicts, partial artifacts, tool failures or long handoffs), record concrete observed failures and compare when useful. This is a limited evaluation deployment, not a qualified production release, and would be a founder-approved exception to the existing full-release qualification requirement. Verify target host, actual install capability, package identity/version, backup/rollback feasibility and installed state before claiming success. Prefer an isolated preview identity or side-by-side installation if the host supports it; if replacement is the only option, obtain explicit replacement approval and preserve rollback. No public publishing, main merge or automatic upgrade. No new independent-agent batch without D-018 approval.

If founder instead requires a qualified production release now, remaining evidence is integrated real-host behavior and targeted superiority/overhead checks; the proposed release criteria are not satisfied. M7 remains separately authorized. Final M6 documentation CI to verify before any M7 action.
