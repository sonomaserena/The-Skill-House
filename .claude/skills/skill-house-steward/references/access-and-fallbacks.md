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

- **Reach:** the plugin's own bundled files. The house repository is usually not reachable.
- **Fallback:** as for a chat with no repository access. A plugin carries a skill, not extra tools, memory or permissions.

## Any host, always

- Never claim a skill is installed, activated or behaviour-tested without having seen it.
- Never present one model playing several roles as independent agents.
- If a step needs something only the founder can grant, prepare up to it and name it.
