# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** SR&D work starts at `b0f4d22` on `codex/skill-house-srd-pilot` and lands on `main` under D-014. Fetch current main before continuing.
- **Phase:** Phase 4 (Laboratory). D-019 closes Phase 3 on the creator 1.1.0 trial. D-011 still governs the naming pilot.
- **Current result:** [SR&D](../evaluations/skill-research-development/pilot-01/report.md) and [Self-Correction](../evaluations/self-correction/pilot-01/report.md) are pinned 0.1.0 candidates. Plans frozen at `93ebb51`, [validation passed](https://github.com/sonomaserena/The-Skill-House/actions/runs/49083710791). Both walkthroughs tied their exposed baselines, 4/4 and 6/6. A single Codex session performed all roles. Independent comparison, host selection and release remain open.
- **Checks:** 29 local unit tests, agent synchronization, package pins and both evidence records. GitHub Actions runs the full validator on each push. See the push result on the current revision for the complete tree.
- **Next action:** Evaluator has a [frozen follow-up](../evaluations/self-correction/edition-check/plan.md) for an edition mismatch and a multi-step correction. Estimate the allowance for four narrow executors in the intended host and obtain batch approval before running. Keep these outputs out of the new cases. Follow D-018 before any agent batch. The [research queue](../workshop/research/README.md) records when to revisit specialist roles.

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
