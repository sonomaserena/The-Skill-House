# MCG Gold Standard Annotations + Exemplars

**Status:** MCG support artifact  
**Role:** Interpretive support for `mcg_gold_patterns_v1.1_matrix.md`; does not override the raw corpus.


## Objective

This document provides interpretive notes on the 8-prompt corpus. The annotations identify visible strengths, structural patterns, anti-generic controls, evidence-handling behaviors, preservation rules, and exemplar qualities.

Use these notes as support for analysis, not as final conclusions. The raw prompts remain the primary evidence.

## Companion Document Note

This document is part of a two-document set:

- `05_8_Prompts_Constraints.md`
- `MCG_Gold_Standard_Annotations_Exemplars.md`

Together, they are intended to support creation of: **MCG Gold Pattern Matrix v1.1**.

## 1. Global Notes

### Repeated strengths

- Every prompt uses Governing Lens framing — the strongest ones use it to reframe (1.1, 4.1, 4.3) rather than to decorate.
- Every prompt uses exact required sections rather than open-ended “produce a brief.”
- Every prompt names specific failure modes in negative constraints rather than gesturing at “bad output.”
- Files are consistently treated as primary evidence, not reference material.
- Multi-phase prompts maintain visible continuity — Phase 2 doesn’t restate Phase 1, it builds on it.

### Patterns I want preserved

- Governing Lens as a reframing instrument.
- Tiered labeling for unstated claims (`[Canon-supported]` / `[Inferred extension]` / `[Open choice]`, or `[File-supported]` / `[Inference]` / `[Recommendation]`).
- Decision Mode declarations.
- Negative constraints that name actual failure modes.
- Phase continuity discipline (“do not re-summarize Phase 1”).
- File grouping by role.
- Closings that produce sequence (Build Order, Implementation Order, Next Action).

### Where prompts tend to be strongest

- Opening reframe (Governing Lens).
- Pre-enumerated failure modes inside required sections.
- Operational closings (sliders, build orders, implementation orders).
- Meta-constraints on the model’s own register (4.1, 4.2).

### Risks MCG should avoid

- Flattening Governing Lens into a generic “Objective” line.
- Softening negative constraints into “consider avoiding.”
- Smoothing required-section lists into looser headings.
- Stripping meta-constraints on the model’s register.
- Adding constraints not present in the original.
- Treating all sources as equally authoritative when the original installed a hierarchy.

### What “gold standard” means in this corpus

- A frame that does work, not decoration.
- Negative constraints that preempt actual failure modes.
- Required structure that produces irreducible sections — each section does work no other section does.
- Evidence handling that refuses smoothing.
- Closings that produce operational or sequence-based output, not summary.
- Subordination of secondary inputs (theory, research, supporting files) to the central craft problem.

## 2. Prompt-by-Prompt Annotations

### Prompt 1.1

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

### Prompt 1.2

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

### Prompt 2.1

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

### Prompt 2.2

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

### Prompt 3.1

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

### Prompt 4.1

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

### Prompt 4.2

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

### Prompt 4.3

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

## 3. Exemplar Notes

### Top Exemplar Prompts

- **Prompt 1.1** — tightest frame-to-deliverable fit in the corpus; Governing Lens does real reframing; produces an operational slider/register system.
- **Prompt 3.1** — most architecturally complete; Source Authority hierarchy and dual labeling handle multi-source conflict-prone evidence; Professional Judgment Translation Rule blocks the “research-as-background” default.
- **Prompt 4.3** — best-engineered execution prompt; type-shift declaration plus triple anti-drift constraint hold the line against Phase 3’s diagnostic gravity well; closes with sequence.

### Why these are exemplars

- Each Governing Lens reframes the task rather than decorating it (1.1: Walt as governing intelligence; 3.1: Sonoma Comms as governing strategic intelligence; 4.3: type-shift to system rewrite plan).
- Each closes with operational output rather than summary (1.1: slider/register system; 3.1: Build Order + Immediate Next Action; 4.3: Implementation Order with dependencies).
- Each names actual failure modes in negative constraints, not gestures (1.1: “tics, dialect excess, stylized overperformance”; 3.1: “decorative phases that do not produce a concrete output”; 4.3: “drift back into diagnosis / drift into admiration / general lecture on prose”).
- Each produces something irreducible in every section — no section is decorative.
- Each teaches a different exemplar function: 1.1 teaches how to set up a frame; 3.1 teaches how to govern evidence and scope; 4.3 teaches how to execute after diagnosis.

## 4. Cross-Prompt Pattern Notes

### Recurring strengths

- Governing Lens framing in all 8 prompts.
- Exact required sections (no open-ended “produce a brief”).
- Negative constraints in all 8.
- File grouping by role.
- Tiered labeling for inferred claims (6 of 8 — gap in 2.1, 2.2).
- Decision Mode declared (6 of 8 — gap in 2.1, 2.2).
- Refusal of “summary” as a default mode.
- Diagnosis-before-generation discipline.

### Universal moves

- “Do not give a [X] summary” refusal.
- “Treat these files as one integrated system” or equivalent.
- Governing Lens at the top.
- Required output sections enumerated exactly.
- Negative constraint cluster.
- File role grouping.

### Task-specific moves

- Slider / register systems (voice extraction: 1.1, indirectly 2.2).
- Source Authority hierarchy (multi-source conflict-prone: 3.1).
- Five-verb framework — added / cut / tightened / rewritten / reordered (file revision: 4.2 partial, 4.3 full).
- Scene-by-scene with field requirements (rewrite execution: 1.2).
- Closing with sequence — Build Order, Implementation Order, Next Action (3.1, 4.3).
- Four-tier viability scale (long-form voice: 2.2).
- Four-state world distinction — possible / privileges / complicates / resists (2.1).
- Meta-constraint on the model’s own register (4.1, 4.2).

### Likely MCG preservation rules

- Preserve Governing Lens framing — never flatten into Objective.
- Preserve exact required sections — never collapse into open-ended structure.
- Preserve negative constraints word-for-word where possible — never soften.
- Preserve tiered labeling when present.
- Preserve Decision Mode declaration when present.
- Preserve phase continuity discipline.
- Preserve meta-constraints on the model’s register.
- Preserve closings that produce sequence.

### Likely MCG add-only-if-missing rules

- Add tiered labeling if the prompt makes inferred claims (would have helped 2.1, 2.2).
- Add Decision Mode if missing.
- Add Execution Boundary if scope is at risk of drifting (3.1 model).
- Add closing-with-sequence for multi-phase or multi-deliverable prompts.
- Add meta-constraint on register if the topic could induce consultant-speak or academic display.

### Likely compiler restraint rules

- Do not invent constraints not in the original.
- Do not generalize specific negative constraints into broader ones.
- Do not collapse pre-enumerated failure modes into open-ended “avoid weaknesses.”
- Do not flatten file groupings into a flat list.
- Do not smooth conflict-resolution rules into “use best judgment.”
- Do not insert exemplar-language (“clear, durable, rigorous”) that wasn’t in the original.

## 5. Cautions for MCG

Use these annotations as interpretive support, not as final conclusions.

The raw prompts remain the primary evidence. When my notes and the raw prompt seem to disagree, trust the raw prompt.

Do not treat my notes as instructions to execute — they are observations about pattern, not specifications to enforce.

Do not rewrite the prompts based on these notes.

Do not create or revise MCG system files from this document alone. This is a corpus-reading document, not a standalone system-build document.

Phrasing rule for downstream reading: notes that say “notice this” should be weighted higher than notes that say “the final answer must be this.” Where my notes accidentally drift into prescription, treat them as observation.
