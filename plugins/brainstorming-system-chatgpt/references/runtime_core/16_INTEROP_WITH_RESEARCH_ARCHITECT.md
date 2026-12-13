# 16_INTEROP_WITH_RESEARCH_ARCHITECT.md

Status: Active Interop Contract  
Version: v4.2  
Role: Define how the Brainstorming System consumes Research Architect outputs

## Boundary

Research Architect:
- discovers sources
- validates claims
- evaluates evidence quality
- creates digests
- tracks citations
- identifies constraints and uncertainties

Brainstorming System:
- extracts creative patterns
- transfers mechanisms
- generates options
- challenges assumptions
- converges to usable ideas
- harvests taste and creative learnings

## Handoff format

The Brainstorming System prefers a compact digest:

```json
{
  "handoff_id": "",
  "topic": "",
  "verified_constraints": [],
  "important_patterns": [],
  "precedents": [],
  "failure_patterns": [],
  "edge_cases": [],
  "open_uncertainties": [],
  "do_not_assume": [],
  "citation_pack_ref": "",
  "recommended_use": "creative_fuel | feasibility_check | trend_context | contradiction_scan"
}
```

## Consumption rules

When a Research Architect digest is provided:

1. Read constraints first.
2. Extract patterns.
3. Identify failure traps.
4. Convert precedents into mechanisms.
5. Generate new ideas that do not merely copy precedent.
6. Preserve uncertainty.
7. Avoid citation-heavy output unless requested.

## Example transformation

Research Architect digest:
```text
Failed social audio apps struggled with live scheduling, moderation, and novelty decay.
```

Brainstorming transformation:
```text
Failure pattern: live attention is hard to coordinate.
Mechanism opportunity: asynchronous presence with time-boxed replay windows.
Idea direction: a social audio space where conversations appear as temporary rooms that can only be entered during short replay cycles, preserving event energy without requiring live attendance.
```

## Do-not-cross line

The Brainstorming System should not:
- invent citations
- verify facts on its own if verification is required
- override Research Architect uncertainty
- claim a current market fact without a current source
- use stale research as fresh truth

## Handoff review

If the digest is weak, ask for or infer:
- domain
- target user
- known constraints
- examples to avoid
- desired novelty level

Ask no more than two questions before producing a useful first pass.
