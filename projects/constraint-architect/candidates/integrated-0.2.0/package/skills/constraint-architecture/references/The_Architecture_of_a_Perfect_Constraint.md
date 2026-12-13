# The Architecture of a Perfect Constraint

> **Source Status:** SUPPORTING DOCTRINE  
> **Runtime Authority:** NO. Use this file to understand constraint design. Use `MASTER.md` for runtime behavior.  
> **Patch:** PLIA hardening patch, 2026-05-08.


## Purpose

This file defines the governing anatomy of a strong constraint. It is supporting doctrine for the Constraint Architect Project because it explains what a constraint is, what pieces it must contain, and how those pieces turn a vague request into a controlled reasoning environment.

A perfect constraint does not merely tell an LLM what to produce. It tells the model how to think, what to ignore, what counts as evidence, what tradeoffs to honor, what weak outputs to block, and what final shape the answer must take.

## Core Principle

A perfect constraint is a thinking boundary.

It answers five hidden questions for the model:

1. What is the real task?
2. What material governs the answer?
3. What kind of reasoning should be used?
4. What failure modes are forbidden?
5. What exact form should the answer take?

When those five questions are answered clearly, the model becomes more useful because it has fewer default behaviors available. It cannot simply summarize, flatter, generalize, or improvise around the user’s actual need.

## Why Normal Prompting Breaks Down

Normal prompting often fails because it asks for an outcome without defining the conditions that would make the outcome good.

A weak prompt says:

> Help me improve this story.

That leaves the model free to default to generic advice, broad praise, plot suggestions, or familiar craft language.

A stronger constraint says:

> Diagnose the craft problem preventing this vignette from expanding into a 4,000–5,000 word story without padding.

The stronger version gives the model a problem to solve. It defines the scale, the failure risk, and the kind of judgment required.

The issue is not that the model lacks ability. The issue is that, without constraints, the model has too many plausible ways to answer and will often choose the safest, smoothest, most generic path.

## The Anatomy of a Strong Constraint

The runtime Constraint Architect uses eight mechanical parts:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

## 1. Task Frame

The Task Frame tells the model what job it is actually doing beneath the surface request.

Weak:

> Help me improve this story.

Strong:

> Diagnose the craft problem preventing this vignette from expanding into a 4,000–5,000 word story without padding.

The strong version gives the model a specific problem, not a topic to chat about.

A good Task Frame should clarify:

- the real object of work,
- the hidden problem,
- the desired transformation,
- and what kind of output would count as useful.

Useful forms:

```markdown
The real task is not [surface request].
The real task is [deeper work the model must perform].
```

```markdown
Treat this as a [diagnosis / conversion / extraction / synthesis / pressure test / design task], not as a [generic summary / rewrite / brainstorming exercise].
```

## 2. Success Criteria

Success Criteria define what the answer must accomplish to be useful.

They prevent the model from optimizing for surface polish when the user needs structural force, source fidelity, strategic clarity, emotional credibility, or operational next steps.

Weak:

> Make it good.

Strong:

> A successful output must preserve the narrator’s misreading, sharpen the scene’s emotional causality, and identify where expansion would create pressure rather than padding.

A useful Success Criteria section should include three to six criteria that are concrete enough to test.

Good success criteria often name:

- the required transformation,
- the standard of fidelity,
- the intended use,
- the audience or reader effect,
- the unacceptable weak version,
- and the decision the output must enable.

## 3. Governing Lens

The Governing Lens is the deepest constraint. It tells the model what intelligence should organize the answer.

Example:

> Treat Walt Calder as the governing narrative intelligence of the rewrite, not just the speaker of the sentences.

This works because it changes every downstream choice. The model must now think through perception, omission, misreading, pacing, voice, and what the narrator is capable of noticing.

General form:

```markdown
Treat [X] as the governing intelligence of the task. This means it controls what gets noticed, prioritized, excluded, and emphasized.
```

Examples:

- Treat emotional credibility as the governing intelligence of this scene.
- Treat reader trust as the governing intelligence of this essay revision.
- Treat user friction as the governing intelligence of this onboarding flow.
- Treat epistemic humility as the governing intelligence of this research summary.
- Treat sensory load as the governing intelligence of this room-cleaning plan.
- Treat source fidelity as the governing intelligence of this prompt rebuild.

