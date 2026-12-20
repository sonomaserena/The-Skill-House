# The Skill House: Claude instructions

@AGENTS.md

Claude Code imports the shared rules above. In Claude Chat, read AGENTS.md on `main` before project work.

The founding roles are available as subagents, but only with the founder's OK for that task (D-022); otherwise play them in the main session: `skill-house-librarian`, `skill-house-anatomist`, `skill-house-architect` and `skill-house-evaluator`. They are generated from `agents/`; edit there and run `python3 scripts/sync_agents.py`.

For new or changed skills/plugins, follow the shared QEP lifecycle in [AGENTS.md](AGENTS.md#qualification--evolution-protocol). Before installation or publication, check the release record that [D-032](docs/decisions.md#d-032-a-minimal-release-rule-for-the-skill-house-10) requires. Private installs on the founder's own accounts, with a rollback ready, are pre-approved under [D-033](docs/decisions.md#d-033-standing-pre-authorization-the-steward-decides-everything-that-isnt-critical). Public publication needs her explicit OK. Never infer approval beyond those two decisions.
