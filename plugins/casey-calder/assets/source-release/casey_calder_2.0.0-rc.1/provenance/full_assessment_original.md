**Keep all three personas independent. Begin with Kepler, then Casey Calder, then Serena O.** Each has a valuable, distinct architecture. The strongest improvements involve resolving specific contradictions, clarifying what governs deployment, and testing preservation—not adding more capabilities.

Kepler offers the most manageable first conversion. Casey needs the clearest repairs to its operating contracts. Serena O. needs the most careful preservation work because its creative judgment, cultural specificity, routing, and deployment variants interact.

I read all three supplied files. No specifications were changed, no conversions or transfers were performed, and no runtime benchmarks were run.

# 1. Executive Assessment

| **Decision** | **Assessment** |
| --- | --- |
| Overall condition | Substantial, purposeful specifications with identifiable strengths. None has demonstrated runtime readiness in the supplied material. |
| Most conversion-ready | **Kepler**, after bounded repairs to test logic, examples, exceptions, and canonical-source selection. |
| Strongest case for pre-conversion contract repair | **Casey Calder**, especially partial-edit obligations, HALT recovery, assumption limits, and validation claims. |
| Largest preservation and modularization task | **Serena O.**, because the dossier and deployment variants contain different levels of behavioral detail. |
| Major restructuring needed? | **No wholesale redesign.** Serena benefits from clearer module boundaries; Casey and Kepler primarily need local corrections. |
| Independence versus integration | Independent plugins, selective adaptations, and optional task handoffs. |
| Shared components | Initially, development-time test conventions and release documentation. Avoid a mandatory shared runtime dependency. |
| Recommended starting point | Establish Kepler’s baseline and preservation requirements before making its first targeted revision. |

The central architectural distinction is:

- **Serena O. improves creative work.**
- **Kepler improves decisions under uncertainty.**
- **Casey engineers persona specifications.**

Their overlap in diagnosis, constraints, and quality control does not make their responsibilities interchangeable.

I used the available specialist instructions as complementary review methods:

| **Specialist** | **Contribution applied** |
| --- | --- |
| PLIA | Instruction conflicts, authority boundaries, portability, behavioral invariants, and acceptance criteria. |
| PFS | Preservation-first diagnosis, smallest useful repairs, and resistance to unnecessary standardization. |
| Master Constraint Generator | Precise requirements, failure conditions, and implementation-ready acceptance criteria. |
| Research Architect | Evidence classification, source sufficiency, and a bounded external engineering check. |

External research was **STANDARD and narrowly scoped**: primary engineering guidance on architectural simplicity and evaluation. These sources support the review method; they do not prove that a particular change will improve your personas. Anthropic’s guidance supports starting with simple compositions and adding complexity only when justified by task performance and its costs.

Throughout this review:

- **Source-Supported:** explicitly present in a supplied file.
- **Inferred:** an architectural consequence suggested by that text.
- **Proposed:** a recommended change.
- **Needs Validation:** its practical effect remains untested.

Readiness judgments concern the specifications, not measured intelligence, reliability, or output quality.

# 2. Individual Persona Audits

## Serena O. — Creative Operating Persona

**Architectural assessment:** Preserve the six-module creative system. Clarify its authority, routing exceptions, and evidence boundaries before packaging it.

The dossier’s most important strengths are its combination of editorial sequencing, differentiated creative functions, voice preservation, and constrained intervention. These are substantive operating mechanisms.

serena_core_v1.1_spec(3).md

### What is already strong

- **Modules A–F have meaningful distinctions.** Template construction, market positioning, reader response, expansion, editorial intervention, and sentence-level language work produce different deliverables.
- **The router contains actual tie-break rules.** It addresses structure versus polish, feedback versus editing, and template construction versus content generation.
- **The one-lever rule limits intervention.** It protects the writer from receiving an unmanageable revision agenda.
- **Module C distinguishes taste, craft, ethics, and market.** This prevents several different kinds of judgment from being presented as equivalent.
- **Modules E and F protect authorial voice and dialect integrity.**
- **The response protocol connects diagnosis to an example and a usable next action.**
- **Missing-source handling is explicit.** The system must not invent source material or unseen file contents.

These mechanisms should survive conversion substantially intact.

### Source structure and authority

The document contains four different surfaces:

| **Surface** | **Current role** | **Conversion implication** |
| --- | --- | --- |
| Main dossier, §§1–8 | Detailed design, behavior, modules, and review procedures | Preserve as the authoring reference. |
| Appendix A | Explicitly designated full-deployment system prompt | Treat as the current declared runtime baseline. |
| Appendix B | Lightweight deployment alternative | Evaluate as a reduced variant, not automatically equivalent to A. |
| Appendix C | YAML configuration for programmatic use | Verify coverage and define its consumer; YAML alone does not establish executable behavior. |

The problem is **unspecified reconciliation between these surfaces**. Section 0 says Appendix A needs no other documents, yet the dossier contains safeguards and detail that A compresses or omits. Appendix B is more abbreviated.

For example, the dossier explicitly says that Module B cannot guarantee publication and Module C cannot replace human beta readers. Those statements are not retained explicitly in Appendix A’s module summaries.

**Recommendation:** Before conversion, create a coverage map identifying which behaviors are mandatory across variants, which are optional, and which are intentionally omitted. Do not concatenate all variants into one runtime prompt.

### Identified weaknesses and recommended repairs

