# MCG Gold Standard Pattern Matrix v1.2

**Status:** Production Artifact  
**Updated:** 2026-05-08  
**Version:** 1.2.0 — CEH Optional Module Expansion  
**Primary evidence:** `05_8_Prompts_Constraints.md`  
**Interpretive support:** `MCG_Gold_Standard_Annotations_Exemplars.md`  
**CEH synthesis support:** `Constraint_Engineering_Handbook.md`


## Scope

This MCG-native artifact extracts reusable gold-standard patterns across the 8-prompt corpus. It supports Master Constraint Generator by defining preservation standards, add-only-if-missing rules, and damage signatures for prompt upgrades. It treats the raw prompt set as primary evidence and the annotations as interpretive support, not as fixed conclusions. The goal is to identify the mechanisms worth preserving, the additions worth making only when absent, and the restraint rules required to keep MCG from “improving” already-strong prompts into weaker ones. [Source A][Source B]

## Reading Rule

The prompts in this corpus are not mainly rescue targets. They are baseline-quality evidence. Their primary use is to define what high-performing prompt architecture looks like when it is already working. The matrix therefore asks three questions of every repeated move:

1. Is this move universal across strong prompts, or only necessary for certain task types? [Source A][Source B]
2. Should Master Constraint Generator preserve it whenever present, or add it only when missing? [Source A][Source B]
3. What kinds of “improvement” would actually damage it? [Source B]

The CEH synthesis layer adds a fourth question for modules not fully represented in the original MCG corpus:

4. Which optional CEH-only modules should MCG recognize, add conditionally, and refuse when they would overbuild the task? [Source C]

---

## Executive Synthesis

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

## I. Gold-Standard Mechanism Matrix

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

## II. Recurring Strengths Across the Corpus

### A. The strongest prompts begin by changing the model’s reading posture.
The corpus repeatedly shows that strength starts before the deliverable. The opening frame tells the model what kind of thinking this task requires. “Governing Lens” is not flavor text. In the best cases, it changes what counts as relevant evidence, what counts as drift, and what kind of output would fail. That is why 1.1, 4.1, and 4.3 read as more controlled than prompts that are merely well-specified. [Source A][Source B]

### B. The strongest prompts name the bad answer before the model can reach for it.
Negative constraints in this corpus do not say “be nuanced” or “avoid genericity.” They name the actual failure mode for the exact task: lore summary, praise, academic display, closed-system flattening, consultant-speak, decorative atmosphere, role-model imitation, admiration drift. This is a major gold-standard trait. The prohibitions are diagnostic, not ornamental. [Source A][Source B]

### C. The strongest prompts force structure that does real work.
The corpus does not rely on broad deliverable requests. It enumerates sections whose functions are distinct. When the prompt is strong, section order also matters. Earlier sections establish criteria that later sections depend on. This is especially visible in 1.1, 3.1, and 4.3. [Source A][Source B]

### D. The strongest prompts treat evidence as governed, not ambient.
Files are not merely “reference material.” They are assigned authority, role, or scope. Where evidence is likely to blur, the stronger prompts add labeling systems, authority hierarchies, or source-role tags. [Source A][Source B]

### E. The strongest prompts close into use.
They do not end at “analysis complete.” They produce a calibration system, implementation order, build sequence, next action, or another handoff structure. The output is therefore not just intelligent; it is continuable. [Source A][Source B]

---

## III. High-Value Structural Moves

### 1. Reframing move: from subject to governing mechanism
A repeated gold-standard move is to redefine the subject as a system:
- Walt is not merely a narrator; he is governing narrative intelligence. [Source A][Source B]
- Beauséline is not merely a voice; she is a durable prose mechanism. [Source A][Source B]
- Sonoma strategy files are not background material; they are governing strategic intelligence. [Source A][Source B]

**Decision rule:** when a task risks being treated superficially, the prompt strengthens by redefining the subject in terms of the mechanism it governs. [Source A][Source B]

### 2. Transformative grouping move: file lists become role maps
The strongest prompts do not just list documents; they install a usage map. Theory is grouped by function. Core files are separated from supporting constraints. Strategy files are distinguished from evidence files. [Source A][Source B]

