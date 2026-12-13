# Candidate: The Naming Room loads its partners by whatever name the host gives them

- **Proposed id:** `the-naming-room`, unchanged
- **Kind:** scoped repair of an existing skill
- **Proposed by and date:** the Steward, 2026-12-13
- **Provenance:** found independently by both naming-room agents in the [creator 1.1.0 trial](../../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md), then verified by the Steward against the held copy of `skills/the-naming-room/SKILL.md`

## The job

The Naming Room's whole method is a relay. The Stacks goes to the shelves, and the Linguistics & Onomastics Expert shapes what comes back. Line 12 tells Claude to load the two partners by exact identifiers, `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`.

In this Claude Code environment the partners are listed as `the-stacks:the-stacks` and `linguistics-onomastics-expert:linguistics-onomastics-expert`. That much is verified here. Where the identifiers don't match, the skill can be chosen correctly and then fail to call its own partners. It would then fall back on Claude's general knowledge, which is exactly the invented-names problem the skill exists to prevent. How claude.ai lists the founder's uploads is unknown.

## When it should and shouldn't activate

Unchanged. This repair touches loading only, not triggering.

## What must be preserved

Everything except the identifiers in that one sentence. That covers:

- the order of the relay
- the rule that The Stacks decides voice and the linguistics skill decides what can be claimed
- every red line
- the founder's wording elsewhere

## Shape

Replace the two exact identifiers with the skills' names, plus an instruction to use whatever identifier the host lists:

> Load both skills with the Skill tool, The Stacks and the Linguistics & Onomastics Expert, under whatever names this host lists them (for example `the-stacks`, `the-stacks:the-stacks` or `anthropic-skills:the-stacks`). If either can't be found, say so before going further rather than carrying on without it.

The last clause is new. It turns a silent failure into a visible one.

## How we'll know it works

- **Free, by the founder:** in claude.ai, ask for a period name without naming the skill, and see whether both partners load. That also settles how claude.ai lists them.
- **Cheap, if wanted:** one narrow agent in Claude Code, given the repaired skill and one naming request, asked only to report which skills it loaded. One question and a one-line answer keep it small.
- **Pass:** both partners load in both hosts, and a deliberately missing partner produces the warning instead of a quiet fallback.

## Risks and costs

Low. One sentence in a founder-owned skill, recorded, re-pinned and reversible. No money. The only usage is the optional single agent.

## Decision

**Build after the founder has read it.** Steward, 2026-12-13. The default if the founder says nothing is to build it in the house copy only, and change no installed copy.

**Built 2026-12-13** at the founder's direction, in the house copy only (one sentence), recorded in `CHANGELOG.md` and the inventory notes, and re-pinned. The installed copy is unchanged. Not yet tested.