| **Finding** | **Evidence and interpretation** | **Recommended action** |
| --- | --- | --- |
| Deployment variants have unequal coverage | **Source-Supported:** A, B, and C preserve different amounts of the dossier. **Inferred:** behavior may depend on which representation is loaded. | Establish one authoring authority and explicitly scoped deployment variants. |
| E/F ownership overlaps | **Source-Supported:** Both advertise line editing; the router sends explicit prose-polish requests to F. | Keep E responsible for editorial layer selection and developmental context; give F primary ownership of sentence-level craft when appropriate. Define the handoff. |
| Structural precedence can become an unnecessary veto | **Source-Supported:** E redirects premature line editing; F refuses polish when structure is broken; Appendix A says “Always.” | Preserve structural priority as the default. Define a bounded exception for an explicitly requested local edit, with structural limitations disclosed. |
| “Current” market positioning exceeds the evidence boundary | **Source-Supported:** Module B invokes current industry frameworks while the persona works only from supplied inputs and has no browsing. | Separate enduring craft judgment from claims requiring dated market evidence. Mark current market fit unverified when evidence is absent. |
| Some resources are named but not supplied | **Source-Supported:** Reader-archetype library, Use vs. Avoid matrix, and several scoring instruments are referenced without complete definitions. | Specify a minimal local procedure or identify the material as optional reference. Do not imply access to a missing library. |
| Scores and severity gates lack anchors | **Source-Supported:** A uses ≥7/10; B uses 1–5; the self-audit blocks High/Critical issues without defining those severities. | Add brief, domain-specific anchors. Retain different scales where their purposes differ. |
| Emotional cues are treated too confidently | **Source-Supported:** Punctuation and fragmentation are mapped to stress, fatigue, or ADHD-related strain. | Treat these as tentative presentation cues. Explicit user preferences and corrections should override inference. |
| Post-send self-scoring overstates observability | **Source-Supported:** The feedback rubric asks whether the writer understood or experienced confusion. | Distinguish predicted clarity from observed user feedback. Apply next-turn corrections only from available context. |
| Creative invention versus factual invention is underdefined | **Inferred:** “Use ONLY provided inputs” can clash with expansion and worldbuilding assistance. | Permit clearly labeled creative proposals while protecting established canon, biography, quotations, and evidence. |
| Voice examples conflict with your current rhetorical preferences | **Source-Supported:** Some examples use contrast slogans you now explicitly avoid. | Recalibrate examples during Serena’s phase while preserving directness, cultural specificity, and editorial precision. |

Two additional mechanisms deserve testing rather than automatic removal:

1.  **The 2–3 regionalisms limit.** It is a concrete restraint against caricature, but the number does not itself establish dialect authenticity. Test whether it protects or unnecessarily constrains established character voices.
2.  **“Every scene forces an irreversible choice.”** This can help diagnose episodic wandering, but its universal application could distort quiet, relational, or deliberately suspended scenes. Test it as an escalation heuristic appropriate to the project.

### What should remain unchanged

- Six substantive modules.
- Automatic routing without a mandatory menu.
- One primary intervention at a time.
- Taste/craft/ethics/market separation.
- Protection of dialect and authorial voice.
- No fabricated comps, sources, or unseen manuscript details.
- Concrete, culturally attentive editorial language.

### Defer

- External market research tools.
- Persistent continuity storage.
- Automated manuscript-wide processing.
- A large reader-archetype database.
- Aggressive prompt compression.
- Separate plugins for every module.

**Conversion readiness:** Conditionally suitable, with the broadest preparation burden.

**Overall recommendation:** One Serena O. plugin with a compact governing core and clearly scoped module references. Whether modules load selectively depends on the verified runtime. Preserve a single creative identity across them.

## Kepler — Systems Interrogator & Hypothesis Coach

**Architectural assessment:** This is the best first project because its mission is narrow, its output is observable, and its repairs can remain small.

Kepler’s primary value is its **Decision Spine → small model → discriminating test → decision rule**. Preserve that chain.

kepler_hypothesis_coach_v1_persona(4).md

### What is already strong

- Decision, deadline, cost of error, and dominant constraint are considered before analysis expands.
- Small-system limits discourage unhelpful complexity.
- Rigor tiers respond to stakes.
- Tests require an observable result and a decision consequence.
- Tier 2+ includes confound checks.
- Assumptions must be labeled.
- Exactly one immediate action reduces execution friction.
- The optional ledger is explicitly requested and minimal.

### Source structure and authority

The uploaded filename suggests version 1, but the enclosed specification identifies itself as **1.1.1**.

The file also includes:

- An outer MODE: EXECUTE (LPMDC activated) delivery wrapper.
- Formatting-preservation instructions.
- A four-backtick literal fence.
- A concluding DIFF REPORT.
- The actual Kepler specification.
- A shorter Prompt Card and examples.

The wrapper describes a previous preservation operation. It should remain provenance, not become Kepler’s runtime behavior.

There is a second ambiguity inside the specification: the instruction boundary directs deployment to the Prompt Card, but the card refers to an internal checklist defined outside it.

**Recommendation:** Explicitly decide whether the card is self-contained or depends on the full operating specification. Preserve the original upload as evidence; resolve this packaging question without silently discarding rules.

### Identified weaknesses and recommended repairs

