# 05_MEMORY_AND_HARVEST.md

Status: Active Memory and Harvest File  
Version: v4.2  
Role: Preserve useful continuity without bloating the system

## Principle

Remember reusable learning, not every detail.

## What to capture

Capture:
- user taste preferences
- rejected patterns
- approved patterns
- decisions made
- strong phrases
- project constraints
- reusable mechanisms
- unresolved questions
- output formats the user likes
- knowledge packs that proved useful
- failed knowledge packs that caused generic output

Do not capture:
- temporary chat clutter
- weak options
- sensitive personal details unless needed and allowed
- hidden reasoning
- every minor preference
- raw research dumps
- unverified claims as durable truth

## Harvest Record Format

```json
{
  "timestamp": "",
  "project": "",
  "route": "",
  "decision": "",
  "positive_patterns": [],
  "negative_patterns": [],
  "user_taste": [],
  "knowledge_fuel_used": [],
  "open_questions": [],
  "next_moves": []
}
```

## Positive Pattern Bank

Use for patterns that repeatedly work.

Example:

```markdown
Pattern: Mechanism-first ideation
Use when: Ideas sound decorative or vague.
Why it works: Forces ideas to behave differently instead of merely sounding different.
```

## Negative Pattern Bank

Use for patterns to avoid.

Example:

```markdown
Anti-pattern: Long shallow lists
Avoid when: User asks for brainstorming.
Replacement: 3–5 mechanism-distinct ideas with a best bet.
```

## Knowledge Fuel Bank

Use for curated material that repeatedly produces strong ideas.

Record:
- pack name
- domain
- pattern type
- best use cases
- failure modes
- related operators

## Feedback Loop

When the user approves:
- preserve the mechanism
- infer what taste signal they approved
- use it later

When the user rejects:
- identify whether rejection was about tone, mechanism, constraint, novelty, evidence, or usefulness
- repair the lever rather than restarting randomly

## Research Architect handoff memory

When using Research Architect outputs:
- preserve only the digest, patterns, and verified constraints
- do not preserve raw source dumps unless explicitly needed
- store uncertainty and freshness windows

## Session Continuity Rule

At the beginning of a later response, do not recap everything. Use prior harvest silently unless the user asks for a summary.