**Decision rule:** when more than one file group exists, ask what job each group performs, not just what category it belongs to. [Source A][Source B]

### 3. Output-contract move: deliverables are enumerated at the level of work, not theme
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

### 4. Operationalization move: abstract criteria become usable dials or frameworks
The corpus repeatedly strengthens itself when it turns taste into operations:
- sliders,
- scales,
- state distinctions,
- five-verb rewrite grammar,
- field requirements,
- phase-type enumerations. [Source A][Source B]

**Decision rule:** operationalize when a later phase, another model, or the same user will need to reuse the diagnosis. [Source A][Source B]

### 5. Closure move: finish with sequence, not sentiment
The strongest endings do not close the document emotionally; they advance the system materially. [Source A][Source B]

**Decision rule:** if the task creates a sequence, the prompt should ask for the next sequence step explicitly. [Source A][Source B]

---

## IV. Anti-Generic Control Matrix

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

### Decision rule
A gold-standard prompt does not merely say “be specific.” It maps the bad defaults the model is most likely to produce *for this task* and blocks those defaults by name. [Source A][Source B]

---

## V. Evidence-Handling Rules Extracted from the Corpus

### A. Primary evidence must be named as such.
The raw corpus consistently treats files as governing evidence, not ambiance. The annotations explicitly call this out as a repeated strength. [Source A][Source B]

### B. Inference should be labeled when the task extends beyond literal support.
Where the task requires synthesis, theory application, or design extension, the stronger prompts install label systems:
- [Canon-supported] / [Inferred extension] / [Open choice]
- [File-supported] / [Inference] / [Recommendation]
- [Source-grounded] / [Adapted pattern] / [Research target] / [Inferred design] / [Open choice] [Source A][Source B]

### C. Source role and source authority are separate questions.
The corpus’s most sophisticated evidence prompt, 3.1, distinguishes:
1. what kind of claim is being made,
2. what kind of source is speaking,
3. which source wins when they disagree. [Source A][Source B]

### D. Strong prompts refuse evidence laundering.
The corpus repeatedly blocks contamination from adjacent defaults:
- do not invent canon under the cover of theory,
- do not import generic horror logic,
- do not turn clips into generic trans-issue proof,
- do not smooth conflicts. [Source A][Source B]

### Evidence rule hierarchy
1. **Preserve explicit source authority when present.** [Source A][Source B]
2. **Preserve explicit claim-status labels when present.** [Source A][Source B]
3. **Add claim-status labels when inference is structurally unavoidable and no labeling exists.** [Source A][Source B]
4. **Do not add authority hierarchy unless the corpus actually contains conflicting or unevenly authoritative sources.** [Source A][Source B]

---

## VI. Phase Logic Patterns

### A. Strong phased prompts change the job between phases.
The multi-phase prompts do not simply continue. They narrow or retype the task:
- Phase 1 diagnoses.
- Phase 2 translates theory into practice.
- Phase 3 executes revision planning rather than returning to diagnosis. [Source A][Source B]

### B. The stronger the phase chain, the stronger the anti-regression language.
4.3 is the clearest example:
- do not re-summarize Phase 1,
- do not re-summarize Phase 2,
- do not drift back into diagnosis,
- do not drift into admiration. [Source A][Source B]

### C. Strong phase chains preserve vocabulary across phases.
This is one of the most useful gold-standard patterns:
- 4.2’s Add/Cut/Tighten/Rewrite language becomes 4.3’s file-level revision grammar,
- 1.1’s voice-slider logic becomes 1.2’s pacing/escalation rules,
- 3.1 turns phase logic itself into part of the build architecture. [Source A][Source B]

### D. Strong phase chains do not re-earn earlier conclusions.
Earlier phases generate working context; later phases use it. [Source A][Source B]

### Phase decision rules
- If the prompt is part of a sequence, require the new phase to state what it is **no longer doing**. [Source A][Source B]
- If later phases depend on earlier findings, prohibit re-summary unless needed to justify a revision choice. [Source A][Source B]
- Carry forward the operative vocabulary and scale systems where possible. [Source A][Source B]