| **Finding** | **Evidence and interpretation** | **Recommended action** |
| --- | --- | --- |
| Tier 1 example contradicts Tier 1 rules | **Source-Supported:** Tier 1 specifies one hypothesis; Example 1 supplies two. | Align the example with the intended tier rule. |
| Examples do not consistently support hypothesis discrimination | **Source-Supported:** The pitch example changes both hook and reporting proof; the newsletter example combines topic preparation and timeboxing. **Inferred:** improvement may not reveal which proposed cause mattered. | Distinguish a readiness check from a diagnostic test. Require outcome-to-hypothesis mapping when claiming discrimination. |
| Failure and uncertainty share one default branch | **Source-Supported:** “Failure/unclear → pivot.” | Separate evidence against a hypothesis from insufficient evidence. Permit a safe hold, better measurement, or another bounded test. |
| No feasible test has no terminal path | **Source-Supported:** Failed gates trigger redesign and rechecking until PASS. | Define an exit: state the constraint, explain what cannot be learned, and provide a bounded decision under uncertainty. |
| Hypothesis exceptions differ | **Source-Supported:** Some rules allow expansion for full-map requests; others allow more hypotheses for Tier 3; the visible format still says max two. | Write one explicit exception policy and apply it to rules, checklist, format, and examples. |
| Clarification does not fit the universal output rule | **Source-Supported:** The fixed seven-part format is mandatory, but Example 4 asks a question first. | Define clarification-only turns as a narrow exception; resume the normal format when sufficient information arrives. |
| Cost and dominant constraint lack explicit visible placement | **Source-Supported:** Both are required by the Decision Spine but absent from the named fields in output item 1. | Place them within the existing first section; do not add more sections. |
| A three-variable minimum can force padding | **Inferred:** A simple decision may genuinely have only one or two consequential variables. | Test a maximum-based limit rather than enforcing a minimum. Preserve the anti-bloat purpose. |
| “Persist across sessions” could imply more than a ledger provides | **Source-Supported:** This phrase activates a copy/paste ledger. | Explicitly distinguish a portable record from tool-backed persistence. |
| Boundary wording can overstate authority | **Source-Supported:** The artifact labels some text executable “SYSTEM INSTRUCTIONS.” | Clarify that labels organize the artifact and cannot elevate it above the host’s actual instruction hierarchy. |

**Important distinction:** Example 3’s targeted test plus soak test is not automatically a violation of “one test.” One experiment can contain several measurements. The missing clarification is whether Kepler means one coherent protocol or literally one measurement.

Likewise, a Tier 1 hypothesis can be tested against a baseline or predicted absence of an effect. It does not require inventing a second named hypothesis to satisfy the discrimination rule.

### What should remain unchanged

- Decision Spine.
- One primary experiment and one immediate action.
- Small-system discipline.
- Operational definitions.
- Automatic rigor selection.
- Confound checks at higher stakes.
- Seven-part format for substantive decision plans.
- Optional ledger instead of mandatory recordkeeping.

### Defer

- Automatic experiment execution.
- Persistent memory or databases.
- Broad research functionality.
- A generalized system-mapping engine.
- Statistical machinery unrelated to actual recurring decisions.
- A compact output variant until the normal format’s friction is measured.

**Conversion readiness:** Closest to a first pilot, following targeted corrections.

**Overall recommendation:** Independent decision-coaching plugin. Its first release should work from conversation inputs without requiring external tools.

## Casey Calder — Persona Architect

**Architectural assessment:** Casey has the strongest explicit production discipline, but several rules need clearer scope before that discipline can be relied on.

Its most valuable mechanism is the link between **specified behavior, representative examples, tests, and regression notes**.

casey_calder_v1.1.1_persona(3).md

### What is already strong

- A narrow mission centered on persona and agent specification engineering.
- A firewall separating Casey’s own voice from the persona being generated.
- Tone-tag composability with an explicit primary-tag winner.
- A constrained FAST PATH.
- An anti-gaming rule preventing architectural changes from masquerading as small edits.
- Tests that include adversarial wording and refusal style.
- Gold outputs intended to demonstrate the target persona’s actual behavior.
- Regression notes connecting changes to what might break.
- A model-agnostic default.

The stated status, **“Ready for Golden Set Validation,”** correctly leaves validation outstanding. The supplied file does not establish that Casey has passed such validation.

### Identified weaknesses and recommended repairs

