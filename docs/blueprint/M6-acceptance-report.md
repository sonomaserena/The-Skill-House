# M6 acceptance report

Prepared by the Steward on 2026-12-20. **Accepted by the founder the same night: "yes, mark it done"** ([D-035](../decisions.md#d-035-m6-accepted-the-skill-house-10-is-done)). The Skill House 1.0 is done. M6 is the last milestone of the [completion work plan](05-completion-work-plan.md). The work order is in the handoff entry "M5 accepted; M6 is all that's left". Everything below was done in one main session with no agents, model calls, paid services or public releases.

## The five assignments

### A. Discovery and reverse engineering: done, recommendation revised

The Character Naming Game that ChatGPT made was taken apart and compared rule by rule with The Naming Room and the Linguistics & Onomastics Expert. The [dossier](../../workshop/dossiers/character-naming-game.md) recommends keeping it as its own skill. Its rated rounds are something neither neighbour does. Its weak spots are all things the Linguistics expert already does well, so the answer is to borrow a few of those habits, not to merge. Folding a quick game into a 440-line instrument would lose the lightness she asked for. Synthesis is covered here: the dossier weighs three skills against one another and argues against consolidating them.

The first use in B overturned that recommendation. The dossier's [section 9](../../workshop/dossiers/character-naming-game.md#9-revised-after-first-use) now says the game isn't the house's route for real naming. The Naming Room is, with The Stacks and the Linguistics expert behind it. Whether to keep the game is the founder's call.

### B. Original creation: built and used once, missed

The house edition, Character Naming Game 1.0.0 (at commit 47cccc3), was revised in place. Her approved routine stays word for word, and five light habits come from the Linguistics expert: looking for the cast, a familiarity note, gender groupings framed as usage, a guard against stock names, and a handoff when the job changes. It is packaged to the house standard, pinned, and guarded by `tests/test_character_naming_game.py`. Status `candidate`. **Its one use missed.** The founder wrote a sample request for assignment E about a character with no real story, and the Steward took it as a live naming job (L-020). She rejected both rounds outright and said she names by atmosphere, vibe and phonetics, which is the work her deep naming skills do (L-021). So B shows the house can build and package a skill to standard, and the use showed that this skill is the wrong tool for her. That's a useful result, but not a success. The founder then retired the game, since she already has several skills and plugins for names.

### C. Improving a weakness: done, at the instruction level

The weakness was the Steward's host guide, which she ran into three times on 2026-12-20. It gave wrong advice about saving plugins from a phone, wrongly said ChatGPT can't reach the house, and said nothing when the Steward installed a skill the house didn't hold. The [plan](../../evaluations/skill-house-steward/m6-host-guidance/plan.md) was frozen and committed before the fix. The [results](../../evaluations/skill-house-steward/m6-host-guidance/results.md) show three cases failing before and passing after. This is a same-session comparison of instructions, not observed behaviour. Steward 0.1.1 carries the fix in all three copies.

### D. Fresh-session recovery: done

This session started from the handoff and the lessons alone and picked up the work order without asking anything. Lessons it applied, and what each changed:

- **L-019** turned a recorded pitfall into a fix. It is the evidence behind assignment C's case 2.
- **L-015** shaped A's recommendation. Improve the light skill she uses rather than add a mode to a heavy one.
- **L-010** kept this session from running a frozen comparison of the two naming editions, since it had written the dossier. That comparison is deferred to a fresh session.
- **L-011** puts the same-session label on C's results.
- **L-003** prompted a deeper fetch before the full test run.

### E. A plain-language request: done, delivery not usable

The founder wrote a request in plain words that named no skill: replace a character's name and give her maiden and married surnames. On this host the naming game wasn't installed, so nothing was selected automatically. The Steward chose the game by reading it from the repository. The Naming Room, which the host did list, would have been the better route (L-021). The interface worked: a plain request was understood and routed without a command. The delivery wasn't usable: she rejected both rounds. Because the request was a sample, nothing real was at stake.

## Against the acceptance criteria

- **Seven fundamental functions.** Discovery, research and reverse engineering, and synthesis in A. Creation in B. Evolution in C. Evaluation in C's frozen comparison. Preservation and distribution in the pinned inventory, the kept original at 3cd1692, and Clean Markdown and the Steward released in M5. Evaluation rests on same-session reading, which is the house's weakest point.
- **Accessible interface.** The Steward routes plain requests on ChatGPT (M4, user-reported). E would add a fresh observation.
- **Proportionate research, engineering and evaluation.** Each assignment went only as deep as its decision needed.
- **Cross-session retrieval.** D.
- **Verified platform usability.** M5: one capability on each of Claude and ChatGPT, each installed, used and rolled back.
- **Critical and governance blockers.** None open. QEP stays frozen by her decision, and D-032 governs releases.
- **Founder acceptance.** Hers alone, and not pre-authorized.

## Limits and deferred work

- No assignment has independent evaluation. Every comparison is same-session.
- B's only use, on a sample character, missed. E's routing worked, but what it delivered wasn't usable, and its request was a sample, not a real need.
- The ChatGPT installs still hold the earlier versions: Steward 0.1.0 and the collected Character Naming Game. Updating them is private and reversible, and needs her upload.
- The two naming neighbours are untested, so A compares instructions, not results.
- Deferred: a frozen comparison of the collected and house editions of the naming game, run by a fresh session that hasn't read the dossier.

## Recommendation

The Steward's verdict: 1.0 is **ready for the founder to use**, with the limits above recorded rather than run again. That's what production ready means here. The house is for her use, and whether a skill goes public is her call, skill by skill (D-035). M6 asked whether the house can find, take apart, build, improve, recover and answer a plain request. It did each of those, and the naming result is an honest failure the house learned from (L-020, L-021), not a blocker. The next real request she brings serves as a further E observation, at no extra cost to her. She gave it.

## Proposed release record

Nothing new is released by M6. Under D-032, Steward 0.1.1 becomes a candidate for a private reinstall in ChatGPT once she wants it. Character Naming Game 1.0.0 isn't proposed for release until she decides whether to keep it. Each needs its own install, use and rollback check (L-013).
