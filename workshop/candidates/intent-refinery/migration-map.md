# Intent Refinery: migration map from MCG 0.2.1

Where every part of Master Constraint Generator 0.2.1 went in the Intent Refinery 2.0 build. The specification asks for this record before anything is pruned (page 3). It is kept outside the runtime package, as page 15 requires.

- **Baseline:** `plugins/master-constraint-generator`, version `0.2.1+bundle.9ba6aa880ca2eebce729e821b9fc8ad7`, unchanged and still pinned. It is the rollback copy (D27).
- **Build:** version `2.0.0-rc.1`, in two editions that share one method (D-023). The Claude edition is the standalone skill at `skills/intent-refinery`. The ChatGPT edition is the self-contained plugin at `plugins/intent-refinery`. Written at milestone M2 on 2026-12-14, extended at M3, and packaged at M4 the same day.
- **Method:** the Steward played the Architect in-session at every milestone. No agents ran. Line-level preservation of the gold corpus was checked by script at M2, and its bytes were confirmed unchanged at M3 and M4 (below). Everything else was read and carried across by hand.

## File by file

"Kept" means the capability survives with one owner in the new package. "Retired" means it was deliberately dropped, with the reason and the decision that allows it.

| 0.2.1 file | Disposition | Now lives in |
| --- | --- | --- |
| `skills/instructions/SKILL.md` | Replaced. The generic folder name `instructions` becomes `intent-refinery` (page 15, D25). Commands, diagnose-first, preserve-strong-signals, smallest useful repair, conditional modules and no execution of the task are kept. The mandatory eight-part output becomes an internal checklist (D15). The rule that every fence must name an exact bad output is kept as a quality standard, not a count (D17). | `SKILL.md` |
| `01_The_Architecture_of_a_Perfect_Constraint.md` | Merged (D20). The eight components, their examples, the five hidden questions, the lens and decision pairing, the fast template and the constraint-first prompt are kept. The "always produce all eight sections" rule is retired (D15). | `constraint-compiler.md`: checklist, reusable forms |
| `02_MCG_Constraint_Generator_Runtime_Model.md` | Merged. Command behaviour, avoiding empty quality words, forcing tradeoffs, naming the weak output, keeping unknowns visible. Its two quoted examples live in the gold corpus prompts. | `SKILL.md`; compiler checklist and output sections |
| `03_The_Constraint_Architecture_Bible.md` | Merged. Lens table, decision modes, fence categories, domain output shapes, the stress-test sequence (now Verify), and the case-study questions. Retired as no-ops: the four levels of prompting and the list of recommended domains. | Compiler checklist, verification, reusable forms |
| `04_Constraints_Examples.md` | Kept. Both worked deliverables are carried into the gold corpus in full. The two prompts are byte-identical to prompts 1.1 and 1.2 in `05`, apart from one blank line, and were removed as duplicates. | `gold-corpus.md` section 5 |
| `05_8_Prompts_Constraints.md` | Kept in full. The file's boundary note is restated. | `gold-corpus.md` section 4 |
| `MCG_Gold_Standard_Annotations_Exemplars.md` | Kept in full after its header. | `gold-corpus.md` section 3 |
| `mcg_gold_patterns_v1.1_matrix.md` | Split by owner. Pattern sections I–VIII and XIV–XVI stay with the corpus. The ladder, preservation, add-only-if-missing, restraint and damage rules move to the compiler. The CEH module matrix moves to conditional modules. Patch notes are retired as history. | Gold corpus section 2; compiler; conditional modules |
| `MCG_Source_Manifest.md` | Retired as runtime material. It described the Custom GPT knowledge bundle, which no longer exists in this form. The authority ladder is kept. Source custody now lives in the house registry and this map. | `SKILL.md` and conditional modules (authority) |
| `mcg_bundle_index_v1.1.md` | Retired as runtime material, for the same reason. Its reliability rules are kept. Its file map is replaced by the references list in `SKILL.md`. | `SKILL.md`; compiler restraint rules |
| `mcg_runtime_orchestrator_v1_engine.md` | Merged (D08). Modes A to E become routing lanes, and Mode E (file maintenance) becomes the system-architecture lane, generalized to any prompt system the person maintains. Mode F (review of MCG's own bundle state) is retired because the house registry does that job. The recognition ladder and the restraint and damage rules are kept. | Conditional modules (routing); compiler (intervention, editing) |
| `mcg_project_router_v1_engine.md` | Merged (D08). The request-type table and tie-break rules are kept. The silent routing packet is replaced by the operating sequence. | Conditional modules (routing); `SKILL.md` |
| `mcg_internal_loop_router_v1_engine.md` | Merged (D08). Intake, source gate, trigger scan, one lever, output contract, self-audit and handoff become the Read, Calibrate, Reconcile, Intervene and Verify sequence. | `SKILL.md`; compiler verification |
| `mcg_one_lever_intervention_map_v1.md` | Kept and made central (D04). It gains two levers: strength recalibration and restraint repair. | Compiler, "Choose one lever" |
| `mcg_authority_boundary_v1.md` | Kept (D05). Ladder, source-role map, data boundary, conflict matrix, unknown label, pause triggers and fences. | Conditional modules; `SKILL.md` |
| `mcg_prompt_compiler_v1_engine.md` | Unified with refinement (D07). Labels, assumption rules, the RESCOPE FLAG, rewrite depth, module selector, boundary template and safety behaviour are kept. Retired: the template input schema, the mandatory eight-section output package (D15, D16), the "at least three failure modes" gate (D17) and the 20-point scorecard. Its runtime invocation stub is retired because the boundary template and constraint-first prompt cover it. | `constraint-compiler.md` |
| `mcg_prompt_refinement_v1_engine.md` | Unified with the compiler (D07). Depth logic, drift checks, engine fences and the quality gate are kept, minus "more constrained than the original", which conflicted with loosening (D18). | `constraint-compiler.md` |
| `mcg_quick_intake_v1_template.md` | Kept in compact form, with the canon and quota fields. The handoff lines are retired. | Compiler, "Fragmentary requests" |
| `mcg_evaluation_v1_checklist.md` | Rewritten as behavioural evaluation (D13, D15). Hard gates and the rule that a missing safety-critical module fails are kept. Retired: the 22-dimension scorecard and "MCG structure compliance". The CEH trigger scan is kept. | Compiler, "Evaluating a prompt"; conditional modules, "The trigger scan" |
| `mcg_operating_persona_v1.md` | Retired as a standalone file (D19). Its working voice, decision temperament and user relationship are kept. The Filipe Vea persona substrate is retired with it: the file already barred it from appearing in output, so only the voice it shaped carries forward. | `SKILL.md`, "How it talks" |
| `lookup/knowledge-index.json` | Retired. It mapped GPT upload names to package paths. | None needed |
| `plugin.json` | Rebuilt at M4 for the ChatGPT edition in the founder's current two-manifest convention: `plugin.json` with an `extensions.com.openai` block, and `.codex-plugin/plugin.json` with a top-level `interface` and `"skills": "./skills"`. The name `gpt-375f389b…` becomes `intent-refinery` (D25), the author is the founder rather than "GPT Creator", and all five commands are described. | `plugins/intent-refinery/plugin.json` and `.codex-plugin/plugin.json` |
| `agents/openai.yaml` | Rebuilt at M4. 0.2.1's `short_description` was cut off mid-word. The new file follows the OpenAI skill creator's documented limits: quoted strings, a 25–64 character description, and a default prompt that names `$intent-refinery`. | `plugins/intent-refinery/skills/intent-refinery/agents/openai.yaml` |
| `assets/gpt-icon.png` | Kept byte for byte at M4 as `intent-refinery-icon.png`. It is the founder's own artwork and carries no old name. | `plugins/intent-refinery/assets/` |

## What M3 added

M3 is the specification's command modernization (page 17). It added no file: each new behaviour went to the mechanism the specification assigns it (pages 8 and 9), inside the four references D31 allows. The gold corpus was not touched.

| Requirement | Where it lives | Owner |
| --- | --- | --- |
| Five commands with distinct intervention contracts | `SKILL.md`, "Commands": each command states how far it may go. Full output contracts in the compiler, "Output by command". | Editing |
| `/constrain-from-example` | Compiler, "Example extraction": context, observe, evaluate (recurring, contextual, incidental), separate content from quality, infer, calibrate, deliver. Confidence is stated in words. The specification's synthetic illustration is kept, labelled as an aid. | Editing |
| `/loosen` | Compiler, "Loosening": where overconstraint hides, the two-question test, narrow before soften before delegate before remove, authority deciding what waits for the person, propagation, never tightening, and "nothing is over-rigid" as a finding. | Editing |
| Bad-output diagnosis in `/constrain-audit` | Compiler, "Diagnosing a supplied output": four kinds of observed failure (omission, intrusion, misweighting, over-compliance), the suspected cause kept separate, root-cause clustering, confidence for a single draw, and the smallest fix. | Diagnostics |
| Visible requirement-change propagation | Conflicts and dependencies, "Show the propagation" and "When the person changes a requirement". The specification's primary-sources case is the worked example. An audit can trace a hypothetical change without applying it. | Integrity |
| Mode selection across all five commands | `SKILL.md`, "Choosing the mode": an explicit command wins, with an honest fallback when the input doesn't suit it. An ordered reading for inference, a requirement change handled as an overlay on any mode, and the inferred mode named when another reading was plausible. Lane detail in conditional modules, "Routing". | Intelligence (routing) |
| Same-prompt comparison | Compiler, "Same prompt, different commands": the specification's page 11 illustration, as guidance only and not a test case. The `/constrain` line is derived from the protection rule, because page 11 doesn't show that command. | Editing |

Audit-only and smallest-repair behaviour were preserved. `/constrain-audit` still returns no rewritten prompt unless asked, and `/constrain-light` still treats zero edits as a complete answer.

## What M4 added

M4 is the specification's preservation, packaging and interoperability milestone (page 18). The founder's decisions for it are D36–D39 in [the candidate](../intent-refinery.md#amendments-to-the-specification). The build choices are [D-026](../../../docs/decisions.md#d-026-how-intent-refinerys-m4-build-was-shaped).

| Requirement | Done |
| --- | --- |
| Preserve unique knowledge | The gold corpus ships whole, both worked deliverables included (D36). Its SHA-256 is unchanged since M2. |
| Remove true redundancy | None was found that would cost knowledge. The references grew 5,092 bytes, all of it the handoff contracts. |
| Normalize the package name | `intent-refinery` everywhere: skill folder, frontmatter, plugin folder and both manifests (D25). |
| Verify references | Every internal link and anchor resolves in both editions. |
| Check platform compatibility | Claude: Agent Skills frontmatter with `license` and `metadata.version`, an 882-character description and an install-shaped ZIP. ChatGPT: both manifests parse, every asset path resolves, `openai.yaml` meets the documented limits, and the plugin ZIP has the expected layout. The `agent-plugins.org` schema couldn't be fetched from this session, so the manifests were checked against the founder's working ones instead. |
| Define portable handoffs | Conditional modules, "Handoffs": offer rather than relay, inbound from PFN read through PFN's own task-state fields, outbound to PFN in its delta format, and outbound to Constraint Architect as Must, Default and Open. Neither neighbour was modified (page 16). |
| Measure package size | Below, with the loading path each command is designed to read (D38). |
| Keep the editions one method | The plugin's skill folder is byte-identical to the Claude edition's, plus `agents/openai.yaml`. `tests/test_intent_refinery_editions.py` fails if they drift. |

## Decisions D01–D24 at M4

| ID | State at M4 |
| --- | --- |
| D01 | All eight capabilities are functions owned by the four mechanisms (`SKILL.md`). |
| D02 | The conditional modules are kept and activate by trigger. |
| D03 | The gold corpus is kept whole: examples, annotations, both worked deliverables and provenance (D36). Unchanged since M2. |
| D04 | The intervention map is central to Intervene. |
| D05 | Authority boundaries are kept. Explicit requirements are protected from silent demotion, including under `/loosen`, where relaxing them is marked as waiting for the person. |
| D06 | All five commands are registered with distinct contracts: `/constrain`, `/constrain-light`, `/constrain-audit` (now with the bad-output path), `/constrain-from-example` and `/loosen`. Both hosts are packaged: the description and `SKILL.md` carry all five on Claude, and the plugin manifests describe all five, with three as starter prompts, on ChatGPT. |
| D07 | One compiler. |
| D08 | One routing mechanism, now covering five commands, output diagnosis and change propagation. |
| D09 | Must, Default and Open, with attributes kept separate. |
| D10 | One conflict and dependency method, with propagation made visible. |
| D11 | The existing corpus is kept. Writing Voice Skill's observe-and-evaluate method is adapted into example extraction. Gold-standard intake for prompts the person admires uses the existing "learning from a strong example" form and the corpus on demand. |
| D12 | Restraint is built in: the no-op test, the leave-alone threshold, soften, delegate and remove, and now `/loosen` as its own command. Agent Context Audit's text was not used (D29). |
| D13 | Behavioural evaluation replaces structural scoring. The development-layer comparisons are M5. M4 ran structural and packaging checks only. |
| D14 | Portable handoff contracts with PFN and Constraint Architect are defined. They are optional, there is no mandatory relay, and neither neighbour was changed. |
| D15–D21 | Applied. |
| D22 | Reversed by D25. The skill is Intent Refinery. |
| D23, D24 | Deferred, unchanged. The handoffs are packets the person carries, not automated orchestration (D23), and no method moved to PFN (D24). |

## Source adoption

D30 makes the fourteen sources a menu. Only the behaviours below were taken. Each was rewritten in the house's words, and no third-party text was copied.

| Source | Licence | Behaviour taken | Owner |
| --- | --- | --- | --- |
| Requirements Analysis | MIT | Traceability of each constraint to its source, the testability of criteria, change-impact tracing. At M3, its change-request discipline shaped visible propagation: name the change, list what it affects, and let a change authorize only what it covers | Intelligence; Integrity |
| Prompt Optimizer | Apache-2.0 | Every instruction must be causal, one owner per behaviour, clustering failures by root cause, saying when the prompt isn't the bottleneck, model-family adapter notes, minimal-diff repair, stopping rules. At M3, root-cause clustering and the bottleneck check carry the bad-output diagnosis | Intelligence; Editing; Diagnostics |
| Prompt Improving | MIT | Preserving the person's natural prompting style, asking one to three questions only when material, no role-play preambles | Editing; `SKILL.md` |
| Conflict Patterns | MIT | Direct, semantic and overlap conflicts, the satisfiability test, the non-conflicts to ignore, injection flags | Integrity |
| Multi-File Synthesis | Founder | Working a conflict before resolving it, the three honest and three dishonest resolutions, following a decision outward | Integrity |
| Self-Correction | Founder | Correct, retain or qualify, separating a new preference from a factual challenge, tracing dependents | Integrity |
| Continuity Fix | Founder | Grouping by underlying decision, dispositions, the no-op re-run as verification, never harmonizing exceptions | Integrity |
| Source-First Research | Founder | Origin sources, recency, independence, "couldn't confirm" as a finding | Conditional modules (factual risk) |
| Agent Skills Harness dossier | Method notes | The no-op test, duplication and sediment, loading references only when needed | Editing |
| Agent Context Audit | Unverified | Its functional goal only (overconstraint and autonomy restoration), which `/loosen` now serves, built from the house's own reasoning. Its text was never read at M2 or M3, and the house doesn't hold it (D29). | Editing |
| Writing Voice Skill | MIT, declared | Adapted at M3 for `/constrain-from-example`: context discovery before analysis, observation anchored in the sample, confidence that rises with recurrence across samples, and a pattern counting only when it recurs. Deliberately not taken: its aim of output indistinguishable from the original, which the specification rules out (page 14), its numerical confidence scores, its persuasion-psychology layers and its JSON and report files. | Editing |
| Adaptive Skill Creator, SR&D, Anthropic Skill Creator, Compress Prompt | Various | The development layer. The creator's preservation-first method governed both milestones. The rest apply at M4 and M5. | — |

## Size

| Measure | 0.2.1 | 2.0 at M2 | 2.0 at M3 | 2.0.0-rc.1 at M4 |
| --- | --- | --- | --- | --- |
| Reference files | 19 | 4 | 4 | 4 |
| Reference bytes | 369,466 | 210,436 | 232,291 | 237,383 |
| Main instruction file | 2,692 bytes | 14,760 bytes | 19,322 bytes | 22,460 bytes |
| Main instruction lines | Not measured | 144 | 166 | 186 |

### The two packages at M4

Measured on install-shaped ZIPs built from the committed files and not kept.

| Package | Files | Unpacked | Zipped |
| --- | --- | --- | --- |
| Claude edition (`intent-refinery/` folder) | 5 | 259,843 bytes | 89,094 bytes |
| ChatGPT edition (plugin root) | 9 | 919,394 bytes | 747,668 bytes |

The ChatGPT edition carries the same text as the Claude edition. The difference is its two manifests, `openai.yaml` and the icon, a 655,639-byte PNG kept unchanged from 0.2.1.

### Reference loading

The founder set the ~123 KB figure as an optimization objective, not a release requirement, and chose selective loading over removing knowledge (D37, D38). `SKILL.md` now carries a loading map that names the sections each request needs, with search hints for the gold corpus. Each designed path, measured section by section:

| Request | Reference bytes read | With `SKILL.md` | Share of the package |
| --- | --- | --- | --- |
| `/constrain-light` | 9,470 | 31,930 | 12% |
| `/constrain` | 29,922 | 52,382 | 20% |
| `/constrain-audit` | 13,980 | 36,440 | 14% |
| `/constrain-from-example` | 12,504 | 34,964 | 13% |
| `/loosen` | 18,693 | 41,153 | 16% |
| A requirement change | 4,262 | 26,722 | 10% |
| A handoff | 4,797 | 27,257 | 10% |
| Is this prompt already strong? | 5,216 | 27,676 | 11% |

A full `/constrain` that switches on every conditional module adds at most 5,584 bytes. The gold corpus row assumes the "already strong" section plus one annotation of average size. Every designed path stays well under 123 KB, although the whole package is 260 KB. These figures measure what the map tells the model to read. Whether a host's model follows the map is a behaviour question for M5.

At M4 the references are 36% smaller than 0.2.1, against 43% at M2 and 37% at M3. M4's 5,092 bytes are the handoff contracts.

At M3 the references were 37% smaller than 0.2.1, down from 43% at M2. The 21,855 bytes M3 added are nearly all the two new commands' methods and output contracts, the bad-output diagnosis and the propagation form, all in the compiler and the conflicts reference. None of it duplicates a method already in the package. The specification's budget was about 123 KB, and it is a target rather than a cap. The gold corpus is 157,118 bytes on its own, because it keeps the founder's prompts, annotations and both worked deliverables whole, as D03 requires. The two deliverables account for about 44.5 KB of that. Moving them out of the runtime package would have brought the references to about 188 KB at M3. At M4 the founder decided to keep them (D36), so the size is managed by loading rather than by removal.

`SKILL.md` is larger than before because it now carries the method that 0.2.1 spread across nineteen references. At 186 lines after M4 it stays well under the 500-line guidance.

## Preservation checks run

- Every non-blank line in the kept sections of `04`, `05`, the annotations and the matrix was matched against `gold-corpus.md` after normalizing heading markers, bullet markers and whitespace: 0 of 1,763 lines missing.
- The two prompts removed from `04` were diffed against prompts 1.1 and 1.2 in `05`: identical apart from one blank line.
- Every internal link and anchor in the new package resolves.
- The clean-markdown checker passes `SKILL.md` and the three authored references with no findings. `gold-corpus.md` reports inherited formatting from the originals, such as numbered lists that restart, headings ending in punctuation and `[Source A]` tags read as reference links. These render acceptably, and fixing them would mean restructuring the founder's text.
- The 0.2.1 package is byte-for-byte unchanged. The validator's pin check confirms it.

At M3:

- `gold-corpus.md` has the same SHA-256 as at M2 (`8ee46d00…4410`), so the line-level preservation check above still holds without being rerun.
- Every internal link and anchor in the package resolves, including the new ones into `SKILL.md`'s "Choosing the mode" and the new compiler and conflicts sections.
- The clean-markdown checker passes `SKILL.md` and the three authored references with no findings.
- The description is 882 characters, within the Agent Skills specification's limit of 1,024.

At M4:

- `gold-corpus.md` still has the M2 SHA-256, in both editions.
- The plugin's copy of the skill is byte-identical to the Claude edition, apart from the added `agents/openai.yaml`. The editions test confirms it, and it failed as it should on a planted one-byte drift.
- The icon is byte-identical to 0.2.1's `assets/gpt-icon.png`.
- Both install-shaped ZIPs have the layout their host expects, with no symlinks and no path traversal.
- The 0.2.1 package is still byte-for-byte unchanged (D39).

None of this tests behaviour. Whether 2.0 calibrates better than 0.2.1 is the question for M5.
