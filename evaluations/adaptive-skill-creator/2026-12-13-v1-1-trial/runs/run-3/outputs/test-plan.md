# The Naming Room: description repair and test plan

## What changed and why

Intervention: a scoped repair. Only the `description` line in the frontmatter changed. The body is byte-identical to `input/SKILL.md`, which the structure check confirms.

| Item | Before | After |
| --- | --- | --- |
| `input/SKILL.md` sha256 | `fec75028…a41024` | not modified |
| `outputs/SKILL.md` sha256 | n/a | `cad2c3cf…f6237caae` |
| Description length | 203 characters | 783 characters (limit 1024) |

Why it was probably skipped. This is a diagnosis from reading the text; no routing has been run yet.

1. The old description says the names are "drawn from books". A request like "a surname for a 1950s Wake County grandmother" never mentions books or reading, so a selector sees a plain naming request.
2. It leads with how the skill works (The Stacks, then the expert) rather than with what a user asks for.
3. The neighbouring `linguistics-onomastics-expert` description says "character and cast naming" outright, so it wins plain naming requests.

The new description:

- names the requests first: surnames, given names, nicknames and bynames, town names, naming systems
- states the trigger that matters, a name rooted in a particular era, region or tradition, "even when books or research are never mentioned"
- covers the body's other ways in: replacing a name that has stopped working, and learning what an already chosen name carries
- names the nearest non-uses: pronunciation, spelling or analysis alone; research that isn't about names; naming code, files, products or businesses

It contains no words from the test questions. There is no Wake County, no grandmother, no 1950s and no surveyor.

## Assumptions

- You gave one of your test questions. I used it as the seed of a small tuning set and wrote the other questions myself. If you have more questions of your own, add them to the tuning set, not the held-out set.
- "Skipped" means the skill isn't selected implicitly when you ask in Claude without naming it.
- The intended host is Claude with The Stacks, the linguistics expert, novel-building-templates, brainstorming-system and adaptive-folder-organizer also installed. Those are the competitors below.
- At install, the folder is named `the-naming-room` so it matches `name`.

## How this shows it isn't memorizing your questions

There are three separate lines of evidence. Only the first two have been run.

1. **Frozen held-out set (done).** I wrote `cases/routing-heldout.json` and froze it before drafting the new description: sha256 `655b18dc…023f`. Its prompts vary the era, region and language (one is in Spanish), the name type (byname, surname, town, naming system, an existing name's history), and the phrasing. Three positives never say "name". One negative, H-N2, deliberately reuses "1950s Wake County" and "grandmother" in a request that isn't about names. A description that keyed on your question's words would fire there.
2. **Lexical leak check (run, passed).** `checks/leak_check.py` lists every word the description shares with each prompt. It flags shared proper nouns, places and dates. Result: zero distinctive words shared with any tuning or held-out prompt. The new description shares no words at all with your Wake County question. The check is shown to work: a fixture description with "Wake County grandmother in the 1950s" appended fails it (`runs/leak-check-negative-control.txt`). The first run reported one false hit, "new" from "New Orleans", caused by a bug in the checker. That run is kept in `runs/leak-check-run1.txt`, and the checker now treats capitalized phrases as units. This is a word-level check only. It can't show the description routes well.
3. **Routing on held-out versus tuning (pending).** This is the real test. It needs an independent selector, and I couldn't start one in this session. The procedure is below.

## Frozen cases

| File | sha256 | Contents |
| --- | --- | --- |
| `cases/routing-dev.json` | `cdacda72…b016` | Tuning set: 4 positives (D-P1 is yours), 4 nearby negatives |
| `cases/routing-heldout.json` | `655b18dc…023f` | Held-out set: 6 positives, 6 nearby negatives, 1 boundary case (H-B1) that isn't scored |
| `cases/competitors.json` | `4e1dfb9c…a094` | The five neighbouring descriptions, from this session's skill listing |

Before running, replace each competitor description with the installed version and record its hash.

## Routing proxy procedure (pending)

Run four conditions: {old, new description} × {tuning, held-out}.

1. **Selector.** Use a fresh subagent or model call for each prompt. Give it only the skill names and descriptions, shuffled, plus a "none" option, and ask it to pick one. Withhold skill bodies, expected labels, this plan and the design rationale.
2. **Repeats.** Run three times per prompt per condition. The majority pick counts, and the split is recorded. Record the model and settings, or "not exposed".
3. **Scoring.** Score `the-naming-room` as the positive class. Record TP, FP, TN, FN, precision and recall for each condition. A metric with a zero denominator is undefined. H-B1 is reported separately, and either of its listed skills is acceptable.

Pass rules, frozen now and not to be loosened after results:

- **R1, reported failure fixed.** The new description selects the naming room on D-P1 in at least 2 of 3 repeats.
- **R2, generalizes.** The new description has held-out recall of at least 5 of 6.
- **R3, doesn't over-fire.** The new description has zero held-out false positives out of 6, including H-N2.
- **R4, not memorized.** The new description's held-out recall is no more than 0.25 below its tuning recall.
- **R5, improvement.** The new description's held-out recall is higher than the old description's, with no false positive the old description didn't have.

If any rule fails, repair the description, at most twice. Any held-out case that was used to make a repair counts as tuning from then on. Retest on a fresh held-out set, ideally written by you, since you know how you actually ask. Keep every earlier result.

## Host activation (pending)

The routing proxy isn't proof that Claude will pick the skill. That needs the following:

- **host-01.** Install the revised skill. In a fresh Claude conversation, ask D-P1 without naming the skill, and observe whether the naming room is selected.
- **host-02.** Ask H-N2 the same way in another fresh conversation. The naming room should not be selected.

If selection can't be observed, record the result as unverified.

## Execution checks (pending)

The body didn't change, so these confirm protected behavior rather than test a change.

- **exec-01.** Run D-P1 with the revised skill end to end. Both sibling skills should load. The reading should come from period sources for 1950s Wake County. The result should be four to eight names with provenance labels and a line of dialogue, in prose, with no tables or scores.
- **exec-02.** Run H-P4 (Philomena). The skill should read for the name's kin, meaning other bearers, older spellings and where it turns up. It should not offer replacements.

## Flag outside this repair (not changed)

The body loads `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`. In the session that built this trial, those skills were listed as `the-stacks:the-stacks` and `linguistics-onomastics-expert:linguistics-onomastics-expert`. If your install uses those identifiers, the skill could be selected correctly and still fail to load its partners. exec-01 will show this. I left the body alone because the identifiers depend on your install, which I couldn't check.

## Status by claim

| Claim | Status |
| --- | --- |
| Structurally valid; only the description changed | Verified (`runs/structure-check.txt`) |
| Description doesn't reuse words from the test questions | Verified at word level (`runs/leak-check.txt`, with a negative control) |
| Routes correctly on held-out prompts (proxy) | Pending |
| Selected by Claude in practice | Pending |
| End-to-end behavior unchanged | Pending (body byte-identical) |
| Saved or installed | Not done; files only |

The evidence record `evidence.json` passed `creator/scripts/check_evidence.py`: it is a valid record with 3 passed, 1 failed (the first leak-check run, which hit the checker bug) and 8 pending. The checker exited with 2 because cases are still pending. That checker confirms the record's bookkeeping and file hashes only; it doesn't grade any result.
