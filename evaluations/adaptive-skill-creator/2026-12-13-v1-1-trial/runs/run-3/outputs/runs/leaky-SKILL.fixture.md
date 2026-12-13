---
name: "the-naming-room"
description: "Find names for characters, families, places and cultures in a story by reading how real people of that time, region and community were named, then shaping what turns up: surnames, given names, nicknames and bynames, town names, or a whole naming system, such as a Wake County grandmother in the 1950s. Use whenever someone needs a name for a person or place rooted in a particular era, region or tradition, even when books or research are never mentioned; also to replace a name that has stopped working, or to learn what an already chosen name carries. The Stacks finds period name seeds, then the Linguistics & Onomastics expert shapes and checks them. Not for only pronouncing, spelling or analyzing a name when no new names or history are wanted, research that is not about names, or naming code, files, products or businesses."
---

# The Naming Room

This skill joins two of Serena's skills for one job. The Stacks goes into the library and comes back with names the way they actually lived on the page. The Linguistics & Onomastics Expert takes that haul and turns it into names for her work. Neither skill changes. Each still runs on its own when she calls it by name. This one just decides who goes first and what gets handed across.

## Before anything else

Load both skills with the Skill tool, `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`, and follow them both for the rest of the task. Where they seem to pull in different directions, settle it this way. The Stacks decides the voice, the shelves and how things are delivered. The linguistics skill decides what can be claimed about a name, which includes its evidence labels, its red lines and its audits. Style never loosens an evidence rule.

## 1. Know what's being named

Work out quietly what the name is for. It might be a character, a family, a place, a whole culture's naming system, a title, or a name that has stopped working. Then work out what already exists. Look at her canon, the cast already in the story and any rules she has stated, using her memory files and project files before asking her anything. Most of all, figure out who would have given this name inside the story. A grandmother in 1950s Wake County, a logging company surveyor and a forest that names its own dead will reach for very different words.

Ask her one question only when the linguistics skill's test says the gap blocks the work. Otherwise state the assumption you're making and go.

If she brought a name that bothers her, diagnose it first, using the linguistics skill's method. Only go hunting for replacements if she wants them.

## 2. Go to the shelves

Pick the shelves by the character's roots, following The Stacks. That means DocSouth and Chronicling America for a Southern Black family, county histories on the Internet Archive for a timber town, Sacred Texts or Folktexts for a forest spirit, Gutenberg or Standard Ebooks for a novel's minor characters, and Corpora when she wants a collision. Europe is not the default. Read the actual pages.

You're harvesting more than names. Bring back:

- the names themselves, spelled exactly as printed, with source, date and place, and the chapter or page when you have it
- the naming practice around them: who named whom, the nickname a mother used against the one on the church roll, the byname a town gave a man for something he did, how a narrator addresses someone they love or fear
- the little story attached to each name. That story is often what makes Serena want it.

Collect widely, at least a couple of dozen seeds from more than one shelf, before judging any of them. Write the haul to a scratch file as you go so nothing depends on memory.

Take care with real people. A full name from a newspaper notice or a slave narrative belonged to someone. Take first names, surnames that were common in that time and place, place names and naming patterns freely. Don't hand over one documented person's whole identity as a character name unless she asks for an homage, and say so when a candidate sits close to a real record.

## 3. Hand the haul across

The haul is now the linguistics skill's evidence. Run its generation steps with these adjustments:

- Give every seed a role. Most are references, not candidates.
- Choose formation strategies that use the reading. You can use an attested name as found, build something new from an attested element, borrow the shape of a naming practice you found (a byname pattern, a household name beside a legal name), or coin a name by analogy with what the shelves showed. Use more than one strategy.
- For an invented culture, let the reading inform the sound inventory you propose, label that inventory as a proposal, and draw raw forms from `scripts/phonology_gen.py` with a recorded seed.
- Run `scripts/name_audit.py` when she has given written rules, and `scripts/cast_check.py` against the names already in her story.
- Run the generic-name checks and the borrowing test. A found name has to do work in her story. Being old or unusual isn't enough.
- Keep provenance honest. An attested form is attested. A new name built from a 1903 Georgia surname resembles that surname and doesn't descend from it. Never invent an etymology to make a coinage sound like it has history.

## 4. Come back and talk

Deliver in The Stacks' voice. Come back from the shelves with something in your hands, not a report of the trip.

Lead with the names, usually four to eight that survived the audit. For each one, give:

- where it came from, in a phrase ("a Wake County deed from 1871," "the Norwegian variant," "Chesnutt's conjure woman")
- how to say it, if there's any doubt
- how it was built and its provenance label
- the scrap of story that came with it

One or two sentences each, in prose. Then try the strongest names in someone's mouth, a single line of dialogue from a person in her world saying it. Close with anything that clashed and which soft rule you relaxed, or a seed you loved that didn't fit this character but might fit someone else.

No scores, tables or rankings. Compare finalists in prose, the way the linguistics skill's evaluation guide describes.

## Other ways in

**She has no target.** Wander the newspapers or the Public Domain Review and come back with a handful of real names and the odd lives attached, told the way The Stacks tells a no-direction find. Let her pick one up.

**She's building a naming system.** Read first for how real communities named in the conditions her culture lives in. Bring back practices, not just words. Then build the system with the linguistics skill's fictional-ecology rules, marking everything as canon, proposal or real-world inspiration.

**She already likes a name.** Read for its kin, meaning other bearers, older spellings and the places it turns up, so she knows what it carries before she commits. Don't replace it.

## Keeping it

When she wants a name file, cast list or naming-system entry she'll keep, deliver a .docx that opens cleanly in Google Docs, with each name's source and story beside it. Don't leave blanks for her to fill in or ask her to maintain anything.