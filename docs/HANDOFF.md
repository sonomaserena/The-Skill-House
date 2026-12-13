# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** work lands on `main`, per the [merge protocol](../AGENTS.md#how-work-moves) ([D-014](decisions.md#d-014-validated-work-merges-to-main-without-asking)). The session branch `claude/skill-house-review-setup-heepl5` is kept level with `main`.
- **Phase:** Phases 1 (Foundation) and 2 (Collection) are complete ([D-016](decisions.md#d-016-phase-2-closes)). Phase 3 (Workshop) is next. Its roles exist as untested drafts.
- **Active work item:** none in progress. Next item below.

## What the third session did

- Took in the founder's second delivery of seven archives. Checked each for symlinks and path traversal, and found none. Read the bundled scripts without running them. The GFM Converter calls a local `pandoc` and says it makes no network calls, Continuity Fix's repair script imports only the standard library, and the Casey tools work on local files.
- Collected six plug-ins whole into `plugins/`: `pfs`, `continuity-fix`, `casey-calder`, `github-flavored-markdown-converter`, `plugin-intelligence-agent`, and `mux`, the ChatGPT edition 0.2.0, held beside the Claude skill `mux-directory` (D-015). The PLIA archive was identical to the one already held, so nothing changed there.
- Reconciled all 21 plugin archives byte-for-byte against their pinned files: every one matches.
- Rewrote the [gap report](../registry/gap-report.md) and closed Phase 2 (D-016).

## What was checked, and how

- `python3 scripts/validate.py`: 0 errors, 4 advisories, 33 entries, 32 packages held. The advisories are unchanged: three overlong `SKILL.md` files and clean-markdown's deliberately broken test fixture. All 43 skills pass the frontmatter rules.
- `python3 -m unittest discover -s tests`: 20 tests pass.
- Source reconciliation, a one-off script run in the session: every pinned hash in the six new plug-ins equals the hash of the matching file in its archive.
- clean-markdown's checker on the changed house Markdown: 0 errors.
- GitHub Actions: see the CI line under "Verification" once the merge lands.
- **Not checked:** no skill's behavior has been tested. Everything held is `collected`, not `assessed`.

## Known limits

- Claude editions recorded in Mux for PLIA, Kepler, Research Architect, Serena O., Casey Calder and Bea haven't been seen by the house.
- Mux lacks rows for twelve held packages, and its own row still says 0.1.0. No Notion records were changed.
- Three plug-ins each carry a skill named `instructions`. Fine here, but a host that indexes by name would collide.
- The source repositories for `organize-folders` and `software-foundry`, named in their manifests, were not reachable from these sessions.

## Next actions

1. **Anatomist:** first dossier, on the founder's own Plugin Intelligence Agent, at depth 3. It already does much of what the Anatomist was drafted to do. Decide from the dossier what the house adopts from it before building its own method further. Then `anthropics/skills` at the pinned revision.
2. **Librarian:** move held packages from `collected` to `assessed`, one short note each, starting with the prompt-design cluster (PFS, MCG, Constraint Architect, PLIA, Nexus, Casey).
3. **Evaluator, with the founder:** write and freeze the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)). Six fictional briefs, three conditions: no skill, `linguistics-onomastics-expert`, `the-naming-room`. The founder judges creative quality. Model runs need the founder's go-ahead on budget.
4. **Founder, low urgency:** the Claude editions above if they differ from the ChatGPT packages, whether the house should add the twelve Mux rows, and which edition of The Stacks is current.

## Permissions and budget

Merging validated work to `main` is pre-authorized (D-014). Paid services, model-driven evaluation runs, scheduled jobs, Notion writes, external plugin changes and platform releases still need the founder. To roll back the collection, revert the collection commits on `main`.

## Verification

- CI: pending for this session's merge.
