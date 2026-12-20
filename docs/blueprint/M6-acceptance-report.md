# M6 acceptance report

Prepared by the Steward on 2026-12-20 for the founder's final decision. M6 is the last milestone of the [completion work plan](05-completion-work-plan.md). The work order is in the handoff entry "M5 accepted; M6 is all that's left". Everything below was done in one main session with no agents, model calls, paid services or public releases.

## The five assignments

### A. Discovery and reverse engineering: done

The Character Naming Game that ChatGPT made was taken apart and compared rule by rule with The Naming Room and the Linguistics & Onomastics Expert. The [dossier](../../workshop/dossiers/character-naming-game.md) recommends keeping it as its own skill. Its rated rounds are something neither neighbour does. Its weak spots are all things the Linguistics expert already does well, so the answer is to borrow a few of those habits, not to merge. Folding a quick game into a 440-line instrument would lose the lightness she asked for. Synthesis is covered here: the dossier weighs three skills against one another and argues against consolidating them.

### B. Original creation: built, first use pending

The house edition, [Character Naming Game 1.0.0](../../skills/character-naming-game/SKILL.md), was revised in place. Her approved routine stays word for word, and five light habits come from the Linguistics expert: looking for the cast, a familiarity note, gender groupings framed as usage, a guard against stock names, and a handoff when the job changes. It is packaged to the house standard, pinned, and guarded by `tests/test_character_naming_game.py`. Status `candidate`. **The first real use still needs her.** The game runs on her favorites and her votes, and the skill forbids inventing votes. A quick search of her Notion turned up no character with an open name, so the round can't be played without her.

### C. Improving a weakness: done, at the instruction level

The weakness was the Steward's host guide, which she ran into three times on 2026-12-20. It gave wrong advice about saving plugins from a phone, wrongly said ChatGPT can't reach the house, and said nothing when the Steward installed a skill the house didn't hold. The [plan](../../evaluations/skill-house-steward/m6-host-guidance/plan.md) was frozen and committed before the fix. The [results](../../evaluations/skill-house-steward/m6-host-guidance/results.md) show three cases failing before and passing after. This is a same-session comparison of instructions, not observed behaviour. Steward 0.1.1 carries the fix in all three copies.

### D. Fresh-session recovery: done

This session started from the handoff and the lessons alone and picked up the work order without asking anything. Lessons it applied, and what each changed:

- **L-019** turned a recorded pitfall into a fix. It is the evidence behind assignment C's case 2.
- **L-015** shaped A's recommendation. Improve the light skill she uses rather than add a mode to a heavy one.
- **L-010** kept this session from running a frozen comparison of the two naming editions, since it had written the dossier. That comparison is deferred to a fresh session.
- **L-011** puts the same-session label on C's results.
- **L-003** prompted a deeper fetch before the full test run.

### E. A plain-language request: pending

One ordinary request from her, in her own words, naming no skill or command, answered with something she can use. It can't be done on her behalf.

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
- B has no real use yet, and E hasn't happened.
- The ChatGPT installs still hold the earlier versions: Steward 0.1.0 and the collected Character Naming Game. Updating them is private and reversible, and needs her upload.
- The two naming neighbours are untested, so A compares instructions, not results.
- Deferred: a frozen comparison of the collected and house editions of the naming game, run by a fresh session that hasn't read the dossier.

## Recommendation

Once B's first round and E are done and recorded, accept 1.0 as a **bounded internal pilot that is ready for daily use**: private use on her own accounts, releases one at a time under D-032, and no public release. The final yes is hers.

## Proposed release record

Nothing new is released by M6. Under D-032, Character Naming Game 1.0.0 and Steward 0.1.1 become candidates for private reinstalls in ChatGPT once she wants them. Each needs its own install, use and rollback check (L-013).
