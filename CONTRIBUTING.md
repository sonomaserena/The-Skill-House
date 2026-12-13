# Contributing

The rules are in [AGENTS.md](AGENTS.md). This page covers the mechanics.

## Setting up

```bash
pip install -r requirements-dev.txt
```

## Adding a skill you already have

1. Copy the package unchanged into `skills/<name>/`, where `<name>` is the `name` in its frontmatter.
2. Add an entry to `registry/inventory.json` with status `collected`, its source and its deployments.
3. Run `python3 scripts/pin.py <name>` and `python3 scripts/validate.py`.

## Changing a skill

1. Make the change, following the Adaptive Skill Creator.
2. Note what changed and why in `CHANGELOG.md` and in the entry's `notes` or `version`.
3. Run `python3 scripts/pin.py <id>`, then the validator.

## Changing an agent role

Edit the file in `agents/`, then run `python3 scripts/sync_agents.py`. Never edit `.claude/agents/` by hand.

## Before you push

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
```