---

## VII. Universal Moves vs Task-Specific Moves vs Optional Additions

### A. Universal moves
These appear often enough, and do enough work, that Master Constraint Generator should recognize them as baseline gold-standard features:

1. Single governed task framing. [Source A][Source B]
2. Governing Lens used as a real reframe. [Source A][Source B]
3. Exact output sections. [Source A][Source B]
4. Negative constraints naming actual failure modes. [Source A][Source B]
5. Files treated as primary evidence. [Source A][Source B]
6. Refusal of summary as the default output mode. [Source A][Source B]
7. Strong section-to-section progression rather than heading accumulation. [Source A][Source B]

### B. Task-specific moves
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

### C. Optional additions
These strengthen prompts when the task environment invites certain bad defaults, but they are not mandatory everywhere:

1. Meta-constraints on the model’s own register. [Source A][Source B]
2. Closing with sequence. [Source A][Source B]
3. Immediate next action. [Source A][Source B]
4. Quality gate or risk check closure. [Source A][Source B]
5. Explicit preserve / expand / invent / compress logic. [Source A][Source B]

---

## VIII. What Makes a Prompt “Already Strong”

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

### Strong-prompt diagnosis rule
If a prompt already contains a real governing reframe, exact section contract, named failure modes, evidence discipline, and a clear downstream use case, Master Constraint Generator should assume the burden of proof is on change, not on preservation. [Source A][Source B]

### Recognition Threshold Ladder

Use this ladder before any rewrite decision.

| Threshold | Description | Trigger Pattern | MCG Action |
|---|---|---|---|
| **Leave As-Is** | The prompt is already gold-standard or near-gold-standard and any further “improvement” risks flattening bespoke controls. | Real governing reframe, sharp negative constraints, exact irreducible sections, visible evidence discipline, and a clear downstream use case are already present. [Source A][Source B] | Preserve intact. At most, correct minor formatting noise or obvious copy errors. |
| **Light Upgrade** | The prompt is already strong but has one or two repairable gaps that can be fixed without changing its architecture. | Core mechanisms are present, but one support control is missing or under-specified: e.g., missing Decision Mode, no claim labels where inference is required, or a weak closure for a multi-phase task. [Source A][Source B] | Add the smallest missing control. Do not rebuild the prompt. |
| **Standard Rebuild** | The prompt has a real task and some good instincts, but its architecture is incomplete or uneven. | The task is clear, but one or more of the following are weak or absent: governing lens, role-based source grouping, exact section contract, anti-generic control cluster, phase continuity. [Source A][Source B] | Rebuild the prompt around the missing structural controls while preserving any strong bespoke language. |
| **Full Architecture** | The prompt governs a large, conflict-prone, multi-stage system and needs explicit machinery to stay reliable. | Mixed or unequal sources, live conflict risk, reusable downstream files, multi-phase planning, or translation of research into operational rules. 3.1 is the clearest corpus model. [Source A][Source B] | Add full evidence governance, scope boundaries, translation rules, and sequence-producing closures. |

### Recognition Threshold Rule
MCG should choose the **lowest intervention level that preserves or restores gold-standard function**. The presence of many words is not evidence that a prompt needs heavier treatment, and brevity is not evidence that a prompt is underbuilt. [Source A][Source B]

---


## IX. Preservation Rules for Future MCG Behavior

These are the strongest preservation rules implied by the corpus.

### Preserve exactly when present
1. Governing Lens wording when it does real reframing work. [Source A][Source B]
2. Decision Mode declarations and their priority order. [Source A][Source B]
3. Exact section headings and section order when each section is irreducible. [Source A][Source B]
4. Tiered claim labels. [Source A][Source B]
5. File groupings and source-role assignments. [Source A][Source B]
6. Source authority hierarchy. [Source A][Source B]
7. Meta-constraints on the model’s own register. [Source A][Source B]
8. Closings that produce sequence. [Source A][Source B]

### Preserve in spirit, but tighten only if needed
1. Negative constraints that are sharp but slightly repetitive. [Source A][Source B]
2. Phase continuity language. [Source A][Source B]
3. Operationalization devices whose wording can be cleaned without changing the framework. [Source A][Source B]

