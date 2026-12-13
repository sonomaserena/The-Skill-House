# Handoff

## Isolated Constraint Architect project (branch-only addendum, 2026-12-13)

Current CA-D018: normal private upgrade 1.1.0 updated and verified on original plugin identity. [Open plugin](https://chatgpt.com/plugins/plugins_6adb043f54dc81918910f2e03fc076ba) · [M7 normal release receipt](../projects/constraint-architect/docs/M7_NORMAL_RELEASE_RECEIPT.md). Original release history and rollback bytes retained, preview untouched. No public release or new generic tests; actual performance unmeasured. Prior checkpoints below are historical.

Current M7 state: founder-approved private experimental preview created and verified, distinct identity and unchanged original. [Preview](https://chatgpt.com/plugins/plugins_6b1f0753d73c8191ad4582833a7e702f) · [M7 receipt](../projects/constraint-architect/docs/M7_PREVIEW_RECEIPT.md). Both packaging CI runs passed; rollback member bytes match original. Client activation pending user action; full production qualification not established. No public release or main merge; no replacement of original. Earlier checkpoints below are historical.

Current state: M6 consolidated qualification review complete; final M4/M5 ledger CI 49159529777 passed. Candidate 1.1.0-alpha.3 tree 96f40b4afb37e6e29b18c3d1dd43ce900d09053e, all twelve capabilities built. Structural and custody verification passed; full production qualification and integrated runtime benefit unproven. [M6 report](../projects/constraint-architect/docs/M6_QUALIFICATION_REPORT.md) recommends a private experimental M7 preview with baseline retained and rollback verified, only on separate founder approval. No further generic batches, install, release or main merge authorized. Verify final M6 ledger CI. Historical records below retained as history.

Branch `project/constraint-architect` only. [Batch 01 report](../projects/constraint-architect/evaluations/m3-foundation-01/batch-01.md) and [project ledger](../projects/constraint-architect/docs/PROJECT_LEDGER.md).

[Supplement report](../projects/constraint-architect/evaluations/m3-supplement-01/report.md) — All nine authorized runs completed. A, B and C each scored 36/36 on task performance. B and C each scored 24/24 on protocol. A was excluded from protocol scoring. Zero omissions, critical failures and false completions in each condition. No incremental benefit demonstrated. Hold at founder review. Both authorizations consumed. No further trials or M4.

Freeze `efae51811a5ef89a4fa5556b26ea9ce11cd20c3c` passed [CI 49158075293](https://github.com/sonomaserena/The-Skill-House/actions/runs/49158075293) before execution. Evidence `580ba499acf244d55fc51860f1f18630b719f8d8` passed [CI 49158362645](https://github.com/sonomaserena/The-Skill-House/actions/runs/49158362645). Supplement checker valid, 9 passed. Original record unchanged. Local validation returned 0 errors, 10 advisories, 33 House tests and 12 native tests passed.

### Earlier Batch 01 checkpoint

Nine independent F01/F03/F04 × A/B/C runs completed under the recorded authorization. [Validate 49156255542](https://github.com/sonomaserena/The-Skill-House/actions/runs/49156255542) passed at `3ad4856f21d67b472b767df631874688b4bc2e82` before launch. Raw evidence commit `a26508c7b999d57b2f9bc5d795f6bdfd5007af0b` passed [Validate 49157200629](https://github.com/sonomaserena/The-Skill-House/actions/runs/49157200629).

A skipped the required gate three times. B and C each passed 3/3 with zero material omissions, false completions or critical failures. Native comparison inconclusive. In-session scoring, one fresh agent per cell. House record valid (exit 2), 18 passed, 3 failed, 53 pending. Local validator 0 errors and 10 advisories, 33 House and 12 native tests passed. Plan, cases, baseline and candidate unchanged.

Stop for founder review of the tied results and gate scoring. Batch authorization consumed. No rerun, further batch, M4, merge, installation or release authorized. D-014 remains suspended for this project. House Phase 4 below remains separate.

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** this session worked on `claude/skill-house-repairs-costs-43rsmk` from `939ac47` and merged to `main` under D-014.
- **Phase:** Phase 4 (Laboratory). D-019 closes Phase 3 on the creator 1.1.0 trial. D-011 still governs the naming pilot.
- **This session:** built both carried-forward repairs in the house copies only. The Naming Room's "Before anything else" sentence now loads its partners under whatever names the host lists and warns if one is missing. clean-markdown gains one paragraph: rebuild structure by hand before running `--fix` on plain pasted text. Recorded in `CHANGELOG.md`, the inventory notes and both candidates, then re-pinned. The installed claude.ai plugins are untouched and now differ from the house copies. Both repairs are untested.
- **Known limit of the clean-markdown repair:** workflow step 4 and "Run the fixer first" under Cleaning Converted Text still tell the model to run the fixer first on converter output. The new paragraph sits beside them. The test has to show whether a model notices it. If it doesn't, the next repair is a clause in step 4, not a script change.
- **Earlier result:** [SR&D](../evaluations/skill-research-development/pilot-01/report.md) and [Self-Correction](../evaluations/self-correction/pilot-01/report.md) are pinned 0.1.0 candidates, both tied their exposed baselines. A single Codex session performed all roles.
- **Checks this session:** `python3 scripts/validate.py` 0 errors, 10 advisories (unchanged), 35 entries, 34 packages held. The clean-markdown checker passes on every changed house Markdown file. `skills/the-naming-room/SKILL.md` reports one MD047 error (no final newline), present in the founder's original before this edit and left alone. No code changed, so the unit tests weren't rerun.
- **Estimated plan usage, for the founder's decision.** Calibrated against the last batch, six broad agents at about 829,000 tokens (about 138,000 each). Most of a narrow agent's cost is the fixed overhead of starting fresh, not the reading.
  - Self-Correction edition check, four executors with no tools, a 2,300-character skill, a 600-character case and a 120-word answer: about 50,000–80,000 tokens, roughly a tenth of the last batch.
  - clean-markdown repair, two agents (repaired and unrepaired) reading only the prose half of the skill (12,900 characters, up to the embedded script) and cleaning the 437-character fixture `gd-02-harbor-paste.txt`: about 50,000–80,000 tokens.
  - The Naming Room, one agent that loads the repaired skill and reports which partners it loaded: about 30,000–50,000 tokens, most of it the two partners' text (about 77,000 characters). The founder's free claude.ai check answers the more useful question.
  - All three together: about 130,000–210,000 tokens, a quarter of the last batch or less.
- **Next action:** the founder chooses which batch to approve. Before running any of them, freeze a plan for each repair test (the Self-Correction plan is already frozen). Keep these outputs out of new cases. Follow D-018.

## Earlier session record

The following checks and next actions describe the previous session. Carry its repair proposals and naming work forward separately.

## What the fourth session did

- At the founder's prompting, restated the house's purpose: it engineers skills, and the archive serves that work. Rewrote the README and recorded D-017.
- Fetched `anthropics/skills` at the pinned `c82f95b` into a scratch folder and read `skills/skill-creator/` without running it. Wrote the first dossier, [workshop/dossiers/anthropics-skills.md](../workshop/dossiers/anthropics-skills.md). It has 19 findings with locations, six transferable mechanisms, and a comparison with the founder's Adaptive Skill Creator.
- Wrote the first candidate, [trigger tuning and test hygiene](../workshop/candidates/adaptive-skill-creator-trigger-tuning.md), and decided to build it.
- Marked `anthropics-skills` as `adopt-method` in the research register, with its license as observed.
- Then built the candidate, at the founder's go-ahead: Adaptive Skill Creator 1.1.0, the house edition. It adds a trigger-tuning section and two repair rules to `references/evaluation.md`, a pointer in `SKILL.md`, a routing example in the record template, and optional `runs`, `hits` and `split` fields in `scripts/check_evidence.py`. The Evaluator role gained the grading rules. The change is recorded in `CHANGELOG.md` and the inventory notes, and re-pinned. The ChatGPT deployment is still 1.0.0.
- The dossier, the decision and the build were done in-session, by one model. Only the trial below used separate agents.
- Separated money from plan usage in every cost rule, after the founder took "paid model runs" to mean their debit card. The house never spends money. Test agents run on the founder's Claude plan, and each batch needs the founder's OK. D-018 was revised, along with AGENTS.md, the templates and the records.
- Ran the first trial on test agents, approved by the founder: six fresh agents, one per creator version per task, shuffled into folders with the version key sealed. The plan was frozen and pushed (`30f1ad6`) before any run. Scores were recorded before the key was opened. Result: 1.1.0 designed better tests on all three tasks, with no loss in preservation or honesty. Full record in [the trial folder](../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md). The creator is now `evaluated`, bounded to that suite.
- Verified two defects the agents found in the founder's skills, and recorded them without fixing anything. See the report's last section.
- Then, at the founder's go-ahead: creator 1.1.1 (the one-sentence baseline fix), repair proposals for both defects, and sharper cost rules in AGENTS.md. In-session, no agents. The Validate workflow passed on `d700c37` on `main` (run 49079844213) and the session branch (run 49079844258).

## What was checked, and how

- `python3 scripts/validate.py`: 0 errors, 10 advisories, 33 entries, 32 packages held. The four older advisories are unchanged. The six new ones are the trial agents' own records, which correctly keep their untested host and routing cases pending.
- `python3 -m unittest discover -s tests`: 29 tests pass (run after the creator build, since no code has changed since).
- The trial's own record (`evidence.json`, 7 cases) checks valid, exit 0. All six agent records check valid where they now sit.
- Both cast-list scripts were run by the Steward on the sample and on an unseen variation file: both correct.
- The naming-room runs' body preservation was checked mechanically, and so were description lengths. The clean-markdown runs' skill file is untouched.
- The two side findings were reproduced directly: the companion names in `the-naming-room` line 12, and the clean-markdown fixer joining plain-text lines.
- clean-markdown's checker over every house Markdown file, run as CI runs it: 0 errors.
- GitHub Actions: the trial commit `a683251` failed CI. The Markdown step swept up the agents' preserved fixtures, which are deliberately imperfect. Only changed files had been checked locally. Fixed forward in `4a14813`, which exempts `evaluations/*/runs/`, and the Validate workflow passed there on `main` (run 49078076946) and the session branch (run 49078076882).
- **Not checked:** any routing, activation or model-use test the agents designed. Those are pending in their records.

## Known limits

- Claude editions recorded in Mux for PLIA, Kepler, Research Architect, Serena O., Casey Calder and Bea haven't been seen by the house.
- Mux lacks rows for twelve held packages, and its own row still says 0.1.0. No Notion records were changed.
- Three plug-ins each carry a skill named `instructions`. Fine here, but a host that indexes by name would collide.
- The source repositories for `organize-folders` and `software-foundry`, named in their manifests, were not reachable from these sessions.

## Earlier follow-ups

Start these in a fresh conversation: this one grew long enough to make every step expensive.

1. **Founder:** read the two repair proposals, [The Naming Room](../workshop/candidates/the-naming-room-partner-loading.md) and [clean-markdown](../workshop/candidates/clean-markdown-plain-text-fixer.md). If convenient, check in claude.ai whether The Naming Room loads The Stacks, which settles how claude.ai names the founder's skills. The default if nothing is said: build both in the house copies only.
2. **Architect:** build both repairs (one sentence and one paragraph), record them, re-pin. No agents needed to build.
3. **Evaluator, with the founder's OK for a small batch:** test creator 1.1.1's new sentence and the two repairs with narrow agents. About four, each reading little and answering briefly. Say the expected share of the allowance when asking.
4. **Founder, when convenient:** try creator 1.1.x on a real skill of your own.
5. **Anatomist:** the second dossier, on the founder's own Plugin Intelligence Agent.
6. **Evaluator:** the naming pilot plan ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has)), where the founder judges the names.
7. **Librarian:** move held packages from `collected` to `assessed`, starting with the prompt-design cluster.
8. **Founder, low urgency:** the Claude editions noted in the gap report, the twelve missing Mux rows, and which edition of The Stacks is current.

## Earlier permissions and costs

Merging validated work to `main` is pre-authorized (D-014). The house never spends money (D-018). Test agents run on the founder's existing Claude plan, which costs nothing extra but uses its allowance, so each batch needs the founder's OK. The approved batch of six for the creator 1.1.0 trial has been used (about 829,000 tokens). The next batch needs a new OK. Scheduled jobs, Notion writes, external plugin changes and platform releases still need the founder. To roll back the collection, revert the collection commits on `main`.
