# M3 — Foundation engineering report

Status: implemented and deterministic checks verified; behavioral exit gate open. M3 only, no M4. M2 approved within documented scope; final M2 CI 49151806471 passed.

## Deliverables and verified custody

| Deliverable | Status |
| --- | --- |
| Frozen plan and cases | Commit 66c33fac35c007e3da269e513cfcf1bd724f6c69 before construction; CI 49154151060 passed |
| Runtime 03, 01, 02, 08 | Four native subordinate references in candidate package |
| Offline module 12 | evaluations/foundation-regression.md, not in runtime |
| Native reference ledger | runtime/foundation/ledger.py, no real host adapter |
| Candidate | 1.1.0-alpha.1; 25 files, 18 unchanged original files, 3 modified copies (entrypoint additions and version manifests), 4 new references |
| Original baseline | 21/21 preserved; baseline and canonical tree 2fba37c3225ff00899741ceb6c29384e112007fd |
| Candidate package tree | 2b33264a2586efc4293a5c8789952a325358d0b1 |

The original MASTER, authority map, failure pack, assets and ordinary mode routing are retained. The entrypoint adds selective compilation after repair and before the existing execution divider, then orchestration/verification/recovery for applicable guarded tasks. Source materials have no authority. No upstream code directly reused or executed; no module beyond the M3 set, installation, deployment or main merge. The current candidate is an isolated engineering artifact, not a qualified release.

## Validation

- Candidate build 0cf75683743e547908c14b89321669d338e295d4; [House CI](https://github.com/sonomaserena/The-Skill-House/actions/runs/49154315664) passed.
- Native implementation d28cc4a097b942e25d707c82cbbac1ffe50993b2; [native workflow](https://github.com/sonomaserena/The-Skill-House/actions/runs/49154467267) and [House CI](https://github.com/sonomaserena/The-Skill-House/actions/runs/49154467189) passed.
- Evidence commit 2bd7259098489b55bf4ca5a3b7292b7e836d8684; 12/12 deterministic synthetic checks passed, all raw outputs retained, 33 existing unit tests passed, House validator zero errors and 10 existing advisories. House evidence checker valid (12 passed, 62 pending, exit 2). Frozen plan/cases identical to freeze commit. Baseline and archive unchanged.
- The reference ledger validates supplied transitions and proof metadata only. It does not execute tools, establish authority, authenticate receipts, or persist state. In a skills-only host the references are instruction-driven, not executable enforcement.

## Unresolved qualification

No fresh executor batch has been approved or run. No baseline or candidate behavioral scores, routing accuracy, comparative improvement, real-host activation or installation observed. Pending: 45 matched A/B/C execution records, 8 description-only routing records, 9 factory-method records. M6 unseen holdouts not exposed or run. The governing M3 exit criterion requires matched trials showing fewer omissions and false completion without critical regressions. Deterministic results cannot establish that criterion. M3 is not passed.

## Next authorization

First narrow trial batch: F01, F03 and F04 under A/B/C, nine independent executions total, one short response per executor. Use an approved separate runtime; this chat does not expose a suitable independent-agent executor. Estimate only, based on House's earlier narrow batch of four at 50,000–80,000 tokens: nine at roughly 112,500–180,000 tokens, actual allowance percentage unknown; budget is not approval. No paid API calls. See M3_TRIAL_HANDOFF.md. Stop after the batch; retain failures and request further authorization if needed. No M4.

## Subsequent authorization checkpoint

Founder explicitly authorized proceeding with the proposed M3 Trial Batch 01 on 2026-12-13 ("Proceed based on my own authorization"). This authorizes exactly nine independent executions of F01/F03/F04 under A/B/C, under the existing frozen plan and D-018. Final prior ledger CI [49154689094](https://github.com/sonomaserena/The-Skill-House/actions/runs/49154689094) passed. Current session has no suitable independent-agent executor; connector discovery and local CLI availability checks found no accessible Claude Code/Codex runtime. No trial was launched, no external service credits or paid API used, and no evidence rows were changed. Batch status: authorized, execution blocked by runtime availability. Do not ask the founder to approve this same batch again; resume in a suitable independently executing runtime after verifying the latest ledger CI. No additional batches or M4 authorized.
