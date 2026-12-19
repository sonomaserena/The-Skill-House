# The Skill House

Where skills are born and developed.

The Skill House is a workshop for building AI skills. It studies the best methods it's allowed to read, takes them apart, and turns what it learns into new skills or better versions of the founder's own. Then it tests whether each one actually beats working without it. The founding roles do that work: the Anatomist takes sources apart, the Architect builds, and the Evaluator tests. The main session runs the shop as Steward.

Behind the workshop sits an archive. Every skill the founder has made is kept here byte-for-byte, so the workshop always starts from the real thing and can tell when a copy has drifted. The archive serves the workshop. It isn't the point of the house ([D-017](docs/decisions.md#d-017-the-house-is-a-workshop-first)).

## Start here

- [Institutional Blueprint v2.0](docs/blueprint/README.md): governing direction, capability register, operating manual and completion plan (institutional M0–M6).

- [docs/HANDOFF.md](docs/HANDOFF.md): where things stand and what comes next. Read this first in every session.
- [docs/recommendations.md](docs/recommendations.md): the review of the master plan and the course it set.
- [AGENTS.md](AGENTS.md): the rules every contributor and agent follows.
- [The Steward](skills/skill-house-steward/SKILL.md): the front door. Ask in plain words and it picks the mode and route.
- [docs/learning](docs/learning/README.md): what the house has learned, and how to find the lesson you need.
- [docs/architecture.md](docs/architecture.md): the layout and the skill lifecycle.
- [registry/inventory.json](registry/inventory.json): everything the house knows about.
- [A Common Place — The Skills Book](https://github.com/sonomaserena/a-common-place/tree/main/catalog/skills-book): consult this reference on demand to discover existing capabilities and their source paths before proposing new skills. Catalog inclusion is not qualification or authorization to install or execute.

## The rooms

- **[workshop/](workshop/README.md)** is where sources get taken apart and new skills get designed. Dossiers record what a source is made of and how we know. Candidates are the skills it proposes.
- **[evaluations/](evaluations/README.md)** is the Laboratory, where a skill has to beat a baseline before anyone calls it good.
- **[skills/](skills/)** and **[plugins/](plugins/)** hold the skills themselves, in the open [Agent Skills](https://agentskills.io/specification) format: standalone skills in one, whole plugins in the other.
- **[registry/](registry/)** is the record of what exists, where it came from, and how far it has been tested.
- **[agents/](agents/README.md)** holds the founding roles.

## Qualification & Evolution Protocol

[QEP](qualification/README.md) governs release-specific qualification and remediation. Its foundation is separate from the existing package inventory and Laboratory; operational integration is gated by its own roadmap.

## Checking the house

```bash
pip install -r requirements-dev.txt
python3 scripts/validate.py
python3 -m unittest discover -s tests
```

CI runs the same checks on every push and pull request.

## Develop a skill

Ask the Steward, “Use Skill Research & Development to investigate a skill that catches continuity errors in a cast list. Compare existing skills first.” The [workflow](workshop/research/README.md) starts with a real failure and ends with a decision you can check. Follow the [Self-Correction pilot](workshop/research/self-correction.md) from research to candidate.

## Status

Institutional reconciliation (M0) has consolidated the governing blueprint and preserved the full drafts. Foundational Expertise (M1) has a reverse-engineering candidate with mechanical verification and a frozen behavioral pilot waiting on the founder's OK to run. Institutional Learning (M3) and the Steward entry point for Unified Conversational Access (M4) are engineering complete as of 2026-12-19; their live demonstrations are still to come. The [handoff](docs/HANDOFF.md) records the exact next action. The historical Workshop and Laboratory milestones retain their evidence and separate meaning.
