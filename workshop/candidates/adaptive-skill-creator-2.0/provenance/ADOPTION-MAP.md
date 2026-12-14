# Source adoption map

This is a design-level adoption map, not executable clearance. All supplied exact file identities and license records are in [archives.json](archives.json); extra library methods are pinned in the adjacent source registers. Read linked resources, verify their rights and inspect code, network, filesystem and subprocess behavior before actual reuse. A method can be independently reconstructed without importing an entire upstream project.

| Source component | Intended mechanism | Milestone and requirement |
| --- | --- | --- |
| S01 SKILL.md and inference/preservation reference | Intent, scope, bounded clarification, source protection | M0–M8, P01–P06 E01 E05 |
| S01 voice-and-creative-fidelity reference | Creative fidelity and style independence | M4, P03 P04 U-F |
| S01 platform-and-delivery reference and metadata/icon | Platform truthfulness, stable identity | M1/M5, P06 P08 |
| S01 evaluation reference and check_evidence.py, plus House 1.1.1 successor | Frozen two-stage checks, routing split, repair limits, evidence integrity | M2/M3, P07–P10 E08 E09 E10 |
| S02 SKILL.md | Progressive disclosure, degrees of freedom | M1, E06 U-B |
| S02 scripts/init_skill.py and scripts/generate_openai_yaml.py | Deterministic scaffold and metadata; inspect sibling import, PyYAML and file writes | M1, E07 |
| S02 agents/openai.yaml and references/openai_yaml.md | OpenAI-specific interface metadata | M1/M5, E07 E11 |
| S02 scripts/quick_validate.py and S03 scripts/quick_validate.py | Consolidated structural validator; avoid duplicate validation paths | M1, E07 |
| S03 scripts/package_skill.py | Target packaging; inspect path safety, archives and validation | M1/M5, E07 E11 |
| S03 SKILL.md, references/schemas.md, agents/grader.md, agents/comparator.md, agents/analyzer.md | Normalized tests, grader/comparator/analyzer roles; preserve ASC pre-freeze policy | M2, E08 U-C |
| S03 scripts/aggregate_benchmark.py and scripts/generate_report.py | Benchmark aggregation and reporting | M2/M6, E08 |
| S03 scripts/run_eval.py, scripts/improve_description.py, scripts/run_loop.py, scripts/utils.py, `scripts/__init__.py` | Claude CLI-dependent trigger experiments and optimization; isolate subprocess, dependencies and budget | M3, E09 U-D |
| S03 assets/eval_review.html, eval-viewer/generate_review.py, eval-viewer/viewer.html | Interactive review; inspect escaping, local HTTP serving, paths and browser calls | M6, U-C |
| S02 and S03 LICENSE.txt | Apache-2.0 text retained; preserve notices and mark modifications when adapted | Every adoption |
| S04–S16 | Methods mapped in pinned primary source registers; additional S04/S07 paths in supplemental.json | U-A–U-G, E01–E12 as specified |
| S17–S19 | Optional experiments and deferred sources | No adoption until scoped review |

Additional source-group rights: MIT text was inspected at each S04–S19 collection root. The Yao Factory gitlink and collection snapshot are separate references; do not assert equivalence without comparison. Skill-specific or embedded third-party material may carry additional terms. The openai/plugins Factory reference remains research-only due to unresolved licensing. No upstream executable has been adopted at M0.
