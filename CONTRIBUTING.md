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

## Adding a whole plugin

1. Check the archive for symlinks and paths that escape it, then extract it unchanged into `plugins/<id>/`. Use the Mux Stable ID as `<id>` when there is one.
2. Add an entry with kind `plugin`, status `collected`, the archive's SHA-256 in `source`, and `contains` listing the folders in its `skills/`.
3. Run `python3 scripts/pin.py <id>` and `python3 scripts/validate.py`.

## Changing a skill

1. Make the change, following the Adaptive Skill Creator.
2. Note what changed and why in `CHANGELOG.md` and in the entry's `notes` or `version`.
3. Run `python3 scripts/pin.py <id>`, then the validator.

## Changing an agent role

Edit the file in `agents/`, then run `python3 scripts/sync_agents.py`. Never edit `.claude/agents/` by hand.

## Finishing

Validated work merges to `main` without asking (D-014). Push, confirm the remote SHA and the CI result, and update `docs/HANDOFF.md`.

## Before you push

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests
```
