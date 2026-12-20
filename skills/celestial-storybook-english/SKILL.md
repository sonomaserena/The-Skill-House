---
name: celestial-storybook-english
description: Write, revise or review the words players read in Where Stars Hatch so they sound like the game's own voice, Celestial Storybook English. Use for narration, hints, captions, interface and settings text, errors, Bond Book pages, the hatchling's diary, Field Journal entries, resident lines, button labels and new names, and whenever someone asks whether a line "sounds like the game", wants copy checked, or says it reads too cute, too cosy or too much like other games. Not for design documents, code comments, other projects or Serena's own fiction.
license: Founder-owned; all rights reserved
metadata:
  version: 0.1.1
---

# Celestial Storybook English

Where Stars Hatch has a voice of its own, accepted by Serena on 12 December 2026 and amended on 20 December (D-064 in the game repository). Its rule in four words: nobody here says magic. The wonder is real, and nobody announces it.

The chapter is the authority, not this skill: `design/celestial-storybook-english.md` in `sonomaserena/where-stars-hatch`. Read the sections that cover your surface before writing a word. This skill holds what tends to go wrong and how to work. If you can't reach the chapter, say so and treat anything you write as unchecked. Don't write the voice from memory.

## Read the right part first

| You're writing | Read |
| --- | --- |
| Anything | 4A.01 (the principle), 4A.03 (who speaks where), 4A.12 (lexicon), 4A.13 (style sheet) |
| Narration, hints, captions, what the player does, returns | 4A.04 The Fireside Voice |
| The hatching, the first evening, growth nights, the named nights | 4A.05 Kept for Best, and its list of when it is allowed |
| Bond Book pages, quirk explanations | 4A.06 The Almanac Tale and 4A.11 the planetary temperaments |
| Interface, settings, errors, consent, buttons, response choices | 4A.07 Plain and Kind |
| Resident lines | 4A.08 Bench Talk, then that resident's section of the Resident Character Bible (`design/narrative/`) |
| The hatchling's diary | 4A.09 The Pocket Moon |
| A new place, plant, object or feature name | 4A.10 Sky-and-Hearth Names |

Then read the nearest lines already in the game (`game/src/core/content.js` holds most of them), and match them where they already pass.

## What goes wrong, and what to do instead

These are the drifts that actually happened in the game, or that the chapter was written to stop. A capable writer makes them by default, because the cosy genre makes them.

- **The genre voice creeps in.** "Oh!", "lovely" on everything, "little" on everything, an exclamation mark to show warmth. The game's residents speak in a median of five words and mean "little" as an amount ("a little sit"). Warmth comes from a noticed detail, not from adjectives. If a line could be pasted into any cozy game, rewrite it.
- **Feelings get named.** Narration says what something does, and the player works out what it feels: "It squeezes its eyes shut, pleased," not "It's so happy to see you." Never describe a line's own tenderness, and never tell the player how to feel. Cozy, heartwarming and adorable are kept out for this reason.
- **Charm stands in front of a decision.** The voice grows warmer the further it is from a choice. Near a button, save, error or consent, say what happened and what the player can do, with buttons that name the action ("Keep my garden," "Replace it"). Never ask "Are you sure?" when nothing would be lost, and never make leaving feel like abandonment.
- **The astrology turns into a horoscope.** In the Almanac Tale, whose planet it is always comes first ("Ada's Moon"), the planets keep their fixed temperaments from 4A.11, the behaviour grows out of the tale, the real term comes last ("Astrologers call this a square"), and nothing predicts, scores or judges the pair. Friction is motion, never bad luck. The old Bond Book pages ("A square sets it at an angle to the other chart") lost the people. Don't copy them.
- **The hatchling sounds like a pet.** The Pocket Moon writes in the first person, literally and seriously, mostly under ten words, and never uses a contraction: "It would not fit in my pocket." It reports, never complains, and knows no astrology words.
- **Spelling and punctuation slip.** British spelling in everything the player reads (colour, favourite, grey, towards). No semicolons: make two sentences, or use "and." Exclamation marks belong only to residents whose canon gives them, chiefly Clover and Juniper. Mrs. Birdsong keeps her full stop (A4). Quotation marks are curly.
- **Canon gets rewritten.** Protected names in 4A.12 never change. Lines marked as canon in `content.js` come from the Volumes. Change them only within the Volumes' own adaptation rules, and keep every word of the household mystery library. A new signature, planetary temperament or coined name that becomes canon needs Serena's yes. Routine copy written within the rules doesn't.

## How to work

1. Read the sections above for the surface, then the nearby lines in the game.
2. Draft. Keep each sentence one idea, readable in one breath.
3. Review every new or changed line against the eleven tests in 4A.18. Say which tests a line fails and why, line by line, rather than giving one verdict. When reviewing someone else's lines, quote each line before your note on it.
4. Run the mechanical check from the game folder: `node --test test/voice.test.js`. It catches kept-out words, exclamation marks, semicolons, American spellings and contractions in the diary. A pass means only that. It can't hear whether a line sounds like the game.
5. Never silence the check by adding to its `ALLOWED` list to get a pass. Fix the line instead. An exception needs a real reason written beside it, such as a diagnostic screen only Serena sees.

## Finish the work

Serena has hundreds of things to do for this game. Don't add to them. Write the copy, check it, ship it through the game's usual route and record it, including rewrites of moments that are behind the chapter. Don't bring her drafts to choose between, lists of lines to review, or follow-ups to remember. When you hand back, say in a line or two what changed and that the check passed.

Only three things are hers to decide: a new signature or planetary temperament, a coined name that will become canon, and resident lines beyond what the Volumes allow. For those, bring one recommendation she can answer with a yes.
