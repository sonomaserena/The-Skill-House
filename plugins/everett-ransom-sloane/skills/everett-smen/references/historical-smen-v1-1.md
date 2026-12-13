# Specification: Structured Modular Engineering Notes (SMEN) v1.1

*v1.1: restores the flowchart, adds non-sequential shapes, an optional decision record, source/inference marking, open questions, note links, and checkable cues.*

**Standard Operating Procedure & Note-Taking Framework**

## 1. Objective

The **Structured Modular Engineering Notes (SMEN)** framework is a standardized, high-density note-taking and documentation specification. It bridges the gap between **academic retention frameworks** (such as the Cornell Note-Taking System) and **technical system architecture specifications** (such as Request for Comments [RFC] and Architecture Decision Records [ADR]).

The goal of SMEN is to convert complex, multi-layered concepts—such as multi-agent LLM pipelines, computational linguistics, system architectures, and mathematical logic—into modular, highly scannable, and actionable reference assets.

## 2. Why SMEN is Effective

Standard prose notes suffer from low information density, high cognitive load, and poor review efficiency. SMEN solves these issues through four core design principles:

- **Instant Scannability (Zero-Friction Review):** Employs rigid header hierarchies, comparison tables, and visual callout blocks to eliminate "walls of text."
- **Dual Cognitive Utility:** Functionally structured to support both **active studying** (learning/memorization) and **technical execution** (building/implementation).
- **Deterministic Layout:** Information is categorized by *function* (Taxonomy, Pipeline Logic, Edge Cases) rather than arbitrary chronological writing.
- **Diagram-Driven Logic:** Replaces verbal process explanations with lightweight ASCII flowcharts, reducing cognitive friction when mapping workflows.

## 3. Best Used For

SMEN is specifically engineered for complex, multi-variable technical and analytical domains:

- **System & Software Architecture:** Mapping microservices, API specifications, and database models.
- **LLM & AI Prompt Engineering:** Documenting multi-agent orchestrations, routing layers, and system prompt specs.
- **Technical Research & Study:** Summarizing research papers, complex linguistic models, or mathematical frameworks.
- **Product & Engineering RFCs:** Drafting product specs, architectural decision records, and API designs.

## 4. Official SMEN Template

Copy and paste the template below to initiate a SMEN document. Sections marked *(Optional)* can be deleted outright when they don't apply.

````
# [Module Code / Title]: [Short Descriptive Name]

