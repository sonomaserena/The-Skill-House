# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** `claude/skill-house-review-setup-heepl5`, pushed to origin. Not yet merged to `main`, which still holds only the initial commit.
- **Phase:** Phase 1 (Foundation) complete. Phase 2 (Collection) partly done. Phase 3 roles drafted ahead of schedule ([D-010](decisions.md#d-010-founding-roles-drafted-ahead-of-phase-3)).
- **Active work item:** none in progress. Next item below.

## What this session did

- Reviewed the master plan, the URESE specification, the Adaptive Skill Creator and The Inner Workshop. The review is in [recommendations.md](recommendations.md), and the decisions it led to are D-001 to D-012 in [decisions.md](decisions.md).
- Built the layout, shared instructions (`AGENTS.md`, `CLAUDE.md`), schemas for the inventory and research register, `scripts/validate.py`, `scripts/pin.py`, `scripts/sync_agents.py`, 15 tests, and a GitHub Actions workflow.
- Collected eleven founder-owned skills byte-for-byte from the Claude plugins synced into this session and from the uploaded creator archive, and pinned every file.
- Inventoried fifteen more as `discovered`: fourteen ChatGPT-side plugins from the Mux registry, read through the Notion connector, and The Inner Workshop.
- Pinned all 32 research-register repositories to a commit and recorded each root license as first read.
- Drafted the four founding roles and generated their Claude Code subagents.
- Stored the master plan (Word original and Markdown copy) and the URESE PDF in `docs/`.

## What was checked, and how

- `python3 scripts/validate.py`: passes with 0 errors and 4 advisories. The advisories are three overlong `SKILL.md` files and one deliberately broken link in clean-markdown's own test fixture. All are recorded, none fixed ([recommendation 8](recommendations.md#8-note-the-repairs-in-your-own-skills-but-hold-them-until-assessment)).
- `python3 -m unittest discover -s tests`: 15 tests pass.
- clean-markdown's `validate_md.py` on every house Markdown file: 0 errors. One review note remains in `master-plan.md`, a cross-reference to "above" that does point to a real section.
- The Adaptive Skill Creator's evidence checker, run on hand-made records: exit 0 for a passing record, 2 for a pending one, 1 for a malformed one, as documented.
- GitHub Actions: the Validate workflow passed on commit `fc5a06f` (run 49072258012).
- **Not checked:** no skill's behavior has been tested; every held skill is `collected`, not `assessed`.

## Known limits

- The collected Claude plugins are installed copies. Whether each is also the master the founder edits is unknown.
- `organize-folders` names `sonomaserena/adaptive-intelligent-folder-organizer` as its repository, which this session could not reach.
- Mux marks a 2026-11-02 update to The Stacks as staged. The copy here may predate it.
- ChatGPT-side plugin files are not in the house. Their inventory entries rest on Mux rows, labeled `user-reported`.
- No Notion records were changed.

## Next actions

1. **Founder:** merge this branch to `main`, or tell the next session to do it.
2. **Founder:** supply the zips for the ChatGPT-side plugins listed as `discovered` in the inventory. This is the only blocker for finishing Phase 2.
3. **Librarian:** collect those zips, then move all held skills from `collected` to `assessed` with a short assessment note each, and write the Phase 2 gap report.
4. **Evaluator, with the founder:** write and freeze the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)). Six fictional briefs, three conditions: no skill, `linguistics-onomastics-expert`, `the-naming-room`. The founder judges creative quality. Model runs need the founder's go-ahead on budget.
5. **Anatomist:** first dossier on `anthropics/skills` at the pinned revision, at depth 3.

## Permissions and budget

No paid services, model-driven evaluation runs, scheduled jobs, Notion writes or external plugin changes are authorized yet. Rollback for this session is simple: the branch is separate from `main`, so leaving it unmerged undoes everything.
