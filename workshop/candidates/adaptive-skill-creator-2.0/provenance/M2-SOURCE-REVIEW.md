# M2 source review and adoption boundaries

The following mechanisms were inspected at the original M0 source pins. No upstream code was executed or vendored. M2 uses first-party Python and the existing House dependencies and evidence schemas. Full publisher file identities for S03 remain in [archives.json](archives.json); the exact Apache license is already held in [Anthropic license](ANTHROPIC-LICENSE.txt).

| Reviewed source | Mechanism adopted and boundary |
| --- | --- |
| Anthropic references/schemas.md at c82f95b | Separate immutable task, run, grading and comparison records; keep existing ASC contracts and fixed anchors |
| Anthropic agents/grader.md | Evidence-backed assertion review, check actual outputs, critique weak checks; reviewer roles only |
| Anthropic agents/comparator.md | Opaque A/B and comparison prior to reveal; frozen ASC rubric replaces post-output rubric generation |
| Anthropic agents/analyzer.md | Compare revealed conditions and traces, identify hypotheses; no automatic patch or causal assertion |
| Anthropic scripts/aggregate_benchmark.py | Paired aggregation and variability; undefined metrics remain null, report missingness instead of zeros |
| Anthropic scripts/generate_report.py | Reviewed as later presentation inspiration; no HTML viewer or external font requests in M2 |
| Superpowers writing-skills at collection a4fe0af | Predefined normal/boundary/pressure tests, no-skill baseline, reproduce failure before repair; no subagents or mandatory deletion of baseline |
| Superpowers test-driven-development at collection a4fe0af | Reviewed test-first method; M2 freezes engineering plan before implementation, but did not run the Python suite red before implementation; do not claim a completed empirical RED/GREEN/REFACTOR cycle |
| Magnus Hedemark agent-evals-and-observability and dataset/design references at collection a4fe0af | Immutable paired case roster, missingness, separate evidence modes, hard risk vetoes; no telemetry, stateful tools or independent execution |

Exact additional blob pins: Superpowers test-driven-development SKILL.md 46838cc9e893c06259e3bdad0fc2425b36242f15; Magnus agent-evals-and-observability/references/datasets.md 28655b6315875ff01b8e65533bc93afc7ebdd452; references/evaluation-design.md 5a975a76efbf1191e0a1b9cf201653a47b6bd682. Primary SKILL.md pins and source paths remain in [S04–S08 register](s04-s08.json). MIT copyright notices remain pinned there; exact license texts retained in [Superpowers license](SUPERPOWERS-LICENSE.txt) and [Magnus license](MAGNUS-LICENSE.txt).

The Anthropic model/CLI runner, description optimizer and report viewer are not adopted or executed. No dependencies beyond the House Python toolchain. Runtime authorization, data access, actual fresh capture and independent review remain separate from the local software's structural validity. The source methods' own further dependencies are not implicitly approved.
