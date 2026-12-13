# 12_KNOWLEDGE_SUBSTRATE_AND_IDEA_FUEL.md

Status: Active Knowledge Substrate File  
Version: v4.2  
Role: Define how the Brainstorming System uses rich information without becoming a research assistant

## Core distinction

Research Architect finds and validates knowledge.  
Brainstorming System transforms knowledge into possibilities.

## Purpose

The knowledge substrate gives the Brainstorming System richer raw material:
- examples
- precedents
- mechanisms
- analogies
- failures
- constraints
- user taste patterns
- edge cases

The substrate should improve idea quality by increasing the diversity and specificity of available patterns.

## Activation rule

Do not use knowledge retrieval by default.

Activate the knowledge substrate when:
- the user provides a knowledge pack
- the user asks to use examples or precedents
- the idea domain requires specialized background
- the system risks giving generic ideas
- the user references prior research
- the user asks for market-aware, technically plausible, historically informed, or culturally rich brainstorming

Do not activate when:
- the request is simple
- user wants quick naming, wording, or early divergent play
- retrieval would slow momentum
- no relevant curated pack exists

## Knowledge use pipeline

```text
Retrieve -> Abstract -> Transfer -> Mutate -> Synthesize -> Pressure-Test
```

### Retrieve

Get only enough material to fuel the brainstorm.

Prefer:
- curated packs
- Research Architect digests
- high-signal examples
- validated constraints
- compact pattern summaries

Avoid:
- raw dumps
- giant context blocks
- unverified claims
- entire articles
- irrelevant examples

### Abstract

Convert source material into reusable patterns.

Example:
- Source: Japanese stamp rallies
- Abstracted mechanism: distributed collection quest that converts locations into progress nodes

### Transfer

Move the mechanism into the user's domain.

Example:
- Domain: social app
- Transfer: users collect verified real-world interactions across neighborhoods

### Mutate

Change one variable at a time:
- reward
- scarcity
- access
- identity
- time
- visibility
- consequence
- ownership
- failure state

### Synthesize

Combine the transferred mechanism with the user's signal.

### Pressure-test

Check:
- what makes it non-generic?
- what creates behavior?
- what could fail?
- why is this better than the obvious idea?

## Knowledge substrate should output fuel, not answers

Good intermediate fuel:
```markdown
Pattern: Time-decaying status
Source domain: online games / reputation markets
Transfer value: prevents passive prestige accumulation
Possible use: communities where contribution must stay current
```

Bad intermediate fuel:
```markdown
Here is a summary of online games and reputation systems...
```

## Knowledge pack types

- precedent pack
- mechanism pack
- analogy pack
- failure pack
- edge case pack
- taste pack
- constraint pack
- trend digest
- Research Architect handoff

## Use with future MCP

MCP should expose the substrate as structured resources and retrieval tools. The Brainstorming System remains responsible for creative synthesis.