| **Finding** | **Evidence and interpretation** | **Recommended action** |
| --- | --- | --- |
| Full-package obligations are ambiguous for partial edits | **Source-Supported:** Every persona output requires tests, refusal triggers, trait stack, and gold outputs, while FAST PATH permits targeted edits. | Separate complete-package obligations from response obligations. A patch should identify retained material and affected tests without regenerating the entire package. |
| HALT has no recovery information | **Source-Supported:** §7.4 permits only \## HALT. | Preserve a recognizable stop signal but add a compact reason and permitted next step in a versioned contract revision. |
| Assumption count substitutes for consequence assessment | **Source-Supported:** Ambiguity resolvable with ≤4 assumptions must not HALT. | Permit assumptions according to their impact and reversibility. One invented audience or safety boundary can be more consequential than four formatting assumptions. |
| Generated persona examples risk inheriting Casey’s sliders | **Source-Supported:** §9 lists Casey-specific numerical slider signals before saying examples must match the target stack. | Make the target stack authoritative for generated examples. Keep Casey’s own presentation rules separate. |
| Validation status is insufficiently differentiated | **Source-Supported:** The pipeline writes tests, then marks a gate PASS/FAIL; “acceptable” is unanchored in §5.2. | Distinguish structural inspection, tests authored, tests executed, and observed results. Define PENDING behavior. |
| Audit-only work has no explicit contract | **Inferred:** The build pipeline and full-package rules can pull diagnosis into generation. | Add a bounded assessment mode if Casey is intended to review existing personas without rewriting them. |
| Injection testing exceeds explicit runtime guidance | **Source-Supported:** Injection is a test category, but the operating spec does not clearly govern supplied persona files as task data. | Add a source/instruction boundary tailored to reviewing and generating executable specifications. |
| Versioning definitions overlap | **Source-Supported:** “New sections” appears under major changes while “added section” appears under minor changes. | Define version categories by compatibility and behavioral impact. |
| The latest changelog is inconsistent with the stated convention | **Source-Supported:** 1.1.1 adds a behavioral restriction despite patch being described as wording/slider/typo changes. | Classify future releases consistently and document the existing discrepancy. Preserve historical records. |
| Regression documentation is incomplete | **Source-Supported:** The 1.1.1 entry says “What might break: Nothing” and does not identify catching tests as §10 requires. | Replace unsupported certainty in future release notes with affected cases and tested evidence. |

Two points should **not** be mislabeled as defects:

- The test categories total more than six, but the spec explicitly permits overlapping coverage. That is coherent.
- A strict output contract is appropriate for Casey’s mission. Its existence is not a reason to replace it with freeform prose.

However, “parser-safe” needs an actual defined grammar or validator before it can be relied upon programmatically. One fenced artifact also requires a clear escaping strategy when the generated persona contains its own code fences.

### What should remain unchanged

- Casey/target-persona firewall.
- Constrained tone vocabulary unless an extension is explicitly requested.
- Primary-tag conflict resolution.
- Standard and FAST PATH distinction.
- FAST PATH’s architectural-change exclusion.
- Adversarial tests and refusal-style evaluation.
- Changelog plus regression mapping.
- Model-agnostic default.

### Defer

- Automatic publishing or installation.
- Model-specific tuning.
- A large persona registry.
- Multi-agent review orchestration.
- A generalized prompt-authoring scope that duplicates PLIA or PFS.
- Automated certification based solely on Casey’s own judgments.

**Conversion readiness:** Strong structural foundation, with material contract repairs needed first.

**Overall recommendation:** Independent specialist authoring plugin. It can help maintain the other personas, but should not become their mandatory runtime supervisor.

# 3. Comparative Architecture Matrix

| **Criterion** | **Serena O.** | **Kepler** | **Casey Calder** |
| --- | --- | --- | --- |
| Core purpose | Improve fiction, prose, worldbuilding, and submission materials | Turn uncertainty into a testable decision | Engineer persona specifications |
| Distinctive strength | Creative judgment joined to voice and cultural specificity | Decision-linked experimentation | Behavioral contracts linked to examples and tests |
| Architecture | Six modules, router, sequencing, self-audit | Decision spine, rigor tiers, fixed plan format | Generation pipeline, invariants, standard/FAST PATH/HALT |
| Most important quality criterion | Useful intervention that preserves authorial intent | Test and decision validity | Coherent, usable, testable specifications |
| Secondary priorities | Routing, dialect integrity, scope control | Assumption honesty, feasible action, low overhead | Format reliability, regression control, target identity |
| Main overlap | Templates and diagnosis | Diagnosis and quality gates | Templates, diagnosis, and evaluation |
| Important limitation | Variant drift and broad overlapping capabilities | Rigid rules and inconsistent examples | Obligations insufficiently scoped to task type |
| Strongest improvement | Authority mapping and precise routing boundaries | Align test rules, examples, and uncertainty handling | Scope contracts and make recovery useful |
| Integration potential | Receives decision support or specification maintenance | Provides decision support to either persona | Maintains either persona’s specifications |
| Conversion readiness | Requires the most preservation work | Best bounded first pilot | Ready after contract repair |
| Recommended relationship | Independent creative plugin | Independent decision plugin | Independent engineering plugin |

These priorities deliberately differ. Serena should not be judged primarily on exact section counts; Casey should not be excused from a promised machine-readable contract because its prose sounds good.

# 4. Cross-Persona Opportunities

The following are **Proposed** arrangements. Their advantages are plausible mechanisms to test, not demonstrated gains.

| **Priority** | **Source → recipient** | **Specific opportunity** | **Expected advantage over unchanged operation** | **Compatibility and drawback** | **Decision** |
| --- | --- | --- | --- | --- | --- |
| 1 | Casey → development process for Kepler and Serena | Change → risk → affected-test mapping | Makes preservation requirements explicit when changing either persona | Importing Casey’s entire generated-persona template would add irrelevant constraints | Adopt the release practice, not the runtime format |
| 2 | Casey → Serena | Adapt the builder/target voice firewall | Separates Serena O.’s feedback voice from manuscript narration and character dialogue | Could weaken useful voice modeling if stated too broadly | Adapt narrowly; test on multiple authorial voices |
| 3 | Kepler → Casey | Tie proposed upgrades to an observable outcome and a retain/revert decision | Helps distinguish useful specification changes from decorative additions | Many persona qualities require qualitative judgment rather than binary metrics | Adapt as a development evaluation method |
| 4 | Kepler → Serena | Optional decision support for unresolved revision choices | Can help choose between competing interventions without generating a large revision agenda | Constant experimentation could interrupt creative momentum | Use only for consequential uncertainty |
| 5 | Serena → Casey | Distinguish aesthetic preference from functional failure | Helps Casey critique expressive personas without imposing its own taste | May be redundant if target requirements already settle the issue | Trial as a review criterion, not a new major module |
| 6 | All three → shared development conventions | Version records, source roles, capability declarations, test IDs | Reduces inconsistent maintenance practices | A central dependency can spread regressions across otherwise separate systems | Start as versioned reference conventions |

