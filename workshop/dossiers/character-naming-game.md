# Capability dossier: Character Naming Game

- **Source:** `skills/character-naming-game`, collected from the founder's ChatGPT export
- **Revision:** SKILL.md sha256 `7a062068…` at commit 3cd1692, as pinned in the inventory
- **License:** founder-owned, all rights reserved (inventory entry)
- **Authorization:** M6 assignment A, set in the handoff of 2026-12-20 under D-033
- **Analyst and date:** the Steward, playing the Anatomist in the main session, 2026-12-20. No agents.
- **Target depth:** level 3, reading every file and comparing it rule by rule with the two neighbouring skills. More depth wouldn't change the keep, merge or retire decision.
- **Reconstruction type:** not applicable. The house owns the source, so the house edition revises it in place.

## 1. What it is

A short, playful routine for naming one fictional character. The writer offers a few names she loves. The skill points out what they have in common, offers ten new names with pronunciations, takes her ✅ ✳️ ❎ votes, and steers the next round by them, for up to five rounds, ending with a shortlist. The Steward built it inside the founder's ChatGPT on 2026-12-20, from her request to turn her own three-step naming routine into a skill.

## 2. Ingredients

- **Purpose and triggers:** naming a character from favorites and ratings. It says to skip name histories, pronunciation lookups, place and product names (line 3).
- **Instructions and rules:** three numbered steps that match her routine: favorites, patterns, then suggest, rate and refine (lines 8–36).
- **Inputs and outputs:** her favorite names and any fixed constraints go in. Rounds of ten numbered names with a respelling and IPA come out, followed by a shortlist with one reason per name.
- **Workflow and decision logic:** one question at most before starting (line 10). Given names only unless she asks for more (line 14). Up to five rounds, then a shortlist offered (line 36).
- **Tools and dependencies:** none. ChatGPT packaging in `agents/openai.yaml` and an icon.
- **Knowledge and references:** none bundled.
- **State and memory:** a running shortlist inside the conversation. Each character's ratings kept separate (line 12). Suggestions stay out of story records (line 36).
- **Guardrails:** never invent votes (line 34). One rejection can't rule out a whole sound (line 32). No unsupported origin claims (line 26).
- **Evaluation:** none of its own. ChatGPT reported eight same-session checks after the surname repair, which aren't independent (L-011).
- **Patterns:** teaching rounds, where most names stay close to her taste and a few vary one feature at a time so each vote teaches something (line 27).

## 3. Findings

| # | Finding | Label | Evidence location |
| --- | --- | --- | --- |
| 1 | The game loop is unique in the house. Numbered rounds, one-tap voting, a running shortlist and a five-round default appear nowhere in The Naming Room or the Linguistics expert. | verified | CNG lines 24–36; searched both neighbours for rounds, ratings and shortlist |
| 2 | Its pattern-finding is a light subset of the Linguistics expert's taste inquiry. Both separate sound from spelling, tie each inference to real examples and treat a single example as a guess. | verified | CNG line 20; Linguistics SKILL.md "Investigating her taste" |
| 3 | It already does a counterexample probe, testing a guessed pattern by offering names without it ("names without J"). | verified | CNG line 20 |
| 4 | It has no familiarity check. Linguistics treats familiarity as a serious confound in what someone likes. | verified | Linguistics SKILL.md "Investigating her taste", red line on familiarity |
| 5 | It never asks for names already in the story. It says to avoid echoes in the cast but only knows the cast if she volunteers it. The Naming Room looks at canon and cast first, and Linguistics ships `cast_check.py`. | verified | CNG line 27; Naming Room step 1; Linguistics `scripts/cast_check.py` |
| 6 | It groups open-brief names by "masculine, feminine and gender-fluid impressions" without saying where the impression comes from. Linguistics forbids calling a sound inherently feminine. The two agree if the grouping is read as usage, but the text doesn't say so. | inferred | CNG line 24; Linguistics red lines |
| 7 | It has no guard against the model's stock names, the generic names Linguistics calls median names. | verified | Linguistics `references/failure-modes.md` |
| 8 | It has no way out when the job changes. If she asks where a name comes from, or why one feels wrong, or wants names from books, it says nothing about the skills built for those. | verified | CNG description and body; Naming Room and Linguistics descriptions |
| 9 | The SKILL.md is host-neutral, so it would load on Claude unchanged. Only the ChatGPT files are host-specific. | verified | SKILL.md has no host-only instructions |
| 10 | The founder uses it: she asked for it, it is installed in her ChatGPT and she exported it for the house. Whether she has played a full game with it is unknown. | user-reported | inventory entry `character-naming-game` |