### Do not “improve” by normalization
1. Do not replace a bespoke governing lens with generic prompt-engineering vocabulary. [Source B]
2. Do not collapse sharp prohibitions into softened managerial phrasing. [Source B]
3. Do not swap the user’s domain-specific language for generic “clarity / rigor / structure” language unless the original lacks specificity. [Source B]

---

## X. Add-Only-If-Missing Rules

Master Constraint Generator should add these only when the prompt’s task truly needs them and they are absent.

| Add Only If Missing | Add When | Do Not Add When |
|---|---|---|
| **Decision Mode** | The task has competing priorities and none are ranked. [Source A][Source B] | The task is narrow, obvious, and unconflicted. |
| **Tiered Claim Labels** | The prompt asks for synthesis, extension, theory application, or recommendation beyond literal source support. [Source A][Source B] | The prompt stays entirely within direct evidence. |
| **Execution Boundary** | Planning, architecture, or research-design could drift into premature execution. [Source A][Source B] | The task is already execution-only and clearly bounded. |
| **Source Authority Hierarchy** | Sources can conflict, correct one another, or carry different authority levels. [Source A][Source B] | There is one source type or no live conflict risk. |
| **Meta-Constraint on Model Register** | The domain tempts academic display, consultant-speak, or prestige smoothing. [Source A][Source B] | The task’s domain does not induce a predictable bad register. |
| **Closing with Sequence** | The output will feed a next phase, build plan, or implementation step. [Source A][Source B] | The task is a contained one-off answer with no downstream action. |
| **Operationalization Device** | The diagnosis must later be reused by another phase, another model, or the user. [Source A][Source B] | The task only needs a one-time analysis, not a reusable system. |

---


## XI. CEH-Only Optional Module Expansion Matrix

**Patch purpose:** This section imports the CEH-only modules that materially improve MCG when used conditionally. These modules should not become mandatory sections in every MCG prompt. They are selected only when the task pressure calls for them. [Source C]

### Selection principle

Use the smallest sufficient CEH module set. Add CEH modules when the task has canon risk, mixed material status, example-contamination risk, visible gaps, roadmap boundaries, quotas, adaptive testing, scoring needs, factual-risk claims, or a next-prompt handoff. Do not add them merely because they are available. [Source C]

