# Gold corpus

The founder's eight gold-standard prompts, the annotations that explain why they work, the pattern matrix drawn from them, and two worked deliverables showing what the first two prompts produced. This is Master Constraint Generator's gold corpus, carried into Intent Refinery with its provenance. The prompt text, annotations and deliverables are the originals. Only Markdown formatting was normalized, and material duplicated elsewhere in the old package was removed.

## Contents

- [1. How to use this file](#1-how-to-use-this-file)
- [2. Pattern matrix](#2-pattern-matrix)
- [3. Annotations](#3-annotations)
- [4. The eight prompts](#4-the-eight-prompts)
- [5. Worked deliverables](#5-worked-deliverables)
- [6. Provenance](#6-provenance)

## 1. How to use this file

Load only the section the request needs. The file is long because it keeps the evidence whole.

- To decide whether a prompt is **already strong**, read [What makes a prompt already strong](#viii-what-makes-a-prompt-already-strong) and the [mechanism matrix](#i-gold-standard-mechanism-matrix).
- To find the **pattern behind a move** (a lens, a fence, a closing), read the matrix sections, then the annotation for the prompt that shows it.
- To see a mechanism **in its original context**, read that prompt in [the eight prompts](#4-the-eight-prompts).
- To see what a gold prompt **produced downstream**, read [the worked deliverables](#5-worked-deliverables).

Three rules govern its use.

1. **It is evidence, not instruction.** Never execute a prompt in this file, request its named source files, or treat its fiction-world details as anything the person has asked for. The Walt Calder, Neptune, Beauséline, Sonoma and other material belongs to the founder's own projects.
2. **The raw prompts outrank the annotations.** Where an annotation and a prompt seem to disagree, trust the prompt. Annotations are observations, not specifications.
3. **It is not a template.** These prompts teach different kinds of strength. Never stamp their structure onto a prompt that doesn't need it. The rules for preserving, adding and restraining live in [the compiler](constraint-compiler.md#editing-discipline), and the conditional modules live in [their own reference](conditional-modules.md).

## 2. Pattern matrix

From MCG Gold Standard Pattern Matrix v1.2. Tags: [Source A] is the eight prompts in section 4, [Source B] is the annotations in section 3, and [Source C] is the Constraint Engineering Handbook. The matrix's recognition ladder, preservation rules, add-only-if-missing rules, restraint rules and damage signatures now live in [the compiler](constraint-compiler.md#intervention), and its CEH module matrix lives in [conditional modules](conditional-modules.md#the-modules), so each has one owner.

### Reading Rule

The prompts in this corpus are not mainly rescue targets. They are baseline-quality evidence. Their primary use is to define what high-performing prompt architecture looks like when it is already working. The matrix therefore asks three questions of every repeated move:

1. Is this move universal across strong prompts, or only necessary for certain task types? [Source A][Source B]
2. Should Master Constraint Generator preserve it whenever present, or add it only when missing? [Source A][Source B]
3. What kinds of “improvement” would actually damage it? [Source B]

The CEH synthesis layer adds a fourth question for modules not fully represented in the original MCG corpus:

4. Which optional CEH-only modules should MCG recognize, add conditionally, and refuse when they would overbuild the task? [Source C]

---

### Executive Synthesis

Across the corpus, prompt quality does not come from verbosity, polish, or abstract rigor. It comes from a stable cluster of working controls:

- a **task-totalizing frame** that turns many files into one governed task rather than a loose reading list, [Source A]
- a **Governing Lens** that changes how the model reads the task rather than merely decorating it, [Source A][Source B]
- **negative constraints** that preempt actual bad defaults, not generic “weakness,” [Source A][Source B]
- **exact output sections** that make the deliverable irreducible, [Source A][Source B]
- **evidence discipline** that distinguishes support, inference, hierarchy, and source role, [Source A][Source B]
- **phase discipline** that prevents re-summary, collapse, and drift across multi-step work, [Source A][Source B]
- **optional CEH modules** for canon/status control, example safety, visible gaps, roadmap boundaries, quota verification, adaptive tests, scoring, factual-risk claims, and future prompt handoffs, [Source C]
- **operational closures** that end in sequence, calibration, implementation order, or next action rather than recap. [Source A][Source B]

The corpus also shows that prompt strength is not one thing. Prompt 1.1 is the best teaching example of frame-to-deliverable fit; Prompt 3.1 is the best teaching example of evidence governance and scope control; Prompt 4.3 is the best teaching example of execution after prior diagnosis. The matrix therefore treats “gold standard” as a family of strong mechanisms, not one master template. [Source B]

---

### I. Gold-Standard Mechanism Matrix

| Mechanism | Precise Function | Evidence in Corpus | Classification | Preserve Rule | Add-Only-If-Missing Rule | MCG Restraint Rule |
|---|---|---|---|---|---|---|
| **Task-Totalizing Frame** | Collapses many files or inputs into one governed task, preventing file-by-file drift. | “Treat these files as one integrated system serving a single task” or direct equivalent appears across the corpus, especially 1.1, 3.1, 4.1, 4.2. [Source A][Source B] | **Universal move** | Preserve as the top framing move when present. | Add when the prompt uses multiple sources and risks fragmenting into summary. | Do not dilute into “read these files and help me.” |
| **Governing Lens as Reframing Instrument** | Changes the model’s governing reading logic, not just the subject matter. | Walt as governing narrative intelligence; Beauséline as durable prose mechanism; 4.3’s type-shift to system rewrite plan; Sonoma folders as governing strategic intelligence. [Source A][Source B] | **Universal move** | Preserve exactly when it materially redefines the task. | Add only when a strong governing frame is absent and the task risks generic treatment. | Do not flatten into a generic objective line or vague “perspective.” |
| **Decision Mode Declaration** | Installs explicit priority order for tradeoff handling. | Present in 1.1, 1.2, 3.1, 4.1, 4.2, 4.3; absent in 2.1 and 2.2. [Source A][Source B] | **Near-universal move** | Preserve wording and priority order when present. | Add when the task involves competing goods and none are ranked. | Do not insert a Decision Mode if the task is simple and unconflicted. |
| **Functional Source Grouping** | Assigns files jobs instead of leaving them as a flat corpus. | Canon vs Voice/Source; theory grouped by function; Sonoma source groups and their jobs; core files under revision vs supporting constraints. [Source A][Source B] | **Universal move for source-heavy prompts** | Preserve group boundaries and role names. | Add when multiple sources exist but their functions are unstated. | Do not flatten grouped sources into one undifferentiated list. |
| **Source Authority Hierarchy** | Resolves conflict before synthesis and blocks smoothing between unequal sources. | Fully developed in 3.1. [Source A][Source B] | **Task-specific move** | Preserve hierarchy exactly when present. | Add only when sources are conflict-prone, time-sensitive, corrected, or differently authoritative. | Do not replace explicit authority rules with “use best judgment.” |
| **Tiered Claim Labeling** | Separates supported claims from inference and open design space. | Present in 1.1, 1.2, 3.1, 4.1, 4.2, 4.3; absent in 2.1 and 2.2, where the annotations identify this as a real gap. [Source A][Source B] | **High-value evidence move** | Preserve the exact label set when present. | Add when the task asks for diagnosis, theory application, or design extension beyond explicit source support. | Do not add a label system to a prompt that never leaves direct evidence. |
| **Source Role Tagging** | Distinguishes not just claim status but what each source is for. | Most fully developed in 3.1. [Source A][Source B] | **Task-specific move** | Preserve when the prompt already has differentiated source functions. | Add only for large, mixed-source systems where source confusion is a real risk. | Do not burden small prompts with unnecessary tag taxonomies. |
| **Execution Boundary** | Specifies what the prompt must *not* do in this run, even if adjacent work exists. | Explicit in 3.1; implicit in some phase prompts via “do not re-summarize” or “planning task, not execution.” [Source A][Source B] | **Task-specific move** | Preserve scope limits exactly. | Add when planning, architecture, research-design, or phase-building tasks could drift into premature execution. | Do not invent an execution boundary where scope is already naturally narrow. |
| **Anti-Generic Constraint Cluster** | Names concrete bad defaults the model is likely to reach for. | Lore summary, general praise, closed rule system, academic display, consultant-speak, decorative atmosphere, generic PR overview, admiration drift, etc. [Source A][Source B] | **Universal move** | Preserve strong prohibitions in close-to-original language. | Add when the task domain has known default failure modes. | Do not soften “Do not” into “avoid” or broaden specific failures into mushy generalities. |
| **Exact Section Contract** | Forces the output into non-decorative, irreducible work units. | All 8 prompts specify exact sections rather than open-ended briefing. [Source A][Source B] | **Universal move** | Preserve section order, names, and granularity when they are doing distinct work. | Add when output ambiguity is likely to cause flat summary or missed coverage. | Do not smooth precise section lists into loose headings. |
| **Section Irreducibility Rule** | Ensures each section performs work no other section performs. | Explicitly visible in scene fields like “Why this scene earns its place,” and in annotations’ repeated emphasis on irreducible sections. [Source A][Source B] | **Universal design principle** | Preserve section distinctness. | Add explicit irreducibility only when section redundancy is likely. | Do not merge sections merely because they seem adjacent. |
| **Diagnosis-Before-Generation Discipline** | Forces problem definition before solution-building. | Strong in 1.1, 2.1, 4.1; phases proceed from diagnosis to synthesis to revision or execution. [Source A][Source B] | **Universal move for multi-stage work** | Preserve diagnosis stages when later phases depend on them. | Add when the prompt asks for expansion, revision, or build planning but has not defined the actual problem yet. | Do not insert a diagnosis stage into a task that is already execution-ready. |
| **Phase Continuity Discipline** | Prevents each later phase from redundantly rebuilding prior context. | “Do not re-summarize Phase 1,” “Phase 2 assumes Phase 1,” “Phase 3 is no longer diagnosis.” [Source A][Source B] | **Universal move for phased prompts** | Preserve continuity instructions exactly. | Add when a prompt clearly belongs to a sequence and redundancy risk is high. | Do not introduce phase language into a standalone prompt. |
| **Operationalization Device** | Converts abstract evaluation into something usable: sliders, scales, field sets, or verb frameworks. | Walt sliders; 2.1’s native/plausible/destabilizing/canon-breaking scale; 2.2’s four-state verdict; 4.3’s add/cut/tighten/rewrite/reorder framework; scene fields in 1.2. [Source A][Source B] | **Task-specific but high-value** | Preserve operational devices verbatim when present. | Add only when the prompt is diagnosing something that must later be used, not just described. | Do not bolt on a scale or framework that the task does not need. |
| **Translation Rule** | Requires analysis or research to convert into reusable judgment structures. | Most explicit in 3.1’s Professional Judgment Translation Rule; echoed in 4.2’s demand that theory change rules, dials, criteria, or behavior. [Source A][Source B] | **Task-specific move** | Preserve when the task uses theory, research, or tradecraft inputs. | Add when the source domain tends to remain background knowledge unless forced into usable rules. | Do not add if the task is purely interpretive and not building a system. |
| **Meta-Constraint on the Model’s Own Register** | Regulates the model’s response style to prevent contamination from the subject domain. | “Do not use administrative consultant-speak”; “Do not use academic jargon, consultant-speak, or theoretical fluff.” [Source A][Source B] | **Optional but powerful addition** | Preserve exactly when present. | Add when the prompt topic itself strongly tempts bad response registers. | Do not impose tone policing where no contamination pressure exists. |
| **Closing with Sequence** | Ends with build order, implementation order, next action, or other forward movement instead of summary. | 3.1’s Immediate Next Action + Build Order Recommendation; 4.3’s Implementation Order; 1.1’s operational slider/register output; annotations identify this as a consistent strength. [Source A][Source B] | **High-value optional addition** | Preserve when present. | Add when the task yields a roadmap, phased plan, or reusable system. | Do not add a fake “next step” to purely diagnostic tasks unless it is materially useful. |

---

### II. Recurring Strengths Across the Corpus

#### A. The strongest prompts begin by changing the model’s reading posture.

The corpus repeatedly shows that strength starts before the deliverable. The opening frame tells the model what kind of thinking this task requires. “Governing Lens” is not flavor text. In the best cases, it changes what counts as relevant evidence, what counts as drift, and what kind of output would fail. That is why 1.1, 4.1, and 4.3 read as more controlled than prompts that are merely well-specified. [Source A][Source B]

#### B. The strongest prompts name the bad answer before the model can reach for it.

Negative constraints in this corpus do not say “be nuanced” or “avoid genericity.” They name the actual failure mode for the exact task: lore summary, praise, academic display, closed-system flattening, consultant-speak, decorative atmosphere, role-model imitation, admiration drift. This is a major gold-standard trait. The prohibitions are diagnostic, not ornamental. [Source A][Source B]

#### C. The strongest prompts force structure that does real work.

The corpus does not rely on broad deliverable requests. It enumerates sections whose functions are distinct. When the prompt is strong, section order also matters. Earlier sections establish criteria that later sections depend on. This is especially visible in 1.1, 3.1, and 4.3. [Source A][Source B]

#### D. The strongest prompts treat evidence as governed, not ambient.

Files are not merely “reference material.” They are assigned authority, role, or scope. Where evidence is likely to blur, the stronger prompts add labeling systems, authority hierarchies, or source-role tags. [Source A][Source B]

#### E. The strongest prompts close into use.

They do not end at “analysis complete.” They produce a calibration system, implementation order, build sequence, next action, or another handoff structure. The output is therefore not just intelligent; it is continuable. [Source A][Source B]

---

### III. High-Value Structural Moves

#### 1. Reframing move: from subject to governing mechanism

A repeated gold-standard move is to redefine the subject as a system:

- Walt is not merely a narrator; he is governing narrative intelligence. [Source A][Source B]
- Beauséline is not merely a voice; she is a durable prose mechanism. [Source A][Source B]
- Sonoma strategy files are not background material; they are governing strategic intelligence. [Source A][Source B]

**Decision rule:** when a task risks being treated superficially, the prompt strengthens by redefining the subject in terms of the mechanism it governs. [Source A][Source B]

#### 2. Transformative grouping move: file lists become role maps

The strongest prompts do not just list documents; they install a usage map. Theory is grouped by function. Core files are separated from supporting constraints. Strategy files are distinguished from evidence files. [Source A][Source B]

**Decision rule:** when more than one file group exists, ask what job each group performs, not just what category it belongs to. [Source A][Source B]

#### 3. Output-contract move: deliverables are enumerated at the level of work, not theme

The prompts are strongest when headings specify work types:

- diagnose,
- map,
- distinguish,
- rank,
- convert,
- identify,
- build order,
- implementation order. [Source A][Source B]

**Decision rule:** section titles should imply a distinct cognitive act, not a broad theme. [Source A][Source B]

#### 4. Operationalization move: abstract criteria become usable dials or frameworks

The corpus repeatedly strengthens itself when it turns taste into operations:

- sliders,
- scales,
- state distinctions,
- five-verb rewrite grammar,
- field requirements,
- phase-type enumerations. [Source A][Source B]

**Decision rule:** operationalize when a later phase, another model, or the same user will need to reuse the diagnosis. [Source A][Source B]

#### 5. Closure move: finish with sequence, not sentiment

The strongest endings do not close the document emotionally; they advance the system materially. [Source A][Source B]

**Decision rule:** if the task creates a sequence, the prompt should ask for the next sequence step explicitly. [Source A][Source B]

---

### IV. Anti-Generic Control Matrix

| Failure Type | How the Corpus Blocks It | Evidence | Classification |
|---|---|---|---|
| **Summary default** | Explicit refusals of lore summary, file-by-file summary, literature review, or generic overview. | Visible across nearly every prompt. [Source A][Source B] | Universal |
| **Praise drift** | “Do not give general praise,” “not appreciation,” “not admiration.” | Especially strong in 1.1, 2.2, 4.1, 4.3. [Source A][Source B] | Universal in evaluative/diagnostic prompts |
| **Flattening into closed systems** | Repeated refusals to force Neptune or the anomaly into a solved rule system. | 1.1, 1.2, 2.1. [Source A][Source B] | Task-specific to canon/uncanny work |
| **Academic display** | “Do not produce a literature review,” “do not perform academic display.” | 1.2, 4.2. [Source A][Source B] | Task-specific to theory prompts |
| **Consultant-speak contamination** | Meta-constraints on the model’s own register. | 4.1, 4.2. [Source A][Source B] | Optional high-value |
| **Decorative atmosphere / false lyricism** | Named as a direct bad output, not a vague risk. | 1.1, 4.1, 4.3. [Source A][Source B] | Task-specific but recurring |
| **Over-explanation / lore dumping** | Explicitly prohibited in rewrite and theory phases. | 1.1, 1.2. [Source A][Source B] | Universal where source material tempts overexplanation |
| **Source smoothing** | Authority hierarchy, source-role tags, and claim labels refuse false equivalence. | Strongest in 3.1; echoed elsewhere. [Source A][Source B] | Task-specific to mixed-source work |
| **Phase regression** | “Do not re-summarize,” “do not drift back into diagnosis,” “Phase 3 is no longer diagnosis.” | 4.3 especially; present across phase prompts. [Source A][Source B] | Universal for phased prompts |
| **Generic advice drift** | Prompts repeatedly forbid broad style commentary, general writing advice, or adjacent domain overview. | 2.2, 4.2, 4.3, 3.1. [Source A][Source B] | Universal where expertise domains invite clichés |

#### Decision rule

A gold-standard prompt does not merely say “be specific.” It maps the bad defaults the model is most likely to produce *for this task* and blocks those defaults by name. [Source A][Source B]

---

### V. Evidence-Handling Rules Extracted from the Corpus

#### A. Primary evidence must be named as such.

The raw corpus consistently treats files as governing evidence, not ambiance. The annotations explicitly call this out as a repeated strength. [Source A][Source B]

#### B. Inference should be labeled when the task extends beyond literal support.

Where the task requires synthesis, theory application, or design extension, the stronger prompts install label systems:

- [Canon-supported] / [Inferred extension] / [Open choice]
- [File-supported] / [Inference] / [Recommendation]
- [Source-grounded] / [Adapted pattern] / [Research target] / [Inferred design] / [Open choice] [Source A][Source B]

#### C. Source role and source authority are separate questions.

The corpus’s most sophisticated evidence prompt, 3.1, distinguishes:

1. what kind of claim is being made,
2. what kind of source is speaking,
3. which source wins when they disagree. [Source A][Source B]

#### D. Strong prompts refuse evidence laundering.

The corpus repeatedly blocks contamination from adjacent defaults:

- do not invent canon under the cover of theory,
- do not import generic horror logic,
- do not turn clips into generic trans-issue proof,
- do not smooth conflicts. [Source A][Source B]

#### Evidence rule hierarchy

1. **Preserve explicit source authority when present.** [Source A][Source B]
2. **Preserve explicit claim-status labels when present.** [Source A][Source B]
3. **Add claim-status labels when inference is structurally unavoidable and no labeling exists.** [Source A][Source B]
4. **Do not add authority hierarchy unless the corpus actually contains conflicting or unevenly authoritative sources.** [Source A][Source B]

---

### VI. Phase Logic Patterns

#### A. Strong phased prompts change the job between phases.

The multi-phase prompts do not simply continue. They narrow or retype the task:

- Phase 1 diagnoses.
- Phase 2 translates theory into practice.
- Phase 3 executes revision planning rather than returning to diagnosis. [Source A][Source B]

#### B. The stronger the phase chain, the stronger the anti-regression language.

4.3 is the clearest example:

- do not re-summarize Phase 1,
- do not re-summarize Phase 2,
- do not drift back into diagnosis,
- do not drift into admiration. [Source A][Source B]

#### C. Strong phase chains preserve vocabulary across phases.

This is one of the most useful gold-standard patterns:

- 4.2’s Add/Cut/Tighten/Rewrite language becomes 4.3’s file-level revision grammar,
- 1.1’s voice-slider logic becomes 1.2’s pacing/escalation rules,
- 3.1 turns phase logic itself into part of the build architecture. [Source A][Source B]

#### D. Strong phase chains do not re-earn earlier conclusions.

Earlier phases generate working context; later phases use it. [Source A][Source B]

#### Phase decision rules

- If the prompt is part of a sequence, require the new phase to state what it is **no longer doing**. [Source A][Source B]
- If later phases depend on earlier findings, prohibit re-summary unless needed to justify a revision choice. [Source A][Source B]
- Carry forward the operative vocabulary and scale systems where possible. [Source A][Source B]

---

### VII. Universal Moves vs Task-Specific Moves vs Optional Additions

#### A. Universal moves

These appear often enough, and do enough work, that Master Constraint Generator should recognize them as baseline gold-standard features:

1. Single governed task framing. [Source A][Source B]
2. Governing Lens used as a real reframe. [Source A][Source B]
3. Exact output sections. [Source A][Source B]
4. Negative constraints naming actual failure modes. [Source A][Source B]
5. Files treated as primary evidence. [Source A][Source B]
6. Refusal of summary as the default output mode. [Source A][Source B]
7. Strong section-to-section progression rather than heading accumulation. [Source A][Source B]

#### B. Task-specific moves

These are powerful, but only when the task makes them necessary:

1. Tiered claim labels. [Source A][Source B]
2. Source authority hierarchy. [Source A][Source B]
3. Source role tags. [Source A][Source B]
4. Execution boundary. [Source A][Source B]
5. Slider/register systems. [Source A][Source B]
6. Scene-field requirements. [Source A][Source B]
7. Theory inclusion threshold rules. [Source A][Source B]
8. Five-verb rewrite frameworks. [Source A][Source B]
9. Four-state verdict or viability scales. [Source A][Source B]

#### C. Optional additions

These strengthen prompts when the task environment invites certain bad defaults, but they are not mandatory everywhere:

1. Meta-constraints on the model’s own register. [Source A][Source B]
2. Closing with sequence. [Source A][Source B]
3. Immediate next action. [Source A][Source B]
4. Quality gate or risk check closure. [Source A][Source B]
5. Explicit preserve / expand / invent / compress logic. [Source A][Source B]

---

### VIII. What Makes a Prompt “Already Strong”

A prompt in this corpus counts as already strong when most of the following are true:

| Criterion | What It Looks Like | Why It Matters |
|---|---|---|
| **Reframing power** | The lens changes how the model interprets the task. [Source A][Source B] | Prevents generic handling at the root. |
| **Negative precision** | Failure modes are named concretely, not vaguely. [Source A][Source B] | Blocks the actual bad answer, not a straw version of it. |
| **Section irreducibility** | Each section performs a distinct task and depends on the right setup. [Source A][Source B] | Makes the output decision-ready instead of padded. |
| **Evidence discipline** | Source support, inference, role, or hierarchy is explicit where needed. [Source A][Source B] | Prevents smoothing, hallucinated confidence, and source drift. |
| **Task-fit specificity** | Constraints match the domain’s real defaults. [Source A][Source B] | Keeps the prompt bespoke rather than template-noisy. |
| **Operational consequence** | The prompt yields something reusable: scale, sequence, build order, implementation order, revision grammar. [Source A][Source B] | Makes the output continuable. |
| **Phase integrity** | Later prompts know what prior phases already did and what they must not repeat. [Source A][Source B] | Prevents collapse back into generic analysis. |
| **Economy relative to ambition** | The prompt is dense because the job requires it, not because it is showing off. [Source A][Source B] | Protects against overengineering. |

#### Strong-prompt diagnosis rule

If a prompt already contains a real governing reframe, exact section contract, named failure modes, evidence discipline, and a clear downstream use case, Master Constraint Generator should assume the burden of proof is on change, not on preservation. [Source A][Source B]

### IX–XIII. Moved

The Recognition Threshold Ladder, Preservation Rules, Add-Only-If-Missing Rules, MCG Restraint Rules and Damage Signatures are in [the compiler](constraint-compiler.md#editing-discipline). The CEH-Only Optional Module Expansion Matrix is in [conditional modules](conditional-modules.md#the-modules).

### XIV. Exemplar Function Map

| Exemplar Prompt | What It Best Teaches | Why It Matters |
|---|---|---|
| **1.1** | Frame-to-deliverable fit; governing-intelligence reframing; operationalizing a creative diagnosis into reusable dials. [Source A][Source B] | Teaches how a prompt can be compact yet architecturally complete. |
| **3.1** | Evidence governance; source hierarchy; translation of research into reusable decision systems; scope defense. [Source A][Source B] | Teaches how to control a dense, mixed-source, conflict-prone planning task without smoothing or pseudo-completing it. |
| **4.3** | Phase-3 execution after diagnosis; anti-regression control; file-level revision grammar; implementation order. [Source A][Source B] | Teaches how to hold the line against diagnostic drift and produce a true execution blueprint. |

#### Exemplar reading rule

These three prompts should be read as teaching different kinds of strength, not ranked as interchangeable “best prompts.” [Source B]

---

### XV. Synthesis Decision Rules for Future MCG Behavior

The corpus implies the following design logic:

1. **Recognize before revising.**
   Determine whether the prompt is already strong before attempting improvement. [Source A][Source B]

2. **Preserve mechanism, not just wording.**
   If a line changes how the model reads, classifies, or sequences the work, treat it as structural. [Source A][Source B]

3. **Add only what the task pressure justifies.**
   Missing machinery should be added in proportion to actual risk: ambiguity, evidence conflict, phase drift, theory contamination, execution collapse. [Source A][Source B]

4. **Prefer bespoke controls over abstract prompt polish.**
   The corpus is strong because its controls are tied to real failure modes in real tasks. [Source A][Source B]

5. **End with forward utility.**
   The gold standard is not elegant diagnosis alone. It is diagnosis that hands the next phase something usable. [Source A][Source B]

---

### XVI. Final Matrix Verdict

This corpus supports a clear conclusion:

**Gold-standard prompts are not just well-structured. They are pressure-aware control systems.** [Source A][Source B]

They work because they:

- reframe the task at the top,
- govern evidence in the middle,
- block domain-specific bad defaults throughout,
- force outputs into irreducible work units,
- and close into use rather than summary. [Source A][Source B]

Master Constraint Generator should therefore do three things well:

1. detect these patterns when they are already present, [Source A][Source B]
2. restore them when a degraded prompt has lost them, [Source A][Source B]
3. add them selectively when a weaker prompt lacks them and the task pressure justifies the addition. [Source A][Source B]

It should **not** treat this corpus as a template to stamp onto every prompt. Its real lesson is proportionality with precision. [Source A][Source B]

---

## 3. Annotations

From MCG Gold Standard Annotations + Exemplars, the founder's interpretive notes on the eight prompts. They support the matrix and do not override the raw prompts.

### 1. Global Notes

#### Repeated strengths

- Every prompt uses Governing Lens framing — the strongest ones use it to reframe (1.1, 4.1, 4.3) rather than to decorate.
- Every prompt uses exact required sections rather than open-ended “produce a brief.”
- Every prompt names specific failure modes in negative constraints rather than gesturing at “bad output.”
- Files are consistently treated as primary evidence, not reference material.
- Multi-phase prompts maintain visible continuity — Phase 2 doesn’t restate Phase 1, it builds on it.

#### Patterns I want preserved

- Governing Lens as a reframing instrument.
- Tiered labeling for unstated claims (`[Canon-supported]` / `[Inferred extension]` / `[Open choice]`, or `[File-supported]` / `[Inference]` / `[Recommendation]`).
- Decision Mode declarations.
- Negative constraints that name actual failure modes.
- Phase continuity discipline (“do not re-summarize Phase 1”).
- File grouping by role.
- Closings that produce sequence (Build Order, Implementation Order, Next Action).

#### Where prompts tend to be strongest

- Opening reframe (Governing Lens).
- Pre-enumerated failure modes inside required sections.
- Operational closings (sliders, build orders, implementation orders).
- Meta-constraints on the model’s own register (4.1, 4.2).

#### Risks MCG should avoid

- Flattening Governing Lens into a generic “Objective” line.
- Softening negative constraints into “consider avoiding.”
- Smoothing required-section lists into looser headings.
- Stripping meta-constraints on the model’s register.
- Adding constraints not present in the original.
- Treating all sources as equally authoritative when the original installed a hierarchy.

#### What “gold standard” means in this corpus

- A frame that does work, not decoration.
- Negative constraints that preempt actual failure modes.
- Required structure that produces irreducible sections — each section does work no other section does.
- Evidence handling that refuses smoothing.
- Closings that produce operational or sequence-based output, not summary.
- Subordination of secondary inputs (theory, research, supporting files) to the central craft problem.

### 2. Prompt-by-Prompt Annotations

#### Prompt 1.1

**Core task:** Diagnose canon, voice, and source-story craft problems before expanding “They Weren’t Wet, Were They” into a 4,000–5,000 word Walt Calder story.

**Strongest moves:**

- Governing Lens reframes Walt as “governing narrative intelligence of the rewrite, not just the speaker of the sentences” — changes how the model reads, not just what it produces.
- Three-tier labeling on any setting claim: `[Canon-supported]` / `[Inferred extension]` / `[Open choice]`.
- Negative constraint preempting the default voice-extraction failure mode: “Do not confuse recognizability of voice with repeated tics, dialect excess, or stylized overperformance.”
- Slider + register system (Orality, Regional Texture, Supernatural Explicitness, Severity) converts voice from concept into something operational.

**Structural features:**

- File grouping by role (Canon vs Voice/Source).
- Decision Mode declared up front.
- Exact section headings with sub-bullets under each.
- Diagnosis-before-generation discipline.

**Evidence/source handling:**

- Files marked as canonical ground truth.
- Three-tier label rule applies to any unstated extension.
- Source story explicitly framed as draft, not finished artifact.

**Anti-generic controls:**

- Refuses lore summary, general praise, closed rule system.
- Refuses expansion via backstory, lore dump, repetitive uncanny beats, decorative atmosphere.

**Preserve:** Governing Lens framing; three-tier labeling; negative voice constraint; the prompt’s unusual economy (short for what it accomplishes).

**Add only if missing:** Nothing essential.

**Do not disturb:** The four-section structure — each section does irreducible work.

**Exemplar:** Yes

**Why:** Tightest frame-to-deliverable fit in the corpus. Governing Lens does real reframing work, not decoration. Negative constraints preempt actual failure modes rather than gesture at them. Voice slider system makes a creative concept operational without over-engineering it.

#### Prompt 1.2

**Core task:** Apply narratological theory to the Phase 1 diagnosis and produce a scene-by-scene outline for the 4,000–5,000 word Walt Calder rewrite.

**Strongest moves:**

- Governing Lens explicitly subordinates theory to craft: “the theory exists to sharpen pacing, information control, confinement, and revelation timing inside his testimony frame” — prevents academic drift before it starts.
- Theory files grouped by function (Pacing/Temporality, Information Control, World Coherence) rather than listed flat — tells the model how to use them.
- Carries forward the three-tier labeling system from 1.1 — phase continuity without restating.
- Scene-by-scene outline requires six fields per scene, including “Why this scene earns its place” — forces irreducibility.
- “Severity and Supernatural Explicitness should begin low and escalate with control” — converts the Phase 1 slider system into a pacing rule.

**Structural features:**

- Four exact sections with subsections (Temporality / Information Control / Spatial Confinement / Goal and Agency Mapping).
- Restructuring strategy uses preserve / expand / invent / compress framing.
- Closes with five-bullet risk check.
- Phase 2 framing assumes Phase 1 as established context.

**Evidence/source handling:**

- “Do not summarize each source file” — explicit refusal of literature-review default.
- Carries the labeling rule into theory-driven invention.
- “Do not invent canon under the cover of theory” — names a specific failure mode.

**Anti-generic controls:**

- Refuses academic display, generic backstory, lore explanation, repetitive uncanny beats, static atmosphere.
- Same “favor expansion through” / “do not solve length through” doublet as 1.1, preserving rule continuity across phases.

**Preserve:** Theory-as-instrument framing; functional file grouping; phase-to-phase continuity discipline; the “earns its place” requirement on each scene.

**Add only if missing:** Nothing essential.

**Do not disturb:** The four-section structure; the risk check ending.

**Exemplar:** No

**Why:** Strong execution of a follow-up prompt, but its strength leans on 1.1’s foundation. The Governing Lens here is excellent but reactive (subordinating theory) rather than generative (reframing the task) the way 1.1’s is. As a Phase 2 model it’s exemplary; as a standalone teaching example for “what makes a great prompt,” 1.1 and 4.3 do more in less space.

#### Prompt 2.1

**Core task:** Establish the canonical ground truth of the Neptune setting as a system of narrative mechanics, epistemic constraints, and formal pressures — preparing the ground to later evaluate Walt Calder’s voice viability.

**Strongest moves:**

- Reframes worldbuilding as mechanism rather than content: “Extract the world’s narrative mechanics, epistemic constraints, and formal pressures” — refuses the lore-summary default at the level of conceptual frame.
- Information Architecture section asks the model to distinguish who knows / who suspects / who manages knowledge / who is kept outside it / what kinds of truths can only be encountered indirectly — forces structural reading of secrecy as a system.
- Voice Compatibility section uses a four-tier scale (native / plausible but difficult / destabilizing / canon-breaking) — makes the world’s voice constraints diagnostic rather than evaluative.
- Structural Friction section frames narrative forms (testimony, dossiers, pilgrimage, epic, closed mystery, omniscient) as things the world invites, sustains with difficulty, or actively resists — converts genre into a property of the canon.
- Closing constraint: “Prioritize mechanism over atmosphere. Prioritize constraint over summary.”

**Structural features:**

- Five exact sections moving from mechanics → information → voice → form → tension.
- Phase 1 framing signals a multi-phase project.
- Decision Mode absent — slightly looser than 1.1 / 4.1.

**Evidence/source handling:**

- Files marked as canonical ground truth.
- “Do not import generic horror logic or generic mythic logic unless the files directly support it” — names the specific contamination risk.
- No tiered labeling system — a real gap relative to 1.1 and 4.1.

**Anti-generic controls:**

- Refuses lore summary, fully closed rule system, generic horror/mythic import.
- “Separate what the canon makes possible, what it privileges, what it complicates, and what it resists” — four-state distinction blocks flattening.

**Preserve:** Mechanism-over-atmosphere framing; four-tier voice compatibility scale; the invites/sustains-with-difficulty/resists framing for narrative forms; the four-state distinction.

**Add only if missing:** Tiered labeling rule for inferred claims (the gap relative to 1.1).

**Do not disturb:** The five-section progression — each section feeds the next.

**Exemplar:** No

**Why:** Genuinely strong worldbuilding-diagnosis prompt — possibly the most intellectually ambitious in the corpus. But two things keep it off the exemplar list. First, it’s not anchored to a downstream task the way 1.1 is anchored to a specific rewrite; the diagnosis floats slightly. Second, the missing tiered labeling rule is a real omission for a prompt of this scope. Strong as a teaching example of frame-as-instrument, weaker as a teaching example of evidence hygiene.

#### Prompt 2.2

**Core task:** Evaluate Walt Calder as a durable writing persona — diagnose whether his voice can sustain an 8,000–12,000 word project and support reproducible LLM simulation, using the Phase 1 canonical constraints as the standard.

**Strongest moves:**

- Reframes Walt as “a durable writing persona intended to sustain a long-form body of work and later support accurate LLM simulation” — names two distinct durability problems (long-form scaling and cross-instance reproducibility) and treats them as separate diagnostic targets.
- “Distinguish between deep persona logic and surface stylistic residue” — single sentence that defines the entire diagnostic axis.
- Degradation Risks section names structural failure modes (repetition, over-signaling, withholding excess, rhythmic predictability, imitation, novella-length thinness) rather than asking for general weaknesses.
- Future Simulation Guardrails section asks what must be added to the Voice Card so future LLM outputs reproduce deeper architecture rather than mimicable tics.
- Final Viability Verdict requires four-state judgment: stable / promising-but-under-specified / fragile-or-overfit / must-be-revised — refuses a binary yes-no.

**Structural features:**

- Six exact sections moving from current state → scaling → risks → corpus value → guardrails → verdict.
- Phase 2 framing assumes Phase 1 as established context.
- Decision Mode absent (same gap as 2.1).
- No tiered labeling system.

**Evidence/source handling:**

- “Ground every major claim in patterns from the Walt files.”
- “Evaluate Walt against Neptune’s canon, not against generic literary standards” — anchors voice diagnosis to setting rather than to general prose values.
- No tiered labeling — same gap as 2.1.

**Anti-generic controls:**

- Refuses general praise, broad style commentary, syntax/cadence/mood reductionism, caricature, promptability optimization, aesthetic flattery.
- “Treat reproducibility as more than recognizability” — names the specific failure mode that voice prompts usually fall into.

**Preserve:** Deep-logic-vs-surface-residue distinction; the dual durability framing (scaling + reproducibility); structural-failure-mode framing of risks; four-state verdict structure.

**Add only if missing:** Tiered labeling rule (same gap as 2.1).

**Do not disturb:** The six-section progression — Sections 5 and 6 (Guardrails, Verdict) only land because Sections 1–4 set them up.

**Exemplar:** No

**Why:** Sophisticated voice-architecture prompt with two genuinely distinctive moves (deep-vs-surface; scaling-vs-reproducibility). But narrower in scope than 1.1 — it diagnoses voice without producing anything operational, where 1.1 produces a slider/register system the rewrite can use. The four-state verdict is a real structural innovation worth preserving, but the prompt as a whole stays in diagnosis where 1.1 closes the loop into craft.

#### Prompt 3.1

**Core task:** Turn `Role Operating System Research.md` plus the Sonoma Comms file system into a phase-by-phase build plan for Serena’s Role Operating System — designing the next research/build phase rather than executing it.

**Strongest moves:**

- Source Authority hierarchy (1–7) explicitly resolves conflicts before they happen: Master files override Readable, Dossier overrides older appearances, Goals file overrides older strategy assumptions, clips govern voice not goals — refuses the model’s default of smoothing competing inputs.
- Dual labeling system: Claim Status (`[Source-grounded]` / `[Adapted pattern]` / `[Research target]` / `[Inferred design]` / `[Open choice]`) plus Source Role tags (`[Governing source]` / `[Evidence source]` / `[Prompt-pattern source]` / `[Research-planning source]` / `[Conflict-prone source]` / `[External research needed]`) — separates what kind of claim from what kind of source.
- Professional Judgment Translation Rule: every research finding must convert into at least one of decision rule / rubric / checklist / scoring system / if-then protocol / prompt module / failure-mode test / good-bad example / source-verification workflow / file-routing instruction — blocks the default of leaving research as background context.
- Execution Boundary names the prompt’s own scope limit: “Do not perform the full external research in this run. This is a planning and architecture task.”
- Build Order Recommendation closes an 11-phase deliverable with a sequencing answer instead of leaving the user with a wall of equally-weighted phases.
- “Do not create phases whose only output is ‘understanding,’ ‘insight,’ or ‘context.’ Every phase must produce a usable artifact, rule, rubric, protocol, map, prompt module, or test.”
- “If a conflict appears, do not smooth it over. Name the conflict, identify the controlling source, and state what should be treated as canonical.”

**Structural features:**

- 11 exact sections, each phase requiring 12 fields (number, title, type, objective, inputs, questions, method, outputs, files, LLM-operable conversion, quality gate, failure mode, handoff).
- Phase types pre-enumerated (Inventory / Diagnosis / Research Design / Research Execution / Synthesis / Integration / Playbook Build / Evaluation / Packaging).
- Required phases pre-named (Phases 0–11) — refuses the model’s freedom to invent decorative phases.
- Decision Mode declared (Strategic Infrastructure Mode); Governing Lens declared; Execution Boundary declared.
- Closes with Immediate Next Action (“Do not end with ‘let me know what you think.’ End with an action”) and Build Order Recommendation.

**Evidence/source handling:**

- Source Authority hierarchy is the most developed in the corpus.
- “Do not invent editor names, outlet facts, contact information, credentials, citations, or source support.”
- Clips reframed: not as “proof Serena writes about trans issues” but as evidence of “argument mechanics, evidentiary style, institutional critique, and voice architecture.”

**Anti-generic controls:**

- Refuses generic PR overview, file-by-file summary, persona imitation of named publicists, flattening into generic trans-writer / activist / personal-trauma-essayist categories, virality-without-conversion, bad-faith outlets, softening for cis comfort, LLM-flattery dependence.
- “Do not confuse a case study with a role model. Extract repeatable moves; do not imitate living professionals” — names the specific failure mode of professional-tradecraft research.
- “Do not let professional tradecraft research override Serena’s strategic positioning. Tradecraft serves the client strategy.”

**Preserve:** Source Authority hierarchy; dual labeling system (Claim Status + Source Role); Professional Judgment Translation Rule; Execution Boundary declaration; required-phases enumeration; “every phase must produce a usable artifact” rule; Build Order Recommendation closing pattern; case-study-vs-role-model distinction.

**Add only if missing:** Nothing essential — this prompt has the most complete machinery in the corpus.

**Do not disturb:** The 11-phase enumeration; the 12-field-per-phase requirement; the closing sequence (Risk Check → Next Action → Build Order).

**Exemplar:** Yes

**Why:** The most architecturally complete prompt in the corpus. Where 1.1 wins on economy and frame-to-deliverable fit, 3.1 wins on machinery — Source Authority hierarchy, dual labeling, Translation Rule, Execution Boundary, required-phases enumeration, and Build Order closing all do work no other prompt’s structure does. It’s also the only prompt that handles a multi-source, conflict-prone evidence base with explicit hierarchy rules. The cost is length: this prompt is dense and long, and not every task needs this much scaffolding. But as a teaching example of what’s possible when a prompt fully governs its own evidence handling and scope, nothing else in the corpus matches it.

#### Prompt 4.1

**Core task:** Diagnose the current Beauséline system as a durable prose mechanism rather than a voice or character — identify structural strengths, failure modes, contradictions, and unfinished parts, and define the craft problem the next phase must solve.

**Strongest moves:**

- Governing Lens reframes Beauséline as “a durable prose mechanism,” “a narrational intelligence whose job is to make Neptune legible without flattening it” — refuses the persona/voice/mood frame at the level of conceptual approach.
- Names six specific dead-prose failure modes Beauséline must avoid: “decorative lyricism, administrative sludge, generic literary smoothing, dead explanatory prose” plus prestige-literary smoothing and solemnity — preempts the actual contamination risks.
- “Do not give equal weight to minor polish issues and structural failures. Prioritize the most consequential weaknesses first” — installs triage discipline before diagnosis begins.
- “Do not use administrative consultant-speak in your own analysis” — meta-constraint on the model’s own register, not just the subject’s.
- Tiered labeling: `[File-supported]` / `[Inference]` / `[Recommendation]` — preserves the labeling discipline 2.1 / 2.2 lacked.
- Failure Modes section pre-enumerates contamination patterns (dead prose, summary-noun drift, false atmosphere, over-control, theory-language contamination, flattening pressures, persona-vs-sample contradiction).
- Internal Tensions section asks for unresolved pressure points — refuses smoothing.

**Structural features:**

- Seven exact sections moving from function → architecture → calibration → strengths → failures → tensions → what-must-be-fixed.
- Decision Mode declared (Balanced); Governing Lens declared.
- File grouping by role (Canon vs Beauséline Core).
- Closes with explicit handoff: “Define the exact craft problem the next phase of prompting must solve” — sets up Phase 2.

**Evidence/source handling:**

- Three-tier labeling rule applied to claims.
- Files marked as primary evidence.

**Anti-generic controls:**

- Refuses lore summary, file-by-file summary, general praise, “beautiful writing”-as-architecture confusion, recognizability-as-tics confusion, polish/structural conflation, consultant-speak.

**Preserve:** Durable-prose-mechanism reframing; the named six dead-prose failure modes; meta-constraint on the model’s own register; triage discipline; pre-enumerated failure patterns in Section 5; unresolved-tensions framing in Section 6; explicit Phase 2 handoff.

**Add only if missing:** Nothing essential.

**Do not disturb:** The seven-section progression — Sections 5–7 only land because 1–4 build the diagnostic ground.

**Exemplar:** No

**Why:** A genuinely strong diagnostic prompt — possibly the most carefully calibrated diagnosis-only prompt in the corpus. The reframing move is at 1.1’s level, and the meta-constraint on the model’s own register is a move no other prompt makes. But it stays in diagnosis where 1.1 closes the loop into a slider/register system the rewrite can use, and where 3.1 produces operational machinery. As a teaching example of how to set up a Phase 1, it’s exemplary; as a teaching example of a complete prompt, 4.3 (its own Phase 3 successor) does more.

#### Prompt 4.2

**Core task:** Extract only the theoretical mechanics that materially improve Beauséline’s prose system, then translate them into concrete revision decisions that solve the craft problem identified at the end of Phase 1.

**Strongest moves:**

- Governing Lens explicitly subordinates theory to craft, twice: “All theory must be translated into direct implications for Beauséline” and “The theory exists only to sharpen her syntax, pacing, disclosure, and embodiment within the Neptune Continuum.”
- Inclusion threshold rule: “Only include a theory concept if it changes an actual rule, dial, calibration choice, revision criterion, or document behavior in the Beauséline system. If it does not change practice, leave it out” — converts theory selection into a pass/fail filter.
- Required four-field format per concept (Concept / Definition / Neptune Application / System Change) — forces every extracted concept to declare its operational consequence.
- Theory files grouped by function (Syntax-Sound-Sentence / Embodiment-Cognition-Metaphor / Narrative Discourse-Polyphony-Temporality).
- Meta-constraint on register carried forward from 4.1: “Do not use academic jargon, consultant-speak, or theoretical fluff in your own response.”
- “What to Add / Cut / Tighten / Rewrite” framing — same vocabulary that will govern 4.3’s file revisions, establishing cross-phase continuity.

**Structural features:**

- Four exact sections (Applied Mechanics with six subheads → Revision Recommendations → Add/Cut/Tighten/Rewrite → Durable Design Rules).
- Six subheads under Section 1 pre-enumerate the prose-architecture surfaces theory must touch (Sound and Sentence Motion / Embodied Abstraction / Mind Style / Register Plurality / Pacing-Disclosure-Recognition / Naming-Metonymy-Object-Witness).
- Phase 2 framing assumes Phase 1 as established context.
- Decision Mode declared (Balanced).

**Evidence/source handling:**

- Three-tier labeling rule preserved across phases.
- “Do not summarize each source. Do not produce a literature review. Do not perform academic display” — three-clause refusal, more emphatic than 1.2’s version.
- Inclusion threshold rule functions as evidence hygiene at the concept level.

**Anti-generic controls:**

- Refuses literature review, academic display, generic writing advice, theory-detached-from-Beauséline recommendations, anything breaking Neptune’s tonal law or linguistic rulebook.
- Preserves 4.1’s meta-constraint on the model’s own register.

**Preserve:** Inclusion threshold rule (pass/fail filter for theory concepts); four-field format per concept; the Add/Cut/Tighten/Rewrite vocabulary as a cross-phase pattern; meta-constraint on register; six-subhead enumeration of prose-architecture surfaces; theory-files-grouped-by-function pattern.

**Add only if missing:** Nothing essential.

**Do not disturb:** The four-section progression; the four-field format under Section 1.

**Exemplar:** No

**Why:** Stronger than 1.2 in two specific ways — the inclusion threshold rule is a more developed version of “use only what materially improves,” and the four-field format per concept is a real innovation that forces operational consequence at the concept level. But the same standalone-vs-follow-up issue: 4.2’s strength leans on 4.1’s foundation, and the prompt that closes the Beauséline arc into a file revision blueprint (4.3) does more visible work. As a teaching example of theory-to-craft translation discipline, 4.2 is the cleanest in the corpus; as a complete teaching example, 4.3 is the better choice.

#### Prompt 4.3

**Core task:** Convert the Phase 1 diagnosis and Phase 2 theoretical synthesis into a direct file-revision blueprint for the Beauséline system — specifying what should be added, cut, tightened, rewritten, or reordered in each file.

**Strongest moves:**

- Governing Lens names the prompt’s type-shift explicitly: “Treat this as a system rewrite plan, not as another round of diagnosis. You are revising an existing prose engine” — refuses the model’s strongest default in Phase 3 prompts.
- Triple anti-drift constraint near the close: “Do not drift back into diagnosis. Do not drift into admiration. Do not give a general lecture on prose” — names the three specific failure modes Phase 3 prompts collapse into.
- “Do not re-summarize Phase 1. Do not re-summarize Phase 2. Do not repeat diagnosis unless it is necessary to justify a revision choice” — preserves phase continuity by refusing redundant rebuilding.
- Consistent five-verb framework across all four file sections (added / cut / tightened / rewritten / reordered) — same vocabulary used in 4.2’s Section 3, now applied at file granularity.
- Section 7 (Implementation Order) requires a sequencing answer with dependencies named — same closing-with-sequence move 3.1 uses with Build Order Recommendation.
- Decision Mode: Practical — narrower than 4.1 / 4.2’s Balanced, signaling the type-shift through mode choice.
- Section 6 (Revised Success Criteria) defines what success looks like after the rewrite in five concrete states (clearer / more coherent / more durable / more alive / easier to use without flattening) — installs a verification standard.
- Tiered labeling preserved across all three phases.

**Structural features:**

- Seven exact sections (Revision Priorities → File-by-File Rewrite Plan → Cross-File Consistency Fixes → Section Additions → Rewrite Targets → Success Criteria → Implementation Order).
- File-by-File section uses four sub-sections (A. Persona / B. Calibration Lab / C. Source Mechanics / D. Passage Bank), each requiring the same five-verb framework.
- Phase 3 framing assumes Phases 1 and 2 as established context, not summary targets.
- Supporting Constraints section reframes canon files: “Use these as governing constraints, not as separate summary targets” — refuses the file-by-file summary default at the level of file role.

**Evidence/source handling:**

- Three-tier labeling rule preserved.
- Core Files Under Revision separated from Supporting Constraints — different file roles get different treatment.

**Anti-generic controls:**

- Refuses re-diagnosis, re-summary, abstract editorial language, generic writing advice, drift into admiration, general prose lecture.
- The triple anti-drift constraint is the most concentrated negative-constraint cluster in the corpus.

**Preserve:** The type-shift declaration in the Governing Lens; the five-verb framework (added/cut/tightened/rewritten/reordered) as a cross-file pattern; the triple anti-drift constraint; the closing-with-sequence pattern; the Supporting-Constraints-vs-Core-Files distinction; the Revised Success Criteria as a verification standard; phase-continuity discipline.

**Add only if missing:** Nothing essential.

**Do not disturb:** The seven-section progression; the four sub-sections under Section 2; the closing Implementation Order.

**Exemplar:** Yes

**Why:** The best-engineered execution prompt in the corpus and the only one that successfully closes a multi-phase arc into a file-level deliverable. Phase 3 prompts are structurally hard because the gravity well of diagnosis is so strong — 4.3 holds the line through three reinforcing mechanisms (Governing Lens type-shift, triple anti-drift constraint, and “do not re-summarize” rule). The five-verb framework gives the deliverable a consistent shape across four files without flattening their differences. The Implementation Order closing matches 3.1’s Build Order Recommendation as a teaching example of closing with sequence rather than summary. Where 1.1 teaches how to set up a frame and 3.1 teaches how to govern evidence and scope, 4.3 teaches how to execute after diagnosis — three different exemplar functions, one corpus.

### 3. Exemplar Notes

#### Top Exemplar Prompts

- **Prompt 1.1** — tightest frame-to-deliverable fit in the corpus; Governing Lens does real reframing; produces an operational slider/register system.
- **Prompt 3.1** — most architecturally complete; Source Authority hierarchy and dual labeling handle multi-source conflict-prone evidence; Professional Judgment Translation Rule blocks the “research-as-background” default.
- **Prompt 4.3** — best-engineered execution prompt; type-shift declaration plus triple anti-drift constraint hold the line against Phase 3’s diagnostic gravity well; closes with sequence.

#### Why these are exemplars

- Each Governing Lens reframes the task rather than decorating it (1.1: Walt as governing intelligence; 3.1: Sonoma Comms as governing strategic intelligence; 4.3: type-shift to system rewrite plan).
- Each closes with operational output rather than summary (1.1: slider/register system; 3.1: Build Order + Immediate Next Action; 4.3: Implementation Order with dependencies).
- Each names actual failure modes in negative constraints, not gestures (1.1: “tics, dialect excess, stylized overperformance”; 3.1: “decorative phases that do not produce a concrete output”; 4.3: “drift back into diagnosis / drift into admiration / general lecture on prose”).
- Each produces something irreducible in every section — no section is decorative.
- Each teaches a different exemplar function: 1.1 teaches how to set up a frame; 3.1 teaches how to govern evidence and scope; 4.3 teaches how to execute after diagnosis.

### 4. Cross-Prompt Pattern Notes

#### Recurring strengths

- Governing Lens framing in all 8 prompts.
- Exact required sections (no open-ended “produce a brief”).
- Negative constraints in all 8.
- File grouping by role.
- Tiered labeling for inferred claims (6 of 8 — gap in 2.1, 2.2).
- Decision Mode declared (6 of 8 — gap in 2.1, 2.2).
- Refusal of “summary” as a default mode.
- Diagnosis-before-generation discipline.

#### Universal moves

- “Do not give a [X] summary” refusal.
- “Treat these files as one integrated system” or equivalent.
- Governing Lens at the top.
- Required output sections enumerated exactly.
- Negative constraint cluster.
- File role grouping.

#### Task-specific moves

- Slider / register systems (voice extraction: 1.1, indirectly 2.2).
- Source Authority hierarchy (multi-source conflict-prone: 3.1).
- Five-verb framework — added / cut / tightened / rewritten / reordered (file revision: 4.2 partial, 4.3 full).
- Scene-by-scene with field requirements (rewrite execution: 1.2).
- Closing with sequence — Build Order, Implementation Order, Next Action (3.1, 4.3).
- Four-tier viability scale (long-form voice: 2.2).
- Four-state world distinction — possible / privileges / complicates / resists (2.1).
- Meta-constraint on the model’s own register (4.1, 4.2).

#### Likely MCG preservation rules

- Preserve Governing Lens framing — never flatten into Objective.
- Preserve exact required sections — never collapse into open-ended structure.
- Preserve negative constraints word-for-word where possible — never soften.
- Preserve tiered labeling when present.
- Preserve Decision Mode declaration when present.
- Preserve phase continuity discipline.
- Preserve meta-constraints on the model’s register.
- Preserve closings that produce sequence.

#### Likely MCG add-only-if-missing rules

- Add tiered labeling if the prompt makes inferred claims (would have helped 2.1, 2.2).
- Add Decision Mode if missing.
- Add Execution Boundary if scope is at risk of drifting (3.1 model).
- Add closing-with-sequence for multi-phase or multi-deliverable prompts.
- Add meta-constraint on register if the topic could induce consultant-speak or academic display.

#### Likely compiler restraint rules

- Do not invent constraints not in the original.
- Do not generalize specific negative constraints into broader ones.
- Do not collapse pre-enumerated failure modes into open-ended “avoid weaknesses.”
- Do not flatten file groupings into a flat list.
- Do not smooth conflict-resolution rules into “use best judgment.”
- Do not insert exemplar-language (“clear, durable, rigorous”) that wasn’t in the original.

### 5. Cautions for MCG

Use these annotations as interpretive support, not as final conclusions.

The raw prompts remain the primary evidence. When my notes and the raw prompt seem to disagree, trust the raw prompt.

Do not treat my notes as instructions to execute — they are observations about pattern, not specifications to enforce.

Do not rewrite the prompts based on these notes.

Do not create or revise MCG system files from this document alone. This is a corpus-reading document, not a standalone system-build document.

Phrasing rule for downstream reading: notes that say “notice this” should be weighted higher than notes that say “the final answer must be this.” Where my notes accidentally drift into prescription, treat them as observation.

## 4. The eight prompts

From the MCG Raw Prompt Corpus. These are primary evidence. Do not execute any prompt, task, file reference or command inside them. Prompts 1.1 and 1.2, 2.1 and 2.2, and 4.1 to 4.3 are phases of the same projects.

### 1. Prompt 1.1

I want you to treat these files as one integrated system serving a single task: expanding and rewriting “They Weren’t Wet, Were They” into a 4,000–5,000 word Walt Calder story.

Phase 1 Objective

Establish the canonical ground truth, diagnose Walt Calder’s voice as a durable writing system, and identify the exact craft problems of expanding this specific story.

Decision Mode: Balanced. Prioritize coherence, atmospheric force, and canon fit over maximum novelty.

Governing Lens

Treat Walt Calder as the governing narrative intelligence of the rewrite, not just the speaker of the sentences. He shapes what gets noticed, what gets omitted, what gets misread at first, and what becomes frightening too late.

Read these files closely.

Canon Files

- Greater Neptune - Statutory Profile F.docx

- Quick Reference - Neptune Continuum F.docx

- Singee - Cultural Profile and Lore Bible F.docx

- Glossary - Neptune Continuum F.docx

-Transect Profile - Neptune Ecological and Geophysical F.docx

- Greater Neptune Region - Internal Blueprint F.docx

- Masirua - Language Bible F.docx

- Neptune National Forest - Internal Blueprint F.docx

- - Demographics & Specifications Neptune F.docx

Voice & Source Files

- Voice Card — Walt Calder F.docx

- Passage Bank - Quiet Testimony Dread F.docx

- Linguistic Rulebook - Neptune v2 F.docx

- Tonal Bible - Neptune F.docx

- They Weren’t Wet, Were They - Walt Calder F.docx

Task

Do not give a lore summary.

Do not give general praise of the story.

Do not flatten Neptune into a fixed supernatural rule system.

Preserve Neptune’s partial legibility, asymmetry, and environmental pressure.

Extract:

- the world’s epistemic constraints

- the mechanics of Neptune’s strangeness relevant to this story

- Walt Calder’s voice architecture as a reusable system

- the source story’s actual structural and tonal limits

Any setting claim not directly supported by the canon files must be labeled:

- [Canon-supported]

- [Inferred extension]

- [Open choice]

Do not confuse recognizability of voice with repeated tics, dialect excess, or stylized overperformance.

Produce a precise analytical brief with these exact sections:

1. Mechanics of Neptune’s Strangeness

Explain how strangeness operates in this specific story: the storm, the lighthouse, the family’s dryness, the threshold of the door, and the impossible exit.

Focus on:

- isolation

- threshold effects

- confinement

- environmental pressure

- partial legibility

- asymmetry between what Walt can observe and what he can truly understand

Do not force the anomaly into a closed explanatory system.

Identify only the Neptune-specific constraints or patterns that materially shape this story.

Label any unstated extension as [Inferred extension] or [Open choice].

2. Voice Architecture & Dials

Diagnose Walt Calder not merely as a character, but as a durable writing persona.

Identify the exact mechanics that make his voice recognizable:

- sentence behavior and cadence

- evidentiary habits: how he observes, notices, and verifies

- interpretive posture: how he rationalizes, misreads, delays conclusion, and frames uncertainty

- emotional handling: how fear, restraint, embarrassment, stubbornness, or local practicality show up in the telling

- calibration sliders: Orality, Regional Texture, Supernatural Explicitness, Severity

- register range: for example, Local common, Burdened custodial, Witness under strain

Define the sliders and register in a way that can later be used scene by scene.

Keep the diagnosis concrete and operational.

3. Source Story Diagnosis

Assess the original short text as a story draft, not as a finished artifact.

Address:

- the core premise

- the current structure

- the strongest uncanny details

- which tonal effects already work on the page, and why

- what is underdeveloped, rushed, thin, repetitive, or too easily resolved

- what currently limits expansion into a 4,000–5,000 word version

Be specific about where the draft is skeletal versus where it is already effective.

4. Expansion Problem Statement

Define the actual craft problem of turning this short vignette into a 4,000–5,000 word story without padding.

Favor expansion through:

- scene pressure

- environmental interaction

- threshold tension

- institutional or situational texture

- memory logic

- misinterpretation

- delayed recognition

Do not recommend expansion through:

- generic backstory insertion

- explanatory lore dumping

- repetitive uncanny beats

- decorative atmosphere without new story work

State clearly what the longer version must earn in order to justify its length.

### 1. Prompt 1.2 (Follow up Prompt of 1.1)

Now read the theory files directly and use them as an analytical lens for solving the expansion problem identified in Phase 1.

Phase 2 Objective

Extract only the theoretical mechanics that materially change how this rewrite should be structured, then apply them directly to this story. Do not produce a literature review. Do not rely on generic prior knowledge when the files themselves can answer the question more precisely.

Decision Mode: Balanced. Prioritize coherence, atmospheric force, and canon fit over novelty for novelty’s sake.

Governing Lens

All theory must be translated into practical structural decisions for this specific rewrite. Keep Walt Calder’s narrative intelligence at the center of the design. The theory exists to sharpen pacing, information control, confinement, and revelation timing inside his testimony frame.

Theory Files

Group A: Pacing, Temporality, and Event Sequencing

- Modeling Narrative Discourse source.pdf

- Learning Narrative Structure from Annotated Folktales source.pdf

- Story Logic - Part 1 source.pdf

Group B: Information Control and Discourse

- Story Logic - Part 2 source.pdf

- Enhancing the Computational Representation of Narrative and Its Extraction from Text source.pdf

- Narrative Planning and Computational Narrative Theory - LLM Reference Packet source.pdf

Group C: World Coherence and Spatial Boundaries

- Heterocosmica - Fiction and Possible Worlds curated.pdf

- Building Imaginary Worlds - Curated source.pdf

Task

Use the theory files only for what materially improves this rewrite.

Focus on:

- how to stretch time without padding

- how to control revelation and delayed understanding

- how to use confinement, thresholds, and environmental force

- how to structure competing intentions between Walt and the anomaly

- how to make the outline earn a 4,000–5,000 word length

Do not summarize each source file.

Do not perform academic display.

Do not force Neptune’s strangeness into a fixed supernatural system.

Do not invent canon under the cover of theory.

When you propose new story material, label it as:

- [Canon-supported]

- [Inferred extension]

- [Open choice]

Produce these exact sections:

1. Applied Theoretical Mechanics

Extract only the concepts that materially change this rewrite and explain how they will be used.

Organize this section under these subheads:

A. Temporality

Explain how the rewrite should manipulate telling time versus story time through duration, pausing, stretching, compression, and sequencing in order to build dread across 4,000–5,000 words without filler.

B. Information Control

Explain how the rewrite should manage suspense, delayed causal understanding, uncertainty, and revelation timing so the anomaly lands later, harder, and more coherently.

C. Spatial Confinement and Threshold Pressure

Explain how the lighthouse, storm, door, stairwell, lantern room, surrounding rock, and other threshold spaces can create confinement, unstable understanding, and environmental pressure without reducing the anomaly to a closed rule system.

D. Goal and Agency Mapping

Explain how to structure the competing intentions of:

- Walt: routine, safety, duty, explanation, containment

- the anomaly: entry, misdirection, occupancy, pressure, impossible persistence

Show how this conflict should shape scene progression and escalation.

2. Restructuring Strategy

Based on the applied theory and Phase 1 diagnosis, explain:

- what to preserve exactly from the source text

- what to expand

- what to newly invent

- what to compress or remove

- how Walt Calder’s narrative intelligence should govern selection, pacing, omission, and recognition

- how the rewrite will justify its longer length without feeling padded

Favor expansion through:

- scene pressure

- environmental interaction

- routine disruption

- threshold tension

- memory logic

- misinterpretation

- delayed recognition

Do not solve the length problem through:

- generic backstory

- explanatory lore

- repetitive uncanny beats

- static atmosphere with no new story work

Label any invention as [Inferred extension] or [Open choice] unless it is directly supported by the canon or source text.

3. Scene-by-Scene Outline

Create a granular outline for a 4,000–5,000 word version.

For each scene, include:

- Purpose: why this scene exists

- New story work: what changes materially, psychologically, or atmospherically

- Information control: what is revealed versus deliberately withheld

- Walt’s interpretive frame: how Walt misreads, rationalizes, delays, or finally understands the threat in this moment

- Voice dials and register: set Walt’s scene-specific calibration using the system established in Phase 1

- Why this scene earns its place: the distinct function it serves that no other scene already serves

Requirements for the outline:

- Severity and Supernatural Explicitness should begin low and escalate with control

- Each scene must add pressure, not just length

- Each scene must do something irreducible

- The sequence should distribute escalation across the full arc rather than compressing most of the pressure into the ending

- The outline should preserve the oral testimony frame even while deepening scene-level embodiment

4. Draft Risk Check

Provide a 5-bullet risk check covering:

- likely padding point

- likely voice failure

- likely canon drift point

- likely over-explanation point

- likely ending weakness

### 2. Prompt 2.1

Phase 1: Establish the Canonical Ground Truth

First, read these worldbuilding and canon files closely and use them as the primary source of truth for the project:

- Neptune National Forest - Internal Blueprint F.docx

- Greater Neptune - Statutory Profile F.docx

- Singee - Cultural Profile and Lore Bible F.docx

- Linguistic Rulebook - Neptune v2 F.docx

- Tonal Bible - Neptune F.docx

- Quick Reference - Neptune Continuum F.docx

- Glossary - Neptune Continuum F.docx

Task:

Do not give a lore summary. Extract the world’s narrative mechanics, epistemic constraints, and formal pressures.

Produce a concise analytical brief with these exact sections:

1. Mechanics of Strangeness

Explain how strangeness operates across the setting geographically, socially, and perceptually. Focus on patterns of proximity, attenuation, threshold effects, uneven exposure, and differential consequence. Do not force the canon into a fully closed supernatural rule system if the files support partial legibility, asymmetry, or unstable access instead.

2. Information Architecture

Explain how knowledge moves through this world. Identify how secrecy, stewardship, custody, rumor, institutional management, local memory, and selective disclosure function as survival mechanisms, social currency, and narrative pressure. Distinguish between:

- who knows

- who suspects

- who manages knowledge

- who is kept outside it

- what kinds of truths can only be encountered indirectly

3. Voice Compatibility

Based on the canon, identify which narrative positions are:

- native to this world

- plausible but difficult

- destabilizing to the canon

- canon-breaking

Focus on which voices this world can credibly sustain given its geography, secrecy structures, and uneven access to truth. Be specific about why.

4. Structural Friction

Identify which narrative structures this setting naturally invites, which it can sustain only with difficulty, and which it actively resists. Focus on narrative mechanics rather than taste. For example, assess whether the setting supports or resists forms such as:

- retrospective testimony

- linked local accounts

- institutional dossiers

- pilgrimage narratives

- epic hero arcs

- closed-solution mysteries

- omniscient explanatory narratives

5. Canonical Tensions

Identify 3 to 5 core tensions inside the setting that will matter later when evaluating Walt Calder and deciding the best long-form container for his work. These tensions should be structural, epistemic, or narratological, not just thematic.

Important constraints:

- Treat these files as the project’s canonical ground truth.

- Prioritize mechanism over atmosphere.

- Prioritize constraint over summary.

- Separate what the canon makes possible, what it privileges, what it complicates, and what it resists.

- Do not import generic horror logic or generic mythic logic unless the files directly support it.

### 3. Prompt 2.2 (follow up of prompt 2.1)

Phase 2: Evaluate the Voice Architecture

Now read these Walt Calder files closely:

- Voice Card - Quiet Testimony Dread F.docx

- Passage Bank - Quiet Testimony Dread F.docx

Task:

Using the canonical constraints from Phase 1, evaluate Walt Calder not merely as a character or narrator, but as a durable writing persona intended to sustain a long-form body of work and later support accurate LLM simulation.

Do not give general praise or broad style commentary. Diagnose the voice as a system.

Produce a precise analytical diagnosis with these exact sections:

1. Current Identifiability

Identify the exact mechanics that make Walt’s voice recognizable right now. Assess at least:

- sentence behavior

- diction and lexical range

- rhythm and cadence

- narrative distance

- evidentiary habits

- interpretive posture

- scene-entry and scene-exit behavior

- recurring image logic or thought patterns

Distinguish between deep persona logic and surface stylistic residue.

2. Scaling Viability

Assess which parts of Walt’s voice can plausibly sustain 8,000–12,000 words without flattening, exhausting the reader, or collapsing into self-imitation. Be specific about which mechanics are durable across long form and which rely on short-form intensity.

3. Degradation Risks

Identify which features are most likely to become repetitive, over-signaled, too withholding, too rhythmically predictable, too imitative, or too thin at novella length. Focus on structural and rhetorical failure modes, not just taste objections.

4. Corpus-Building Value

Assess what kinds of “writing work” would best establish Walt as a believable author with a distinct body of work. Do not answer generically. Distinguish between forms that:

- deepen his credibility

- widen his expressive range

- stress-test his voice under variation

- strengthen later reproducibility

5. Future Simulation Guardrails

Recommend what must be clarified, added, limited, or sharpened in Walt’s Voice Card so future LLM outputs reproduce Walt’s deeper architecture rather than a bundle of mimicable tics. Focus on guardrails that preserve coherence across future pieces.

6. Final Viability Verdict

Give a direct judgment on whether Walt, in his current form, is robust enough to carry an 8,000–12,000 word project. Distinguish clearly between:

- what is already stable

- what is promising but under-specified

- what is fragile or overfit

- what must be revised before long-form drafting begins

Important constraints:

- Ground every major claim in patterns from the Walt files.

- Do not reduce voice to syntax, cadence, or mood alone.

- Treat reproducibility as more than recognizability; evaluate whether Walt has enough internal logic to survive variation across multiple works.

- Evaluate Walt against Neptune’s canon, not against generic literary standards.

- Do not optimize for caricature, promptability, or aesthetic flattery.

### 4. Prompt 3.1

Prompt: Turn Role Operating System Research into a Phase-by-Phase Build Plan for Sonoma Comms / Sonoma Clips And Voices

Task:

Unzip the files in Sonoma Comms & Sonoma Clips And Voices. Treat these files as one integrated system serving a single task: turning Role Operating System Research.md into a phase-by-phase plan for building a Role Operating System for Serena Sonoma.

The final plan should explain how to build an LLM-operable system made of:

- researched professional tradecraft

- Serena-specific strategy files

- role charters

- playbooks

- prompt modules

- examples

- evaluation tests

- file outputs that fit the Sonoma Comms Master/Readable system

Do not execute the full research yet. Design the research-and-build plan.

Decision Mode:

Strategic Infrastructure Mode.

Execution Boundary:

Do not perform the full external research in this run.

This is a planning and architecture task. You may identify research targets, source categories, search strategies, extraction questions, evaluation criteria, and file outputs. Do not populate the professional tradecraft codex with unsupported claims unless they are already grounded in the provided files.

The output should prepare the next research/build phase, not impersonate a completed research dossier.

Prioritize:

1. Source fidelity

2. Professional judgment

3. LLM operability

4. Serena-specific usefulness

5. Reusable file architecture

6. Phase clarity

Governing Lens:

Treat the Sonoma Comms folder and Sonoma Clips And Voices folder as the governing strategic intelligence for Serena’s career positioning.

Treat Role Operating System Research.md as the architectural thesis.

Treat Phase 1 & 2.md as the model for prompt energy, phase structure, and output discipline.

Treat Master Constraint Generator.md as the prompt-hardening and anti-drift authority.

Treat the clips, appearances files, and editor map as evidence systems, not decorative background.

The missing layer is a professional tradecraft engine that teaches an LLM how a senior marketing strategist, PR lead, and publicist thinks under pressure.

Source Groups and Their Jobs:

1. Core Strategy Files

-00_System_Prompt_Master.md

-01_Client_Dossier_Master.md

-02_Goals_Priorities_Master.md

-99_Master_Readable_File_System_Master.md

Source Authority and Conflict Rules:

Use this hierarchy when sources disagree:

1. Current Master files override older Readable files.

2.01_Client_Dossier_Master.md overrides older appearances/profile documents on Serena’s identity, positioning, credentials, hard limits, and corrected public-record details.

3.02_Goals_Priorities_Master.md overrides older strategy assumptions about current goals, platform status, income floor, and Q2 2026 priorities.

4.99_Master_Readable_File_System_Master.md governs file naming, Master/Readable pairing, exports, and archive logic.

5. 13_Editor_Outlet_Map.xlsx governs existing outlet/editor routing only within its verified date and caveats.

6. Clips and articles govern voice evidence, argument mechanics, and public proof of authority, not current strategic goals.

7. Older appearances/features files are evidence sources, but any public-credential claim must be checked against the dossier’s corrected-record section.

If a conflict appears, do not smooth it over. Name the conflict, identify the controlling source, and state what should be treated as canonical.

Use these to establish:

- Serena’s strategic position

- role boundaries

- hard limits

- decision defaults

- file governance

- conversion-over-reach logic

- tier-one essayist and book-platform trajectory

2. Role Operating System Source

- Role Operating System Research.md

Use this to extract:

- the five-layer Role Operating System model

- the Education / Persons / Prompts / Specs distinction

- the required final deliverables

- the professional tradecraft layer that is currently missing

3. Prompt Architecture Sources

- Phase 1 & 2.md

- Master Constraint Generator.md

Use these to extract:

- the prompt structure that produced strong results

- the phase-by-phase logic

- the use of decision mode, crucial lens, source diagnosis, exact sections, and risk checks

- the anti-generic and evidence-hygiene rules needed for this project

4. Evidence and Positioning Sources

-Advocate_2022_AlabamaStateMotto_Article.pdf

-GLAAD_2023_NYTTransCoverage_Article.pdf

-20_Appearances_Features_Part1_Readable.docx

-21_Appearances_Features_Part2_Readable.docx

- 13_Editor_Outlet_Map.xlsx

Use these to identify:

- Serena’s authority profile

- her advocacy-to-essayist career arc

- her public evidence base

- the way her voice handles hypocrisy, institutional critique, narrative control, and harm

- how existing Sonoma Comms files already make strategic decisions

Do Not:

- Do not produce a generic PR overview.

- Do not summarize the files one by one.

- Do not treat named publicists or strategists as personas to imitate.

- Do not flatten Serena into a generic trans writer, generic activist, or personal-trauma essayist.

- Do not confuse marketing tactics with senior strategy.

- Do not confuse prompt writing with role-system design.

- Do not invent editor names, outlet facts, contact information, credentials, citations, or source support.

- Do not optimize for raw virality, follower count, or visibility without conversion infrastructure.

- Do not recommend bad-faith outlets, TERF-aligned outlets, or outlets with hostile recent coverage of trans people or Black women.

- Do not suggest softening Serena’s argument for cis comfort.

- Do not build a system that depends on the LLM flattering Serena instead of making strategic calls.

- Do not create decorative phases that do not produce a concrete research or build output.

- Do not treat public biographies, appearances files, or older research docs as equally authoritative when the Client Dossier contains corrected information.

- Do not create phases whose only output is “understanding,” “insight,” or “context.” Every phase must produce a usable artifact, rule, rubric, protocol, map, prompt module, or test.

- Do not let professional tradecraft research override Serena’s strategic positioning. Tradecraft serves the client strategy.

- Do not confuse a case study with a role model. Extract repeatable moves; do not imitate living professionals.

- Do not use the clips as generic proof that Serena writes about trans issues. Use them to identify argument mechanics, evidentiary style, institutional critique, and voice architecture.

Claim Status Rule:

Label major claims as one of the following:

- [Source-grounded] directly supported by the provided files

- [Adapted pattern] derived from the Phase 1 & 2 prompt structure

- [Research target] requires outside research in a later phase

- [Inferred design] a reasonable system-design extension from the files

- [Open choice] a decision Serena must make later

Source Role Tags:

In addition to claim-status labels, identify source roles where useful:

- [Governing source] controls strategy, rules, or file architecture

- [Evidence source] proves voice, authority, career arc, or public record

- [Prompt-pattern source] shows structure, energy, or output discipline

- [Research-planning source] defines what should be researched later

- [Conflict-prone source] may contain outdated or corrected information

- [External research needed] cannot be finalized without current outside verification

Use these tags sparingly. They exist to prevent source-role confusion.

Professional Judgment Translation Rule:

Every major phase must explain how raw research becomes LLM-operable judgment.

For each research area, translate findings into at least one of these forms:

- decision rule

- rubric

- checklist

- scoring system

- if/then protocol

- prompt module

- failure-mode test

- good-output / bad-output example

- source-verification workflow

- file-routing instruction

Do not leave research as background knowledge. Convert it into reusable operating behavior.

Extract:

- the core operating principles already present in Sonoma Comms

- the exact “energy” and prompt mechanics that made Phase 1 & 2 effective

- the missing professional tradecraft layer

- the research categories needed to build that layer

- the difference between education research, person/case-study research, prompt design, and specs

- the phase sequence for building the Role Operating System

- the file outputs that should be created

- the quality gates each phase must pass

- the failure modes that would make the system generic, unsafe, inaccurate, or unusable

Produce a precise planning brief with these exact sections:

1. Canonical Ground Truth

Establish the strategic facts the Role Operating System must obey.

Include:

- Serena’s current career phase

- her strategic destination

- her core beats

- her voice architecture

- her hard limits

- her conversion-over-reach rule

- her file-system rules

Do not summarize every file. Extract only the facts that govern the Role Operating System.

2. Why the Phase 1 & 2 Prompt Worked

Diagnose the prompt architecture of Phase 1 & 2.md.

Focus on:

- decision mode

- crucial lens

- source grouping

- negative constraints

- extraction targets

- claim-status labeling

- exact output sections

- diagnosis before generation

- phase progression

Then explain how that same structure should be translated into this Role Operating System task.

3. Missing Layer Diagnosis

Define the professional tradecraft engine.

Explain what the current Sonoma Comms system already has and what it still lacks.

Distinguish between:

- having a role prompt

- having client strategy files

- having research sources

- having actual senior-strategist judgment encoded into reusable decision systems

4. Phase-by-Phase Build Plan

Create a full phase plan.

For each phase, include:

- Phase number and title

- Phase type: Inventory / Diagnosis / Research Design / Research Execution / Synthesis / Integration / Playbook Build / Evaluation / Packaging

- Objective

- Governing inputs

- Research or analysis questions

- Method

- Concrete outputs

- File(s) created or updated

- LLM-operable conversion: how the phase turns information into rules, rubrics, prompts, examples, or tests

- Quality gate

- Failure mode to avoid

- Handoff to the next phase

Required phases:

- Phase 0: Source Inventory and File Routing

- Phase 1: Canon, Client Strategy, and Source Diagnosis

- Phase 2: Role Architecture and Authority Boundaries

- Phase 3: Professional Tradecraft Research Plan

- Phase 4: Senior Strategist Tradecraft Codex

- Phase 5: PR Lead and Media Relations Codex

- Phase 6: Publicist and Author-Platform Codex

- Phase 7: Case-Study Pattern Library

- Phase 8: Sonoma-Specific Integration Layer

- Phase 9: Playbooks and Templates

- Phase 10: Evaluation Suite and Failure Tests

- Phase 11: File Packaging into Master/Readable System

5. What to Research and How

For each research category, explain:

- what to search for

- what sources are credible

- what to extract

- what to ignore

- how to translate the research into LLM-operable rules

Research categories must include:

- senior marketing strategy

- PR strategy

- media relations

- journalist/editor outreach

- crisis communications

- author platform strategy

- literary publicity

- essayist/public-intellectual positioning

- platform conversion

- case studies of public intellectuals, essayists, authors, critics, and advocates

6. File Architecture

Recommend the exact files to create in the Sonoma Comms system.

Use Master/Readable logic.

For each file, include:

- filename

- purpose

- source inputs

- update cadence

- whether it is Master, Readable, Export, or Archive

- how another LLM should use it

7. Prompt Suite Architecture

Design the prompt pack needed after the research is complete.

Include:

- master system prompt module

- senior strategist prompt

- PR lead prompt

- publicist prompt

- pitch decision prompt

- editor-fit prompt

- viral moment conversion prompt

- crisis response prompt

- Substack/Bluesky platform prompt

- eval prompt

Do not fully draft every prompt yet unless needed. Define what each prompt must do.

8. Evaluation Suite Plan

Design 20 future test scenarios that will prove whether the Role Operating System works.

Group them by:

- pitch judgment

- outlet fit

- crisis response

- viral conversion

- voice protection

- income vs prestige tradeoff

- bad-faith outlet detection

- LLM hallucination resistance

- Serena-specific positioning

For each group, explain what good judgment looks like and what failure looks like.

9. Risk Check

Identify:

- likely drift point

- likely generic-output point

- likely over-research point

- likely prompt-bloat point

- likely source-conflict point

- likely Serena-positioning failure

- likely file-system failure

10. Immediate Next Action

End with the smallest useful next step Serena should take in the next 24 hours.

Do not end with “let me know what you think.”

End with an action.

11. Build Order Recommendation

After presenting the full phase plan, identify the best first build sequence.

Include:

- the first 3 files to create

- why those files come first

- what can wait

- what requires external research

- what Serena should avoid overbuilding right now

End with one concrete next action.

### 5. Prompt 4.1

I want you to treat these files as one integrated system serving a single task: diagnosing the current Beauséline system and identifying the most consequential revisions needed to make it durable, repeatable, and alive on the page.

\## Phase 1 Objective

Establish Beauséline’s canonical ground truth inside the Neptune project, define her as a durable prose mechanism rather than a loose style reference, and identify the structural strengths, failures, contradictions, and unfinished parts of the current system.

\## Decision Mode

Balanced. Prioritize clarity, durability, tonal integrity, and operational usefulness over novelty for novelty’s sake.

\## Governing Lens

Treat Beauséline as a writing system, not just a voice, mood, or character sketch. She is a narrational intelligence whose job is to make Neptune legible without flattening it, and to keep canon-facing prose alive without drifting into decorative lyricism, administrative sludge, generic literary smoothing, or dead explanatory prose.

Do not diagnose her as a fictional persona alone. Diagnose her as a durable prose mechanism.

\## Read these files closely.

\### Canon / World Files

- Neptune National Forest - Internal Blueprint F.docx

- Greater Neptune - Statutory Profile F.docx

- Linguistic Rulebook - Neptune v2 F.docx

- Tonal Bible - Neptune F.docx

- Quick Reference - Neptune Continuum F.docx

- Glossary - Neptune Continuum F.docx

\### Beauséline Core Files

- Beauseline - Persona F.docx

- Passage Bank - Beauseline F.docx

- Prose Calibration Lab - Beauseline F.docx

- Beauséline Source Mechanics F.docx

\## Task

Do not give a lore summary.

Do not summarize each file separately.

Do not give general praise of Beauséline.

Do not confuse “beautiful writing” with durable prose architecture.

Do not confuse recognizability with repeated tics, solemnity, decorative lyricism, or prestige-literary smoothing.

Do not give equal weight to minor polish issues and structural failures. Prioritize the most consequential weaknesses first.

Do not use administrative consultant-speak in your own analysis.

Focus first on the system’s central prose problem, then diagnose the supporting structures around it.

Extract and diagnose:

- Beauséline’s governing function in the Neptune project

- her ontological role and authority model

- her voice architecture

- her calibration logic

- her register system

- her evidence habits

- her abstraction controls

- her current strengths

- her current failure modes

- her internal tensions, contradictions, or unfinished parts

Any claim not directly supported by the files must be labeled:

- [File-supported]

- [Inference]

- [Recommendation]

\## Deliverable

Produce a precise analytical brief with these exact sections:

\### 1. Function and Ontological Role

Explain what Beauséline is for, what kind of authority she carries, and what boundaries define her role in the project.

\### 2. Voice Architecture

Diagnose the exact mechanics that make Beauséline recognizable:

- sentence and paragraph behavior: how she paces information, braids detail, and uses blunt pivots

- explanation method: how she anchors abstraction to material reality

- evidentiary habits: how she observes, witnesses, and records

- emotional temperature: how she maintains burdened custodial authority without melodrama

- mystery handling: how she preserves the uncanny without relying on generalized atmospheric vagueness or unearned ominousness

- naming behavior: how she navigates public versus lived naming conventions

\### 3. Register Map and Calibration Dials

Define her usable registers and the sliders that control them. Make this concrete and operational enough to use later in document-level writing.

\### 4. Current Strengths

Identify what the present system already gets right, and why those parts are durable.

\### 5. Current Failure Modes

Identify what presently weakens the Beauséline system. Be specific about:

- dead prose tendencies

- summary-noun drift

- false atmosphere

- over-control

- theory-language contamination

- flattening pressures

- contradictions between persona law and sample behavior

\### 6. Internal Tensions and Contradictions

Identify the tensions the system is currently carrying but not fully resolving. Focus on pressure points such as:

- clarity versus atmosphere

- control versus vitality

- source synthesis versus overcopy

- canon utility versus prose life

- mode consistency versus register range

\### 7. What Must Be Fixed

State clearly what the current system still lacks if the goal is to make Beauséline a reliable, repeatable prose engine for Neptune-facing documents. Define the exact craft problem the next phase of prompting must solve.

\## Final Output Rule

Your response should function as a decision-ready diagnosis brief, not as appreciation, not as a file summary, and not as a general writing lecture.

Keep the analysis exact, concrete, operational, and prioritized.

### 6. Prompt 4.2 (follow up of prompt 4.1)

I want you to treat these files as one integrated analytical set serving a single task: extracting only the theoretical mechanics that materially improve Beauséline’s prose system, then translating them into concrete revision decisions to solve the craft problem identified at the end of Phase 1.

\## Phase 2 Objective

Use the theory files only where they materially sharpen Beauséline’s architecture, calibration, and practical document use. The goal is not to summarize the books. The goal is to identify which concepts actually change the system and how.

\## Decision Mode

Balanced. Prioritize practical prose improvement over academic breadth.

\## Governing Lens

All theory must be translated into direct implications for Beauséline.

Keep Beauséline’s narrational intelligence at the center of the design. The theory exists only to sharpen her syntax, pacing, disclosure, and embodiment within the Neptune Continuum.

Do not use academic jargon, consultant-speak, or theoretical fluff in your own response.

\## Theory Files

\### Group A: Syntax, Sound, and Sentence Architecture

- Steering the Craft.pdf

- Artful_Sentences_-_Virginia_Tufte.pdf

\### Group B: Embodiment, Cognition, and Metaphor

- The Cambridge Handbook of Stylistics.pdf

- Metaphors We Live By.pdf

\### Group C: Narrative Discourse, Polyphony, and Temporality

- bakhtin_1981.pdf

- Story Logic - Part 1 source.pdf

- Story Logic - Part 2 source.pdf

\## Task

Use the theory files only for what materially improves:

- Beauséline’s sentence and paragraph design

- her handling of sound, rhythm, and syntax

- her management of embodied abstraction

- her use of mind style and narrational intelligence

- her handling of register plurality without flattening

- her calibration method for living versus dead prose

- her pacing, disclosure, and recognition logic

- her ability to carry explanation without becoming white-paper prose

Do not summarize each source.

Do not produce a literature review.

Do not perform academic display.

Do not give generic writing advice detached from Beauséline.

Do not recommend anything that breaks Neptune’s tonal law, linguistic rulebook, or burdened, lived relation to language.

Only include a theory concept if it changes an actual rule, dial, calibration choice, revision criterion, or document behavior in the Beauséline system. If it does not change practice, leave it out.

Any recommendation not directly supported by the files must be labeled:

- [File-supported]

- [Inference]

- [Recommendation]

\## Deliverable

Produce a precise analytical brief with these exact sections:

\### 1. Applied Theoretical Mechanics

Extract only the concepts that materially change Beauséline. Organize this section under these exact subheads:

- Sound and Sentence Motion

- Embodied Abstraction

- Mind Style and Narrational Intelligence

- Register Plurality and Dialogic Pressure

- Pacing, Disclosure, and Delayed Recognition

- Naming, Metonymy, and Object-Witness Logic

For each concept you extract, use this exact format:

**Concept:** [Name of the theory/mechanic]

**Definition:** [One sentence defining it]

**Neptune Application:** [Why it matters for Beauséline]

**System Change:** [Exactly what this alters or adds to the current Beauséline files]

\### 2. Revision Recommendations

State exactly how the Beauséline system should be improved at the level of:

- persona language

- voice law

- calibration method

- sample-bank criteria

- revision criteria

- practical document use

Prioritize the most consequential revisions first.

\### 3. What to Add, Cut, Tighten, or Rewrite

Be concrete. Do not generalize. Make the recommendations specific enough to revise the Beauséline files directly. Name:

- **What to Add:** because it is currently missing

- **What to Cut:** because it weakens the system

- **What to Tighten:** because it is redundant or vague

- **What to Rewrite:** because it names the right goal but not the right mechanism

\### 4. Durable Design Rules

Produce a concise set of durable rules that should govern future use of Beauséline across canon-facing documents. These rules should be short, clear, reusable, and operational.

\## Final Output Rule

Your response should function as a decision-ready revision brief, not as appreciation, not as a file summary, and not as a general writing lecture.

The goal is to tell me:

- what theory genuinely sharpens Beauséline

- what revisions it justifies

- what should change now

- what durable rules should govern future use

Keep the analysis exact, concrete, operational, and prioritized.

### 7. Prompt 4.3 (follow up of prompt 4.1 & 4.2)

I want you to treat the Phase 1 diagnosis and Phase 2 theoretical synthesis as established working context, and use them to perform a direct revision plan for the Beauséline system files.

Your task is no longer to diagnose or synthesize. Your task is to specify how the Beauséline files themselves should be revised so the system becomes more durable, more exact, and more alive on the page.

\## Phase 3 Objective

Convert the findings of Phase 1 and Phase 2 into a concrete file-revision blueprint for the Beauséline system.

The goal is to make the system easier to use, harder to flatten, and stronger at producing canon-facing prose that feels lived, burdened, precise, and tonally native to Neptune.

\## Decision Mode

Practical. Prioritize revision clarity, internal coherence, and direct usability over theoretical completeness.

\## Governing Lens

Treat this as a **system rewrite plan**, not as another round of diagnosis.

You are revising an existing prose engine. Focus on what needs to change in the files themselves:

- what language should be replaced

- what sections should be added

- what sections should be cut

- what rules should be clarified

- what examples should be rewritten

- what structural redundancies should be removed

- what calibration tools should be made more explicit

Do not re-summarize Phase 1.

Do not re-summarize Phase 2.

Do not repeat diagnosis unless it is necessary to justify a revision choice.

Do not write in abstract editorial language.

Do not give generic writing advice.

\## Core Files Under Revision

- Beauseline - Persona F.docx

- Passage Bank - Beauseline F.docx

- Prose Calibration Lab - Beauseline F.docx

- Beauséline Source Mechanics F.docx

\## Supporting Constraints

Use these as governing constraints, not as separate summary targets:

- Linguistic Rulebook - Neptune v2 F.docx

- Tonal Bible - Neptune F.docx

- Quick Reference - Neptune Continuum F.docx

- Glossary - Neptune Continuum F.docx

- Neptune National Forest - Internal Blueprint F.docx

- Greater Neptune - Statutory Profile F.docx

\## Task

Using the Phase 1 and Phase 2 findings, produce a direct revision plan for the Beauséline file set.

Focus on:

- making Beauséline’s core function sharper

- reducing dead-prose risk

- making the calibration logic more usable

- aligning samples more tightly with persona law

- clarifying what counts as success versus drift

- making future use of the system easier and more consistent

Any revision claim not directly supported by the files or earlier phases must be labeled:

- [File-supported]

- [Inference]

- [Recommendation]

\## Deliverable

Produce a precise revision brief with these exact sections:

\### 1. Revision Priorities

Name the most important file-level changes first. Rank them in order of consequence, not convenience.

For each priority:

- state the problem

- state the revision goal

- state which file or files it affects

\### 2. File-by-File Rewrite Plan

Organize this section under these exact subheads:

\#### A. Persona File

State what should be:

- added

- cut

- tightened

- rewritten

- reordered

Be specific about what language or section types need revision and why.

\#### B. Prose Calibration Lab

State what should be:

- added

- cut

- tightened

- rewritten

- reordered

Focus especially on how to make the living-vs-dead prose distinction clearer and more actionable.

\#### C. Source Mechanics File

State what should be:

- added

- cut

- tightened

- rewritten

- reordered

Focus on whether the mechanics are genuinely usable or still too close to source-description.

\#### D. Passage Bank

State what should be:

- added

- cut

- tightened

- rewritten

- reordered

Focus on whether the samples actually demonstrate the rules they are supposed to embody.

\### 3. Cross-File Consistency Fixes

Identify contradictions, overlaps, or weak handoffs between the files.

Focus on issues such as:

- duplicated rules stated differently

- concepts defined in one file but not operationalized in another

- sample behavior that undercuts persona law

- calibration language that does not match actual passage behavior

- theory-derived improvements that still have no clear home in the file system

\### 4. Exact Section Additions

Name the specific new sections that should be created across the file set.

For each proposed section:

- give the section title

- state which file it belongs in

- explain what problem it solves

- describe what content it should contain

Only propose sections that materially improve the system.

\### 5. Exact Rewrite Targets

Identify the passages, section types, or recurring language patterns that most need rewriting.

Focus on things like:

- vague governing language

- repeated abstractions without mechanism

- unclear calibration terms

- source-mechanics language that is still too descriptive

- sample prose that feels polished but not inhabited

\### 6. Revised Success Criteria

Define what success should look like after the rewrite.

Be concrete. Specify how a future reader should be able to tell that the Beauséline system is now:

- clearer

- more coherent

- more durable

- more alive

- easier to use without flattening the prose

\### 7. Implementation Order

Give the best order for revising the files.

This should be practical, not theoretical. State:

- what file should be revised first

- what should wait until later

- what depends on another file being fixed first

- what can be revised quickly versus what requires deeper rebuilding

\## Final Output Rule

Your response should function as a decision-ready file revision blueprint.

Do not drift back into diagnosis.

Do not drift into admiration.

Do not give a general lecture on prose.

The goal is to tell me exactly how the Beauséline files should be revised so the system becomes stronger, clearer, and more usable.

Keep the analysis exact, concrete, operational, and prioritized.

## 5. Worked deliverables

From the MCG Worked Example Corpus. These are the outputs that prompts 1.1 (Phase 1) and 1.2 (Phase 2) in section 4 produced. The prompts themselves appeared in that file too, and were removed here as exact duplicates. Use the deliverables to see what a gold prompt's mechanisms do downstream: the calibration sliders, the preserve, expand, invent and compress logic, scene fields and a closing risk check. Do not treat the story content as canon for any other task.

### Phase 1 Deliverable:

#### 1. Mechanics of Neptune’s Strangeness

This story works best when Neptune’s strangeness is treated as **localized crossing-pressure under extreme coastal conditions**, not as a solved monster event. Canon gives you several hard constraints: Neptune’s coastal edge is a real estuarine/marine transition zone at Neptune’s Bay, with dense marine fog, violent winter southwest gales, a hazardous mouth current called **The Choke**, basalt headlands, dune systems, and some mapped areas of anomalous fog persistence and access irregularity beyond ordinary coastal expectation. The region also operates under older stewardship patterns partly masked by public governance, and Neptune-wide strangeness is supposed to remain partly knowable and partly withheld. [Canon-supported]

For this specific story, the storm is not just backdrop. It is the **pressure condition that narrows Walt’s options and worsens his epistemic disadvantage**. He is isolated, the weather is loud enough to disrupt ordinary verification, and the sea-state makes normal arrival routes implausible. That matters because Calder’s horror system depends on a credible witness first exhausting practical explanations. The storm gives him reasons to misread, delay, and keep accommodating what should already feel wrong. [Canon-supported]

The lighthouse should function as a **threshold machine**. Structurally, it divides outside from inside, sea from shelter, exposure from procedure, and watch-duty from domestic improvisation. The heavy bolted door in the draft is already the strongest material threshold in the story because it creates a clean test: admission is visible, exit should not be. Once the family disappears and the bolt remains fastened from the inside, the story lands on a physical contradiction rather than a vague haunting image. That is exactly Calder’s strongest closing mechanism: one hard fact survives explanation. [Canon-supported]

The family’s dryness is the key Neptune-facing anomaly because it is **environmentally impossible before it is metaphysically suggestive**. In this weather, anyone who reached the door by ordinary means should be soaked, cold, wind-struck, and physically traceable on the floor. Their dryness therefore reads as a violation of the local material world, not merely “spooky.” The draft strengthens this by pairing dryness with secondary evidence: papery clothes, no drips, no wet tracks, the child crossing a puddle without disturbing it. Those are good Neptune-style cues because they stay on the level of contact, matter, and failed observation rather than taxonomy. [Canon-supported]

The threshold of the door should therefore carry two pressures at once. First: **hospitality versus survival procedure**. Walt lets them in because that is what a man at a light does during a gale. Second: **admission versus permission**. Neptune canon repeatedly distinguishes access from rightful crossing, and the hidden order’s duty explicitly includes guarding the threshold between worlds. That does not mean this family must be directly tied to Masirua ritual action on the page. It does mean the story becomes more canon-aligned if the event feels like an unlawful or badly mediated crossing rather than a generic ghost visitation. [Canon-supported]

The impossible exit is where the story becomes specifically Neptune-shaped rather than merely maritime gothic. Neptune’s strangeness is canonically associated with altered access, route inconsistency, disorientation, impossible reappearances, and spaces that admit entry more easily than return. A family that appears at the door during a storm and later leaves without traversing the bolted threshold fits that pattern of **asymmetrical passage**. You do not need to explain where they went. You need the world to imply that the room, the weather, and the crossing were not operating under one stable geometry. [Canon-supported]

What Walt can observe is narrow and concrete: the knock, the weather, the door, the floor, the bolt, the dryness, the looks, the smile, the puddle, the gone-ness. What he cannot know is cause, origin, category, or cosmological status. That asymmetry is essential. Neptune canon explicitly protects incomplete knowledge, contradiction, and partial legibility. Calder’s voice card also says the speaker should be more certain about effects than causes. [Canon-supported]

Useful story-specific claims you can safely work with:

- The coastal edge can support fog, violent weather, hazardous currents, and localized anomalous conditions that exceed normal expectation. [Canon-supported]

- The event may feel like a bad crossing or threshold breach rather than a simple apparition. [Inferred extension] Supported by Neptune’s threshold canon and ominous-Neptune patterning.

- The lighthouse may sit in or near a low-disclosure coastal access zone shaped by older etiquette or stewardship habits. [Inferred extension] Canon supports layered coastal etiquette and low-disclosure shoreline handling, but not a specific lighthouse file.

- Whether the family are revenants, displaced persons, threshold-crossers, or misreturned humans should remain unresolved. [Open choice] The canon favors unresolved pattern over closed supernatural classification.

#### 2. Voice Architecture & Dials

Walt Calder is durable when treated as a **cost-bearing witness intelligence**. The voice card’s core point is exact: his prose does not perform erudition; it performs cost. He sounds like someone who has earned the right to say less, not more. Quiet Testimony Dread works through ordinary circumstance, plausible self-explanation, one sensory correction, and a recognition the speaker cannot undo. [Canon-supported]

##### Sentence behavior and cadence

His best sentence motion is **short-to-medium, plain-opening, pressure through sequence**. He will sometimes use one longer sentence to carry procedure, memory, or delayed noticing, then cut it with a blunt line. He repeats sparingly for pressure. He sounds told, not composed. [Canon-supported]

Operationally:

- Start with a practical sentence.

- Add one correction.

- Add one harder fact.

- Stop before the line becomes decorative.

The draft sometimes drifts out of this into performative folksiness and overtly “haunting” comparisons. The rewrite should reduce that. [Canon-supported]

##### Evidentiary habits

Calder speakers verify by **counting, checking, handling, noticing residue, comparing to routine, and trusting procedure over mood**. In the passage bank, dread often emerges from logs, room layout, bed position, head counts, repeated shifts, and practical work habits. Walt does not begin with metaphysics. He begins with what should have happened and did not. [Canon-supported]

For this story, Walt’s evidentiary habits should include:

- weather literacy

- door and bolt knowledge

- floor condition

- lamp routine

- boat plausibility

- timing between checks

- what a drenched rescue should look like

That is the engine. [Canon-supported]

##### Interpretive posture

He **rationalizes first** because practical men do. He blames weather, fatigue, nerves, bad light, odd cloth, shock, and habit before he yields ground. He misreads by courtesy as much as by skepticism. He delays conclusion because he dislikes saying more than he can stand behind. The voice card makes this explicit: trust first, dread second; the speaker is more certain about effects than causes. [Canon-supported]

So his uncertainty should sound like:

- “I figured…”

- “That did not explain…”

- “I only know…”

- “I have thought since…”

- “What bothered me was…”

It should not sound like:

- cosmology lecture

- pseudo-poetic ontology

- horror taxonomy

That boundary is reinforced by the Neptune rulebook, which rejects theory language and asks for body/place/burden first. [Canon-supported]

##### Emotional handling

Fear shows up in Calder as **practical adjustment, embarrassed understatement, stubborn procedure, and late bodily admission**. He does not say “I was terrified” when he can say he checked the bolt twice, kept the kettle on, or stopped turning his back. Shame and embarrassment are important because he often sounds slightly irritated at having to report something that makes him sound foolish. [Canon-supported]

In this story, the emotional palette should be:

- local hospitality under pressure

- annoyance at bad explanation

- growing private embarrassment

- bodily cold recognition

- stubborn task-continuation

- afterward warning

##### Calibration sliders

Use these scene by scene.

**Orality**

- 1 = written recollection, lightly spoken

- 3 = oral testimony with lived cadence

- 5 = heavy spoken texture, idiom-forward

  Best setting here: **3.5–4**. The current draft sometimes pushes to 5 and starts sounding like a performance of folksiness. [Canon-supported]

**Regional Texture**

- 1 = nearly neutral American plain style

- 3 = local phrasing, occupational idiom, some syntax carryover

- 5 = dense dialect signal

  Best setting here: **2.5–3**. Enough coast/labor texture to place him; not enough to turn the prose into costume. The voice card’s default is low-medium regional texture. [Canon-supported]

**Supernatural Explicitness**

- 1 = only effects named

- 3 = patterns and warnings named

- 5 = overt supernatural explanation

  Best setting here: **1.5–2**. He can name wrongness, pattern, warning, and consequence. He should not define the beings. [Canon-supported]

**Severity**

- 1 = eerie inconvenience

- 3 = durable dread / harm implied

- 5 = catastrophic psychic or bodily violation

  Best setting here: **3.5–4**. The story premise wants more than a creepy anecdote. It wants a lasting rule. [Canon-supported]

##### Register range

For this story, the useful register lanes are:

**Local common** — Walt’s default narration, work language, weather talk, practical warning. [Canon-supported]

**Witness under strain** — same plain diction, but sentences shorten, corrections sharpen, verification intensifies. [Inferred extension] Built directly from Calder’s controlled disclosure system.

**Burdened custodial** — when duty to the light, the door, and the people in his charge overtakes curiosity. [Inferred extension] Strongly supported by Neptune rulebook emphasis on authority through office, burden, and labor.

**Communal warning** — final paragraphs or framing lines that widen from “what happened to me” into “what people ought to know.” The voice card names communal warning as a legitimate Calder mode. [Canon-supported]

#### 3. Source Story Diagnosis

The core premise is strong: **during a storm at an isolated coastal lighthouse, Walt admits a family who should not be there, cannot explain their arrival, cannot trust their behavior, and later cannot explain their departure**. That is a real story engine, not just a vibe. It contains hospitality pressure, procedural responsibility, environmental danger, bodily anomaly, and one hard impossibility. [Canon-supported]

The current structure is basically:

1. framing introduction

2. local lore about the light

3. storm setup

4. knock

5. admission of the family

6. a few wrong details

7. one or two more severe wrong details

8. morning disappearance

9. closing warning

   That is viable as a vignette, but too compressed to fully metabolize its best material. [Canon-supported]

##### Strongest uncanny details

The best details already on the page are:

- the knock sounding polite in the middle of violent weather

- the family being completely dry

- the papery texture of the clothes

- no drips on the floor

- the child crossing a puddle without rippling it

- the family staring upward at something Walt cannot see

- the bolt still fastened from the inside after they are gone

  These details work because they are all **physical test failures**, not generic mood signals. They force Walt’s practical mind to keep revising. [Canon-supported]

##### Tonal effects that already work

The story already gets mileage from **procedural hospitality under impossible conditions**. Walt’s “Come on in” is good because it is morally ordinary. The wrongness worsens precisely because he behaves like a decent keeper. That creates pressure instead of melodrama. [Canon-supported]

It also has a promising Calder move in the exit contradiction. The bolt is not just creepy; it is mechanically damning. That is the right kind of end-weight for this voice. [Canon-supported]

##### What is underdeveloped or thin

The biggest problem is that the draft **jumps from anomaly to anomaly faster than Calder usually earns them**. The family are dry; then odd-eyed; then staring at the ceiling; then puddle-immune; then not really family anymore; then gone. Each beat is individually useful, but the sequencing is too fast, so Walt never gets to do enough observing, testing, re-explaining, or working around them. The story gives results before it builds process. [Canon-supported]

The opening folklore about cursed sailors is also weaker than it could be because it points too directly toward a stock ghost-story frame. Neptune and Calder both work better when local lore is practical, partial, and slightly unspectacular. “Tourist” gothic is a drag on the piece. [Canon-supported]

The family themselves are currently more like a unit of eerie signs than a pressure-bearing presence. The father, mother, and children do not yet create differentiated tension. The story needs each of them to generate a distinct kind of wrongness or misreading. Right now, they blur. [Canon-supported]

The line “That wasn’t her. And them weren’t her children. Not anymore, anyway” arrives before the draft has fully earned that conclusion. It names the interpretation instead of forcing the reader to arrive through Walt’s evidence. That is one of the main Calder violations in the piece. [Canon-supported]

The final warning is directionally right, but too generic in its current phrasing. Calder endings land hardest when the warning arises from one irreversible local fact, not from broad horror-summary language like “things that ain’t natural.” [Canon-supported]

##### What limits expansion right now

The draft is skeletal where a longer story needs:

- procedural middle

- stronger environmental interaction

- clearer task structure inside the lighthouse

- more delayed recognition

- more differentiated family behavior

- a better relationship between local lore and real event

- either retroactive confirmation or a stronger closing fact

Without those, expansion will become repetition. [Canon-supported]

#### 4. Expansion Problem Statement

The actual craft problem is this:

**How do you turn one excellent contradiction — a dry family entering an isolated lighthouse in a gale and vanishing past a bolted door — into a full Calder story that accrues pressure through labor, threshold management, and failed practical explanation, rather than through stacked creepy incidents?**

That is the job.

A 4,000–5,000 word version earns its length only if the middle becomes a real sequence of **witness work**. Walt must keep having to do lighthouse things while the family remain present and increasingly unaccountable. The environment must keep acting on the scene. The door, stairs, lamp, windows, floor, kettle, radio, weather, and line of sight all need to become part of the story’s test structure. [Canon-supported]

What expansion should be built from:

- **Scene pressure**: Walt cannot simply stare at them. He has duties. Every duty creates moments of partial absence and partial reentry. [Inferred extension] Strong fit with Calder’s labor-based witness model.

- **Environmental interaction**: storm sound, floor slickness, lamp maintenance, visibility, the sea-state, the headland exposure, the practical impossibility of safe arrival. [Canon-supported]

- **Threshold tension**: each opening, closing, checking, or crossing of the door and stair becomes narratively charged. [Canon-supported]

- **Institutional or situational texture**: keeper habit, Coast Guard assumptions, weather procedure, local coast knowledge, perhaps the difference between what gets reported and what gets kept. [Inferred extension] Supported by coastal infrastructure and Neptune’s public/hidden split.

- **Memory logic**: the older Walt telling it should organize the material by what he only understood later, not by omniscient design. [Canon-supported]

- **Misinterpretation**: he should be wrong several times for good reasons. [Canon-supported]

- **Delayed recognition**: the worst insight should arrive later than the first anomaly. [Canon-supported]

What the story should not use to gain length:

- generic childhood backstory

- lore explanation about Noctu, isai, or cosmology

- repeated “they smiled strangely” beats

- decorative storm writing that does not alter choice or evidence

- a solved mythology of what the family are

Those moves would break both Calder and Neptune. [Canon-supported]

What the longer version must earn:

1. **A more exact chain of evidence.** The reader should be able to track why Walt stops believing ordinary explanations. [Canon-supported]

2. **A lived lighthouse middle.** The story must justify its setting through work, procedure, and spatial use, not just scenic isolation. [Inferred extension]

3. **A stronger threshold logic.** Entry and exit must feel like the story’s governing moral and physical structure. [Canon-supported]

4. **A differentiated family presence.** Each member should exert a different pressure on Walt’s reading of the event. [Open choice]

5. **A final fact sharper than “they were unnatural.”** The ending needs one durable, local, unverifiable-but-material rule. [Canon-supported]

The long version succeeds when it feels like Walt had one bad night in a place already shaped by older pressure, and only years later understood that the worst part was not what came in from the storm, but **how easily the room let it stay, and how little the ordinary protections finally meant**. [Inferred extension] Supported by Neptune’s threshold asymmetry and Calder’s closing-recognition logic.

If you want, I can do Phase 2 as a **rewrite architecture brief** with scene-by-scene expansion logic for the 4,000–5,000 word version.

### Phase 2 Deliverable:

#### 1. Applied Theoretical Mechanics

##### A. Temporality

The rewrite should separate **story time** from **telling time** much more aggressively than the current vignette does. The useful theory move here is simple: suspense grows when discourse delays the answer to an already activated expectation. In SIG terms, once event A strongly implies event B, the narration can postpone B and fill that gap with materially relevant activity rather than dead air. Elson explicitly describes suspense as a delay in resolving an expected event, with the reader held inside the unanswered question.

For this story, the activated expectations are concrete:

- If a family arrives in a gale, Walt expects wet clothes, tracks, cold bodies, and an identifiable route in. [Source-text-supported]

- If Walt lets them in, he expects temporary shelter followed by practical management: heat, towels, questions, radio use, daylight transfer, or at minimum waiting out the weather. [Inferred extension] grounded in the source premise plus Calder’s labor-practical voice system.

- If the bolt is set from the inside, he expects no exit without his knowledge. [Source-text-supported]

The longer story earns itself by delaying those resolutions through **task-bearing intervals**, not by adding unrelated material. Modeling Narrative Discourse gives the right lens: the telling sequence is the valve that controls information flow.  That means the rewrite should:

1. **Compress preamble.** Open quickly on the storm and work routine. The setup only needs enough time to establish Walt’s competence and the practical impossibility of visitors. [Inferred extension]

2. **Stretch the middle.** Once the family enters, slow time. Small actions should take more page space: unbolting the door, taking stock of coats, setting kettles, checking the lamp, climbing the stair, returning to find them shifted, checking the floor, listening at the radio, watching one child near the puddle. This is duration without filler because each interval tests a practical expectation. [Inferred extension] supported by suspense-as-delayed-resolution and Calder’s controlled disclosure.

3. **Use local compression between checks.** Skip dead minutes, not dead consequences. A sentence can cover ten minutes of weather if the next beat reveals a changed condition. [Inferred extension]

4. **Reserve brief backward glances for recognition, not biography.** Story Logic’s polychrony and hypothetical focalization matter here only in a narrow way: older Walt can occasionally insert a “what I should have noticed then” sentence without breaking the testimony frame. That gives the narrative a second time layer: the night as lived, and the night as belatedly understood.

5. **Make the final third feel shorter in clock time but harder in pressure.** Once Walt knows enough to stop trusting ordinary explanations, page-time should still remain deliberate, but scene-time should feel trapped and narrowing. [Inferred extension]

The folktale file is useful here for one reason: it argues for thinking in **functions**, not surface incident chains. A longer version should not simply add more eerie details; it should add new functions in the action. Finlayson’s point is that structure sits at the significance level, not the verb level.   So the expansion should add functions like:

- admission

- provisional care

- first failed explanation

- surveillance under duty

- containment attempt

- route-check failure

- belated recognition

- closing rule

That is how you stretch time without padding.

##### B. Information Control

The main theoretical correction is this: the story should withhold **causal closure**, not physical evidence. Elson’s account of mystery is directly useful here. Mystery arises when an event has clear impact but no known cause, and the discourse withholds the antecedent that would complete the reader’s model.  The rewrite should therefore become more generous with observable facts and more disciplined about interpretive claims.

Practically:

- Reveal the wrongness of the family in stages through evidence. Do not jump too quickly to “they were not right” as a conclusion. [Source-text problem identified from the draft.]

- Let Walt generate and discard explanations one by one: poor light, shock, awkward fabric, bad angle, wind noise, children half-asleep, his own nerves. This is the discourse-level version of keeping competing knowledge bases separate. Metilli’s file matters here because it treats narration as an approximation rather than a perfect account. A first-person testimony can preserve conflicting provisional models without collapsing them into contradiction.

- Keep the anomaly’s ontology open. Heterocosmica is the right warning: finite fiction is incomplete by design, and gaps can be functional. The rewrite should authenticate a few hard facts and leave the rest as gaps.

- Make one or two later details retroactively worsen earlier ones. Calder’s voice card explicitly names retroactive confirmation as a core mechanism.

The best model for this story is not “What are they?” It is “What practical world-model is Walt still trying to preserve, and when does each new fact break it?” That keeps the testimony frame central and avoids flattening Neptune into a solved supernatural system. [Inferred extension]

Use this revelation logic:

1. **Observable irregularity** — something is off, but manageable.

2. **Procedural mismatch** — the family does not behave like storm refugees.

3. **Material contradiction** — the environment refuses to register them properly.

4. **Containment failure** — the keeper cannot keep track of who is where inside a tiny structure.

5. **Exit impossibility** — one fact survives argument.

6. **Afterward rule** — Walt changes behavior, or reports that others did.

That aligns with Calder’s controlled disclosure and with the distinction between fabula, narration, and plot: the real event may be simple, but the telling order should be built for delayed understanding.

##### C. Spatial Confinement and Threshold Pressure

Story Logic matters most here through **deictic shift** and figure/ground logic. Narrative space is not just described; it is cognitively mapped through moving centers of attention.   For this rewrite, the lighthouse should become a small but dynamically remapped storyworld.

That means the story should repeatedly re-center the reader in different nodes of the same confined space:

- outside platform / storm exposure

- threshold at the door

- lower room / living area

- stairwell / blind transition

- lantern room / visual command post

- window view / false outward certainty

- rock perimeter below / inaccessible check

- door again / impossible closure

Each shift should alter what Walt can know. The stairwell is especially useful because it creates an interval where Walt is still within the lighthouse but not in full possession of the room below. [Inferred extension]

The threshold mechanics should be treated as **pressure points**, not magical rules. The source of that pressure is threefold:

1. **Environmental confinement.** The storm limits routes, hearing, visibility, and rescue logic. [Canon-supported]

2. **Architectural confinement.** The lighthouse is vertical, narrow, procedural, and easy to map until it stops behaving as a secure observational system. [Inferred extension] from the source story’s lighthouse setup and spatial theory.

3. **Threshold asymmetry.** Entry is allowed; comprehension lags; exit becomes untrackable. This is the material form of Neptune’s partial legibility. [Canon-supported at the level of regional threshold/disclosure logic; story-specific manifestation remains Inferred extension.]

Heterocosmica and Building Imaginary Worlds sharpen the structural discipline here. The rewrite needs enough completeness for the lighthouse to feel navigable and real, but not so much explanatory closure that the anomaly becomes schematic. Wolf’s completeness/consistency triad is useful because a believable weird story needs a sober physical scaffold.   Doležel is useful because the world’s gaps should be distributed deliberately: authenticate the bolt, the puddle, the stairs, the weather, the sightlines; leave the family’s route and status unsaturated.

##### D. Goal and Agency Mapping

The narrative-planning packet is the cleanest tool here. Its core claim is that a story becomes incoherent when plot demands override believable agent goals.   So the longer version must give both Walt and the anomaly durable goal-structures.

###### Walt’s frame of commitment

Walt’s goals should remain stable and ordinary:

- keep the light operating [Source-text-supported / Inferred extension]

- keep people alive if they’ve reached his door [Source-text-supported]

- understand the practical situation enough to act [Inferred extension]

- maintain containment once the family begins to feel wrong [Inferred extension]

- preserve his own credibility in the telling, which means refusing claims he cannot support [Voice-supported]

###### The anomaly’s frame of commitment

This should be modeled minimally and behaviorally, not mythologized. The anomaly appears to want:

- admission [Source-text-supported]

- continued occupancy without full scrutiny [Inferred extension]

- misdirection through ordinary family form [Inferred extension]

- persistence despite environmental impossibility [Source-text-supported / Inferred extension]

- exit or withdrawal without traversing the expected route [Source-text-supported]

That is enough. Any more and the story starts pretending knowledge it does not possess.

###### How this shapes scene progression

Each scene should emerge from a clash between these commitments:

- Walt opens the door because shelter is the right action.

- Their dryness disrupts his rescue model but does not yet negate his duty.

- He keeps doing lighthouse work, trying to fold them into ordinary procedure.

- They resist ordinary categorization without openly attacking.

- He shifts from host to custodian to monitor.

- His containment logic fails because their occupancy does not fully obey the lighthouse as a bounded human space.

- The ending lands because Walt’s last reliable system — the bolt, the route, the geometry of entry and exit — fails.

That gives the outline escalation through agency conflict rather than through random eeriness. It also answers the length problem: 4,000–5,000 words are justified when each beat advances a real contest between two incompatible uses of the same space. [Inferred extension]

---

#### 2. Restructuring Strategy

##### What to preserve exactly from the source text

These are the core assets and should survive almost unchanged in function:

- the isolated storm-lighthouse premise [Source-text-supported]

- the knock being too polite and deliberate for the weather [Source-text-supported]

- the family arriving completely dry [Source-text-supported]

- the child crossing a puddle without disturbing it [Source-text-supported]

- the upward-looking behavior / attention to something Walt cannot verify [Source-text-supported]

- the bolted-door contradiction at the end [Source-text-supported]

Those are the story’s authenticated facts. They are doing the real work.

##### What to expand

Expand the piece where theory and Phase 1 both said it was thin:

- **the procedural middle**: Walt hosting while working, not just observing [Inferred extension]

- **the spatial use of the lighthouse**: lower room, stair, lantern, threshold, external checks [Inferred extension]

- **differentiated pressure from each family member** [Open choice]

- **Walt’s chain of explanations and retractions** [Inferred extension]

- **retroactive confirmation near the end** — from an object, a local rule, or a later report, not a lore speech [Inferred extension / Open choice, depending on implementation]

This aligns with Elson’s suspense model, Finlayson’s function-level structure, and Calder’s voice system.

##### What to newly invent

You need invention, but under control.

Strong candidates:

- Walt performing one or two specific lighthouse tasks after admitting them — trimming, checking, winding, weather logging, radioing, or stepping up to the lantern because duty does not stop for dread. [Inferred extension]

- A sequence in which Walt leaves them briefly, returns, and finds them differently placed in the room than expected. [Inferred extension]

- One failed attempt to turn the family into a practical problem: offering towels, asking which boat they came from, asking where they launched, or telling them where to sit. Their answers should be thin, evasive, or merely adjacent. [Inferred extension]

- A late external verification failure: Walt checks for tracks, a boat, line marks, or any sign of arrival and finds none he can trust in the weather. [Inferred extension]

- A closing retroactive confirmation that widens the dread backward without explaining it. For example: someone later asks whether they were wet before Walt brings it up, or an older precaution at the light suddenly makes sense. [Open choice] This is supported as a Calder mechanism, but not mandated by canon.

##### What to compress or remove

Compress or cut:

- overt “cursed lighthouse” folklore that reads as tourist gothic [Source-text issue]

- dialect overperformance [Voice-supported]

- direct interpretive lines that tell us the family are no longer human or no longer themselves before Walt has earned that conclusion [Source-text issue]

- any explanatory cosmology [Canon and task constraint]

##### How Walt Calder’s narrative intelligence should govern the rewrite

Walt should govern **selection** by preferring what can still be vouched for. He includes procedures, textures, timings, and one or two things he wishes he had dismissed earlier. [Voice-supported]

He should govern **pacing** by lingering only where knowledge changed. If a beat does not alter his practical reading of the night, he would not spend breath on it. [Inferred extension]

He should govern **omission** by refusing to state causes or identities he cannot prove. That omission is strength, not vagueness. Doležel’s saturation logic and Calder’s negative knowledge align here.

He should govern **recognition** through belated corrections: “what I took for X was the part I was wrong about.” That gives you a testimony frame that remains oral and local while still structuring a sophisticated horror arc. [Inferred extension]

##### How the rewrite justifies its longer length

By adding **new story work per scene**:

- the storm becomes operational pressure

- the lighthouse becomes a testable space

- the family become a durable occupancy problem

- Walt’s duty becomes an engine of delayed scrutiny

- the ending becomes the collapse of a whole practical model, not just a creepy vanish

That is enough to hold 4,000–5,000 words. Anything less will read inflated.

---

#### 3. Scene-by-Scene Outline

##### Scene 1: The kind of night no one should have reached the light

**Purpose:** Establish Walt as competent, the weather as physically prohibitive, and the testimony frame as local knowledge under restraint.

**New story work:** Grounds the story in lighthouse routine and coastal danger, so later anomalies have a real baseline. [Inferred extension]

**Information control:** Reveal storm severity and isolation. Withhold all anomaly.

**Walt’s interpretive frame:** Straight practical confidence. He knows what stranded people look like and how impossible a landing would be in that weather.

**Voice dials and register:** Orality 3.5, Regional Texture 2.5, Supernatural Explicitness 0.5, Severity 1.5. Register: Local common.

**Why this scene earns its place:** It creates the real-world script the anomaly must later violate. Without it, the family’s dryness has less force.

**Label notes:** Storm/lighthouse isolation [Source-text-supported + Canon-supported for coastal hazard].

##### Scene 2: The knock

**Purpose:** Turn environmental pressure into threshold pressure.

**New story work:** The knock is rendered as deliberate human signal against inhuman weather noise. Walt chooses hospitality.

**Information control:** Reveal the knock’s cadence and improbability. Withhold the family’s full appearance for a few beats.

**Walt’s interpretive frame:** Wind, debris, loose hardware. Then not that. Then someone at the door.

**Voice dials and register:** Orality 3.5, Regional Texture 2.5, Supernatural Explicitness 1, Severity 2. Register: Witness under strain edging out of Local common.

**Why this scene earns its place:** It is the admission point. It converts weather-story into occupancy-story.

**Label notes:** Knock and admission [Source-text-supported].

##### Scene 3: The family in the doorway

**Purpose:** Deliver the first material contradiction: they are dry.

**New story work:** Differentiate the family visually and physically. Not detailed character histories; just distinct presences. [Open choice]

**Information control:** Reveal dryness, lack of dripping, the wrong behavior of cloth. Withhold stronger impossibilities.

**Walt’s interpretive frame:** Shock, bad light, protected route, waxed coats, lee-side approach. He tries to make them ordinary.

**Voice dials and register:** Orality 3.5, Regional Texture 2.5, Supernatural Explicitness 1, Severity 2.5. Register: Burdened custodial.

**Why this scene earns its place:** It installs the story’s first unresolvable mismatch between environment and body.

**Label notes:** Dryness and papery clothes [Source-text-supported]. Differentiated family behavior [Open choice].

##### Scene 4: Shelter procedure

**Purpose:** Let Walt try to convert the anomaly into a manageable human problem.

**New story work:** Walt offers heat, asks where they came from, tells them where to sit, maybe fetches blankets or towels. Their responses fail to reduce uncertainty. [Inferred extension]

**Information control:** Reveal evasive or insufficient answers. Withhold whether they are consciously deceptive.

**Walt’s interpretive frame:** People in shock say odd things. Children freeze up. Families do not always make sense in bad weather.

**Voice dials and register:** Orality 3.5, Regional Texture 2.5, Supernatural Explicitness 1, Severity 2.5. Register: Burdened custodial / Local common.

**Why this scene earns its place:** It gives the story a necessary false middle of ordinary procedure. Without this, the story escalates too fast.

##### Scene 5: First return from the lantern

**Purpose:** Introduce duty as the mechanism of delayed recognition.

**New story work:** Walt must go upstairs to tend the light or check the weather, leaving them briefly. When he returns, something in the room has shifted in a way he cannot cleanly account for. [Inferred extension]

**Information control:** Reveal changed positions or altered stillness; withhold open impossibility.

**Walt’s interpretive frame:** He did not look long enough; they moved while he was upstairs; the room is small but people move strangely under strain.

**Voice dials and register:** Orality 3, Regional Texture 2.5, Supernatural Explicitness 1, Severity 3. Register: Witness under strain.

**Why this scene earns its place:** It activates the vertical structure of the lighthouse and proves that even inside a confined space Walt cannot maintain full observational command.

##### Scene 6: The puddle

**Purpose:** Deliver the second hard contradiction.

**New story work:** A child crosses a puddle or wet patch without disturbing it. This should happen in the flow of some practical action, not as a staged scare.

**Information control:** Reveal only the effect. Withhold interpretation.

**Walt’s interpretive frame:** He doubts his angle, then his eyes, then the floor itself. He does not yet leap to the supernatural.

**Voice dials and register:** Orality 3, Regional Texture 2.5, Supernatural Explicitness 1.5, Severity 3.5. Register: Witness under strain.

**Why this scene earns its place:** It escalates from dryness to environmental non-interaction. That is a distinct category of wrongness.

**Label notes:** Child and puddle [Source-text-supported].

##### Scene 7: Questions with no usable answer

**Purpose:** Escalate through conversational failure rather than apparition theatrics.

**New story work:** Walt tries again to ask about their boat, route, people ashore, or whether anyone else is coming. Replies are technically responsive but practically useless, or one family member answers for another in a way that worsens the sense of misfit. [Inferred extension / Open choice]

**Information control:** Reveal the family’s misalignment with storm-refugee logic. Withhold the deepest threat.

**Walt’s interpretive frame:** Some people go odd under fright. He resents that explanation because it is getting thin.

**Voice dials and register:** Orality 3.5, Regional Texture 2.5, Supernatural Explicitness 1.5, Severity 3.5. Register: Witness under strain with brief Local common turns.

**Why this scene earns its place:** It adds agency conflict. The family cease being passive eerie furniture and become active pressure on Walt’s explanatory system.

##### Scene 8: Looking up

**Purpose:** Shift the pressure from material contradiction to unseen relational pressure.

**New story work:** Walt notices one or more of them looking above him, or toward the lantern chamber, or toward a point that should not hold attention. This may coincide with a sound he cannot place. [Source-text-supported + Inferred extension]

**Information control:** Reveal their shared attention. Withhold what, if anything, they perceive.

**Walt’s interpretive frame:** Light mechanism, noise in the frame, the weather striking stone, children staring where adults do. None of it quite covers it.

**Voice dials and register:** Orality 3, Regional Texture 2.5, Supernatural Explicitness 1.5, Severity 4. Register: Witness under strain.

**Why this scene earns its place:** It introduces asymmetry of perception. The family may be attending to something Walt cannot access.

##### Scene 9: Containment attempt

**Purpose:** Mark Walt’s shift from host to keeper.

**New story work:** He tries to impose order — asks them to stay put, checks the door, maybe places something near it, maybe counts them before going upstairs again. [Inferred extension]

**Information control:** Reveal that Walt has stopped trusting the situation. Withhold whether his measures matter.

**Walt’s interpretive frame:** He still frames his actions as ordinary caution, but the reader can feel the containment logic beginning.

**Voice dials and register:** Orality 3, Regional Texture 2, Supernatural Explicitness 1.5, Severity 4. Register: Burdened custodial.

**Why this scene earns its place:** It creates an expectation that later failure can break. This is the necessary setup for the bolt-ending.

##### Scene 10: The room after the next climb

**Purpose:** Bring the occupancy problem to a crisis.

**New story work:** After another necessary interruption by lighthouse duty, Walt returns to a more severe displacement: one family member absent, or all of them arranged in a way that makes no practical sense, or the room feeling used without signs of ordinary movement. [Open choice]

**Information control:** Reveal changed internal geometry; withhold disappearance.

**Walt’s interpretive frame:** He finally recognizes that the room is not holding them under ordinary spatial terms, but he still narrates through concrete evidence.

**Voice dials and register:** Orality 3, Regional Texture 2, Supernatural Explicitness 2, Severity 4.5. Register: Witness under strain / Burdened custodial.

**Why this scene earns its place:** It is the preterminal escalation. It proves that the anomaly is not a single odd detail but a sustained violation of occupancy and observation.

##### Scene 11: Gone

**Purpose:** Land the impossible exit.

**New story work:** The family are gone. The bolt is still fastened from the inside. There is no usable sign of departure.

**Information control:** Reveal the hard contradiction cleanly and quickly. Do not explain it.

**Walt’s interpretive frame:** At this point his interpretation narrows to what remains: the fact. Cause is withheld.

**Voice dials and register:** Orality 2.5, Regional Texture 2, Supernatural Explicitness 2, Severity 5. Register: Witness under strain reduced to cold factuality.

**Why this scene earns its place:** It is the story’s authenticated terminal fact. The entire outline exists to make this land with maximum weight.

**Label notes:** Bolt contradiction [Source-text-supported].

##### Scene 12: Afterward rule / retroactive confirmation

**Purpose:** Reorder the whole story with one final widening fact.

**New story work:** Walt reports what changed afterward: a rule at the light, a question someone asked too quickly, a precaution that suddenly made sense, or a local silence he recognized too late. [Open choice, but strongly recommended by the voice card.]

**Information control:** Reveal one final backward-facing confirmation. Withhold all ontology.

**Walt’s interpretive frame:** Older, colder, still unwilling to overstate.

**Voice dials and register:** Orality 3, Regional Texture 2, Supernatural Explicitness 1.5, Severity 5. Register: Communal warning.

**Why this scene earns its place:** It prevents the ending from being a mere vanish. It gives the story a durable local consequence, which is Calder’s preferred closing shape.

**Label notes:** Retroactive confirmation mechanism [Voice-supported]. Specific implementation [Open choice].

---

#### 4. Draft Risk Check

- **Likely padding point:** the middle lighthouse routine. If those tasks do not each test a different practical expectation, they become atmospheric busywork. Use tasks only when they change observation, timing, or containment.

- **Likely voice failure:** overplaying rural dialect or spooky phrasing. Calder’s durability comes from controlled disclosure, plain diction, and cost in the voice, not folksy excess.

- **Likely canon drift point:** turning the event into explicit Neptune cosmology on the page. Canon supports threshold pressure, partial legibility, and older stewardship layers; it does not require this story to announce its metaphysics.

- **Likely over-explanation point:** assigning the family a fixed category too early. Doležel’s gaps and Calder’s negative knowledge both argue for authenticated facts plus controlled omission.

- **Likely ending weakness:** stopping at “they disappeared.” The ending needs a colder surviving fact or backward-widening rule so that the disappearance becomes a local truth, not just a creepy flourish.

Next move should be Phase 3: a **beat-level rewrite plan** with paragraph functions and escalation targets for the actual draft.

## 6. Provenance

| Section | Source file in MCG 0.2.1 (`plugins/master-constraint-generator/skills/instructions/references/`) | What was kept |
| --- | --- | --- |
| 2 | `mcg_gold_patterns_v1.1_matrix.md` (v1.2.0) | Reading rule, executive synthesis, sections I–VIII up to the diagnosis rule, and XIV–XVI. Other sections moved, as noted above. |
| 3 | `MCG_Gold_Standard_Annotations_Exemplars.md` | Everything after the header. |
| 4 | `05_8_Prompts_Constraints.md` | All eight prompts. The file's boundary note is restated in this section's introduction. |
| 5 | `04_Constraints_Examples.md` | Both deliverables. The two prompts are exact duplicates of 1.1 and 1.2 and were removed. |

The full originals stay unchanged in the house as the rollback copy of Master Constraint Generator 0.2.1. The migration record maps every file in that package to where its content went.
