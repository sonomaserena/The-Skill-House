# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** work lands on `main`, per the [merge protocol](../AGENTS.md#how-work-moves) ([D-014](decisions.md#d-014-validated-work-merges-to-main-without-asking)). The session branch `claude/skill-house-review-setup-heepl5` is kept level with `main`.
- **Phase:** Phase 3 (Workshop) is under way. The house is a workshop first ([D-017](decisions.md#d-017-the-house-is-a-workshop-first)). The first candidate is built. The phase closes when its behavior has been tested by the free routes in D-018.
- **Active work item:** none in progress. Next item below.

## What the fourth session did

- At the founder's prompting, restated the house's purpose: it engineers skills, and the archive serves that work. Rewrote the README and recorded D-017.
- Fetched `anthropics/skills` at the pinned `c82f95b` into a scratch folder and read `skills/skill-creator/` without running it. Wrote the first dossier, [workshop/dossiers/anthropics-skills.md](../workshop/dossiers/anthropics-skills.md). It has 19 findings with locations, six transferable mechanisms, and a comparison with the founder's Adaptive Skill Creator.
- Wrote the first candidate, [trigger tuning and test hygiene](../workshop/candidates/adaptive-skill-creator-trigger-tuning.md), and decided to build it.
- Marked `anthropics-skills` as `adopt-method` in the research register, with its license as observed.
- Then built the candidate, at the founder's go-ahead: Adaptive Skill Creator 1.1.0, the house edition. It adds a trigger-tuning section and two repair rules to `references/evaluation.md`, a pointer in `SKILL.md`, a routing example in the record template, and optional `runs`, `hits` and `split` fields in `scripts/check_evidence.py`. The Evaluator role gained the grading rules. The change is recorded in `CHANGELOG.md` and the inventory notes, and re-pinned. The ChatGPT deployment is still 1.0.0.
- Executed in-session throughout: one model read the source, wrote the dossier, decided, and built. No subagent or independent runtime was used.

## What was checked, and how

- `python3 scripts/validate.py`: 0 errors, 4 advisories (unchanged), 33 entries, 32 packages held.
- `python3 -m unittest discover -s tests`: 29 tests pass, 9 of them new for the evidence checker. The full suite ran once because the checker is shared tooling.
- The previous and upgraded checkers were run on the same four records without the new fields (passing, pending, malformed, wrong hash). Output and exit codes are byte-identical.
- The record template's JSON example parses.
- GitHub Actions: the Validate workflow passed on `acef521` on `main` (run 49075980584) and the session branch (run 49075980650).
- clean-markdown's checker on every Markdown file changed: 0 errors.
- The dossier's line references were checked against the source at the pinned revision after writing, and two were corrected.
- **Not checked:** whether the upgraded creator makes better skills than 1.0.0. That needs model runs. Nothing from the studied source was executed.

## Known limits

- Claude editions recorded in Mux for PLIA, Kepler, Research Architect, Serena O., Casey Calder and Bea haven't been seen by the house.
- Mux lacks rows for twelve held packages, and its own row still says 0.1.0. No Notion records were changed.
- Three plug-ins each carry a skill named `instructions`. Fine here, but a host that indexes by name would collide.
- The source repositories for `organize-folders` and `software-foundry`, named in their manifests, were not reachable from these sessions.

## Next actions

1. **No money for evaluation ([D-018](decisions.md#d-018-no-money-for-evaluation)).** Behavior tests of creator 1.1.0 use free routes only: a few fresh-subagent trials inside the founder's existing Claude plan if the founder agrees to spend that usage, and the founder trying it in their own chats. Until one of those happens, the upgrade stays `collected`.
2. **Evaluator:** freeze a small behavior plan for creator 1.1.0 in `evaluations/adaptive-skill-creator/`, sized for free routes, and the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)), where the founder judges the names.
3. **Anatomist:** the second dossier, on the founder's own Plugin Intelligence Agent. Then the document skills and `mcp-builder` in `anthropics/skills`, for how they bundle scripts.
4. **Librarian:** move held packages from `collected` to `assessed`, starting with the prompt-design cluster.
5. **Founder, low urgency:** the Claude editions noted in the gap report, the twelve missing Mux rows, which edition of The Stacks is current, and whether to install creator 1.1.0 in place of the 1.0.0 deployment once it's tested.

## Permissions and budget

Merging validated work to `main` is pre-authorized (D-014). The money budget for evaluation is zero (D-018). Paid services, model-driven evaluation runs, scheduled jobs, Notion writes, external plugin changes and platform releases still need the founder. To roll back the collection, revert the collection commits on `main`.
