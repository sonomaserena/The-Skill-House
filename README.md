# The Skill House

Where skills are born and developed.

The Skill House is the private home for the founder's AI skills: the place they're collected, studied, built, tested and eventually shipped to Claude, ChatGPT, Codex and other agents. Each skill has one canonical copy here, a registry entry that says where it came from and where it runs, and a test record that says what it has actually been shown to do.

## Start here

- [docs/HANDOFF.md](docs/HANDOFF.md): where things stand and what comes next. Read this first in every session.
- [docs/recommendations.md](docs/recommendations.md): the review of the master plan and the course it set.
- [AGENTS.md](AGENTS.md): the rules every contributor and agent follows.
- [docs/architecture.md](docs/architecture.md): the layout and the skill lifecycle.
- [registry/inventory.json](registry/inventory.json): everything the house knows about.

## The rooms

- **[skills/](skills/)** and **[plugins/](plugins/)** hold the skills themselves, in the open [Agent Skills](https://agentskills.io/specification) format: standalone skills in one, whole plugins in the other.
- **[registry/](registry/)** is the record of what exists, where it came from, and how far it has been tested.
- **[workshop/](workshop/README.md)** is where sources get taken apart and new skills get proposed.
- **[evaluations/](evaluations/README.md)** is the Laboratory, where a skill has to beat a baseline before anyone calls it good.

## Checking the house

```bash
pip install -r requirements-dev.txt
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

CI runs the same checks on every push and pull request.

## Status

Phase 1 (Foundation) is complete. Phase 2 (Collection) is nearly complete: 26 packages holding 37 skills are collected, pinned and reconciled with their sources. Five plug-ins known from Mux are still missing. See the [gap report](registry/gap-report.md) and the [handoff](docs/HANDOFF.md).
