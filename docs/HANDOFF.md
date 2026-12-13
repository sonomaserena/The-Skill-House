# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** work lands on `main`, per the [merge protocol](../AGENTS.md#how-work-moves) ([D-014](decisions.md#d-014-validated-work-merges-to-main-without-asking)). The session branch `claude/skill-house-review-setup-heepl5` is kept level with `main`.
- **Phase:** Phase 3 (Workshop) is under way. The house is a workshop first ([D-017](decisions.md#d-017-the-house-is-a-workshop-first)). The first dossier meets the master plan's exit criterion, but the phase stays open until its candidate is built and tested.
- **Active work item:** build the first candidate. See the next actions.

## What the fourth session did

- At the founder's prompting, restated the house's purpose: it engineers skills, and the archive serves that work. Rewrote the README and recorded D-017.
- Fetched `anthropics/skills` at the pinned `c82f95b` into a scratch folder and read `skills/skill-creator/` without running it. Wrote the first dossier, [workshop/dossiers/anthropics-skills.md](../workshop/dossiers/anthropics-skills.md). It has 19 findings with locations, six transferable mechanisms, and a comparison with the founder's Adaptive Skill Creator.
- Wrote the first candidate, [trigger tuning and test hygiene](../workshop/candidates/adaptive-skill-creator-trigger-tuning.md), and decided to build it.
- Marked `anthropics-skills` as `adopt-method` in the research register, with its license as observed.
- Executed in-session: one model read the source, wrote the dossier and made the decision. No subagent or independent runtime was used.

## What was checked, and how

- `python3 scripts/validate.py`: 0 errors, 4 advisories (unchanged), 33 entries, 32 packages held.
- clean-markdown's checker on every Markdown file changed: 0 errors.
- The dossier's line references were checked against the source at the pinned revision after writing, and two were corrected.
- No code changed, so the unittest suite wasn't rerun. It passed (20 tests) at `60af97d`.
- GitHub Actions: the Validate workflow passed on `3c914fe` on `main` (run 49075216320) and the session branch (run 49075216138).
- **Not checked:** no claim in the dossier about how well Anthropic's tuning loop works in practice. The source ships no results. Nothing was executed.

## Known limits

- Claude editions recorded in Mux for PLIA, Kepler, Research Architect, Serena O., Casey Calder and Bea haven't been seen by the house.
- Mux lacks rows for twelve held packages, and its own row still says 0.1.0. No Notion records were changed.
- Three plug-ins each carry a skill named `instructions`. Fine here, but a host that indexes by name would collide.
- The source repositories for `organize-folders` and `software-foundry`, named in their manifests, were not reachable from these sessions.

## Next actions

1. **Architect:** build the [candidate](../workshop/candidates/adaptive-skill-creator-trigger-tuning.md):
   - the "Trigger tuning" section in `skills/adaptive-skill-creator/references/evaluation.md`, in the creator's own terse register
   - a one-line pointer in its `SKILL.md`
   - the optional `runs`, `hits` and `split` fields in `scripts/check_evidence.py`, with unit tests
   - the grader rules in `agents/evaluator.md` (then run `python3 scripts/sync_agents.py`)

   Record the reason in `CHANGELOG.md` and the inventory notes, then `python3 scripts/pin.py adaptive-skill-creator`. Credit `anthropics/skills` (Apache 2.0) for the ideas, and copy no text.
2. **Evaluator, with the founder:** freeze the behavior plan for the upgraded creator, and the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)). Both need the founder's go-ahead on model-run budget before anything runs.
3. **Anatomist:** the second dossier, on the founder's own Plugin Intelligence Agent. Then the document skills and `mcp-builder` in `anthropics/skills`, for how they bundle scripts.
4. **Librarian:** move held packages from `collected` to `assessed`, starting with the prompt-design cluster.
5. **Founder, low urgency:** the Claude editions noted in the gap report, the twelve missing Mux rows, and which edition of The Stacks is current.

## Permissions and budget

Merging validated work to `main` is pre-authorized (D-014). Paid services, model-driven evaluation runs, scheduled jobs, Notion writes, external plugin changes and platform releases still need the founder. To roll back the collection, revert the collection commits on `main`.