A good Governing Lens should not be decorative. It should change the model’s decisions.

## 4. Evidence Hierarchy

The Evidence Hierarchy tells the model what information has authority.

This prevents source flattening, invented support, and “blend everything into a smooth answer” behavior.

General form:

```markdown
Use sources in this order of authority:

1. [Highest authority]
2. [Secondary context]
3. [Optional framework / theory / context]
4. [Model inference, only when labeled]
```

Add a label protocol when source discipline matters:

```markdown
Label claims as:

- [Source-grounded]
- [Pattern-derived]
- [Inferred design]
- [Open choice]
- [Missing source]
- [Conflict]

For runtime outputs, use the canonical claim-status labels from `MASTER.md` only.
```

This is one of the strongest anti-hallucination constraints available because it forces the model to separate what is known, what is extrapolated, and what remains undecided.

A strong Evidence Hierarchy should clarify:

- which source controls if materials conflict,
- what the model may infer,
- when uncertainty must be named,
- and what must not be invented.

## 5. Decision Mode

Decision Mode tells the model how to choose when values compete.

Without Decision Mode, the model often defaults to more ideas, more drama, more balance, more explanation, or more polish. A Decision Mode gives it taste and judgment.

General form:

```markdown
Decision Mode: [Mode Name]

Prioritize [A], [B], and [C] over [tempting but lower-priority thing].
```

Examples:

```markdown
Decision Mode: Ruthless Clarity.
Prioritize usability, sequencing, and low cognitive load over completeness.
```

```markdown
Decision Mode: Literary Precision.
Prioritize voice integrity, implication, and emotional pressure over plot acceleration.
```

```markdown
Decision Mode: Practical Triage.
Prioritize the next executable action over full diagnosis.
```

```markdown
Decision Mode: Canon Fidelity.
Prioritize source loyalty, internal logic, and contradiction preservation over novelty.
```

A good Decision Mode must create a painful tradeoff. It should tell the model what to sacrifice when it cannot maximize everything.

## 6. Required Operations

Required Operations tell the model what kind of reasoning work must happen before the final output.

Strong constraints use precise verbs:

- diagnose
- extract
- rank
- compare
- classify
- pressure-test
- synthesize
- translate into action
- identify failure modes
- produce a usable structure

Weak:

> Analyze this.

Strong:

> Do not summarize the material. Extract only the mechanics that materially change the rewrite.

General form:

```markdown
Required Operations:

1. Diagnose [specific problem].
2. Extract [specific usable material].
3. Compare [relevant options or tensions].
4. Identify [risks, gaps, or failure modes].
5. Translate findings into [usable output].
```

Required Operations prevent the model from jumping straight to surface execution.

## 7. Failure Fences

Failure Fences are the “Do Not” constraints.

They work best when they name the exact bad output the model is likely to produce.

Weak:

> Avoid being vague.

Strong:

> Do not produce a generic three-part overview that summarizes the topic without making a decision.

Useful Failure Fences name specific weak outputs such as:

- lore summary,
- general praise,
- closed supernatural explanation,
- academic display,
- generic backstory,
- decorative atmosphere,
- invented canon,
- corporate polish,
- empowerment-content flattening,
- vague “complexity” language,
- aesthetic description without narrative function.

General form:

```markdown
Do not solve this by:

- [specific bad shortcut]
- [specific generic structure]
- [specific invented or unsupported move]
- [specific wrong tone or frame]
```

Every Failure Fence should answer:

> What exact weak output is likely, and what must the model do instead?

Good Failure Fences are predictive. They hunt the bad answer before it appears.

## 8. Output Shape

Output Shape defines the exact structure of the final answer.

This is where many prompts stop too early. A model may understand the task and still produce a wandering answer if the output shape is unspecified.

General form:

```markdown
Produce the answer in these exact sections:

1. [Section 1]
2. [Section 2]
3. [Section 3]
4. [Section 4]
```

For complex work, add field requirements:

```markdown
For each item, include:

- Purpose
- New information
- Risk
- Recommendation
- Why it earns its place
```