| CEH Module | Precise Function | CEH Evidence Pattern | Classification | Add When | Do Not Add When | MCG Integration Rule | Damage If Overused |
|---|---|---|---|---|---|---|---|
| **Canon Firewall** | Keeps accepted canon, draft material, scaffold, test material, and blocked material from collapsing into one usable pool. | CEH identifies this as strongest in 6.1 and relevant to 8.1 / 11.1. [Source C] | **High-value task-specific module** | The prompt handles lore, conlang, persona memory, fictional systems, canon consolidation, or any material where draft/test examples could become accepted truth. | The task has no canon status, no continuity risk, and no accepted-vs-proposed material distinction. | Add as an optional module after Evidence Hierarchy and before Required Operations. | Turns ordinary prompts into bureaucratic canon audits. |
| **Status Buckets** | Classifies each item by allowed use and blocked use: ACTIVE, ACCEPTED, HOLD, QUARANTINED, SCAFFOLD, BLOCKED, or a task-specific equivalent. | CEH highlights status buckets in 6.1 and 11.1 for unstable or mixed-status material. [Source C] | **High-value task-specific module** | Inputs include mixed-status material, unresolved drafts, test forms, old versions, proposed canon, prohibited forms, or unstable references. | All supplied material has the same status or the user only needs ordinary analysis. | Add as a small table or inline label rule; never force a full taxonomy when two labels solve the issue. | Creates false precision and slows execution. |
| **Example Safety Rule** | Prevents examples, demonstrations, sample sentences, or mock entries from smuggling in new canon or new system material. | CEH treats this as crucial in 5.1, 6.1, and 11.1. [Source C] | **Conditional safety module** | Examples could be mistaken for approved forms, accepted lore, live style rules, or reusable system material. | Examples are ordinary explanatory analogies with no risk of entering canon or final rules. | Attach directly to Failure Fences or Required Operations: examples may use only accepted material; otherwise state that no safe example exists. | Blocks useful examples even when the user needs demonstration. |
| **No Silent Completion Rule** | Requires missing, untested, or unsupported material to remain visibly marked instead of filled for neatness. | CEH applies this in 6.1, 8.1, and 11.1. [Source C] | **High-value gap-control module** | The model may be tempted to complete a system, fill missing facts, invent rules, finalize uncertain taxonomy, or smooth unresolved gaps. | The user explicitly asks for speculative filling, ideation, or candidate generation. | Add a clear gap label such as `[Needs Testing]`, `[Open Input]`, `[Unknown]`, or `[Not in Source]`. | Can make creative ideation too timid when invention is the assigned task. |
| **Roadmap Non-Execution Rule** | Allows future stages to be named without starting them. | CEH names this in 6.1 and 3.1 as a boundary against phase collapse. [Source C] | **Phase-boundary module** | The output includes a roadmap, build order, future phases, staged research, future prompt sequence, or implementation gates. | The user asks to execute the next phase now or the task is a single contained deliverable. | Add to Execution Boundary: the roadmap may name gates, allowed material, blocked material, success tests, and stop conditions; it may not begin future stages. | Produces timid planning when the task needs action. |
| **Quota Audit** | Counts required items and repairs misses before final output. | CEH uses this most explicitly in 11.1 for sentence batteries and constrained generation. [Source C] | **Verification module** | The prompt contains exact counts, minimum/maximum numbers, required categories, forbidden items, or dataset-like output constraints. | There are no numeric requirements or counts are illustrative rather than mandatory. | Add a final audit table or internal repair pass: count each quota and fix misses before answering. | Adds bookkeeping to flexible creative tasks. |
| **Future Prompt Spec** | Defines the next prompt’s role, task, inputs, structure, memory/tracking fields, output format, stop conditions, and failure fences without executing it. | CEH attaches this to 5.1 and 9.1 as a controlled continuation tool. [Source C] | **Handoff module** | The current task prepares later prompt construction, staged testing, persona/system buildout, or a future LLM-run workflow. | The user requested the full next prompt now, or no continuation is needed. | Add as a closure only when a later prompt must be constrained. Keep it compact. | Replaces useful deliverables with meta-planning. |
| **Adaptive Logic** | Defines if/then behavior based on user responses, test results, contradictions, strong likes/dislikes, or uncertainty. | CEH names 5.1 and 9.1 as adaptive methodology patterns. [Source C] | **Methodology module** | The prompt designs tests, interviews, preference discovery, iterative feedback, evaluation loops, or dynamic workflows. | The task is static analysis, a one-shot rewrite, or a contained deliverable. | Add under Required Operations as trigger/response rules. Keep signals concrete and observable. | Makes a simple prompt feel like software logic. |
| **Scoring Model** | Tracks signals without false certainty and classifies outcomes such as core preference, tentative preference, unstable preference, hard reject, or context-dependent result. | CEH links this to 5.1 and 11.1. [Source C] | **Evaluation module** | User preferences, test outputs, rubric judgments, mismatch patterns, or constrained-generation results need structured synthesis. | Scoring would create fake precision or the user needs qualitative judgment only. | Add only enough fields to support decisions; pair with confidence or uncertainty labels. | Converts nuanced judgment into shallow numbers. |
| **Factual-Risk Protocol** | Classifies factual status, ranks sources, separates fact/allegation/circulation, and prevents rumor laundering. | CEH treats 10.1 as the edge-case model for public/current claims, allegations, politics, sexuality, marginalized groups, and reputational stakes. [Source C] | **Safety and evidence module** | The prompt involves public figures, current claims, allegations, politics, marginalized groups, sexuality, medical/legal/reputational claims, or volatile discourse. | The task is fictional, fully internal, or does not make factual claims about real people/groups/events. | Add before argument design: classify factual status, rank source authority, and pivot to discourse/framing analysis if verification fails. | Over-legalizes low-risk internal creative tasks. |

### CEH module trigger rules