## 4. Going deeper

Not needed. The skill has no nested parts, and the comparison answered the decision.

## 5. Transferable mechanisms

- **Teaching rounds.** Most of each round stays close to the strongest pattern, and a few names change one feature at a time. A vote on a near miss tells you which feature mattered. It works only when she votes on enough names in a round to compare.
- **Votes that cost nothing.** Numbers and three symbols, accepted in any form. Feedback gets given because giving it is easy.
- **A stop rule.** Five rounds by default, then a shortlist. This keeps the game from becoming an endless list.

## 6. Comparison with the house

**The Naming Room** finds names on the shelves through The Stacks and shapes them with the Linguistics expert. It brings back four to eight names with a source and a story each, in prose, with no rankings. Its starting point is reading. The game's starting point is her taste. They overlap only in the result, a handful of names, so neither replaces the other.

**The Linguistics & Onomastics Expert** is the house's deep instrument: evidence labels, history, diagnosis, invented naming systems and audits, in about 440 lines. Its taste inquiry and generation steps cover what the game does in step 2 more rigorously, but it has no loop. It builds a pool of 30 to 50, shows the survivors and stops. Folding the game into it would add a mode to an already long skill and bury the light, quick routine she asked for under four opening questions and two labels on every claim.

The real gap the game fills is a fast, rated, back-and-forth way of naming one character. Its own weak spots, findings 4 to 8, are all things the Linguistics expert already knows how to do, so the cure is to borrow a few of its habits in light form, not to merge the two.

## 7. Recommendation and proposed candidate

**Keep it, as its own skill.** Don't merge and don't retire. Retiring a skill she uses would be her call in any case, under D-033. The proposal, which assignment B builds:

- **Name:** Character Naming Game, house edition 1.0.0, revised in place at `skills/character-naming-game`.
- **Use case:** naming one character from her favorites, on Claude or ChatGPT.
- **What it keeps:** the three steps, the given-names default, the surname guard, ten names a round, the voting line, five rounds and the shortlist. Most of the wording stays as she approved it in ChatGPT.
- **What it borrows from the Linguistics expert, lightly:** a familiarity check on the favorites, a cast check, a note that gender groupings describe usage and not sounds, a guard against stock names, and a handoff to Linguistics or The Naming Room when the job changes.
- **The test that would show it works:** one real game with the founder. Her first round should show the borrowed habits without slowing anything down, and her votes should visibly change round two. A stronger, frozen comparison against the collected version would need a fresh session that hasn't read this dossier (L-010) and is left for later.

Label: proposed.

## 8. Gaps and open questions

- Whether she has ever played a full five rounds with it is unknown.
- How it behaves in ChatGPT after the repair rests on ChatGPT's own report.
- Neither neighbouring skill is behaviour-tested either, so the comparison is of instructions, not of results.

## 9. Revised after first use

On 2026-12-20 the house edition was used once in Claude Code, on a character the founder had written as a sample M6 test prompt. She had no real naming need. She rejected both rounds outright: round one read her single favorite as old and Welsh, and round two as long and sweeping. She then said she names by atmosphere, vibe and phonetics, and that this is why she built the Linguistics expert, The Stacks and The Naming Room. A new, light skill taking a crack at it isn't how she works (L-021).

That overturns the recommendation in section 7. The finding that the game's loop is unique still stands, but a unique loop isn't worth much if it can't reach the atmosphere she names by. **Revised recommendation:** the game is not the house's route for real character naming. That route is The Naming Room, with The Stacks and the Linguistics expert behind it. At most the game is a quick warm-up for tossing names around. Whether to keep it, fold its voting line into The Naming Room, or retire it is the founder's call, since retiring a skill she has installed is hers under D-033. Until she decides, it stays `candidate` and nothing else changes.

The founder settled it the same night: she doesn't want to keep the game, since she already has several skills and plugins for names. It is retired, `deprecated` in the inventory, and its files survive in Git at 3cd1692 and 47cccc3.
