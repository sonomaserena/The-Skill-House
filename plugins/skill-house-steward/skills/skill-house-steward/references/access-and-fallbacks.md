# Access and fallbacks by host

What each host can usually reach, and what to do when it can't. "Usually" matters: check the tools you actually have in the session before relying on any row here.

## Claude Code or Codex with the repository checked out

- **Reach:** every house file, the validator, the tests, `scripts/lessons.py`, and Git.
- **Roles:** played in-session by default. Claude Code also has generated role subagents in `.claude/agents/`, and its project settings ask before any agent runs. Use them only with the founder's OK for that batch.
- **Watch for:** a shallow clone makes two historical tests error (lesson L-003). Fetch more history before trusting a local test run.

## A chat with the repository attached but no shell

- **Reach:** files can be read. Scripts can't run.
- **Fallback:** read `docs/learning/lessons.json` and filter by `applies_to` yourself. Do validation-shaped checks by reading, and say that the validator wasn't run.
- **Handoff:** list the exact files to change and the checks still owed, so a session with a shell can finish.

## A chat with no repository access

- **Reach:** only what the founder pastes or uploads, and whatever skills this host has installed.
- **Say so** in your first reply, in one line. Don't describe house records you can't see.
- **Do:** Discovery, Investigation and Creation drafts can still go ahead from the founder's material. Deliver the result with a handoff naming where it should land in the house.

## ChatGPT with a house plugin installed

- **Reach:** the plugin's own bundled files, plus whatever the founder's connectors reach. With GitHub connected, ChatGPT has read the house repository live and given an accurate status (lesson L-019).
- **Check first:** before saying the house can't be seen, try reading `docs/HANDOFF.md` through the GitHub connector, and say in one line which it is.
- **Fallback:** if it can't be read, as for a chat with no repository access. A plugin carries a skill, not extra tools, memory or permissions.

## Installing on Claude from a phone

- **Plugin saves need a computer.** Saving a plugin to the founder's Claude account works from the Claude desktop app or claude.ai in a browser, where she taps save or uploads the file herself. It doesn't work from the phone. The Claude Code iPhone file card offers only View file, and a regular Claude chat has no tool that writes plugins. Don't suggest either route.
- **Do:** build the file, give its hash, and write the exact save-and-check steps into the handoff for her next computer session. Carry on with everything else meanwhile. A pending save blocks nothing that doesn't need the installed copy.

## A skill made or installed outside the repository

- When the Steward creates, changes or installs a skill on a host the house can't write to, such as ChatGPT personal Skills, say in the reply exactly what was installed, where, and under what name.
- Tell her how to export it, for ChatGPT a ZIP of the skill, and say that the next repository session will collect it byte for byte. Until it's collected, the house doesn't hold it.

## Which Adaptive Skill Creator you have

- The canonical version lives in a private repository. Read it there when you can, and in a shell run `scripts/adaptive_pin.py check` on that checkout to see whether it is the version the house pinned.
- With only the house repository, use the held copy and say in one line that it is the older version.
- The whole arrangement is in `docs/blueprint/M2-integration-contract.md`.

## Any host, always

- Never claim a skill is installed, activated or behaviour-tested without having seen it.
- Never present one model playing several roles as independent agents.
- If a step needs something only the founder can grant, prepare up to it and name it.
