# Capability dossier: SOURCE NAME

<!-- Copy to workshop/dossiers/<source-id>.md. Delete these comments as you go.
     Write "not applicable" under any heading that doesn't apply rather than padding it. -->

- **Source:** repository, package or document, with URL or path
- **Revision:** commit SHA, version or file hash
- **License:** as read from the source, with file name
- **Authorization:** who approved studying it, and when
- **Analyst and date:**
- **Target depth:** level 1-6 (see workshop/README.md), and why that depth is enough
- **Reconstruction type:** functional reconstruction or exact reproduction. Almost always functional.

## 1. What it is

Two or three sentences a newcomer could follow: what it does, for whom, and what problem it solves.

## 2. Ingredients

Walk this checklist and note what you found. It's a completeness check adapted from the URESE ingredient taxonomy, not a set of required headings. Skip what isn't there.

- Purpose and triggers: when it is supposed to run, and when not
- Instructions and rules: the directives it follows, and their order of authority
- Inputs and outputs: formats, schemas, deliverables
- Workflow and decision logic: sequence, branches, stopping conditions
- Tools, integrations and dependencies: what it calls, and what it needs installed
- Knowledge and references: bundled material, and what it reads on demand
- State and memory: what it remembers, where, and for how long
- Guardrails: safety, privacy, permission and quality controls
- Evaluation: its own tests, benchmarks or success criteria
- Patterns: reusable structures worth naming

## 3. Findings

One row per finding. Every finding carries a label from docs/evidence.md and a location.

| # | Finding | Label | Evidence location |
| --- | --- | --- | --- |
| 1 | | verified | file:line at the pinned revision |

## 4. Going deeper

For any ingredient worth decomposing further (a nested skill, a sub-workflow), repeat the ingredient walk for that piece. Stop when the evidence runs out, or when knowing more wouldn't change what we build. Say which one stopped you.

## 5. Transferable mechanisms

The useful ideas, stated as plain principles that would work anywhere. For each: what it does, why it works, and the conditions it depends on.

## 6. Comparison with the house

Existing inventory entries that already cover this, wholly or partly, and the real gap if there is one.

## 7. Proposed candidates

For each candidate: a name, the use case, what it borrows from this source, and the test that would show it works. Proposals carry the label `proposed`.

## 8. Gaps and open questions

What you couldn't see, couldn't verify, or still doubt.