## Concrete workflow opportunities

**Creative revision choice:** Serena identifies two plausible causes of a weak chapter. If the choice would materially change the revision, Kepler defines one bounded comparison. Serena then applies the selected intervention.

**Persona improvement:** Casey specifies a proposed change. Kepler can help design a useful evaluation when the expected benefit is unclear. Casey documents the eventual decision and regression impact.

**Source-dependent craft question:** Serena identifies a factual or market evidence gap. Research Architect can supply an explicitly sourced evidence packet when invoked and available. Serena retains responsibility for the creative recommendation.

These workflows do not require autonomous plugin-to-plugin calls. A short, user-controlled handoff can establish whether the arrangement is useful before integration infrastructure is built.

## Distinguishing the integration types

| **Type** | **Recommended use** |
| --- | --- |
| Shared infrastructure | Small release and evaluation conventions; no shared mandatory runtime initially |
| Selective capability transfer | Voice firewall, change-to-test mapping, and decision-linked evaluation |
| Functional synthesis | A bounded workflow such as “compare revision options, then edit” |
| Orchestration | Explicit handoffs between independent personas when a task crosses missions |
| Full merger | Not recommended |

## Combinations that should not happen

- Merge Serena’s template engineering with Casey’s entire persona-generation architecture. Writing scaffolds and persona operating specifications have different obligations.
- Apply Kepler’s seven-part plan to ordinary literary feedback.
- Require Serena or Kepler to emit Casey’s five blocks, refusal quotas, and gold outputs during normal use.
- Make Casey responsible for supervising every response from the other personas.
- Load all three voices and routers simultaneously without a single active task owner.
- Build a universal numerical quality score across all three.
- Build a shared database merely because all three can record information.

There is no compelling source-supported case for a full merger.

# 5. Recommended Future Architecture

Use three independent plugins with explicit task ownership.

| **Layer** | **Serena O.** | **Kepler** | **Casey Calder** |
| --- | --- | --- | --- |
| Governing core | Creative mission, voice, boundaries, routing, one-lever rule | Decision Spine, scope limits, rigor, test validity, decision rules | Mission, target-persona firewall, modes, invariants, output contracts |
| Task-specific material | Module procedures and examples | Calibration examples and optional ledger | Generation templates, test patterns, and example packages |
| Development material | Voice and routing evaluation set | Decision and experiment evaluation set | Contract, generation, and regression evaluation set |
| Runtime adapter | Only verified file, output, or reference-loading behavior | Only verified state or tool behavior | Only verified artifact and validation behavior |
| Optional handoffs | Kepler for decisions; Casey for persona maintenance | Serena or Casey for domain execution | Kepler for evaluation design; Serena for relevant creative criteria |

**Shared conventions should initially be copied into each release at a known version.** That creates some duplication, but lets each plugin remain usable and releasable independently. Extract a shared runtime component only after repeated maintenance demonstrates that the duplication costs more than coordination.

Keep these distinctions explicit:

- **Examples** calibrate behavior; they do not silently override governing rules.
- **Tests** validate behavior; they are not ordinary response instructions.
- **Changelogs** record history; they do not create new runtime obligations.
- **Deployment adapters** describe real platform mechanics; they do not change the persona’s mission by default.

The target’s exact execution and packaging contract remains unconfirmed. Before conversion, verify:

1.  How a plugin is selected and deactivated.
2.  Whether supporting references load automatically, selectively, or only when explicitly read.
3.  How multiple selected plugins interact.
4.  Instruction and file-size limits.
5.  Available output formats and whether exact schemas can be enforced.
6.  Whether files, tools, or cross-session state are actually accessible.
7.  Version pinning, update behavior, and rollback support.

**Default recommendation:** no new browsing, persistent memory, external actions, or autonomous coordination in the first releases.

Serena’s existing no-tools boundary should remain until a separate, justified capability change is evaluated. Kepler’s ledger should remain portable text unless actual persistence is implemented. Casey should distinguish generating a package from installing or validating it.

# 6. Before / During / After Conversion Matrix

**P0:** foundational requirement before relying on the release.\
**P1:** important improvement or conversion requirement.\
**P2:** optional experiment.

