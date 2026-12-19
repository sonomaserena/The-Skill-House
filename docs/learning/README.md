# Institutional learning

This is where the house keeps what it has learned the hard way, so the next session doesn't have to learn it again. It is the M3 deliverable in the [completion work plan](../blueprint/05-completion-work-plan.md#m3--institutional-learning): a small lesson collection, a way to find the right lesson at the right moment, and a rule for correcting lessons that turn out wrong.

It isn't a memory database and it doesn't retrain anything. It's one JSON file that any session can read, and a short script that searches it.

## What a lesson is

A lesson is something a past assignment taught that would change what a future one does. "Reasoning tokens count against the output cap" is a lesson, because the next person who sizes a cap will size it differently. "The M8 pilot ran on 2026-12-15" is not, because it changes nothing anyone does next. That belongs in the handoff.

Each lesson in [lessons.json](lessons.json) carries:

- **id and title:** `L-` and three digits, plus a title someone could act on from the list view alone.
- **kind:** `founder-guidance` for something the founder told the house, `practice` for a way of working that held up, `method` for an evaluation or engineering technique, and `pitfall` for a trap someone walked into.
- **lesson:** two to five plain sentences that say what happened and what to do about it.
- **applies_to:** tags that say when to reach for it. The eight operating modes (`discovery`, `investigation`, `creation`, `synthesis`, `evolution`, `evaluation`, `portfolio-review`, `distribution`) come first, plus a few working tags such as `budget`, `testing`, `custody` and `continuity`.
- **evidence:** paths inside the repository, each with an optional note naming the section. The validator fails if a cited file goes missing.
- **how_known:** a label from the [evidence vocabulary](../evidence.md). Founder guidance is `user-reported`.
- **limits:** how far the lesson reaches. "One pilot with one seed" is a limit worth writing down.
- **status:** `active`, `superseded` or `retired`, with `superseded_by` or `retired_because` when it isn't active.

The [schema](lessons.schema.json) holds the exact rules.

## Finding a lesson

At the start of an assignment, after reading the handoff, search with the words of the task:

```bash
python3 scripts/lessons.py find cap continuation evaluation
python3 scripts/lessons.py list --applies-to budget
python3 scripts/lessons.py show L-005
```

`find` ranks active lessons by how many of your words they share and shows the top five in full. If an old lesson matches but has been superseded, you get its replacement instead, so a correction always wins. Retired lessons stay out of the results unless you add `--all`.

In a chat with no shell, read `lessons.json` directly and filter by `applies_to`. The file is small on purpose.

When a lesson shapes what you do, name it in the handoff or the report ("following L-006, the control ran alone first"). That is how the house shows learning happened, rather than claiming it.

## Adding, correcting and retiring

Add a lesson when an assignment closes with something that generalizes, especially a failure. Write it from the evidence, cite the files, and keep founder guidance in the founder's sense without dressing it up. Then run `python3 scripts/lessons.py check`.

When a lesson turns out wrong or incomplete, don't edit history away. Add the corrected lesson with a new id, set the old one to `superseded` with `superseded_by` pointing at the new one, and say why in the new lesson's text. A small factual fix that doesn't change the advice can be made in place, with the date in `corrected`.

Retire a lesson when it no longer applies, for example when the tool it warns about is gone, and say why in `retired_because`.

The Librarian owns the collection. Anyone can propose a lesson. The Steward adds it.

## Where this stands

Engineering complete on 2026-12-19: sixteen curated lessons, the schema, the retrieval script, validator integration and tests. The work plan's acceptance also asks for a fresh session to retrieve a relevant lesson and do better because of it. That demonstration hasn't happened yet. The next fresh session that starts an evaluation or an agent request is the natural place for it, and the handoff says so.
