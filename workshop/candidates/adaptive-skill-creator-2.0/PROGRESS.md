# ASC 2.0 — progress register

Date: 2026-12-14. M0 foundation candidate prepared against House base `c1f900e06201cb9aae052d54847c7ee74526e5a8`. Base existing Validate runs 49299485385 and 49299400966 passed. First candidate 5ffa736 passed structure (0 errors, 11 existing advisories) and all 76 tests, including six ASC tests; existing Validate run 49304618057 failed only on an extra blank line in the handoff Markdown. The formatting issue is corrected, with no change to the original specification or frozen cases. Second candidate 2054d04 also passed the validator and all 76 tests; run 49304930647 failed Markdown on a literal Python filename in the new adoption map. It is now formatted as code. Corrected candidate 9800e7f passed the complete Validate workflow ([run 49305162443](https://github.com/sonomaserena/The-Skill-House/actions/runs/49305162443)), including all 76 unit tests (six ASC M0), zero structural errors, 11 pre-existing advisories and Markdown. Comparison against the pinned House base shows no changes to skills, plugins, qualification, registry or workflows. Engineering acceptance is demonstrated; this closeout record must pass the existing workflow before integration. Do not advance to M1 in this assignment.

| Acceptance requirement | Evidence at candidate creation |
| --- | --- |
| Freeze S01–S03 and original ASC | Archive CRC/hash checks 3/3; 33 files; original historical House 8/8 blob match; current House 1.1.1 preserved |
| Publisher provenance, rights and mapping | 7/7 OpenAI and 18/18 Anthropic match official pinned files and A Common Place payloads; Apache text included; S04–S19 primary paths/commit/blob/license records; no code copy, component/transitive review before reuse |
| House and Factory reconciliation | [Architecture](ARCHITECTURE.md); current House complete tree 1,047 entries; Factory 49 tree entries, six gitlinks; no migration |
| Contracts and profiles | [Schema](contracts.schema.json), [profiles](profiles.json); existing evidence v1 preserved; schema and preservation tests in existing suite |
| P/U/E traceability | [Frozen plan](../../../evaluations/adaptive-skill-creator/2.0-m0/plan.md): all 29 requirement IDs mapped; 30 scenarios plus 12 routing queries; no model execution |
| Paths and thresholds ratified | [Decisions](DECISIONS.md), ASC-D05–D12 |
| Baseline characterization, permissions | [Architecture](ARCHITECTURE.md); historical trial bounded; complete installed parity and fresh host behavior unverified |
| Independent governance | QEP operational stop unchanged; no new automations, agents, paid calls, registry or release |

## Roadmap

| Milestone | Disposition |
| --- | --- |
| ASC M0 Architecture & Preservation | Complete — merged at 7b6e45c, main Validate 49305546294 passed |
| ASC M1 Unified Construction Engine | Complete — merged at 81b152b, main Validate 49311329069 passed |
| ASC M2 Empirical Evaluation Laboratory | Complete: closed 2026-12-14 on founder confirmation of bundle custody (ASC-D26) |
| ASC M3 Activation & Repair Optimization | Engineering verified 2026-12-14; routing experiment and repair retest open pending separate authorization (ASC-D29) |
| ASC M4 Knowledge & Reverse Engineering | Planned |
| ASC M5 Cross-Platform Compilation | Planned |
| ASC M6 Evaluation Studio | Planned |
| ASC M7 Skill House Integration | Live integration blocked by existing QEP stop |
| ASC M8 Comparative Qualification | Planned; independent assessment and owner gate required |

All six installed textual resources exposed to this session (entrypoint, four references and checker) were compared with the historical source and match after trimming trailing whitespace and the tool resource-list wrapper. YAML and icon are not exposed by the installed read tool, so full installed-package parity remains unverified. No upstream scripts executed, no current canonical skill changes, no new automation, no private QEP mutation during M0. Full publisher release distribution provenance and installed-package byte parity are not inferred. M0 records evidence and unknowns; actual new runtime behavior, semantic contract implementation, source code reuse clearance, native host activation and comparative performance belong to later milestones.

## M1 — Unified construction engine

Owner authorized M1 only. Main base 7b6e45c; existing main Validate 49305546294 passed. Initial candidate 0f8ae58 passed [Validate 49309930450](https://github.com/sonomaserena/The-Skill-House/actions/runs/49309930450) with 90 tests, zero structural errors, 11 existing advisories. All 14 new M1 tests passed. Hardening adds destination isolation, active SVG pattern and nested archive rejection, schema-shaped success results and a future-safe historical preservation test. Hardened candidate 2c4a077 passed Validate 49310654885 with 91 tests; documented candidate 0e50a65 passed [Validate 49310882400](https://github.com/sonomaserena/The-Skill-House/actions/runs/49310882400). Exact comparison to M0 shows no changes to held skills, plugins, registry, qualification, workflows or frozen M0 evaluation files. Both retained license blob IDs match the upstream pins. All M1 engineering acceptance criteria are met within the structural scope; [closeout](../../../evaluations/adaptive-skill-creator/2.0-m1/report.md) and [observed hashes](../../../evaluations/adaptive-skill-creator/2.0-m1/observations.json) record the actual evidence. Final closeout commit must pass existing CI before integration. See [construction manual](M1-CONSTRUCTION.md) and [verification plan](../../../evaluations/adaptive-skill-creator/2.0-m1/plan.md).

No new model calls, native installation, independent agents, additional automations, QEP mutation or M2 implementation. Structural proof is distinct from behavioral testing; the frozen M0 behavioral cases remain unrun.

## M2 — Empirical Evaluation Laboratory

Owner authorized M2 only. Base 81b152b; main Validate 49311329069 passed. Frozen M2 verification and pilot plan committed before implementation at 8cad642. Initial candidate 220f3cc passed Validate 49319284104 (103 tests); hardened candidate d1c3103 passed 49319528188 (104 tests); documented candidate 52e32b6 passed [Validate 49320158188](https://github.com/sonomaserena/The-Skill-House/actions/runs/49320158188) (105 tests, 14 new M2 methods, zero structural errors, 11 pre-existing advisories). Source notices match pinned blobs. Exact diff leaves held skill packages, registry, qualification, prior M0/M1 evaluation folders and workflows untouched. [Closeout](../../../evaluations/adaptive-skill-creator/2.0-m2/report.md) and [observed pilot hashes](../../../evaluations/adaptive-skill-creator/2.0-m2/observations.json) retain evidence; [Laboratory manual](M2-LABORATORY.md) explains operation.

M2 engineering gate passes. The fresh empirical gate is blocked: no Claude/Codex CLI or authorized fresh model endpoint in this session; no new agents or paid calls. The actual deterministic pilot preparation reproduced the M1 skill archive, froze a two-pair no-skill comparison, and recorded four blocked assignments without outputs or scores. Zero fresh model executions. No creator performance claim. Preserve the block, complete the fresh matched trial with actual captures and review before M2 operational closeout; do not start M3. Final closeout commit is subject to existing CI prior to integration. QEP remains suspended; no new automation, independent agent, paid call, installed modification or live QEP write.

### M2 empirical follow-up, 2026-12-14

Main c12e5a9 passed Validate 49320599872. The [empirical review](../../../evaluations/adaptive-skill-creator/2.0-m2/empirical-closeout.md) and [preflight evidence](../../../evaluations/adaptive-skill-creator/2.0-m2/preflight.json) reproduce all four pilot identities and the same four blocked sides. Codex CLI now reports a login, but agent execution is excluded and no eligible separate runtime with verified no-charge capacity was available. Zero executions, captures or reviews and 0/2 matched pairs. No score. ASC-D23 keeps operational acceptance open pending fresh execution, import and review. M3 remains stopped and QEP remains suspended.

### M2 fresh pilot, 2026-12-14

The founder authorized four isolated executions. The [fresh pilot closeout](../../../evaluations/adaptive-skill-creator/2.0-m2/fresh-pilot.md) and [observation record](../../../evaluations/adaptive-skill-creator/2.0-m2/fresh-observations.json) record the outcome. The plan `d393d53d…a4a1` was frozen and pushed at `52903c7` before dispatch, with the dataset and rubric unchanged. Four headless CLI executions ran, one call each, with no retries, no tools and no overage. Captures were imported, reviewed same-session against blind packets, compared, revealed, analyzed and aggregated. Results: ordinary 6/6 against 6/6, boundary 5/6 against 5/6, mean paired difference 0.0 points, no vetoes. Both boundary outputs filed the unconfirmed draft under Decisions. The v1 checker reports a valid record with 2 passed and 2 failed. M2's operational gate is met as honestly labeled, non-independent review; the milestone is eligible for closure once the founder holds the private bundle. No gain or superiority is claimed. M3 is not started and the QEP suspension is unchanged.

## M3 — Activation & Repair Optimization

Founder authorized M3 on 2026-12-14 with M2 closed (ASC-D26) and every further execution requiring its own authorization (ASC-D27). The [plan](../../../evaluations/adaptive-skill-creator/2.0-m3/plan.md) was frozen at eb13680 before any M3 code. The [closeout](../../../evaluations/adaptive-skill-creator/2.0-m3/report.md), [observations](../../../evaluations/adaptive-skill-creator/2.0-m3/observations.json) and [operating manual](M3-ACTIVATION-REPAIR.md) record the result. The new activation and repair tools pass every engineering gate: neighbor-aware datasets with `none`, confusion metrics with null zero denominators, partition isolation and spending, bounded variants, scoped repair records, targeted retests with protected regressions, and the two-cycle stop. 122 tests pass locally, 17 of them new, and four planted defects were caught. A review against the frozen plan found the first draft refused pending retest results where A08 says they block. The code was corrected before closeout.

Both empirical pilots are prepared from frozen material with zero executions. R1 runs the M0 routing seed against the 1.1.1 description (ceiling 84). R2 reproduces and retests the M2 boundary failure with a one-line body repair (ceiling 18). Both wait for founder authorization (ASC-D29). Native host selection is unverified. No model calls, agents, automations, installs or QEP writes. M4 is not started and the QEP suspension is unchanged.
