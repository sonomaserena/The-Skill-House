# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** work lands on `main`, per the [merge protocol](../AGENTS.md#how-work-moves) ([D-014](decisions.md#d-014-validated-work-merges-to-main-without-asking)). The session branch `claude/skill-house-review-setup-heepl5` is kept level with `main`.
- **Phase:** Phase 1 (Foundation) complete. Phase 2 (Collection) met its exit criteria for everything held, and stays open only for five missing plug-ins. The Phase 3 roles exist as untested drafts.
- **Active work item:** none in progress. Next item below.

## What the second session did

- Merged the foundation to `main` (`32665c8`) on the founder's instruction, and wrote the merge protocol into `AGENTS.md`, `CONTRIBUTING.md` and D-014.
- Checked all fifteen supplied plugin archives for symlinks and path traversal. Found none. Read the bundled scripts without running them: the Pandoc converter's scripts call a local `pandoc` binary, and nothing makes network calls.
- Collected the fifteen plugins whole into `plugins/` (D-013). Nine of them replaced `discovered` entries, and six are new to the house.
- Extended the validator and schema to hold whole plugins, with five new tests.
- Reconciled all 26 held packages byte-for-byte against their sources: 26 match, 0 differ.
- Wrote the [Phase 2 gap report](../registry/gap-report.md).

## What was checked, and how

- `python3 scripts/validate.py`: 0 errors, 4 advisories. The advisories are the same as before: three overlong `SKILL.md` files and clean-markdown's deliberately broken test fixture. All 37 skills pass the frontmatter rules.
- `python3 -m unittest discover -s tests`: 20 tests pass.
- Source reconciliation, a one-off script run in the session: every pinned hash equals the hash of the matching file in the original archive or synced plugin.
- clean-markdown's checker on every house Markdown file: 0 errors.
- GitHub Actions: the Validate workflow passed on `13f6ee6` on both `main` (run 49073119281) and the session branch (run 49073116710).
- **Not checked:** no skill's behavior has been tested. Everything held is `collected`, not `assessed`.

## Known limits

- The five plug-ins listed as missing in the gap report have no files here.
- Several plug-ins have Claude editions recorded in Mux that the house hasn't seen.
- Mux lacks rows for twelve held packages. No Notion records were changed.
- The source repositories for `organize-folders` and `software-foundry`, named in their manifests, were not reachable from these sessions.

## Next actions

1. **Founder, whenever convenient:** the five missing plug-ins (PFS, Continuity Fix, Casey Calder, the GFM Converter, the Plugin Intelligence Agent), and any Claude editions that differ from the ChatGPT packages.
2. **Librarian:** move held packages from `collected` to `assessed`, one short assessment note each, starting with the prompt-design cluster named in the gap report.
3. **Evaluator, with the founder:** write and freeze the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)). Six fictional briefs, three conditions: no skill, `linguistics-onomastics-expert`, `the-naming-room`. The founder judges creative quality. Model runs need the founder's go-ahead on budget.
4. **Anatomist:** first dossier, on `anthropics/skills` at the pinned revision, at depth 3.
5. **Founder decision, low urgency:** whether the house should add the twelve missing Mux rows, and which edition of The Stacks is current.

## Permissions and budget

Merging validated work to `main` is pre-authorized (D-014). Paid services, model-driven evaluation runs, scheduled jobs, Notion writes, external plugin changes and platform releases still need the founder. To roll back the collection, revert the collection commit on `main`.