> **Executive Summary:** [Provide a concise, 2-3 sentence overview of the core framework, hypothesis, or architecture.]
>
> **Domain / Tags:** `#DomainName` `#SystemDesign` `#Research`
>
> **Status:** `[Draft | Review | Final]` | **Last Updated:** [YYYY-MM-DD]
>
> **Source:** [Paper, book, doc, or link this note is built from; `Original` if it's your own design] *(Optional)*
>
> **Links:** Depends on `[Module Code]` · Related `[Module Code]` *(Optional; omit if standalone)*

---

## 1. Domain Taxonomy & Core Concepts
| Pillar / Element | Functional Description | Primary Metrics / Focus | Risk / Failure Mode Mitigated |
| :--- | :--- | :--- | :--- |
| **01. [Element]** | [Short definition] | [Key evaluation criteria] | [What breaks if missing; for study topics, the misunderstanding it prevents] |
| **02. [Element]** | [Short definition] | [Key evaluation criteria] | [What breaks if missing; for study topics, the misunderstanding it prevents] |

---

## 2. System Architecture & Processing Pipeline

### 2.1 Visual Execution Flow
**Shape:** `[Pipeline | Dependency Map | Hierarchy | N/A: not sequential]`

```
[ Input Layer ] ──► [ Processing / Routing Layer ] ──► [ Output / Execution ]
       │                           │                              │
       ▼                           ▼                              ▼
(Data Prepping)          (Multi-Agent / Rules)           (Formatted Result)
```

### 2.2 Layer Breakdown
* **Layer 1: Input / Ingestion:** [Brief specification of input requirements, or the first level of the hierarchy / map]
* **Layer 2: Evaluation / Processing:** [Core transformation logic, or the next level down]
* **Layer 3: Output / Synthesis:** [Format, schema, or expected output, or what the structure lets you conclude]

> 💡 **Insight:** [The one idea that makes this structure click, the thing you'd say if you had one breath to explain it] *(Optional)*

---

## 3. Technical Specifications & Guardrails

### 3.1 Hard Constraints
1. **Rule 1:** [Deterministic rule or constraint; for study topics, an invariant, axiom, or condition that always holds]
2. **Rule 2:** [Deterministic rule or constraint; for study topics, an invariant, axiom, or condition that always holds]

### 3.2 Edge Cases & Fallbacks
> ⚠️ **Warning / Edge Case:** [Identify potential failure mode or edge case]
> * **Mitigation Protocol:** [How the system or student should address it]

### 3.3 Decision Record *(Optional; delete, or write "N/A" with a reason, if this note records no choice)*
| Decision | Chosen | Rejected Alternatives (and why) | Revisit If |
| :--- | :--- | :--- | :--- |
| [The question that had to be settled] | [What was picked] | [Each losing option and the reason it lost] | [The condition that would reopen this] |

### 3.4 Open Questions & Unknowns *(Optional)*
- [ ] [Something the source doesn't answer, or you haven't verified yet]

---

## 4. Review & Self-Testing Cues (Cornell Cues)
| Cue | Question | Answer In | Must Mention |
| :--- | :--- | :--- | :--- |
| **Q1** | [Targeted cue question to test recall of Section 1] | §1 | [The 2-4 terms a correct answer can't leave out] |
| **Q2** | [Targeted cue question to test recall of Section 2] | §2.1 | [The 2-4 terms a correct answer can't leave out] |
| **Q3** | [Targeted cue question to test a constraint, edge case, or decision] | §3.x | [The 2-4 terms a correct answer can't leave out] |
````

## 5. How to Use SMEN (Step-by-Step)

### Step 1: Initialize the Metadata Block

Fill out the title, executive summary, domain tags, and status. The summary must be brief enough to explain the entire document in under 15 seconds.

If the note is built from someone else's work, name it on the **Source** line. From then on, unmarked statements mean *the source says this*, and anything you concluded yourself gets an inline `[inf]` tag. If this note only makes sense after another one, or was split off from one, record it on the **Links** line using the other note's module code.

### Step 2: Tabulate the Taxonomy (Section 1)

Convert definitions, component roles, or key terms into a **Markdown Table**. Force yourself to define:

1. What it is (*Description*)
2. How it's measured (*Metrics*)
3. Why it matters (*Risk Mitigated*)

For a study topic, read *Risk Mitigated* as the specific confusion or wrong answer you'd fall into without this element. "Without Quantity, you can't explain why *some* implies *not all*" is a good entry; "important for understanding" is not.

### Step 3: Draw the Execution Flow (Section 2)

Map any sequential logic, multi-stage pipeline, or operational workflow using **ASCII flowcharts**. Keep boxes focused on inputs, processes, and outputs.

Not every subject flows left to right. Pick the **Shape** that matches the material and draw that instead:

- **Pipeline:** data or control moves through stages in order. Use the default diagram.
- **Dependency Map:** nothing "runs," but some ideas can't be understood before others, as with lemmas feeding a proof. Arrows mean *is required by*.
- **Hierarchy:** one principle branches into parts, as with a grammar or a classification scheme. Draw it as a tree.
- **N/A: not sequential:** the concepts sit side by side and the Section 1 table already holds the structure. Write the line, add one sentence on why, and delete 2.2.

```
Dependency Map                     Hierarchy
[ Lemma A ]──┐                     Root Principle
             ├──► [ Theorem ]      ├── Part 1
[ Lemma B ]──┘                     ├── Part 2
                                   └── Part 3
```

For a map or hierarchy, 2.2 describes levels or nodes instead of processing layers.

### Step 4: Isolate Constraints & Edge Cases (Section 3)

Do not blend rules into descriptive prose. Use numbered lists for **Hard Rules** and blockquotes (> ⚠️) for **Edge Cases & Guardrails**.

When the note captures a choice (yours, a team's, or a paper author's), fill in the **Decision Record**, including the options that lost. Those are the first thing you'll forget and the first thing someone will propose again. Anything you couldn't resolve goes in **Open Questions** as a checkbox, so a later pass can tick it off rather than rediscover it. Skip both for a plain concept note.

### Step 5: Add Cornell Recall Cues (Section 4)

Formulate 3–5 high-yield self-testing questions based on the content. Use these during review sessions to test active recall without re-reading the whole document.

Point each cue at the section that answers it, and list the few terms a correct answer has to contain. During review, cover the last two columns, answer aloud, then check. A miss sends you straight to one section instead of back through the whole note.

## 6. Pro Note-Taking Tips for Maximum Quality

1. **The "Table-First" Rule:** If you are listing three or more items that share common properties (e.g., categories, tools, or techniques), convert them into a comparison table immediately.
2. **Keep Diagrams Monospaced:** Always wrap ASCII flowcharts inside code blocks (```) to ensure consistent font width and alignment across screen sizes.
3. **Use Explicit Visual Cues:**
   - Use > ⚠️ for warnings, failure modes, or edge cases.
   - Use > 💡 for key insights, mathematical intuition, or breakthrough concepts.
   - Use bold text (**term**) strictly for primary keywords to anchor visual scanning.
   - Use `[inf]` inline to mark your own inference in a note that has a Source.
4. **Maintain Atomicity:** Each SMEN document should cover *one* cohesive module, architecture, or research paper. If a document grows too long, split it into modular sub-files (e.g., SMEN-01: Acoustic Analysis, SMEN-02: Pragmatic Auditing) and connect them through each file's **Links** line.

---
---

# Example Note (SMEN v1.1)

````
# LING-04: Grice's Cooperative Principle & the Maxims

> **Executive Summary:** Listeners assume speakers are cooperating, so they read meaning into what's said beyond the literal words. Four maxims describe what "cooperative" means. Openly breaking one is how speakers imply things without saying them.
>
> **Domain / Tags:** `#Pragmatics` `#Linguistics` `#Research`
>
> **Status:** `Review` | **Last Updated:** 2026-10-20
>
> **Source:** Grice, H. P. (1975). "Logic and Conversation." In Cole & Morgan (eds.), *Syntax and Semantics 3: Speech Acts*.
>
> **Links:** Related `LING-05` (Relevance Theory)

---

## 1. Domain Taxonomy & Core Concepts
| Pillar / Element | Functional Description | Primary Metrics / Focus | Risk / Failure Mode Mitigated |
| :--- | :--- | :--- | :--- |
| **01. Quantity** | Say as much as needed, no more | Informativeness | Can't explain why "some passed" implies "not all did" |
| **02. Quality** | Say only what you believe true and can back up | Truthfulness, evidence | Can't explain why irony registers as irony |
| **03. Relation** | Be relevant | Fit to the talk's purpose | Can't explain how a non-answer still answers |
| **04. Manner** | Be clear, unambiguous, brief, orderly | Form, not content | Can't explain why "she married and got pregnant" implies sequence |

---

## 2. System Architecture & Processing Pipeline

### 2.1 Visual Execution Flow
**Shape:** `Hierarchy`

```
Cooperative Principle
├── Quantity
├── Quality
├── Relation
└── Manner
      │  speaker openly flouts one
      ▼
Listener infers an implicature
```

### 2.2 Layer Breakdown
* **Layer 1: Principle:** Contribute what the conversation's purpose requires.
* **Layer 2: Maxims:** The four categories in §1.
* **Layer 3: Inference:** A visible breach plus assumed cooperation yields implied meaning.

> 💡 **Insight:** The maxims aren't rules people obey. They're assumptions listeners hold, which is exactly why breaking one in plain sight communicates.

---

## 3. Technical Specifications & Guardrails

### 3.1 Hard Constraints
1. **Cooperation is presumed:** No assumption of cooperation, no implicature.
2. **Cancellability:** An implicature can be withdrawn without contradiction ("Some, in fact all, passed").

### 3.2 Edge Cases & Fallbacks
> ⚠️ **Warning / Edge Case:** A covert *violation* (lying, quietly withholding) is not a *flout*. It misleads instead of implying.
> * **Mitigation Protocol:** Ask whether the speaker means to be caught breaking the maxim. Only a flout does.

### 3.3 Decision Record
N/A: study note, no choice recorded.

### 3.4 Open Questions & Unknowns
- [ ] Do the maxims hold across cultures? Keenan (1976) on Malagasy says Quantity doesn't. Not yet read.
- [ ] [inf] An over-hedged LLM answer breaks Quantity and Manner at once. Worth testing as an output-audit check.

---

## 4. Review & Self-Testing Cues (Cornell Cues)
| Cue | Question | Answer In | Must Mention |
| :--- | :--- | :--- | :--- |
| **Q1** | Why does "some passed" suggest "not all"? | §1 | Quantity, informative |
| **Q2** | What turns a broken maxim into meaning? | §2.1 | flout, cooperation assumed |
| **Q3** | How do you tell a lie from an implicature? | §3.2 | covert vs. open |
````
