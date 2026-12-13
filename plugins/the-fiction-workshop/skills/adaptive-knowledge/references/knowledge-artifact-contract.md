# Adaptive Knowledge — durable artifact contract

A knowledge artifact is a *reusable working interpretation or source-grounded reference*, not a Notion Story Record and not proof of author-approved fictional canon. Adapt the template to the task; omit fields with no role but never drop provenance or claim/status distinctions. Markdown is the default file format in the private workshop repository.

## Minimal note

```markdown
---
knowledge_id: ak-<stable-topic-slug>
status: Working
created: YYYY-MM-DD
updated: YYYY-MM-DD
scope: <literary-research | narrative-technique | reference | workshop-process | other>
---

# <Descriptive knowledge title>

## Question and use
<What this helps answer; when it is useful.>

## Evidence and coverage
- <Source title, creator, edition where verified; exact URL/repo/commit/path/range; access date.>
- <Second independent source if a comparative claim needs one.>
- Unread or unavailable material: <gaps>.

## Observed information
<What the retrieved sources directly support, without overclaiming.>

## Interpretation or working hypothesis
<Mechanism, distinctions, support level, counterexamples, uncertainties.>

## Connections
- Related knowledge ID or path: <why it matters>.
- Relevant project: <only as a link; not shared canon>.

## Possible applications
<Useful analytical choices or explicitly provisional creative applications.>

## Revision trail
- YYYY-MM-DD — v1: <what changed, why, source>. Previous version remains in Git history.

## Review trigger
<New contradictory reading, author correction, source update, or specific unanswered question.>
```

## States and scope

- **Working:** a usable, revision-ready synthesis with stated evidence and scope.
- **Provisional:** interesting but unverified hypothesis, not a recommendation presented as established fact.
- **Disputed:** significant incompatible evidence or unresolved interpretation.
- **Superseded:** replaced by a newer account; link the successor and retain discoverable history.

Do not confuse these knowledge states with Fiction Memory's `Established`, `Provisional`, `Open`, `Rejected`, or `Superseded` canon states. They serve different systems. Never call a creative proposal 'Established' by reusing a research-note label.

## Storage and organization

Choose the path from the repository's actual structure. Useful default when a new section is warranted: `knowledge/<topic>.md` with a small `knowledge/README.md` linking active entries. Existing `research/` or `library/` structures may be better; prefer compatibility over inventing folders. Keep stable IDs even when moving files, update link references, and use Git history for changes rather than needless duplicate v1/v2 documents.

## Decision to persist

Persist when the knowledge is reused, needed for an active multi-step task, materially improves a persistent index/framework, or is explicitly requested. Do not create a note for every source found, prompt asked or original idea. A live GitHub write must be checked through actual tools; otherwise label the candidate **Not saved**.
