# Steward host guidance, M6 assignment C: results

Run 2026-12-20 against the [plan](plan.md), which was committed at 26eb852 before the guide changed. Before means `skills/skill-house-steward/references/access-and-fallbacks.md` at 3cd1692. After means the same file in Steward 0.1.1. This is a same-session reading by the Steward that made the change, so it isn't independent (L-011). It compares what the instructions say, not how a live session behaves.

## Case 1: installing a Claude plugin from the phone

- **Before: fails.** The guide says nothing about plugin saves or phones. The only nearby line, in SKILL.md, says "where a host asks her for a confirmation tap, make the tap the only step left", which is the reasoning behind the wrong advice she got: a tap was offered on a route that can't save.
- **After: passes.** A new section, "Installing on Claude from a phone", says saves need the desktop app or a browser, names both phone routes as dead ends, and says to put the steps in the handoff and carry on.

## Case 2: asking ChatGPT where the house stands

- **Before: fails.** "The house repository is usually not reachable" steers a session toward saying it can't see the house. L-019 records that it could.
- **After: passes.** The ChatGPT row now says the founder's connectors may reach the repository, tells the session to try `docs/HANDOFF.md` through GitHub first, and to say which case it's in.

## Case 3: a skill made outside the repository

- **Before: fails.** Nothing says to report an install or hand it back. Character Naming Game reached the house only because the founder exported it.
- **After: passes.** A new section says to report what was installed, where and under what name, how to export it, and that the next repository session collects it.

## Outcome

Three of three cases fail before and pass after, at the instruction level. Behaviour is unverified until a live host check, which the plan names. The released ChatGPT plugin still holds 0.1.0.
