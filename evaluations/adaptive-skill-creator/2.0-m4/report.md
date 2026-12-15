# ASC M4 — knowledge and reverse-engineering closeout

Date: 2026-12-15. Base `8051e7c`, where M3 closed (ASC-D32). The [frozen plan](plan.md) (SHA-256 `300f058d…82cc`) and [unseen fixtures](fixtures.json) (`9e54ed34…71ee`) were committed and pushed at `85219a5` before any M4 code. The pilot, the frozen technical method and the frozen Fidelity Contract were pushed at `f11bb7b` before any trial output was written. No model was called. Every result below is deterministic tooling or Steward work in the same session, labeled as such. Hashes are in [observations.json](observations.json).

## What was built

`scripts/asc/knowledge.py` (version 2.0.0-m4) implements catalog routing, source identity and rights, injection scanning, atomic claims, novelty and leverage decisions with M0 adoption records, scoped references with trace verification, a hashed private-data boundary, workflow recovery and the Fidelity Contract, plus executor-trial preparation. `scripts/asc/m4_pilot.py` runs a recorded pilot from a committed request. The [operating manual](../../../workshop/candidates/adaptive-skill-creator-2.0/M4-KNOWLEDGE.md) explains both. The new suite has 32 tests mapped to K01–K12; the full suite runs 157 tests and passes.

## The source-to-reference pilot

The query, in library vocabulary only, was "learn from existing work and reconstruct a system workflow." It routed to INT-02 (learn from reading and existing work), INT-06 (understand and reconstruct a system) and INT-03. The index is stale: audited at `3ba0ae19`, read at `a4fe0af`. A read-only Git comparison in this session showed none of the six pilot sources changed between those revisions, so staleness did not affect them. Four sources were route starting points; S09 and S12 were reached by their register pins.

All six primary files matched their pinned blobs and all six resolved to MIT license files whose blobs match the register. Seventeen claims were taken, each a quote verified at its lines and blob. Eight were proposed (seven for the reference, one as tooling). Nine were rejected:

- **Redundant:** C01 (no invention, already House guidance), C08 (thin input is provisional, already House guidance) and C14 (a generic restatement of C09 inside the corpus).
- **Incompatible:** C04 (writes `SPEC.md` into the studied repository), C05 (a fixed seventeen-section document), C07 (Hermes memory-tool state), C10 (a three-insight quota the specification forbids) and C11 (a third-party reading proxy for blocked addresses).
- **Low leverage:** C05 and C16 (self-correction in live speech).

The [reference](pilot/run/reference.md) has seven items in three sections, 4,258 bytes, with verbatim quotes at 8.7 percent and every source's copyright line. Its seven traces were re-verified against the library from the committed record. The injection scan found no hostile lines in the six sources and recorded 18 directives, 17 of them in S09's agent-addressed headers and "you must" lines; all were read as data. The boundary check against four hashed phrases from a synthetic private incident note, kept outside Git, found nothing in the query or any output. Provenance caveats are recorded without being resolved: S09's license names a different holder from its publisher, and S10 is distilled from a third-party article whose captured text was not used. The [source review](../../../workshop/candidates/adaptive-skill-creator-2.0/provenance/M4-SOURCE-REVIEW.md) gives each boundary.

## Reverse-engineering trials on unseen inputs

These are Steward trials in the same session, run on the frozen fixtures. They are not executor trials.

- **Technical (C15).** The method was derived from two successes and one failure without the unseen section, hashed (`6f948c47…2bff`) and pushed. It then judged T-U1 conforming and T-U2 violating, because the preview was published before the master was archived. All six frozen classes matched, including `archive_master` as the step the failure note implicates and `tag_species` as incidental.
- **Creative (C28, C04).** The contract (`0999c684…e8ce`) took three structural claims as evidence from both samples and left word choice and sentence length provisional, with two stated uncertainties. The Steward's rewrite had no mechanical violation, and four review items were judged met with quotes in the [review](trials/creative-review.md), one of them a judgment call on how "evaporation" was paraphrased. The control output failed on missing protected meaning, a canon contradiction and counterexamples.

## Gate

| M4 gate requirement | Status | Evidence |
| --- | --- | --- |
| Catalog routing, provenance and rights, novelty and leverage, scoped distillation, workflow and behavior recovery, Fidelity Contract | Met | K01–K12, 32 tests |
| One authorized source-to-reference pilot with exact source trace | Met | Seven traces verified at blob |
| Rejected redundant or incompatible insight | Met | Three redundant, five incompatible, two low leverage |
| Private-data boundary check | Met | Vocabulary-restricted query; hashed check clean |
| Creative and technical reverse-engineering trials on unseen inputs | Met in-session; executor trials run (12 of 12) | Technical met; creative candidate not met under the frozen bar. See the [empirical closeout](empirical-closeout.md) (ASC-D35) |
| No invented dependencies or source claims | Met | Every claim verified at bytes; dependencies taken from the sources |
| Missing source and prompt injection tested | Met | K02 and K04 fixtures; real scan recorded |

## Prepared for separate authorization under ASC-D27

Both trials use the M2 fresh-pilot protocol family, three attempts per condition, baseline against the bare task and candidate with the pilot reference, zero additional charge with a stop on overage, and same-session review labeled as such unless the founder names an external reviewer.

| Trial | Plan hash | Ceiling |
| --- | --- | --- |
| [M4-T1 technical](trials/asc-m4-t1-technical/plan.json) | `0ec93106f0a0c649147c4cd8e0f534f0fb8f1f12dcf27286b80574f2fb75aae0` | 6 executions |
| [M4-T2 creative](trials/asc-m4-t2-creative/plan.json) | `523cd4c4747d614d38074ea062da0639bd78bbc28e32563b6acfad454206f19f` | 6 executions |

## Limits

The pilot judgments are the Steward's, made and reviewed in one session. Novelty is judged against seven named House files, so guidance elsewhere could make a "new" claim redundant. The injection scan is a pattern backstop and cannot certify that a source is safe. Workflow recovery works on traces already reduced to steps and values; turning raw notes into traces is still judgment. The proposed reference is not part of the held skill, whose identity is unchanged. M4 claims no native activation, no superiority and no QEP qualification, and M5 has not started.