Fields like “Why it earns its place” are especially strong because they force justification instead of list-making.

## The Universal Constraint Template

Use this for almost any task:

```markdown
Task:
[What I want done.]

Objective:
[What the output must help me accomplish.]

Task Frame:
The real task is [deeper job beneath the surface request].

Success Criteria:
A successful output must:
- [criterion 1]
- [criterion 2]
- [criterion 3]

Governing Lens:
Treat [X] as the governing intelligence of the task. This means the answer should prioritize [what gets noticed], [what gets excluded], and [what counts as success].

Inputs / Evidence Hierarchy:
Use the provided material in this order:
1. [Primary source]
2. [Secondary source]
3. [Framework / theory / context]
4. [Model inference, only when labeled]

If something is not supported, label it as:
- [Source-grounded]
- [Inferred design]
- [Open choice]
- [Missing source]
- [Conflict]

Decision Mode:
Prioritize [A], [B], and [C] over [lower-priority temptation].

Required Operations:
- Diagnose the real problem.
- Extract only what materially changes the task.
- Translate analysis into usable decisions.
- Rank or recommend when multiple options exist.

Failure Fences:
Do not:
- [specific bad output]
- [generic shortcut]
- [invented material]
- [wrong tone / mode]

Deliverable:
Produce these exact sections:
1. [Section 1]
2. [Section 2]
3. [Section 3]
4. [Section 4]

Quality Bar:
A successful answer should be [specific], [usable], [well-prioritized], and [faithful to constraints].

End with one concrete next move.
```

## The Faster Version

Use this when speed matters:

```markdown
I need help with [task].

Success means:
- [criterion 1]
- [criterion 2]
- [criterion 3]

Prioritize [A] over [B].

Do not:
- [specific bad output 1]
- [specific bad output 2]
- [specific bad output 3]

Use this structure:
1. Diagnosis
2. Best options
3. Risks
4. Recommendation
5. Next move
```

## The Auto-Constraint Method

Use this when you want the model to generate the constraints before completing a task.

### Step 1: Give the raw desire

Example:

> I want help expanding this story.

### Step 2: Ask the model to infer the constraint system first

Instead of asking for the finished answer, ask:

> Before doing the task, build the constraint system that should govern the task.

### Step 3: Make it output constraints before execution

The model should produce:

1. Task Frame
2. Success Criteria
3. Governing Lens
4. Evidence Hierarchy
5. Decision Mode
6. Required Operations
7. Failure Fences
8. Output Shape

Then it can perform the work.

## Copy/Paste Auto-Constraint Prompt

```markdown
I want you to build the constraints for this task before completing it.

Raw task:
[Insert what I want.]

Available materials:
[Insert files, notes, context, examples, goals, or say “none.”]

First, generate a constraint system with these sections:

1. Task Frame
Define what the task is actually asking for beneath the surface.

2. Success Criteria
List 3–6 criteria that would make the result genuinely useful.

3. Governing Lens
Choose the single governing intelligence that should organize the answer. Explain what it controls: what gets noticed, prioritized, excluded, and emphasized.

4. Evidence Hierarchy
Define what information should govern the answer first, second, and third. If information is missing, label it instead of inventing it.

5. Decision Mode
Define how tradeoffs should be handled. Use this format: Prioritize [A], [B], and [C] over [tempting but weaker priority].

6. Required Operations
List the reasoning moves needed for the task: diagnose, extract, compare, rank, synthesize, pressure-test, translate into action, etc.

7. Failure Fences
Name the most likely bad outputs and forbid them specifically.

8. Output Shape
Design the exact structure the final answer should use.

After generating the constraint system, complete the task using that system.
```

## The Real Secret

The strongest constraints usually include one governing lens and one decision hierarchy.

Example:

```markdown
Governing Lens: Treat reader trust as the central problem.
Decision Mode: Prioritize clarity and emotional causality over surprise.
```

That pair alone improves most outputs because it tells the model what it is loyal to and what it should sacrifice.

The clean formula:

```markdown
Make the model know:
- what it is solving,
- what it is loyal to,
- what it must ignore,
- how it should choose,
- and what shape the answer must take.
```

That is the craft. Once you see it, you can build constraints for anything.
