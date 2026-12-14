# Architecture

The repository is the house. Skills live in one place, the registry says what each one is and where it came from, the Workshop takes things apart and proposes new skills, and the Laboratory tests them. Everything else serves those four.

## Layout

| Path | Holds |
| --- | --- |
| `skills/<id>/` | Skill packages in the [Agent Skills](https://agentskills.io/specification) format: `SKILL.md` plus optional `references/`, `scripts/`, `assets/`. One canonical copy each. |
| `plugins/<id>/` | Whole plugin packages held exactly as supplied: manifests, assets, shared references and their skills ([D-013](decisions.md#d-013-whole-plugins-are-held-intact-in-plugins)). |
| `registry/inventory.json` | Every skill, plugin and agent system the house knows about, held or not, with source, deployments, status and pinned file hashes. |
| `registry/manifests/` | Manifests of the single-skill Claude plugins whose skills live in `skills/`. |
| `registry/gap-report.md` | What's missing, conflicting or duplicated in the collection. |
| `workshop/` | The research register, capability dossiers and candidate proposals. |
| `evaluations/` | Plans, inputs, outputs, evidence records and reports, one folder per run. |
| `agents/` | Portable role specifications for the four founding roles. |
| `.claude/agents/` | Claude Code subagents generated from `agents/`. Never edited by hand. |
| `scripts/` | The validator, the hash pinner and the agent generator. |
| `tests/` | Tests for the scripts. |
| `qualification/` | QEP standards, roadmap, schema and public-safe progress; private qualification records live outside public Git. |
| `docs/` | This file, the evidence vocabulary, decisions, the handoff ledger, the review, and the master plan with its source documents. |
| `.github/workflows/` | Validation on every push and pull request. |

Reserved for Phase 5, created only when there's something to put in them: `adapters/` for platform export logic and `distribution/` for release packages ([D-005](decisions.md#d-005-defer-platform-folders-until-phase-5)).

## Lifecycle

```text
discovered -> collected -> assessed -> candidate -> evaluated -> approved -> released
                                                                          \-> deprecated (from any stage)
```

- **discovered:** known by report; the house doesn't hold the files.
- **collected:** files held here byte-for-byte and pinned; not yet reviewed against the house standard.
- **assessed:** reviewed: frontmatter, structure, licensing, overlaps and known defects recorded.
- **candidate:** a new or revised package ready for testing.
- **evaluated:** at least one frozen-plan run recorded, whatever the result.
- **approved:** passed its plan with no critical failures; the founder or Steward signed off. Or the founder signed off with qualification explicitly waived, recorded as a decision, with the entry's notes saying it isn't behaviour-tested.
- **released:** exported to a named platform with install, use and rollback checked.

A skill can be installed and in daily use while still `collected`. Where it runs is recorded in `deployments`; status only tracks what the house has verified.

## Checks

`scripts/validate.py` runs locally and in CI. It checks that the required files exist, that the registry and research register match their schemas, that every held package matches its pinned hashes and has no symlinks, that every skill, standalone or inside a plugin, has valid Agent Skills frontmatter and no broken links, that every plugin's manifests parse and its `contains` list matches its skills, that every folder in `skills/` and `plugins/` has a registry entry, that the generated agents match their sources, that evaluation records pass the Adaptive Skill Creator's checker, and that nothing looks like a credential.

Problems in a `collected` skill that the house hasn't yet assessed, such as an overlong `SKILL.md`, show as advisories. The same problems are errors once a skill is `approved` or `released`.