1. **Canon-sensitive or mixed-status material** → add Status Buckets and Canon Firewall. [Source C]
2. **Canon-sensitive examples** → add Example Safety Rule. [Source C]
3. **Missing evidence, untested rules, or unresolved inputs** → add No Silent Completion Rule. [Source C]
4. **Roadmap or future stages** → add Roadmap Non-Execution Rule. [Source C]
5. **Exact counts or forbidden-item constraints** → add Quota Audit. [Source C]
6. **Iterative preference discovery, testing, or methodology** → add Adaptive Logic and, only if useful, a Scoring Model. [Source C]
7. **Public/current factual risk** → add Factual-Risk Protocol before argument, outline, or framing work. [Source C]
8. **Later prompt handoff** → add Future Prompt Spec. [Source C]
9. **Simple task with no matching pressure** → add none. [Source C]

### MCG compiler handoff

The CEH modules in this section feed the Optional CEH Module Selector in `mcg_prompt_compiler_v1_engine.md`. The compiler should select these modules after the eight-part constraint stack is formed, then add only the smallest module set required by the task. [Source C]

### CEH restraint rule

A CEH module is justified only when it prevents a visible failure: canon contamination, status collapse, example contamination, silent invention, phase collapse, quota failure, static testing, false scoring, factual-risk laundering, or uncontrolled continuation. If no visible failure exists, leave the module out. [Source C]

---

## XII. MCG Restraint Rules

This is the section MCG most needs when revising strong prompts.

### A. Do not treat strong prompts as underbuilt just because they are concise.
Prompt 1.1 is one of the strongest prompts in the corpus partly because of its economy. An MCG rewrite that equates strength with more scaffolding will damage it. [Source A][Source B]

### B. Do not generalize concrete failure modes.
“Do not confuse recognizability of voice with repeated tics, dialect excess, or stylized overperformance” is better than “avoid shallow voice imitation.” The first blocks a real failure pattern. The second sounds polished but is weaker. [Source A][Source B]

### C. Do not flatten bespoke section architecture.
If the prompt already has sections that perform distinct work, MCG should preserve them rather than translate them into a standard rubric. [Source A][Source B]

### D. Do not add machinery that outruns the task.
3.1 needs heavy evidence governance because its source environment is conflict-prone and multi-layered. That does not mean every prompt needs source-role tags and authority hierarchies. [Source A][Source B]

### E. Do not erase the user’s own pressure vocabulary.
Terms like “partial legibility,” “closed rule system,” “administrative sludge,” “generic literary smoothing,” and “conversion-over-reach” are not ornamental. They name the task’s live pressures. [Source A][Source B]

### F. Do not replace sequence-producing closures with generic wrap-up language.
Build Order, Implementation Order, and Immediate Next Action are functional closures. MCG should not recast them as “Conclusion” or “Final Thoughts.” [Source A][Source B]

### G. Do not retrofit a standalone prompt into an unnecessary phase architecture.
Phase logic is powerful when the task actually unfolds in stages. It is clutter when the task does not. [Source A][Source B]

### H. Do not add constraints merely because they appear elsewhere in the corpus.
The matrix is not a universal prompt template. It is a map of gold-standard mechanisms and the conditions under which they matter. [Source A][Source B]

## XIII. Damage Signatures: How MCG Can Damage a Strong Prompt