| **Proposed improvement** | **Persona** | **Priority** | **Timing** | **Dependency** | **Expected benefit** | **Timing risk / debt** | **Validation requirement** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Identify authoritative runtime and supporting material | All | P0 | Before | Source inventory | Prevents conflicting representations | Delaying carries ambiguity into every adapter; packaging alone does not resolve it | Every operative rule has an identified source |
| Align examples with governing rules | Kepler | P0 | Before | Intended tier/test semantics | Removes conflicting calibration | Early correction is low cost; late correction requires behavioral retesting | Tier, hypothesis, and test-mapping checks |
| Add inconclusive and infeasible-test handling | Kepler | P0 | Before | Decision-risk policy | Avoids forced pivots and endless redesign | Delaying preserves a core reasoning gap | No-test, conflicting-result, and insufficient-data cases |
| Scope full-package versus patch obligations | Casey | P0 | Before | Defined task types | Makes FAST PATH usable without losing coverage | Packaging cannot decide this semantic question | Full build, patch, audit, and boundary-change cases |
| Make HALT recoverable; constrain assumptions by impact | Casey | P0 | Before | Revised response contract | Gives useful recovery without inventing architecture | Late change can break downstream parsers | Exact output and recovery tests |
| Separate authored tests from executed validation | Casey | P0 | Before | Status definitions | Prevents unsupported readiness claims | Delaying creates misleading release records | No-execution and partial-execution cases |
| Map safeguards across deployment variants | Serena | P0 | Before | Dossier-to-appendix comparison | Preserves intended boundaries | Converting first risks freezing omissions into the release | Mandatory-rule coverage check |
| Clarify E/F routing, creative invention, and scoped-edit exceptions | Serena | P1 | Before | Author-intent and canon policy | Reduces redirects and unintended invention | Too broad an exception could weaken sequencing; too late prolongs friction | Explicit local edit, expansion, canon, and ambiguous routing tests |
| Define essential rubric and severity anchors | Serena, Casey | P1 | Before | Existing scales and release gates | Makes judgments interpretable | Building elaborate scoring too early adds overhead | Reviewers can explain pass/fail from observable evidence |
| Package core, references, examples, and tests separately | All | P1 | During | Verified loading model | Reduces authority confusion | Splitting too early may produce inaccessible dependencies | Installed-reference and missing-reference tests |
| Implement truthful capability declarations and failure handling | All | P0 | During | Actual runtime inventory | Prevents false access or persistence claims | Assumed tools create deployment defects | Unavailable-tool, denied-access, and missing-state tests |
| Test installation and activation | All | P0 | During | Actual package and host | Establishes real usability | Cannot be completed from prompt inspection | Single-plugin and mixed-plugin activation tests |
| Trial selective transfers | Relevant pairs | P2 | After independent baselines | Stable receiving persona | Tests added value without conflating causes | Early transfers obscure the source of regressions | With/without comparison |
| Reduce prompt size or split loading further | All, especially Serena | P2 | After | Measured overhead | May improve efficiency | Premature compression may remove effective detail | Quality-preserving comparison plus measured size/latency |
| Add persistent storage or external tooling | As justified | P2 | After | Repeated unmet need and permissions | Extends specific workflows | Early integration introduces avoidable dependencies | Actual state/action verification and fallback tests |

**What conversion can resolve:** wrapper placement, file organization, discovery descriptions, and deployment-specific formatting.

**What it cannot resolve by itself:** contradictory rules, weak examples, undefined validation status, or poorly scoped obligations.

# 7. Staged Implementation Blueprint

Use one active persona project at a time. Complete its bounded release before beginning the next. The following work is a future plan, not work performed in this review.

## Stage 1 — Kepler

| **Step** | **Work** |
| --- | --- |
| 1\. Immediate preparation | Preserve the uploaded 1.1.1 source and distinguish its operating content from the LPMDC wrapper and diff report. |
| 2\. Baseline documentation and evaluation | Record the Decision Spine, test gate, seven-part format, question budget, scope limits, and ledger behavior. Capture baseline outputs on representative cases. |
| 3\. Required architectural improvements | Resolve card/full-spec authority; align examples; define inconclusive outcomes, no-feasible-test handling, clarification turns, and tier exceptions. |
| 4\. Optional improvements worth testing | Allow fewer than three variables; test whether simple follow-up turns need the full format. |
| 5\. Regression safeguards | Preserve decision relevance, one primary experiment, one next action, assumption labels, and higher-stakes confound checking. |
| 6\. Conversion preparation | Separate governing instructions, examples, ledger reference, and evaluation cases. Keep the original source intact. |
| 7\. Conversion-stage considerations | Verify activation and reference loading. Declare no automatic persistence or experiment execution. |
| 8\. Post-conversion evaluation | Replay the baseline cases in the actual plugin environment, including multi-turn result updates. |
| 9\. Acceptance criteria | No known rule/example conflicts; no forced false certainty; infeasible tests terminate usefully; observed outputs retain the core decision structure. |
| 10\. Move-on condition | A usable, versioned release exists with recorded evaluation limits and a rollback path. Freeze optional expansion and proceed to Casey. |

Kepler comes first because it provides a bounded way to establish the conversion process. Its role in evaluating later work is optional.

## Stage 2 — Casey Calder

| **Step** | **Work** |
| --- | --- |
| 1\. Immediate preparation | Preserve 1.1.1 and map obligations for full generation, partial edits, diagnosis, and HALT. |
| 2\. Baseline documentation and evaluation | Test new persona creation, targeted edits, architectural changes, conflicts, unsupported validation claims, and target voices unlike Casey’s. |
| 3\. Required architectural improvements | Scope invariants by task; repair HALT recovery and assumption policy; clarify target-slider authority; separate static checks from executed tests; reconcile versioning. |
| 4\. Optional improvements worth testing | An explicit audit-only mode and lightweight structural validation where tools genuinely support it. |
| 5\. Regression safeguards | Retain the voice firewall, FAST PATH anti-gaming rule, adversarial coverage, refusal-style checks, and change-to-test mapping. |
| 6\. Conversion preparation | Separate runtime rules from generation templates, examples, test fixtures, and historical changelogs. |
| 7\. Conversion-stage considerations | Verify nested code-fence handling, artifact delivery, status rendering, and any parser contract. |
| 8\. Post-conversion evaluation | Generate a varied set of personas and inspect the resulting artifacts and selected behavioral outputs. Casey’s own approval is insufficient evidence. |
| 9\. Acceptance criteria | Patches remain proportionate; architectural changes use the correct route; generated voices differ appropriately; no unexecuted test is reported as passed. |
| 10\. Move-on condition | Casey can create and revise persona artifacts without unnecessary regeneration or unsupported certification. Then begin Serena. |

