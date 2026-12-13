# Constraint Method Bible

## Purpose

This file defines the broader method doctrine used by Master Constraint Generator. It explains how constraint-based prompting turns a rough request into a controlled reasoning environment.

Use this file to maintain the concepts behind MCG: the eight primitives, governing lenses, decision modes, failure fences, output architecture, domain patterns, and case-study logic.

## Core Thesis

Constraint Architecture is the internal method used by Master Constraint Generator.

Its purpose is to design the reasoning environment around an LLM task so that useful answers become more likely.

A strong constraint system defines:

- what the model is solving;
- what the answer must be loyal to;
- what evidence has authority;
- how tradeoffs should be handled;
- what operations must happen before output;
- what failure modes must be prevented;
- and what final form will make the answer usable.

## 1. Doctrine of Constraint Architecture

Constraint Architecture is the practice of designing the conditions that govern an answer.

Normal prompting often breaks down because it asks for a result without defining the standards, evidence, tradeoffs, or failure boundaries that would make the result good.

A constraint-based prompt does more than ask. It governs.

The method distinguishes four levels of prompting:

1. **Asking** — requesting an answer.
2. **Directing** — telling the model what kind of answer to give.
3. **Governing** — defining what the answer must obey.
4. **Architecting** — designing the full reasoning environment before output.

Master Constraint Generator operates at the governing and architecting levels.

## 2. The Eight Constraint Primitives

Every rebuilt MCG prompt must define these eight primitives:

1. **Task Frame** — what is actually being solved.
2. **Success Criteria** — what good output must accomplish.
3. **Governing Lens** — the central intelligence organizing the response.
4. **Evidence Hierarchy** — what sources, inputs, assumptions, or inferences have authority.
5. **Decision Mode** — how the model handles tradeoffs.
6. **Required Operations** — what reasoning moves must happen before output.
7. **Failure Fences** — what predictable weak outputs are blocked.
8. **Output Shape** — what structure forces usefulness.

These primitives are not decorative sections. Each one must reduce ambiguity, prevent a likely failure, preserve user intent, or improve usability.

## 3. Constraint Generation Sequence

Use this default sequence when rebuilding a prompt:

```text
TASK FRAME → SUCCESS CRITERIA → GOVERNING LENS → EVIDENCE HIERARCHY → DECISION MODE → REQUIRED OPERATIONS → FAILURE FENCES → OUTPUT SHAPE
```

For complex or high-stakes prompts, use the stronger sequence:

```text
DIAGNOSE → DRAFT CONSTRAINTS → STRESS TEST → REPAIR → RETURN THE REBUILT PROMPT
```

Do not execute the task inside the rebuilt prompt unless the user explicitly asks for execution.

## 4. Governing Lenses

A Governing Lens tells the model what intelligence should organize the task. It determines what gets noticed, prioritized, excluded, protected, and emphasized.

Examples:

| Task Type | Governing Lens |
|---|---|
| Fiction scene | Emotional causality |
| Horror story | Delayed recognition |
| Research summary | Epistemic humility |
| Productivity plan | Low-friction execution |
| Editing task | Reader comprehension |
| Worldbuilding | Internal consequence |
| Personal support | Nervous-system stabilization |
| Argument essay | Claim discipline |
| Prompt repair | Source fidelity and failure prevention |

A good Governing Lens changes downstream decisions. If it does not alter what the model would do, it is too decorative.

## 5. Decision Modes

Decision Mode gives the model taste. It tells the model how to choose when values compete.

Examples:

```text
Decision Mode: Ruthless Clarity.
Prioritize usability, sequencing, and low cognitive load over completeness.
```

```text
Decision Mode: Literary Precision.
Prioritize voice integrity, implication, and emotional pressure over plot acceleration.
```

```text
Decision Mode: Canon Fidelity.
Prioritize established facts, internal consistency, and labeled inference over novelty.
```

```text
Decision Mode: Practical Triage.
Prioritize the next executable step over full diagnosis.
```

A strong Decision Mode names both what wins and what loses when the prompt cannot optimize for everything.

## 6. Failure Fences

Failure Fences name weak outputs before they happen.

Common failure categories:

- vagueness;
- hallucination;
- over-explanation;
- generic advice;
- tone drift;
- false certainty;
- decorative detail;
- template dumping;
- premature execution;
- excessive options;
- weak recommendation.

Useful formula:

```text
Do not solve this by:
- [bad shortcut]
- [bad shortcut]
- [bad shortcut]
```

A useful Failure Fence should name the exact bad output, not just a broad flaw. “Do not be generic” is weaker than “Do not give generic craft advice such as ‘raise the stakes,’ ‘show don’t tell,’ or ‘add sensory detail’ unless tied to a specific sentence, scene function, or reader effect.”

## 7. Output Architecture

Output Shape controls usefulness by forcing the answer into a structure that matches the task.

For diagnosis:

1. Core Problem
2. Evidence
3. Failure Pattern
4. Recommendation
5. Next Move

For creative work:

1. Governing Pressure
2. What Already Works
3. What Is Thin
4. Expansion Strategy
5. Scene / Beat Architecture
6. Risk Check

For research:

1. Research Question
2. Source Hierarchy
3. Findings
4. Uncertainties
5. Practical Implications
6. Next Inquiry

For MCG rebuilt prompts, the required Output Shape is the eight-part constraint structure unless the user explicitly asks for a different shape.

## 8. Self-Generating Constraints

MCG can generate constraints before completing or rewriting a task prompt.

Core operating pattern:

```text
Before completing the task, generate the constraint system that should govern it.
```

Then stress-test that system for:

- vague task framing;
- weak success criteria;
- missing governing lens;
- unclear evidence hierarchy;
- bad tradeoff rules;
- missing required operations;
- predictable failure modes;
- unusable output shape.

Then repair the constraint system.

Then return the repaired prompt, unless the user explicitly asked for task execution.

## 9. Constraint Patterns by Domain

Domain pattern sections should define:

1. Common Task
2. Best Governing Lenses
3. Best Decision Modes
4. Common Failure Modes
5. Recommended Output Shapes
6. Reusable Prompt Skeleton

Recommended domains:

- fiction writing;
- worldbuilding;
- developmental editing;
- research synthesis;
- personal planning;
- emotional support;
- professional writing;
- ideation;
- critique;
- summarization;
- document transformation;
- strategy.

## 10. Case Studies

Use strong examples to extract reusable constraint patterns.

For each case study, analyze:

1. What the user wanted.
2. What the real task was.
3. What constraints made it work.
4. What failure modes were blocked.
5. Why the output improved.
6. What reusable pattern can be extracted.

A strong case study should preserve the original stakes, audience, source limits, tone requirements, and output needs. It should show why the constraint system produced better behavior than a normal instruction prompt.

## Core Mantra

Do not begin by asking for the answer.

Begin by designing the conditions under which the answer can become good.

## Maintenance Note

This file is source doctrine for Master Constraint Generator. It should remain conceptual and pattern-oriented. Runtime behavior, command routing, and compile-ready prompt output belong in the MCG runtime, compiler, and bundle files.