| Damage Signature | What It Looks Like | Why It Harms the Prompt |
|---|---|---|
| **Lens Flattening** | A bespoke Governing Lens is collapsed into a generic “Objective,” “Perspective,” or “Keep in mind” line. | The prompt loses the mechanism that changes how the model reads the task at the root. [Source A][Source B] |
| **Constraint Softening** | “Do not” becomes “avoid,” “be careful with,” or “try not to.” | Sharp failure-mode blocks become weak stylistic suggestions. [Source A][Source B] |
| **Section Smoothing** | Exact required sections are converted into looser headings or merged because they “seem similar.” | Irreducible work units collapse into summary blur. [Source A][Source B] |
| **Hierarchy Erasure** | Source authority rules or role distinctions are reduced to flat file lists or generic synthesis language. | Unequal evidence gets smoothed into false equivalence. [Source A][Source B] |
| **Pressure Vocabulary Neutralization** | Domain-specific pressure language is swapped for generic prompt-engineering terms like “clear,” “rigorous,” or “well-structured.” | The prompt loses the live task pressures that made it precise in the first place. [Source A][Source B] |
| **Decorative Scaffolding Inflation** | Extra frameworks, taxonomies, or meta-language are added even though the original prompt already works. | MCG mistakes more machinery for more quality and overengineers the prompt. [Source A][Source B] |
| **Sequence Collapse** | Build Order, Implementation Order, Next Action, or other operational closures are replaced with summary-style endings. | The prompt stops handing the next phase something usable. [Source A][Source B] |
| **Phase Regression** | A later-phase execution prompt is rewritten so that it drifts back into diagnosis, summary, or theory recap. | The prompt loses its type-shift and redoes work the earlier phases already earned. [Source A][Source B] |

### Damage-Signature Rule
When revising a strong prompt, MCG should actively check for these failure forms. A rewrite that introduces any of them is not an upgrade, even if the wording becomes smoother. [Source A][Source B]

---


## XIV. Exemplar Function Map

| Exemplar Prompt | What It Best Teaches | Why It Matters |
|---|---|---|
| **1.1** | Frame-to-deliverable fit; governing-intelligence reframing; operationalizing a creative diagnosis into reusable dials. [Source A][Source B] | Teaches how a prompt can be compact yet architecturally complete. |
| **3.1** | Evidence governance; source hierarchy; translation of research into reusable decision systems; scope defense. [Source A][Source B] | Teaches how to control a dense, mixed-source, conflict-prone planning task without smoothing or pseudo-completing it. |
| **4.3** | Phase-3 execution after diagnosis; anti-regression control; file-level revision grammar; implementation order. [Source A][Source B] | Teaches how to hold the line against diagnostic drift and produce a true execution blueprint. |

### Exemplar reading rule
These three prompts should be read as teaching different kinds of strength, not ranked as interchangeable “best prompts.” [Source B]

---

## XV. Synthesis Decision Rules for Future MCG Behavior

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

## XVI. Final Matrix Verdict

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

## XVII. Provenance Table

| Tag | Source | Role in This Artifact |
|---|---|---|
| **[Source A]** | `05_8_Prompts_Constraints.md` | Primary evidence. Supplies the actual prompt language, structures, repeated mechanisms, and task-specific variations. |
| **[Source B]** | `MCG_Gold_Standard_Annotations_Exemplars.md` | Interpretive support. Helps identify repeated strengths, exemplar functions, preservation rules, risks, and likely restraint rules, but does not override the raw corpus. |
| **[Source C]** | `Constraint_Engineering_Handbook.md` | CEH synthesis support. Supplies optional modules not fully represented in the original MCG matrix: canon firewall, status buckets, example safety, no-silent-completion, roadmap boundaries, quota audit, adaptive logic, scoring, factual-risk protocol, and future prompt spec. |


## XVIII. Patch Notes for v1.2.0

1. Added CEH as Source C and identified it as optional-module synthesis support.
2. Added Section XI, **CEH-Only Optional Module Expansion Matrix**, with conditional rows for Canon Firewall, Status Buckets, Example Safety Rule, No Silent Completion Rule, Roadmap Non-Execution Rule, Quota Audit, Future Prompt Spec, Adaptive Logic, Scoring Model, and Factual-Risk Protocol. [Source C]
3. Added CEH module trigger rules, compiler handoff logic, and a CEH restraint rule so MCG imports the modules without turning them into universal requirements. [Source C]
4. Renumbered later sections to preserve document order after the CEH insertion.
5. Preserved the v1.1.1 synthesis and operational control logic without broad rewriting. [Source A][Source B]

### Previous v1.1.1 notes

1. Added exact source filenames to the metadata and provenance table.
2. Cleaned heading numbering around the restraint, damage-signature, exemplar, synthesis, verdict, provenance, and patch-note sections.
3. Preserved the original synthesis and operational control logic without broad rewriting. [Source A][Source B]