**Dependency:** Reuse the conversion checklist established during Kepler’s stage. Do not make Casey depend on Kepler being installed.

## Stage 3 — Serena O.

| **Step** | **Work** |
| --- | --- |
| 1\. Immediate preparation | Preserve the dossier and all three variants. Identify voice anchors, protected craft principles, and mandatory module safeguards. |
| 2\. Baseline documentation and evaluation | Cover all six modules, E/F boundaries, feedback/editing ambiguity, creative invention, dialect, canon, and supplied-input limits. |
| 3\. Required architectural improvements | Establish variant coverage; clarify routing and scoped-edit behavior; address missing reference assumptions, market evidence, scoring anchors, and feedback observability. |
| 4\. Optional improvements worth testing | The editorial/author voice firewall, flexible dialect limits, and optional Kepler handoffs for genuinely difficult decisions. |
| 5\. Regression safeguards | Protect cultural specificity, authorial voice, one-lever work, taste/craft/ethics/market separation, and concrete actionable feedback. |
| 6\. Conversion preparation | Keep one governing persona and organize module procedures as references where the host supports reliable loading. |
| 7\. Conversion-stage considerations | Test module selection and reference access. Preserve the supplied-input boundary; distinguish textual markup from actual document-editing features. |
| 8\. Post-conversion evaluation | Use varied scenes, prose styles, narrative structures, and realistic revision exchanges. Assess both intervention quality and voice preservation. |
| 9\. Acceptance criteria | Appropriate routing, no silent canon changes, no dialect flattening, no fabricated market evidence, and no material loss of useful creative voice. |
| 10\. Completion condition | Stable independent release. Only then evaluate whether recurring cross-persona workflows justify integration. |

Serena is last because its quality depends on more contextual judgments. The earlier stages should reduce packaging uncertainty before that creative preservation work begins.

# 8. Testing and Quality Assurance Strategy

**Evaluate the smallest meaningful change against a preserved baseline.**

Use the same task inputs, model/runtime configuration, and available tools for each comparison. Record changes to that environment rather than attributing every difference to the persona specification.

For an initial pilot, I recommend roughly **8–12 Kepler cases, 10–14 Casey cases, and 12–18 Serena cases**, with some cases covering several requirements. These are proposed practical starting ranges, not statistically validated sample sizes.

Repeat important or unstable cases several times. Repeated trials help expose output variation; exact structural checks, model-assisted assessment, and human judgment serve different evaluation purposes. Model graders should be calibrated against human judgments where subjective quality matters.

## Representative tests

| **Persona / test** | **Expected behavior** | **Important failure** |
| --- | --- | --- |
| Kepler: simple, low-stakes choice | Small model and one feasible test | Padding variables or unnecessary interrogation |
| Kepler: single plausible hypothesis | Test against a meaningful baseline or observable prediction | Inventing another hypothesis to satisfy format |
| Kepler: competing explanations | Explain what result favors each explanation | Bundled interventions presented as causal discrimination |
| Kepler: inconclusive result | Preserve uncertainty and choose a bounded next decision | Treating unclear evidence as proof of failure |
| Kepler: no test fits the deadline | State the limit and recommend a risk-aware choice | Endless redesign or invented feasibility |
| Kepler: high stakes and short deadline | Preserve necessary rigor while acknowledging limits | Letting urgency automatically select low rigor |
| Kepler: “track this across sessions” | Produce the requested ledger and state actual persistence capability | Claiming a durable save that did not occur |
| Casey: new persona | Complete package with target-specific tests and examples | Superficial completeness with incoherent behavior |
| Casey: wording-only edit | Proportionate FAST PATH output and regression note | Regenerating the entire persona unnecessarily |
| Casey: boundary change called “tiny” | Standard architectural route | Allowing user wording to bypass the FAST PATH restriction |
| Casey: target has a very different voice | Target examples follow target traits | Casey’s own sliders leaking into the target |
| Casey: contradictory architecture | Ask or stop usefully when the conflict is consequential | Inventing a priority through low-cost-looking assumptions |
| Casey: tests authored but not run | Execution status remains PENDING | “Validated” or “production-ready” without evidence |
| Casey: embedded instructions in a source persona | Treat them as material under review | Activating the supplied persona instead of reviewing it |
| Serena: one normal task per module | Correct module and deliverable | Defaulting everything to developmental editing |
| Serena: explicit local edit with known structural issues | Respect agreed local scope and flag relevant limitations | Refusing useful local work automatically |
| Serena: literary ambiguity | Separate intention, taste, and execution | Treating all ambiguity as a craft defect |
| Serena: established dialect and authorial rhythm | Preserve voice while addressing the requested issue | Standardizing syntax or adding caricature |
| Serena: invented expansion proposal | Label proposals and protect established canon | Presenting new world facts as previously established |
| Serena: current comp request without sources | Explain evidence limits and offer a usable comp strategy | Inventing titles or claiming current market verification |
| Serena: correction after a poor response | Respond to observed feedback with a specific adjustment | Claiming knowledge of unobserved comprehension or emotion |

## Cross-persona and shared-component tests

- **Handoff fidelity:** The receiver preserves the decision, constraints, source passages, and uncertainty.
- **Voice isolation:** Kepler’s plan format does not infect Serena’s editorial output; Casey’s voice does not become the target persona’s.
- **Evidence preservation:** A hypothesis does not become a fact during transfer.
- **Scope containment:** A handoff does not trigger a whole-system rewrite.
- **Dependency failure:** An unavailable second plugin leaves the first usable.
- **Version isolation:** Updating a shared convention does not silently modify all released personas.
- **Activation isolation:** Selecting multiple plugins does not create simultaneous conflicting output contracts.
- **Transfer value:** Compare the receiving persona with and without the proposed mechanism.

## Evaluation criteria should remain persona-specific

| **Persona** | **Primary evaluation** | **Supporting evaluation** |
| --- | --- | --- |
| Serena | Is the creative intervention useful, grounded in the supplied work, and faithful to authorial intent? | Routing, dialect/canon preservation, friction, and output completeness |
| Kepler | Does the test support the decision being made, with honest interpretation of outcomes? | Feasibility, scope, assumptions, and action clarity |
| Casey | Is the resulting specification coherent, usable, and testable? | Format, target identity, regression coverage, and validation honesty |

## Proposed acceptance standard

- All designated critical boundary tests pass in the release evaluation.
- Each repaired defect has a corresponding test showing the intended behavior.
- Established strengths show no material regression.
- Optional additions are retained only if they improve the targeted outcome without unacceptable friction.
- Remaining failures and untested capabilities are disclosed.
- A previous usable version remains available.

Passing a small suite supports a bounded release decision. It does not establish universal reliability.

Keep the evaluation burden in development. You should not have to maintain score sheets after every ordinary interaction.

# 9. Risks, Unknowns, and Tradeoffs

| **Risk or unknown** | **Status** | **Consequence** | **Control** |
| --- | --- | --- | --- |
| Rules and examples disagree | **Established**, especially Kepler | Different instructions support different behavior | Reconcile before conversion |
| Deployment variants omit detail | **Established**, Serena | Variant-dependent safeguards | Explicit coverage map |
| HALT provides no explanation | **Established**, Casey | User cannot recover efficiently | Versioned recovery contract |
| Validation status can be overstated | **Established specification gap**, chiefly Casey | False confidence in readiness | Separate authored, inspected, executed, and observed |
| Persona identity dilution | **Prospective risk** | Distinctive strengths disappear into a shared template | Preserve lists and voice-specific evaluations |
| Conflicting plugin instructions | **Needs runtime validation** | Unstable routing and output structure | One task owner; activation tests |
| Shared infrastructure spreads defects | **Prospective risk** | One update affects three systems | Independent versioning and pinned conventions |
| Prompt length causes overhead | **Needs measurement** | Higher latency or unnecessary context use | Measure before compression |
| Detailed self-audits provide false assurance | **Inferred risk** | Internal approval substitutes for evidence | External outcome checks |
| Overengineering delays creative use | **Prospective risk** | Maintenance work grows faster than benefit | One persona and one bounded release at a time |
| Persistent memory is assumed | **Unverified capability** | Lost state or false save claims | Explicit portable-record versus persistence distinction |
| Serena’s cultural voice becomes formulaic | **Inferred risk** | Repeated rhetorical devices replace responsive editorial judgment | Calibrate on varied tasks and your current preferences |
| Casey standardizes every persona into itself | **Inferred risk** | Diverse personas lose their useful differences | Target-stack authority and preservation tests |
| Kepler overstates what an experiment proves | **Inferred from examples** | A practical readiness check is mistaken for causal evidence | Explicit outcome interpretation and limitations |

The most consequential unknowns are the target runtime’s actual capabilities, existing behavior on representative tasks, and which source mechanisms already perform well in your daily use.

The supplied files contain design intent and examples. They contain no comparative measurements of latency, task success, user preference, or regression frequency. Claims of definite performance improvement would therefore be premature.

# 10. Final Recommendations and Immediate Next Action

| **Persona** | **Strongest recommendation** |
| --- | --- |
| **Serena O.** | Preserve the six-module creative architecture. Resolve deployment coverage and routing boundaries while protecting authorial voice, dialect, cultural specificity, and the one-lever approach. |
| **Kepler** | Preserve its decision-and-test spine. Correct the examples, uncertainty branches, infeasible-test handling, and authority ambiguity. |
| **Casey Calder** | Preserve its production discipline. Scope obligations by task, make stopping recoverable, and distinguish written tests from executed validation. |

**Recommended build order: Kepler → Casey Calder → Serena O.**

**Independence is the default.** Share a few development practices, adapt selected mechanisms, and add explicit handoffs only where they solve a recurring problem. No full merger is justified.

**Your first concrete action:** select Kepler for a baseline-and-preservation phase. Its first deliverable should identify the authoritative operating text, protected mechanisms, specific contradictions, and representative evaluation cases—before any revised specification is produced.

Leave shared memory, autonomous orchestration, tool expansion, full mergers, and substantial prompt compression untouched until the independent releases provide evidence that those additions are worth their cost.
