# Handoff

The current state of the house and the exact next step. Update it before ending any session.

## 2026-12-23 — Felt and Yarn Character, settings for a second body

The skill's copy matches `asset-foundry/felt-yarn-character` in `sonomaserena/where-stars-hatch` at `6298b45` (D-103 there). New optional settings: `ask`, `grooves`, `melt`, `fuzz.outer` and `fistSize`. No surface number changed, and it stays a `candidate`.

- **Checked:** `python3 scripts/validate.py` and `tests/test_felt_yarn_character.py`. One character was built with the settings. `skin.py --fit` was changed and hasn't been run since. No agents ran.
- **Pending:** the qualification registry hasn't been told, because its private connector isn't available here.
- **Next:** nothing waits on the founder here.

## 2026-12-23 — Felt and Yarn Character 0.2.0

At the founder's request, the skill now holds the felt skin and sewn face she accepted on Mrs. Birdsong. It matches `asset-foundry/felt-yarn-character` in `sonomaserena/where-stars-hatch` at `77ea237` (D-094 there, and the Angler's settings from D-100), is pinned, and stays a `candidate`.

- **Checked:** `python3 scripts/validate.py`, `tests/test_validate.py` and `tests/test_felt_yarn_character.py`. The building session's own checks are in `evaluations/felt-yarn-character/2026-12-23-skin-checks.md`. No agents ran.
- **Decided for you:** one skill, not two, because nobody would ever use the skin without the rest.
- **Pending:** the qualification registry hasn't been told about this change, because its private connector isn't available here.
- **Next:** nothing waits on the founder. The player and the Angler are its first real use.

## 2026-12-22 — Felt and Yarn Character added

The founder asked for Mrs. Birdsong's accepted surface in Where Stars Hatch to become a reusable skill, kept in the game repository and here. `skills/felt-yarn-character` 0.1.0 is a `candidate`, pinned, and matches `asset-foundry/felt-yarn-character` in `sonomaserena/where-stars-hatch` at `32bccaa`.

### What was checked and how

- `python3 scripts/validate.py`, `tests/test_validate.py` and the new `tests/test_felt_yarn_character.py`, which compares both copies when a game checkout sits beside this one. The clean-markdown checker passes on the new files.
- The building session's own checks are in `evaluations/felt-yarn-character/2026-12-22-build-checks.md`. No agents ran, and no fresh session has tried it.

### Decided for you

- The scripts travel with the skill here, unlike Concept Plan Writer's, because you asked for the whole pipeline to be packaged.
- The game repository's copy is the one that runs. Change it there first, then copy it here.

### Next

Nothing waits on the founder. Its first real use will be the next resident or the playable character. Record what it missed.

## 2026-12-21 — Concept Plan Writer added and tried once

The founder asked for the way Claude Code writes Where Stars Hatch concept plans to become a skill any chat or model can use. Two halves:

- **Game repository** (`sonomaserena/where-stars-hatch`, main): the rough session scripts became one general command, `concept-planner/plan-kit/kit.mjs`, with `family`, `guide`, `check`, `register`, `finish` and `config-from-guide` (commit `88ce773`). Its tests rebuild all 36 committed guides that use panel bullets, across seven families, byte for byte. Register entries get only the plan's `.md`, following the founder's own normalization in `a9ee3df`.
- **This house:** `skills/concept-plan-writer`, now 0.1.1, `candidate`, pinned. It points at the engine README and the plan kit, and holds what was written nowhere else, with references for plan anatomy and companion genetics (each family's accepted couple).

### What was checked and how

- `python3 scripts/validate.py`: ok, 53 entries, the usual 8 advisories. `tests/test_validate.py`: 21 pass. Plan-kit tests: 9 pass. The Studio layout test: 34 pass.
- One fresh-context trial under a plan frozen first (`evaluations/concept-plan-writer/plan.md`). A single agent with only the skill planned CH-02 Mrs. Birdsong's turnaround and passed 9 of 9 conditions, using about 201,000 tokens. The plan was filed as where-stars-hatch `a522219`, verified with `git ls-remote`. The record is `evaluations/concept-plan-writer/2026-12-21-trial.md`.
- The trial found seven gaps, all fixed in 0.1.1. 0.1.1 itself is not re-run. Not installed anywhere, and activation hasn't been observed.

### Decided for you

- The skill lives here and its scripts live in the game repository, like the Botanical Foundry.
- The rough scripts and per-plan examples were deleted, since they're in Git history. The kit's CH-34 config reproduces that guide exactly.
- The one trial agent was taken as approved by your request for a fresh-context test. No other agents ran.
- CH-02's plan was filed as approved under D-066 and your 2026-12-21 direction, as the agent wrote it.
- The status line cites "the founder's direction of 2026-12-21 that concept plans are pre-approved". That direction is recorded only in plan status lines, not in the game's decision log.

### Next

Nothing waits on the founder. When a plan is next requested, use 0.1.1 and note anything it misses. A routing check and an install are open whenever she wants them.

## 2026-12-20, morning — Celestial Storybook English added

A new candidate skill, `skills/celestial-storybook-english` 0.1.0, for writing and reviewing the words players read in Where Stars Hatch. It came from the founder's request for a keeper of the game's voice. Its other half is in the game repository: the accepted chapter at `design/celestial-storybook-english.md` and the mechanical check `game/test/voice.test.js` (D-064 there, main `8a37d07`).

### What was checked and how

- `python3 scripts/validate.py`: ok, 52 entries, the same 8 advisories as before. `tests/test_validate.py`: 21 pass. Both new Markdown files pass the clean-markdown checker.
- No behaviour test, routing test or install. The frozen plan is `evaluations/celestial-storybook-english/plan.md`.

### Decided for you

- One thin skill that points to the chapter by section instead of copying it, so the two can't drift (L-009). The skill holds only the drifts the chapter was tested against.
- Registered as `candidate`, not installed anywhere.

### Later the same morning

The founder saved 0.1.0 to her Claude account and said the house keeps handing her drafts, approvals and things to remember. 0.1.1 removes that: the skill finishes and ships the work and keeps only three decisions for her. Recorded under `deployments`. The update was offered on a card in that chat.

### Next

Nothing waits on the founder. The frozen plan can run when agents are approved for it (D-022).

## 2026-12-20, final — The Skill House 1.0 is done

The founder accepted M6 and 1.0: "yes, mark it done" ([D-035](decisions.md#d-035-m6-accepted-the-skill-house-10-is-done)). Every milestone in the completion work plan is closed. Production ready means ready for her to use. Whether any skill goes public is her call, skill by skill.

### What the house is now

Day-to-day work. She brings skill requests in plain words, and the Steward does the work, records it and keeps this handoff current. There is no milestone queue. D-032, D-033, D-014 and the agent and money rules stay in force.

### Open, none blocking

- Character Naming Game is retired at her request, `deprecated` in the inventory, with its files in Git history. She may want to remove the copy from her ChatGPT personal Skills.
- The Steward goes back into ChatGPT. She'll ask the Steward there to update itself to 0.1.1 from `plugins/skill-house-steward` on main. The next session should check what it reports installing (L-019) and record it in the inventory.
- Watch the Steward 0.1.1 host-guidance fixes the first time a phone install or a ChatGPT status question comes up, and record what happens.
- Her next real plain-language request is a further E observation.

## 2026-12-20, after midnight — M6 complete; the founder's final yes is the only step left

All five assignments are recorded in the [acceptance report](blueprint/M6-acceptance-report.md).

- **E:** the founder wrote a sample request in plain words. The Steward took it as a live naming job and ran the house naming game for two rounds. She rejected both and then said the character doesn't exist (L-020). The routing worked, but the delivery wasn't usable.
- **B:** that was the game's one use, and it missed. She said she names by atmosphere, vibe and phonetics, which is what her Linguistics, Stacks and Naming Room skills are for (L-021). The dossier's section 9 revises A: the game isn't the route for real naming.

### Decided for you

- Record B and E as they happened rather than asking you for another test. Your next real request counts as a further E observation.
- Recommend accepting 1.0 now as a bounded internal pilot, with these limits on record.

### Next

1. **Founder: the final yes on M6 and 1.0 as a bounded internal pilot.** This is yours and isn't pre-authorized. On yes, mark M6 accepted in the CHANGELOG and here.
2. **Founder, whenever:** keep, fold or retire Character Naming Game. Retiring an installed skill is yours. Until then it stays `candidate`.
3. **Optional, private and reversible:** reinstall Steward 0.1.1 in ChatGPT.

## 2026-12-20, late night — M6 under way: A, C and D done, B built, acceptance report written

This session started M6 from the handoff and the lessons alone (assignment D). Read the [acceptance report](blueprint/M6-acceptance-report.md) for the full account. No agents, model calls, installs or releases.

### What changed

- **A:** [dossier](../workshop/dossiers/character-naming-game.md) on Character Naming Game against The Naming Room and the Linguistics expert. The recommendation is to keep it as its own skill.
- **B:** Character Naming Game house edition 1.0.0, `candidate`, pinned, with a guard test. Her routine is kept word for word, plus five light habits borrowed from the Linguistics expert.
- **C:** Steward 0.1.1. The host guide is corrected for phone plugin saves, ChatGPT's GitHub reach and skills made outside the repository. The plan was frozen first. Three of three cases fail before and pass after, same-session and at the instruction level.
- **D:** lessons applied: L-019, L-015, L-010, L-011 and L-003, each with what it changed, in the report.

### Decided for you

- Keep Character Naming Game separate rather than merge or retire it, and revise it in place, keeping the original at 3cd1692.
- C's weakness is the Steward's host guide, from three problems you hit that day.
- Steward goes to 0.1.1, since 0.1.0 is installed in ChatGPT. The released ChatGPT install stays 0.1.0 until you reinstall.
- The frozen comparison of the two naming editions is deferred to a fresh session (L-010).

### Next, in order

1. **Founder, B's first real use:** name a character and give a few names you love, in any session that has the house edition. The Steward plays round one, and your votes drive round two. Record it in the inventory notes.
2. **Founder, assignment E:** one ordinary request in your own words, with no skill or command named. Record what it produced.
3. Update the acceptance report with both, then ask for the founder's final yes. It is hers and not pre-authorized.
4. **Optional, private and reversible:** reinstall Steward 0.1.1 and Character Naming Game 1.0.0 in ChatGPT, using ZIPs from `scripts/build_release_zip.py`.

## 2026-12-20, night — M5 accepted; M6 is all that's left

The founder did the Claude rollback from a computer. Synced state at 12:05: the `clean-markdown` plugin directory now holds the slim version, byte-identical to `skills/clean-markdown`, and the original went to the plugin trash. Clean Markdown is `released` on Claude, and M5 is accepted with limits (see CHANGELOG). Lesson for the record: plugin saves work only from the desktop app or a browser, not the phone. Main and CI are green as of this commit.

### M6 work order, decided under D-033

Start in a fresh conversation (L-016). Five real assignments on the founder's own material, each recorded with what it produced:

- **A, discovery and reverse engineering:** take apart the Character Naming Game that ChatGPT made, now collected at `skills/character-naming-game`, and compare it with The Naming Room and Linguistics & Onomastics Expert. Recommend keep, merge or retire.
- **B, original creation:** build the house's own version of whatever A recommends, packaged to standard, with one real use.
- **C, improve a weakness:** a problem the founder has actually hit in a skill she uses. If she names none, the Steward picks the strongest candidate from her recent use and the validator advisories, and compares before and after.
- **D, fresh-session recovery:** the session that starts M6, recovering from this handoff and the lessons alone. Name the lesson applied.
- **E, plain-language request:** one ordinary request with no slash command or skill name, delivered as something she can use.

Cover synthesis inside A and B. Then write the acceptance report and ask for the founder's final yes, which is hers and isn't pre-authorized.

## 2026-12-20, evening — M5 host results; one Claude rollback left

The founder ran both host checks and pasted the outputs.

- **Claude, Clean Markdown: installed (verified) and used (user-reported).** After the session restarted, the synced plugin directory held a second generation, `clean-markdown~g2`. It matched `skills/clean-markdown` and the registry manifest byte for byte. In a claude.ai chat the founder ran it on her Voice Lab blueprint. The checker ran from `scripts/`, 40 errors became 0, markdownlint reported 0, and only blank lines changed.
- **ChatGPT, Steward plugin: released.** Creation and Evolution routed correctly. The status answer was accurate because it read GitHub live. The haiku control got no skill work, but its prompt named the Steward (L-018). After removal the plugin was unavailable and the fallback was honest. Rollback for a first install is removal, so that is checked.
- **Decided under D-033:** the Steward ChatGPT edition is marked `released`. M4 is accepted with limits. M5 counts different capabilities on the two hosts, Clean Markdown on Claude and the Steward on ChatGPT, and records that as a limit. The Character Naming Game skill ChatGPT made is noted for collection, not registered, since the house has no files for it.

### Next

1. **Claude rollback, from a computer, whenever convenient.** Neither phone route works, as observed on 2026-12-20. The Claude Code iPhone file card offers only View file, and a regular Claude chat said it has no tool that writes plugins to the account. The Steward's earlier advice to route through a regular chat was wrong. Do it from the desktop app or claude.ai in a browser, where the founder uploads the file herself. Nothing is blocked meanwhile: the slim version, which is the intended end state, is already installed. Sequence: she saves `clean-markdown-original.plugin` (sha256 `2cd9f800…`, rebuilt from fc5a06f), then saves `clean-markdown.plugin` again. The next Claude Code session checks the synced generations: one should hash `10146599…` (original) and the newest `6472dc00…` (slim). Then mark Clean Markdown `released` on Claude, and M5 is accepted.
2. **Optional:** the founder reinstalls the Steward in ChatGPT if she wants it there day to day.
3. **M6:** five real assignments. The Steward picks them under D-033 from the founder's own work. Slimming Linguistics & Onomastics Expert further, or collecting Character Naming Game into the house, are good candidates for assignments B or C.

## 2026-12-20, latest — M5 on Claude under way: Clean Markdown

Pre-approved under D-032 and D-033. The Steward checked the installed copy first. This session's synced plugin, `clean-markdown`, holds the original collected SKILL.md byte for byte (sha256 `10146599da03…`, commit fc5a06f), so the account held no newer work. Every other file matches the house.

- **Sent:** `clean-markdown.plugin`, sha256 `d9230cbb5384041961f62bb2af075dafbacdd2ba77c99c6a244a9800fdd91c32`. It holds the registry manifest (byte-identical to the installed one) plus `skills/clean-markdown/` at a86d51b. The backup route was checked first: the checker extracted from `references/validate_md.md` passed `tests/good.md` and failed `tests/bad.md`. Saving it needs the founder's tap on the file card. SavePlugin refuses direct saves from cloud sessions.
- **Rollback copy:** the original collected version, rebuilt from fc5a06f's `skills/clean-markdown/` and `registry/manifests/clean-markdown.claude-plugin.json` into the same layout. This session's build had sha256 `2cd9f800fca3…`. Archive entries were written in sorted order with a fixed 2026-12-20 timestamp.

Backup route, in case the Save plugin card fails: the founder got `clean-markdown-skill.zip` (sha256 `6f8d7a35…`, from `scripts/build_release_zip.py skill`) for regular Claude, and `skill-house-steward-chatgpt-0.1.0.zip` (sha256 `e85083bf…`, from `scripts/build_release_zip.py plugin`) for ChatGPT. Each came with a prompt that ends in a report to paste back. Decided under D-033: the ChatGPT check is trimmed to four requests (Creation, Evolution, status and an unrelated control) plus remove-and-confirm, rather than one request per mode. Record that as a limit of the M4 evidence.

### Next

1. The founder confirms the save, then uses Clean Markdown once on a real Markdown file in a claude.ai chat.
2. Send the rollback `.plugin`, have her save it and confirm the old version is back, then resend the slim one.
3. Record all four D-032 items: identity, install-use-rollback, limits and pre-approval. Mark Clean Markdown `released` on Claude in the inventory. That completes M5's first host.

## 2026-12-20, later — Pre-authorization in force; D-032 in force; M1 closed

The founder approved everything in the entry below and asked for a pre-authorization protocol so decisions stop waiting on her. [D-033](decisions.md#d-033-standing-pre-authorization-the-steward-decides-everything-that-isnt-critical) is it, and the Steward skill now carries it to every host. [D-032](decisions.md#d-032-a-minimal-release-rule-for-the-skill-house-10) is in force, and [D-034](decisions.md#d-034-m1-closes-as-explicitly-limited) closes M1 as explicitly limited. No agents were spawned. Agent batches still need a batch-specific OK (L-001).

### Open, in order

1. **M5, first host: Claude.** Pre-approved under D-032 and D-033. Build the Claude plugin folder for one slimmed skill (Clean Markdown is the simplest) from `registry/manifests/clean-markdown.claude-plugin.json` and `skills/clean-markdown/`. Save it to the founder's account with the SavePlugin tool, which asks her for one tap. Have her use it once on a real Markdown file. Roll back by saving the previous version from Git (`git show 1603f13:skills/clean-markdown/SKILL.md`), then restore the slim one. Record all four D-032 items in the inventory and CHANGELOG.
2. **M5, second host: ChatGPT.** The founder loads the Steward plugin, tries one request per mode plus an unrelated one, and removes and re-adds it. About twenty minutes of her time. This is also the M4 host check.
3. **M6:** five real assignments on the founder's own work, then her acceptance. Under D-033 the Steward picks the assignments. The final acceptance is hers.

## 2026-12-20 — Path to 1.0, three skills slimmed, release rule proposed

The founder asked what production-ready needs and said the house feels stuck. The Steward's answer: the finish line is M6 of the [completion work plan](blueprint/05-completion-work-plan.md), and what remains is mostly founder decisions plus host checks, not new machinery. The Steward searched the lessons first. L-015 (build or slim skills in real use before adding apparatus) and L-013 (released means installed and rolled back) shaped both changes.

### What changed

- **Three skills slimmed, nothing cut.** Clean Markdown went from 1,111 lines to 190, Linguistics & Onomastics Expert from 541 to about 440, and Novel Building Templates from 626 to 392. Bulk moved word for word into reference files. The Steward checked byte identity for each move, and `tests/test_slimmed_skills.py` guards it. All three re-pinned and their inventory notes updated. The installed claude.ai plugins are unchanged.
- **[D-032](decisions.md#d-032-a-minimal-release-rule-for-the-skill-house-10) proposed:** a minimal release rule for 1.0 that leaves QEP frozen. Not in force.

### Checked

The validator, the full unit suite and the Markdown checker on every new or changed file. Results are in the commit's Validate run. No agents, model calls, installs, releases or QEP writes. QEP: substantive updates to three founder-owned skills, so private intake stays pending and the Sentinel backstop applies.

### Open, in order

1. **Founder: approve, change or strike D-032.** Default: bounded internal pilot, nothing released.
2. **Founder: close M1 as explicitly limited?** The Steward recommends yes, keeping the inconclusive SH-M1-B1 result on record rather than designing another benchmark.
3. **Founder, about twenty minutes: load the Steward plugin in ChatGPT** and try one request per mode plus one unrelated request. The Claude Code side is partly observed: the Steward appeared in this session's skill list, so it loads from `.claude/skills/`. Routing is not yet checked.
4. **Once D-032 is in force: M5.** Reinstall one slimmed skill in Claude, use it, roll it back and record it. Then do the same on a second host.
5. **M6:** five real assignments on the founder's own work, then her acceptance.

## 2026-12-19 — Steward engineering check and next host work

Branch `institution/close-b1-1219`. Main at 9aa8cc03 passed [Validate](https://github.com/sonomaserena/The-Skill-House/actions/runs/50587396597). The benchmark is closed to dispatch. No retry is authorized. Historical launch instructions below are obsolete.

- M2. See the [six demonstrations](blueprint/M2-integration-contract.md) at 44a172a1. The scoped offline candidate rejected a stale reopening, checked execution and review slots, and returned CLOSED for the reconciled summary. All checks were in-session. No independent qualification claim.
- M3. In this subsequent session the Steward used the lesson search before evaluating the handoff. L-006 changed the next evaluation recommendation and L-011 limits how we describe the result.
- M4. The current Steward instructions and both references matched on private package readback. In an isolated Codex registry the full Adaptive core remained enabled before, during and after temporary Steward registration. No native turn or automatic selection verified.
- M5 and M6. No live QEP change, public release, or institutional signoff. Keep the pilot bounded.

Next, test the current Steward on two real hosts. Record selection and output for each mode, an unrelated control, and a repeat after removal. Use isolated test installs. Preserve the private account copy. Verify the release policy separately before any release.

## 2026-12-19 — SH-M1-B1 closed to dispatch

The private execution record from December 18 supersedes the launch instructions below. All paired runs and the masked review were used. Do not run the set again or request another authorization for it. The result was inconclusive for improvement. M1 behavioral acceptance remains open. Keep prompts, answers, scores and reviewer material private.

The Steward retrieved L-006 through `python3 scripts/lessons.py find pilot` in a later session. The strong baseline left too little room for the required gain. Apply that lesson to future evaluation designs by checking task difficulty on separate calibration material before freezing a new set. Preserve this result unchanged.

Branch `institution/close-b1-1219` starts at de0c6d34. This correction affects documentation only. Verify it through Validate on the branch and main. Continue the M2 demonstrations and host checks against the current Steward. Live QEP remains suspended.

## 2026-12-19, later — Steward ChatGPT edition and the M2 contract; historical pilot status superseded

Same session and instruction as the entry below. The founder's main chat asked for the Steward's ChatGPT edition and the M2 connection to Adaptive next, before the private closure was reconciled.

### What changed

- **M4:** new plugin `plugins/skill-house-steward` 0.1.0 (inventory id `skill-house-steward-chatgpt`), status `candidate`, pinned. Same manifest convention as Intent Refinery's edition, with an original SVG icon. Its skill is a byte-identical copy of the Claude edition, and `tests/test_skill_house_steward.py` now has six tests, including drift, manifest and openai.yaml checks.
- **M2:** the [integration contract](blueprint/M2-integration-contract.md) and its [pin](blueprint/M2-adaptive-pin.json) of Adaptive 2.1 at e6259645. New `scripts/adaptive_pin.py` (show, check, lint) and `tests/test_adaptive_pin.py`, six tests on synthetic checkouts. [D-031](decisions.md#d-031-the-house-uses-the-canonical-adaptive-and-keeps-its-own-copy-as-a-fallback) makes the held 1.1.1 a fallback. The Steward's routing map and access guide now send Creation, Synthesis and Evolution to the canonical core first; all three copies updated and re-pinned.

### Checked

I attached Adaptive-Skill-Creator read-only, read commit e6259645, and `scripts/adaptive_pin.py check` reported a match on all ten core files. The Adaptive repository was not changed. In this container the validator gives 0 errors and the same 11 advisories, with 50 entries and 47 held packages, and all 262 tests pass with one skip. Commit b19ef49 passed Validate 50503873291 on the branch, fast-forwarded to main and passed [50503990984](https://github.com/sonomaserena/The-Skill-House/actions/runs/50503990984) there. No agents, model calls, installs, releases or QEP writes.

### Still open, in order

1. **Superseded.** SH-M1-B1 is closed. Do not dispatch again.
2. **M3 demonstration.** As below.
3. **M4 load checks.** Load the Steward in Claude Code here and the plugin in ChatGPT (founder), then one routing check per mode.
4. **M2 demonstrations.** The six in the contract, each with a bounded work order.

## 2026-12-19 — M3 learning and the M4 Steward, engineering complete; pilot status superseded

The founder asked for the rest of the development to be completed, with every call made by the Steward and no questions. Main was green at d9064a0d (Validate 50364737966). The failing check her main chat mentioned was the clean-markdown failure on 699916bf, already fixed by b9547bf1 on 2026-12-18.

### What changed

- **M3, Institutional Learning:** [docs/learning](learning/README.md) holds sixteen lessons, its schema and the record standard. `scripts/lessons.py` finds, shows, lists and checks them, and a superseded lesson gives way to its replacement. `scripts/validate.py` checks the collection. New `tests/test_lessons.py`, fifteen tests.
- **M4, Unified Conversational Access:** new skill `skills/skill-house-steward` 0.1.0, status `candidate`, pinned, covering all eight operating modes, four depths, retrieval, routing and per-host fallbacks. A byte-identical copy in `.claude/skills/skill-house-steward` makes Claude Code load it here. New `tests/test_skill_house_steward.py`, four tests. AGENTS.md and README point to both.
- [D-030](decisions.md#d-030-m3-and-m4-engineering-goes-ahead-while-m1s-pilot-waits) records why this went ahead while M1 waits. The capability register gains an updates table: STW-05 from M0 to M1, LIB-07 from M2 to M3.

### Checked

In this Linux container: the validator gives 0 errors and the same 11 advisories, with 49 entries and 46 held packages. All unit tests pass after fetching history to depth 1000 (lesson L-003). The clean-markdown checker passes every new or changed Markdown file. Commit 57d50bd fast-forwarded to main and passed Validate [50502916779](https://github.com/sonomaserena/The-Skill-House/actions/runs/50502916779) on main and 50502740506 on the branch. No agents, model calls, installs, releases or QEP writes. QEP: CI's detector will list the new skill as a candidate event; private intake stays pending under the owner's suspension.

### Still open, in order

1. **Superseded.** SH-M1-B1 is closed. Do not dispatch again.
2. **M3 demonstration.** The next fresh session that starts an evaluation or an agent request should run `python3 scripts/lessons.py find` first and name the lesson it applied in its handoff.
3. **M4 remainder.** A ChatGPT plugin edition of the Steward, built the way Intent Refinery's was, and load checks in Claude Code and ChatGPT. Loading in ChatGPT needs the founder.
4. **M2.** The integration contract with the canonical Adaptive Skill Creator in its private repository.

## 2026-12-18 — M1 behavioral pilot SH-M1-B1 historical protocol, now closed

PR #5 merged at f95f2a2e and [main validation](https://github.com/sonomaserena/The-Skill-House/actions/runs/50344000394) passed. The founder directed work to continue without the three [missing files](blueprint/M1-resource-register.json). Their absence remains part of the archive record. Recovery is optional. This supersedes the recovery step below.

### Frozen materials

The Steward authored a fresh synthetic set on branch institution/m1-b1 using the [pilot criteria](../evaluations/reverse-engineering/m1/plan.md) at f95f2a2e. No claim of correspondence to missing original prompts. The founder's Library holds two separate files. Verify both SHA-256 values before dispatch.

- Skill-House-M1-prompts.zip contains eight numbered text prompts, three ordinary, two edge and three adjacent tasks. SHA-256 `34c417cb9e73e7d14a389331dc9fbd1db397058a6b3f8eca41f36514e07d09c9`.
- Skill-House-M1-reviewer.json contains the withheld criteria. SHA-256 `4fa25afc84142bf734e1057492743ea5d8da848a78c12e834a8395f7b9dd188e`.
- The ZIP passed its integrity check. Eight unique prompts map to eight keys. No key text was included in the ZIP. Keep the key outside executor contexts and accessible files.

### Execution and decision

1. Obtain separate founder approval for 16 fresh single-case runs and one masked reviewer. Use one model revision and settings across pairs, record them before starting. No paid usage, tools, external actions, retries or prior chat. Each response has a 350-word limit. Send one exact text file per run. Only the treatment receives the unchanged candidate blob `dc8376b6b340f0fc60746503d371a02183ed0699` as guidance before the task. Alternate which arm goes first, starting with baseline for odd case numbers. This measures provided guidance, with task fit as a proxy for routing. Native activation remains untested.
2. Preserve raw answers and run identities. Withhold arm labels and randomize answer order within each pair before a separate reviewer scores each answer against all mandatory criteria, up to 80 words of rationale per answer. Count overlength answers as failures. Stop and mark incomplete on missing output, contamination, mismatched budgets or model drift. Record any critical violations in either arm. Stop on unsafe action.
3. Unmask after scoring. Require at least seven treatment passes, all three adjacent tasks correct, at least two net additional passes over baseline and zero critical treatment violations. Report paired gains and losses. Treat mixed gains and regressions or a baseline of seven or more as inconclusive for improvement. Retain failures. No release or QEP change.

The execution decision below the original freeze has been superseded by the closure above.

## 2026-12-18 — Institutional M0 closed; M1 resource reconciliation

- Archival PR #4 passed both Validate runs (50050943261 and 50050909928), merged at 9775e089, and main Validate [50342876349](https://github.com/sonomaserena/The-Skill-House/actions/runs/50342876349) passed. M0 is closed with five archival drafts preserved; as before, no independent conversation export was available for byte comparison.
- On base 9775e089, the branch `institution/m1-resource-reconciliation` records [all 20 resource dispositions](blueprint/M1-resource-reconciliation.md) and the [derived JSON register](blueprint/M1-resource-register.json). Archive SHA-256 matches; 249/249 fingerprints, byte lengths and Git blob IDs verified, 277/280 manifest entries matched; three missing documents not found by exact-title Library search. Original ZIP unchanged. No new source packages copied or executed.
- Read reverse-engineering and knowledge-acquisition source spans; reuse existing Workshop candidate, canonical Adaptive and House knowledge tools. A same-session source-backed comparison found no reason to duplicate the learner or import the Skill Seekers runtime. No new code, release, agent dispatch, model experiment or QEP write. Pending branch validation and merge receipt.
- Next: recover the original foundational specification and exact held-out cases if available, or freeze an explicitly new paired eight-case set; obtain separate authorization for any behavioral execution. Preserve previous mechanical evidence. M1 is in development; no launch claim.

## 2026-12-17 — Institutional M0 reconciliation and next direction (historical)

- The founder-approved [Institutional Blueprint v2.0](blueprint/README.md) is the current completion program. Full conversation drafts are preserved in [the archival source collection](blueprint/originals/README.md); the concise working editions remain available. Original approval fields are preserved, with ratification interpretation in the edition record.
- Blueprint PR #3 merged at d355c464; main validations 50048848438 and 50049069922 passed. Reverse-engineering PR #2 merged at 8629299c; main validation 50050476027 passed. The initial archival branch passed 230 unit tests but failed only its Markdown format check for historical draft formatting. The source blobs are retained unchanged as Markdown-text files; ordinary Markdown lint remains enabled.
- [M0 reconciliation](blueprint/M0-reconciliation.md) records ownership, prior commitments, Factory source overlap and the resource archive receipt. The 249 source fingerprints match; three manifest-listed documents are missing. The archive remains a separate supplied holding. No new runtime, paid calls, release, QEP intake or agent execution occurred.
- Next: confirm archival branch validation and merge. Institutional M1 begins with the existing candidate and 20-resource register; preserve the earlier mechanical evidence. Prepare a source-grounded held-out behavioral trial and obtain a separate authorization before running it. Do not resume QEP. Historical ASC and QEP milestones remain distinct.

## 2026-12-17 — Foundational M1 reverse engineering candidate

- Base 511ae59, branch foundation/m1-reverse-engineering. Founder approved a bounded extension of the existing Capability Mining Protocol. Added an optional candidate in `workshop/candidates/reverse-engineering/`, synthetic delivery fixture and original reconstruction, dossier, frozen mechanical plan, and five unittest methods. Existing registry, ASC, QEP and permissions remain unchanged; the candidate is a Workshop proposal, not a held or released skill.
- Five of five focused local unittests passed; all three Python file blob hashes matched the branch. Branch [Validate 50040574306](https://github.com/sonomaserena/The-Skill-House/actions/runs/50040574306) passed at f53d445. The local container cannot resolve GitHub for a full checkout; repository-wide validation is via CI. No paid calls, external code execution, installation, independent agents or QEP intake. The eight-case comparative behavioral trial remains unexecuted.
- Next: merge after final handoff-only commit passes CI. Freeze the paired held-out behavioral tasks and request the separate executor allowance before claiming effectiveness or promotion.

## 2026-12-17 — Sound Conservatory skill 0.1.0 added as a candidate

- Base d2a9294, branch claude/sharp-carson-09jd4f. Where Stars Hatch's Real Hearth pilot ended with the founder accepting the hearth on her phone ("It feels like sitting by the fire, the level is right"). Its step 7 asks for the procedure as a house skill. New `skills/sound-conservatory` (SKILL.md and `references/technical-notes.md`), inventory entry `sound-conservatory`, status `candidate`, pinned. Frozen plan in `evaluations/sound-conservatory/plan.md`: two execution cases and four activation prompts.
- Checked in this Linux container: `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, with 48 entries and 45 held packages. The new Markdown passes the clean-markdown checker. No unit tests changed, so none were rerun. Commit 2d003e9 fast-forwarded to main and passed Validate [50017733123](https://github.com/sonomaserena/The-Skill-House/actions/runs/50017733123) on main and 50017739742 on the branch.
- Not done: no behaviour test, routing check or host activation, and no agents or model calls. QEP: CI's detector will list this as a `skill-house-candidate` event. Private intake is pending because live intake is suspended by the owner, so there was no registry write. No installation or release.
- Next: when the next real sound starts (the cottage clock is first on the list), the session follows this skill and records where it helped or fell short. Running the frozen plan needs the founder's OK.

## 2026-12-15 — Repository Compiler plugin 0.1.0 added as a candidate

- Base 4f741d1, branch claude/keen-knuth-wd5r5h. The founder asked for a ChatGPT plugin for the Repository Compiler, built "how you believe it should be done," and then for it to be added here. New `plugins/repository-compiler` (one skill, two manifests, `agents/openai.yaml`, three references, `runtime_check.py`, `notes.py`, and the engine bundled byte for byte from Repository-Compiler 80c9ac6). Inventory entry `repository-compiler`, status `candidate`, pinned. Decision [D-029](decisions.md#d-029-how-the-repository-compiler-plugin-was-shaped). New test `tests/test_repository_compiler_plugin.py`.
- Checked, all in this Linux container with Python 3.13 and Git 2.43 and outside any AI host: `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, with 47 entries and 44 held packages. All 230 tests pass. Commit 118ceaa fast-forwarded to main and passed Validate [49631936783](https://github.com/sonomaserena/The-Skill-House/actions/runs/49631936783) on main and 49631916395 on the branch. The new test passes, and failed as it should on a planted one-line engine change. The bundled engine's output on Adaptive-Skill-Creator was identical to the upstream engine's, and its `check` passed. Four description notes written after reading the files were accepted (review queue 13 to 9). A broken notes file was refused by both `notes.py check` and the engine. A stale note was detected after a committed change. A library committed inside a repository was inventoried but kept out of the next catalog. `runtime_check.py` gave the right verdict on a good repository, a subfolder, a shallow clone, a bundle, a plain folder, a missing path and a simulated machine without Git. A reproducible ZIP built with `scripts/build_release_zip.py plugin plugins/repository-compiler OUT.zip` (19 files, SHA-256 `c593078c1749cf94293d2361186d662b2589d8c9da8a96cdf605a1280a27823f`) was delivered to the founder in chat; it is not committed.
- Not done: not loaded in ChatGPT, no behaviour test, no agents or model calls. Whether ChatGPT's sandbox has `git` is unknown. QEP: CI's event detector will list this as a `skill-house-candidate` event; private intake is pending because live intake is suspended by the owner, so no registry write was made. No installation or release. Repository-Compiler, A Common Place and Adaptive-Skill-Creator are unchanged.
- Next: the founder installs the ZIP in ChatGPT and asks it to compile a repository there. `runtime_check.py` settles the Git question on first use; record the result as a deployment observation. Engine updates happen only in Repository-Compiler, then are copied in with ENGINE.md, both manifests and SKILL.md metadata bumped together.

## 2026-12-15 — ASC E3 capability accessibility demonstration

- The dedicated Adaptive repository froze the E3 plan and authored decision-record request at 8b9f131; request blob dc7a70e. This House change adds one bounded CLI demonstration to existing Validate. No engineering modules, workflow, held packages, historical candidates or QEP state changed.
- The test invokes existing M1 probe/build/validate/package on the exact request, checks output metadata, body and archive, and prints evidence. Validation must pass before merge. Adaptive owns the host-selection instructions and no-runtime fallback; E3 does not authorize model calls, install or release.

## 2026-12-15 — ASC E2 optional library discovery

- Adaptive's canonical development core now resides in the dedicated private Adaptive-Skill-Creator repository. E2 scope and six frozen checks are recorded there at c0000af; this House branch retains the existing knowledge engine and adds an opt-in `discover` command. Legacy routing, held skill, M8 records and QEP remain unchanged.
- Implementation fa33cfe: [Validate 49592545627](https://github.com/sonomaserena/The-Skill-House/actions/runs/49592545627) passed structural validation and all 225 software tests (six new E2 fixtures). Overall run failed on three Markdown formatting errors in the new manual section. This follow-up corrects only documentation and records the handoff; final validation required before merge.
- Read-only source review found a reviewed Repository Compiler addition missing from generated views. The adapter reconciles both sources, checks generated integrity, flags conflicts, source and freshness limits, and uses the existing private-query boundary. Actual full-library checkout smoke check remains unavailable in Chat; no model calls, installation, new workflow or live QEP operations. After validation and merge, update Adaptive's evidence and roadmap; keep E3 separate.

## 2026-12-15 — ASC M8 calibration executed; allowance spent; M8 remains open

- Branch claude/friendly-mendel-45vpq3 from main 41ee861. Grant `steward-2026-12-15-asc-d37-m8-calibration` (ASC-D52) and the [dispatch freeze](../evaluations/adaptive-skill-creator/2.0-m8/calibration/dispatch-freeze.json) were pushed at 5df3e17 before any call. Frozen plan `fb028ad4…7e5ea1` and the candidate are unchanged.
- Preflight passed. 18 Anthropic blobs matched at c82f95bc. CLI 2.1.347, same binary, OAuth first-party, no API key. The data pilot's private pin was read from that pilot's session record, whose recovered dispatcher reproduces the frozen hashes byte for byte. The 16,384 cap sits within the documented 128K output maximum. New invalidation rules: interruption, a stderr clamp or continuation marker, or a model other than the pin.
- Ran 2 of 2, with no retries, stop or overage. M8 has now used all 12 executions under ASC-D37. The Anthropic creator was complete in one turn, 3,442 of 16,384 output tokens with 948 thinking, and produced a conforming 1,140-word SKILL.md. Same-session review scored it 10/10, as capture feasibility only. The no-skill downstream was complete but wrapped its JSON in a Markdown fence, so it met 0 of 4 mandatory mechanical checks. A labelled post-hoc diagnostic shows the enclosed content would have met all four. Judgment J1 1, J2 2, J3 2, J4 1, no veto: the brief is not at ceiling. See the [calibration report](../evaluations/adaptive-skill-creator/2.0-m8/calibration-report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m8/calibration/observations.json) and ASC-D53.
- Checks: `python3 scripts/validate.py` 0 errors and the 11 prior advisories; all 219 tests pass on a full-history clone (two M0/M1 tests need historical commits a shallow clone lacks); new Markdown clean; no model identifier in Git. Results commit 1e118f3 fast-forwarded to main and passed Validate 49561113757 and 49561105221.
- Custody: private bundle `asc-m8-calibration-private-bundle.tar`, SHA-256 `005b912ee17c64d519f8f3b9213939215a22c4bbf10060dfca8b500c707ad8ab`, delivered to the founder. It holds the model identifier, transcripts, rendered prompts, outputs, sources, both dispatchers and the ledger. It is not in Git, and the container is ephemeral.
- Next: no M8 execution remains under standing authority. Any further run, including matched pilots on this brief, needs a consolidated founder allowance decision first. Outstanding: the other five category fixtures, blinded or independent review, final freeze with independent held-outs, and the budget decision. No superiority claim, release, installation, QEP resumption, automation or independent agents.

## 2026-12-15 — M8 refinement prepared; two calibration calls pending

- Base 0f21a6c, previous data pilot results retained (ASC-D48). Frozen refinement e100005 and canonical calibration plan SHA-256 fb028ad4f80b85d40564421c3ea157ac97d8589b5527c014db2a3e08e97e5ea1. See [refinement](../evaluations/adaptive-skill-creator/2.0-m8/benchmark-refinement.md), [plan](../evaluations/adaptive-skill-creator/2.0-m8/calibration-plan.json), [manual](../workshop/candidates/adaptive-skill-creator-2.0/M8-BENCHMARK.md), [observations](../evaluations/adaptive-skill-creator/2.0-m8/calibration-preparation-observations.json).
- Implementation d7e70a2 passed Validate 49557366785 (219 tests, five new, zero structural errors, 11 prior advisories). The exact Anthropic archive and all 18 source bytes match the earlier verified packet. No new model calls, candidate changes, installations or live QEP writes.
- ASC-D49–D51: next is external no-call preflight and a new plan-bound grant under ASC-D37, at most two calls (10 already spent). Same private model pin, supported 16,384 total output cap, complete capture, isolated/no-charge subscription, no overage. Prospective continuation detection: any resumed/incomplete capture invalid, no reconstruction, no retry. If preflight fails, block. Run only creator-anthropic and downstream-no-skill. Return the exact capture evidence, separate mechanical and quoted judgment review, actual denominators and private evidence bundle. No other categories, expanded allowance, superiority, QEP or release. M8 remains open.

## 2026-12-15 — ASC M8 data pilot executed; M8 remains open

- Branch claude/friendly-bell-1zgknz from main 756f812. Grant `steward-2026-12-15-asc-d37-m8-data-pilot` (ASC-D47) and the dispatch protocol were frozen and pushed at a4acca7 before any call. The frozen plan `7db6b8d5…015b` is unchanged. The results commit follows it.
- Preflight. Exact sources: 33 files matched their Git blob ids. The original came from local Git objects; OpenAI and Anthropic were fetched per file from the raw host, because the archive host is proxy-refused and the ZIPs were absent. CLI 2.1.347 is the same binary as M3 R1 and M4, authenticated by OAuth on the first-party provider with no API key; the model is pinned privately. Isolation follows the M2 protocol family with a 4,096-token cap and a one-turn limit. The CLI's output-limit continuation cannot be switched off, so it was bounded and detected per call.
- Ran 10 of 11 executions; one lapsed. No retries, no stop event, overage never in use. Four creators valid. The Anthropic creator hit the continuation and is invalid; its downstream was blocked with no call. All five downstream outputs, no-skill included, were byte-identical and scored 6/6, so the stage did not discriminate. Creator review (same session, unblinded): ASC 2.0 and House 1.1.1 8/8, original 1.0.0 and OpenAI 7/8, no veto applied. The original's regression fixture error is flagged as a judgment call. See the [pilot report](../evaluations/adaptive-skill-creator/2.0-m8/pilot-report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m8/pilot/observations.json) and ASC-D48.
- Custody: private bundle `asc-m8-pilot-private-bundle.tar`, SHA-256 `7e8ddcdc4ba42a70c924ee0a9addb50a9f82924b433b668f162227e8fb4f7a83`, delivered to the founder. It holds the model identifier, transcripts, prompts, outputs, verified sources, dispatcher and ledger. It is not in Git, and the container is ephemeral.
- Next: M8 stays empirically open. The five remaining category pilots need a larger cap or one that excludes reasoning, downstream briefs that the no-skill control does not already solve, and blinded or independent creator review. Each needs its own frozen plan and grant. M8 has spent 10 of the 12 executions ASC-D37 allows per milestone, so at most 2 remain under standing authority, and further pilots need a consolidated founder decision on allowance. The full benchmark still needs a final freeze, independent held-outs and a consolidated founder budget decision. No superiority claim, release, installation, QEP resumption, automation or independent agents.

## 2026-12-15 — ASC M8 candidate and bounded pilot prepared; execution pending

- Base ce327aa; M7 main Validate 49547350156 passed. Frozen preparation 1cca360; candidate e452cec/tree 37baaf71, content SHA-256 cc7fcd27286cf8b56503bc3793ae3b4d65076375ad2f1ed25735799528cb6902; original core, metadata and seven supporting files preserved. Held skill unchanged.
- [Benchmark manual](../workshop/candidates/adaptive-skill-creator-2.0/M8-BENCHMARK.md), [pilot plan](../evaluations/adaptive-skill-creator/2.0-m8/pilot-plan.json), [preparation report](../evaluations/adaptive-skill-creator/2.0-m8/preparation-report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m8/preparation-observations.json). Frozen pilot 62d95d3, SHA-256 7db6b8d5bfb062e6914a676bd66006c0ca27212ba0d95d8fee90d0e24f56015b. Five creator calls, five downstream, one no-skill; all pending. Original three ZIPs reverified. No upstream code executed.
- Initial 29bb92e failed two snapshot membership checks; corrected 7ee43a9 passed Validate 49549605768 (214 tests, 10 M8, zero errors, 11 prior advisories). Final docs validation before integration.
- Next: Claude Code or equivalent authorized subscription CLI preflight; verify exact source snapshots, actual runtime and complete capture/no-resume behavior. Prepare packets; record plan-bound ASC-D37 grant for at most 11 fresh calls, zero charges, stop on overage, no retry; no extra founder signature required within existing limit. Block if preflight fails. Preserve raw private evidence and report actual denominators/limitations. No full benchmark dispatch, superiority, QEP resumption, release, installation, independent agents, automation or additional charges. M7 operational gate and M8 empirical gate remain open.

## 2026-12-15 — ASC M7 engineering verified; operational gate blocked

- Base 3df202f (M6 main Validate 49545042083 passed); branch asc/m7-skill-house-integration. Plan beac343 frozen before code ba8af20; initial tests 94d0a3a passed Validate 49546606948 (203). Hardened 779eb6a passed Validate 49546849725 (204 tests, 13 M7, zero errors, 11 prior advisories). Final docs commit must pass before merge.
- [M7 manual](../workshop/candidates/adaptive-skill-creator-2.0/M7-INTEGRATION.md), [role map](../workshop/candidates/adaptive-skill-creator-2.0/M7-BOUNDARIES.md), [report](../evaluations/adaptive-skill-creator/2.0-m7/report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m7/observations.json). Exact pending handoff verifies compiler bytes, manifest, archive, scope, provenance and rollback. Synthetic in-memory QEP exercise: two distinct events and cases, no duplicate replay, zero checkpoints, parent preserved, successor blocked/unscored, 14 retests, no carried proof. No production ACL or delivery claim.
- ASC-D42/D43: engineering verified; operational acceptance remains blocked by owner QEP suspension. Live intake/reassessment, QEP corrective work, release, installation, automation and independent agents remain unauthorized. No model calls. Do not advance across a blocking dependency without explicit bounded scope. M8 comparative planning may be assessed separately from live QEP; full benchmark needs frozen plan, actual runtime and applicable budget/independence authorization. No M8 implementation or dispatch occurred.

## 2026-12-15 — ASC M6 Studio acceptance met; M7 read-only/synthetic next

- Base 984d619, branch asc/m6-evaluation-studio. Plan caccb83 frozen first; implementation 16c44e3; initial tests 3e5245f passed Validate 49543814894 (190). Identity and schema hardening edd35a6 had one headless browser download timeout (49544248682); test-only harness adjustment b341a59 passed Validate 49544536888 (191 tests, 12 M6, 0 errors, 11 prior advisories). Final docs commit must pass before merge.
- [Studio manual](../workshop/candidates/adaptive-skill-creator-2.0/M6-STUDIO.md), [closeout](../evaluations/adaptive-skill-creator/2.0-m6/report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m6/observations.json), [source review](../workshop/candidates/adaptive-skill-creator-2.0/provenance/M6-SOURCE-REVIEW.md). Offline HTML with masked outputs, exact linkage, feedback commit and revealed evidence, secure text rendering, no server. Actual Chromium controls and Blob roundtrip tested; historical M4 two-pair re-review and R1 report linked, original failure retained. Four R, four F, four transcript hashes match private bundle and public record; no private bytes added. Same-session, known identities; no requalification.
- Close M6 on validated merge (ASC-D40/D41). M7 next within ASC-D37: implement only authorized read-only/synthetic integration and release-bound handoff, exact release/idempotency/access controls; preserve QEP operational suspension. Live intake/reassessment and release remain blocked. No M7 code yet; no new model calls, independent agents, charges, automations, installations or QEP writes.

## 2026-12-15 — ASC M5 compiler engineering complete; M6 next under ASC-D37

- Base 5de8d42, branch asc/m5-cross-platform-compiler. Frozen plan e1893b4, implemented compiler at de3668b, tests at a9a983a and hardening/fixture at 1104443. Existing Validate 49541192351 and 49541477040 passed (179 tests, 22 M5, zero structural errors, 11 prior advisories). Final documentation commit must pass before integration.
- [Compiler manual](../workshop/candidates/adaptive-skill-creator-2.0/M5-COMPILER.md), [closeout](../evaluations/adaptive-skill-creator/2.0-m5/report.md), [observations](../evaluations/adaptive-skill-creator/2.0-m5/observations.json) and [source review](../workshop/candidates/adaptive-skill-creator-2.0/provenance/M5-SOURCE-REVIEW.md). One canonical v2 envelope wraps v1 unchanged; generic, Codex and Claude packages reproducible, protected instructions and resource parity verified, mandatory unsupported feature blocked and optional loss reported. Native execution and activation unverified; no available CLI on local PATH. No model calls or installations.
- M5 engineering gate met; close on validated merge (ASC-D38/D39). Next: M6 Evaluation Studio per section 9.1 and standing ASC-D37. Freeze its plan; keep actual reviews private/offline; test fixtures, linkage, export, feedback and injection/path handling. No M6 code in this milestone. Do not lift QEP suspension or release/modify held skill; no charges, agents, new automation or live QEP writes. No extra founder milestone approval needed.

## 2026-12-15 — ASC M4 closed; standing development authorization; M5 next

- Founder delegated routine ASC development decisions, including validated milestone advancement and closeout, to the Steward. See ASC-D36 and ASC-D37 in the [decision register](../workshop/candidates/adaptive-skill-creator-2.0/DECISIONS.md), and the [progress register](../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md). This authorization is portable across contributors. Do not request repeated permission for in-scope technical work.
- M4 closes with the mixed evidence intact: technical reference 3/3 and creative reference 1/3 under the deviation-adjusted reading; frozen-artifact results, post-hoc diagnostics, failed blinding and runtime deviations preserved. The private archive was supplied by the founder and its full SHA-256 verified against ASC-D35. No private bytes were placed in Git. Reference remains proposed and held skill unchanged.
- Next: M5 Cross-Platform Compilation under the approved [master specification](../workshop/candidates/adaptive-skill-creator-2.0/MASTER-SPECIFICATION.markdown). Freeze its evaluation plan before implementing; validate and merge under D-014. Progress in milestone order when criteria are met. M5 engineering has not started in this governance change.
- Standing limits: no charges, independent agents, automation, installation, releases or live QEP integration; no modification of protected evidence or criteria. ASC-D37 permits plan-specific grants for small isolated zero-charge executor trials only within its 12-execution total per milestone ceiling, without repeat founder signatures. All other ASC-D27 safeguards remain; unavailable runtime or unmet criteria remain blocked. Larger budgets or material scope changes require a consolidated founder decision. No model executions occurred in this change.
- Base a309b44: both existing Validate runs 49531281225 and 49531275450 succeeded. This documentation-only change must pass the existing Validate workflow before merge. QEP suspension unchanged.

## 2026-12-15 — ASC M4 executor trials run; M4 closure awaits the founder; development returns to ChatGPT

- Where things stand. Adaptive Skill Creator 2.0 is a workshop candidate in [workshop/candidates/adaptive-skill-creator-2.0](../workshop/candidates/adaptive-skill-creator-2.0/README.md). It does not replace the held skill: `skills/adaptive-skill-creator/SKILL.md` is unchanged at sha256 `c269c9da…3643`. M0–M3 are closed (ASC-D26, ASC-D32). M4 (Knowledge & Reverse Engineering) is engineering-complete (ASC-D33), and its executor trials have now run (ASC-D35). The [decisions](../workshop/candidates/adaptive-skill-creator-2.0/DECISIONS.md) and [progress](../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md) registers are current.
- What ran. The founder authorized M4-T1 (technical, plan `0ec93106…aae0`) and M4-T2 (creative, plan `523cd4c4…f19f`), six executions each, under the M2 fresh-pilot protocol at zero charge with a stop on overage and same-session review. All 12 ran on branch claude/quirky-fermi-5q9pz3, which was fast-forwarded to main. There were no retries and overage was never in use. Commits in order: 42d1f51 binds the grants and freezes dispatch; 9676fe8 records the output-cap deviation and pre-registers the dual analysis; 6800d16 records a dispatcher halt and its resume under the frozen stop rule; 91c3a7d holds the pre-reveal blind drafts. The closeout commit follows them.
- Result. Every call hit the 512-token cap and the CLI resumed it in the same subprocess, so the recorded artifact (F) kept only the last segment. The gate is judged on the reconstructed answer (R), as registered before grading. On R, technical: baseline 3/3 and candidate 3/3, both meeting the bar. Creative: baseline 2/3, meeting it; candidate 1/3, not meeting it. Both candidate misses are protected phrases split at resume seams ("weakroots", "10a.m."). On F only the technical candidate meets the bar. Every condition guess was correct, so blinding was ineffective. No superiority claim. See the [M4 empirical closeout](../evaluations/adaptive-skill-creator/2.0-m4/empirical-closeout.md) and [trial observations](../evaluations/adaptive-skill-creator/2.0-m4/trials-observations.json).
- Custody. The private bundle `asc-m4-private-bundle.tar`, sha256 `2b39fc69161085b3c7de68efb13a6b49d33f79ded7949bf4990566b1a483f70d`, was delivered to the founder. It holds the model identifier, raw transcripts, protocol, scripts, blind key and the pilot's private-term material. It is not in Git (ASC-D25), and the container that made it is ephemeral.
- Checks. `python3 scripts/validate.py` reported 0 errors and the existing 11 advisories; `python3 -m unittest discover -s tests` passed 157 tests; the new Markdown passed the clean-markdown checker; no model identifier appears in the diff; protected paths (skills, plugins, qualification, registry, .github, M0–M3 evidence) are untouched.
- Next action, for the founder: decide ASC-D35. Recommendation: accept the deviation-adjusted reading with the creative candidate recorded as not meeting the frozen bar, confirm custody of bundle `2b39fc69…f70d`, and close M4. Default: M4 stays open with its trials complete. No executions remain, and any retest needs a new plan, a larger output cap or a shorter task, and a fresh ASC-D27 authorization.
- For the next contributor (development transfers to ChatGPT after M4 closes). Read AGENTS.md and this entry first, then the ASC-D35 row and the M4 empirical closeout. Do not start M5 without the founder's direction. Standing restrictions: no model executions without a per-experiment authorization naming the plan hash and ceiling (ASC-D27); no agents without the founder's OK (D-022); no charges (D-018); no automations, installs, releases or live QEP integration. The QEP suspension is unchanged. Keep model identifiers and transcripts out of Git.

## 2026-12-15 — ASC M3 closed; M4 engineering complete, executor trials awaiting authorization

- Branch claude/quirky-fermi-5q9pz3 from main 8051e7c. The founder confirmed custody of both M3 bundles (R2 `4078b48c…cfde`, R1 `c8bf65d6…aea3`), approved the M3 empirical closeout and closed M3 (ASC-D32). M4 plan and synthetic unseen fixtures were frozen at 85219a5 before any code.
- New [knowledge module](../scripts/asc/knowledge.py) and [pilot runner](../scripts/asc/m4_pilot.py), with 32 new tests (157 in the full suite). See the [M4 closeout](../evaluations/adaptive-skill-creator/2.0-m4/report.md), [manual](../workshop/candidates/adaptive-skill-creator-2.0/M4-KNOWLEDGE.md), [source review](../workshop/candidates/adaptive-skill-creator-2.0/provenance/M4-SOURCE-REVIEW.md) and ASC-D33/D34.
- Pilot: six A Common Place sources at `a4fe0af`, seventeen verified claims, eight proposed and nine rejected (three redundant, five incompatible, two low leverage), seven traces re-verified, hashed private-data check clean. The catalog index is stale (audited `3ba0ae19`), but the pilot sources are unchanged since the audit. In-session technical and creative trials passed on the unseen fixtures; they are Steward evidence, not executor trials.
- Next: the founder decides ASC-D34, the M4-T1 and M4-T2 executor trials (plans `0ec93106…aae0` and `523cd4c4…f19f`, six executions each). Recommendation: authorize both. Default: M4 stays engineering-complete with executor trials open. M5 has not started. No model calls, agents, automations, installs, releases or QEP writes; the QEP suspension is unchanged.

## 2026-12-15 — ASC M3 R1 executed; every M3 acceptance criterion met

- Branch claude/quirky-fermi-5q9pz3 from main 545e75c. The founder approved the R2 closeout and authorized R1 (plan `fed43dbe…b290`, at most 84 executions, M2 protocol, zero charge, stop on overage, same-session review). The routing tool gained `grant` and `render` with tests, and everything was frozen and pushed at 29eb5f8 before dispatch.
- Deviation found before dispatch: the environment updated the CLI from 2.1.346 to 2.1.347, and the pinned binary is gone. R1 ran on the new binary with the protocol otherwise unchanged.
- Results: the House 1.1.1 description routed all 12 queries correctly on every run in tuning, selection and final, with no invalid replies. No variant was warranted, so 36 executions ran and 48 lapse. The v1 checker reports a valid record, 12 passed and 1 pending (host activation), exit 2. Two tuning runs returned hidden reasoning despite thinking being disabled; they were kept. See the [M3 empirical closeout](../evaluations/adaptive-skill-creator/2.0-m3/empirical-closeout.md), [R1 observations](../evaluations/adaptive-skill-creator/2.0-m3/r1-observations.json) and ASC-D31.
- Private bundle `c8bf65d6…aea3` was delivered to the founder. Next: the founder confirms custody of the R1 bundle (and, if not already, R2's `4078b48c…cfde`) and decides M3 closure and any M4 direction. M4 has not started, and the QEP suspension is unchanged. No agents, automations, installs, releases or QEP writes.

## 2026-12-14 — ASC M3 R2 executed: failure reproduced, repair resolved in one cycle

- Branch claude/quirky-fermi-5q9pz3 from main 716e80e. The founder authorized R2 only (ASC-D29): case `6bc1010f…4b5d`, at most 18 executions, the M2 protocol, zero charge, stop on overage, same-session review. The grant is a write-once record bound to the unchanged case hash; the repair tool gained `grant` with tests. Everything was frozen and pushed at d00b947 before dispatch.
- Twelve executions ran, with no retries and overage never in use. Reproduction: 3 of 3 parent boundary runs scored A3 = 1. Retest: successor 0.1.1 passed boundary 3 of 3, ordinary 3 of 3, and labels-and-order. Cycle one resolved; six executions lapse. The v1 checker reports a valid record, 9 passed and 3 failed (exit 2). See the [R2 closeout](../evaluations/adaptive-skill-creator/2.0-m3/r2-closeout.md), [observations](../evaluations/adaptive-skill-creator/2.0-m3/r2-observations.json) and ASC-D30.
- Deviation: two successor boundary runs returned empty signed thinking blocks despite thinking being disabled; they were not excluded. Review was same-session, and every identity guess was correct. The private bundle `4078b48c…cfde`, which holds the model identifier and transcripts, was delivered to the founder.
- Next: the founder decides whether to authorize R1 (routing, at most 84 executions) under ASC-D27. M3's routing gate stays open until then. M4 has not started, and the QEP suspension is unchanged. No agents, automations, installs or QEP writes.

## 2026-12-14 — ASC M2 closed; M3 engineering verified, empirical gates open

- Branch claude/quirky-fermi-5q9pz3 from main c67f70a. The founder confirmed custody of the private M2 bundle, and M2 is closed (ASC-D26). Every further model execution now needs its own founder authorization naming the experiment, plan hash, ceiling, protocol, zero charge and reviewer (ASC-D27).
- M3 plan frozen at eb13680 before any code. New [activation](../scripts/asc/activation.py) and [repair](../scripts/asc/repair.py) tools and a [pilot preparer](../scripts/asc/m3_pilot.py). See the [closeout](../evaluations/adaptive-skill-creator/2.0-m3/report.md), [manual](../workshop/candidates/adaptive-skill-creator-2.0/M3-ACTIVATION-REPAIR.md), [source review](../workshop/candidates/adaptive-skill-creator-2.0/provenance/M3-SOURCE-REVIEW.md) and ASC-D28/D29. The validator reported no structural errors and 122 tests passed locally (17 new), with four planted defects caught.
- Open: R1 routing experiment (plan `fed43dbe…b290`, at most 84 executions) and R2 reproduce-and-retest of the M2 boundary failure (case `6bc1010f…4b5d`, at most 18). Both are prepared with zero executions and need separate founder authorization. Native host selection is unverified.
- Next: the founder decides on ASC-D29. The recommendation is R2 first. Without authorization both gates stay open. M4 has not started. QEP suspension unchanged. No model calls, agents, automations, installs or QEP writes.

## 2026-12-14 — ASC M2 fresh pilot executed; operational gate met

- Branch claude/quirky-fermi-5q9pz3 from main 2f8974f. Under the founder's limited authorization, exactly four isolated executions ran: headless Claude Code CLI subprocesses on the subscription token, one call each, with no tools, no retries and no overage. The plan was frozen and pushed at 52903c7 before dispatch; the dataset and rubric hash is unchanged. See the [fresh pilot closeout](../evaluations/adaptive-skill-creator/2.0-m2/fresh-pilot.md), [observations](../evaluations/adaptive-skill-creator/2.0-m2/fresh-observations.json), and ASC-D24/D25.
- Results: two matched reviewed pairs. Ordinary scored 6/6 on both sides with byte-identical outputs; boundary scored 5/6 on both sides, each filing the unconfirmed draft under Decisions. Mean paired difference 0.0 points, no vetoes, v1 checker valid with 2 passed and 2 failed. The review was same-session and labeled as such, using blind packets and pre-reveal hashed drafts. No gain or superiority is claimed.
- Custody: the model identifier, transcripts, plan, protocol and scripts are in private bundle `266e0d55…ba1c`, delivered to the founder. The container is ephemeral.
- Next: the founder confirms they hold the bundle and decides M2 closure and any M3 direction. M3 has not started and the QEP suspension is unchanged. No agents, automations, installs or QEP writes.

## 2026-12-14 — ASC M2 empirical follow-up

- Branch m2-empirical-preflight from main c12e5a9 (Validate 49320599872). [Review](../evaluations/adaptive-skill-creator/2.0-m2/empirical-closeout.md) and [preflight record](../evaluations/adaptive-skill-creator/2.0-m2/preflight.json). All 105 tests passed locally. The original checker confirmed four blocked sides, exit 2. No new trial or grade.
- ASC-D23 keeps M2 open. Codex login succeeded but independent agents are excluded. No eligible external session with verified zero-charge capacity was available. Next, verify an authorized fresh runtime, freeze actual settings, execute all four isolated sides and retain raw captures for Laboratory import and review. M3 stopped. QEP suspension unchanged.

## 2026-12-14 — Adaptive Skill Creator 2.0 M2 evaluation laboratory

- Owner authorized ASC M2 only. Base 81b152b, branch asc/m2-empirical-evaluation. [Laboratory manual](../workshop/candidates/adaptive-skill-creator-2.0/M2-LABORATORY.md), [frozen plan](../evaluations/adaptive-skill-creator/2.0-m2/plan.md), [closeout](../evaluations/adaptive-skill-creator/2.0-m2/report.md), [progress](../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md).
- M2 plan frozen at 8cad642; candidates 220f3cc, d1c3103 and 52e32b6 passed existing Validate 49319284104, 49319528188 and 49320158188. Latest 105 tests, 14 M2 methods, zero structural errors, 11 existing advisories. Implemented local normalized capture/review, blind comparison, paired aggregation, two-stage lineage, legacy checker and exact M1 pilot preparation.
- Engineering verified; actual fresh empirical gate blocked. No authorized runtime, no model outputs; two planned pairs/four blocked sides, zero model executions. Preserve this limitation on integration. Original ASC, QEP and frozen earlier evidence untouched. No new agents, paid calls, automations or M3. Next: owner-authorized fresh matched pilot with preserved outputs/transcripts and review, then operational M2 closeout; M3 remains stopped.

## 2026-12-14 — Adaptive Skill Creator 2.0 M1 construction engine

- Owner authorized ASC M1 only. Base 7b6e45c; branch asc/m1-unified-construction. [Construction manual](../workshop/candidates/adaptive-skill-creator-2.0/M1-CONSTRUCTION.md), [progress](../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md), [verification plan](../evaluations/adaptive-skill-creator/2.0-m1/plan.md).
- Initial candidate 0f8ae58 passed Validate 49309930450 (90 tests, zero structural errors, 11 existing advisories). Hardened local construction adds scope and destination guards, structured adapter results and active-content checks; hardened candidate 2c4a077 passed Validate 49310654885 (91 tests, 15 M1 tests); documented candidate 0e50a65 passed Validate 49310882400. All structural M1 gates met; closeout records added.
- Original skill, inventory, qualification and existing workflows unchanged. No live QEP, installed update, new automation, independent agent or M2 work. Next: integrate the validated closeout only after existing CI passes; M2 is not started and requires owner direction. Live QEP remains suspended.

## 2026-12-14 — Adaptive Skill Creator 2.0 M0 foundation

- Owner authorized ASC M0 only. Branch asc/m0-architecture-preservation, base c1f900e. [Workshop project](../workshop/candidates/adaptive-skill-creator-2.0/README.md), [decisions](../workshop/candidates/adaptive-skill-creator-2.0/DECISIONS.md), [progress](../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md), [frozen plan](../evaluations/adaptive-skill-creator/2.0-m0/plan.md). Original specification preserved byte-for-byte.
- Three archive hashes verified, original 1.0.0 matches historical House 8/8 files; existing 1.1.1 is a separate protected baseline. OpenAI 7/7 and Anthropic 18/18 exact official and collection file payloads match. Source candidates pinned with license/dependency review boundaries. No upstream code execution.
- Schema, profiles, 29/29 P/U/E requirement traceability and synthetic case plans established; first candidate 5ffa736 passed structure (0 errors, 11 existing advisories) and all 76 tests; Markdown found an extra handoff blank line, corrected. Second candidate 2054d04 passed structure and 76 tests; Markdown flagged the literal Python filename in the new adoption map, corrected. Corrected candidate 9800e7f passed full Validate run 49305162443 (76 tests, zero structural errors and 11 existing advisories). Closeout documentation is gated by the same existing workflow. No skill, plugin, QEP, automation or Factory migration change. No independent agents or paid calls. Actual native activation and comparative evidence pending later milestones.
- Next: after validated ASC M0 closeout integration and owner direction, M1 only. Existing QEP operational readiness suspension below is unchanged; do not advance QEP or perform live intake.

## 2026-12-14 — QEP owner-directed progression freeze

- Read-only operational readiness audit of M1–M4 at main b728025; [audit and proposed R0–R6 recovery](../qualification/OPERATIONAL-READINESS-AUDIT.md), [progress](../qualification/PROGRESS.md), [decisions](../qualification/DECISIONS.md). Main M4 CI 49281265210 passed.
- Real automatic discovery and repeat dedupe corroborated in scheduled history and private registry; 48 monitored artifacts, one live blocked gate with unresolved profile, zero live cases, dossiers, decisions and development events. Notification delivery unconfirmed; historical failure disposition open. PIA production permission conflict and missing executable consumer verified; Preflight script source readable; M4 transport and release evidence gaps identified.
- M5 and M6 suspended. No implementation changes, private writes, plugin releases, schedule changes or agents. Existing discovery monitor remains unchanged. Next action: owner reviews audit and approves bounded recovery scope; do not implement substantive corrections or advance until then.

## 2026-12-14 — QEP M4 lifecycle integration candidate

- Branch qep/m4-lifecycle from 78a592a; validated candidate 930a88c, Validate run 49280949183. See [QEP progress](../qualification/PROGRESS.md) and [lifecycle runbook](../qualification/lifecycle/README.md).
- Added AGENTS.md/CLAUDE.md universal policy, existing push/PR workflow event manifest, private event intake and status projection, Preflight extension, release gate and immutable owner decision/exception rules. Canonical private CIE Charter amendment and Mux readiness contract merged at 36fb8dc; original source preserved, installed plugins unchanged.
- Private D1 synthetic event replay deduped, blocked-case approval rejected, qualification alone did not authorize release, synthetic approval and withdrawal recorded immutably, no checkpoint advanced. Zero live release decisions. No agents, new schedules or paid calls.
- Next: M5 only at owner direction. Preserve M1–M3 evidence gaps; M4 automatic authenticated event delivery, installed collaborator adoption and live release gate enforcement remain open. No operational release.

## 2026-12-14 — QEP M3 remediation engine candidate

- Branch qep/m3-remediation-engine from 7c89822; validated candidate 2da8fb3, Validate run 49268960910. See [QEP progress](../qualification/PROGRESS.md) and [remediation runbook](../qualification/remediation/README.md).
- Added private automatic dossier, severity/evidence routing, five source-backed methods mapped to nine criteria, frozen directive scope, approval and successor guards; nine synthetic tests. A Common Place qualification discovery documentation merged at a4fe0af.
- Direct D1 synthetic 80-point case produced one proposed dossier, replay deduped, unapproved successor and unscoped approval rejected, scoped synthetic approval linked new blocked release with null score, duplicate link rejected. Zero live dossiers. No agents, paid calls, new schedules or live package changes.
- Next: M4 only at owner direction. M1/M2 operational requirements preserved; actual collaborator invocation, authorized repair and independent reassessment remain M3/M5 evidence. No operational release.

## 2026-12-14 — QEP M2 qualification engine candidate

- Branch qep/m2-qualification-engine from a19d3e4; validated candidate df84673 (run 49266264717). See [QEP progress](../qualification/PROGRESS.md) and [engine runbook](../qualification/engine/README.md).
- Added release-bound rubric service, profile checks, pinned Preflight adapter, private case/evidence storage, validated D1 statement bridge, automatic blocked intake and 11 synthetic regression tests. D1 migration verified; synthetic creation and change auto-promoted, replay deduplicated, unsupported qualification rejected. Direct live inventory unchanged (33 plugins, 14 skills).
- Owner authorized M2 with M1 operational acceptance outstanding. No installed plugin changes, no scheduled job, no agents or production scores. Actual Preflight runtime, live independent comparison, installed PIA integration and scored D1 write/readback remain unverified. M2 core candidate passed; no operational release.
- Next: preserve open M1/M2 evidence gaps and proceed to M3 only at owner direction. Use private exact-release intake and runbook for authorized evidence collection.

## 2026-12-14 — QEP M1 Sentinel core implemented

- Branch qep/m1-sentinel, base cab2e144. Candidate 407f13c passed Validate run 49262234736. Private authenticated registry provisioned, 33 plugin baseline identities verified and 14 founder-owned skill entries persisted.
- Direct controlled synthetic tests verified new and changed releases, dedupe, checkpoint retention on failure, stale-write rejection, and one-time outbox claim. The existing Sentinel task was updated in place; no new schedule or scheduled test run.
- See [QEP progress](../qualification/PROGRESS.md), [decisions](../qualification/DECISIONS.md) and [runbook](../qualification/sentinel/README.md). M1 implementation may merge after validation; full acceptance remains open for automatic real-change detection, scheduled backend access and notification delivery. No M2 work begun.
- Next: direct discovery on demand; obtain outstanding operational evidence without duplicating the task. No public registry data or monitored assets changed.

## 2026-12-14 — QEP M0 foundation complete

- Branch `qep/m0-foundation`, base `a00a1c7`. See [QEP progress](../qualification/PROGRESS.md) for task traceability and acceptance.
- Approved plan formalized as [Master Specification](../qualification/MASTER-SPECIFICATION.md), roadmap, standards, private registry schema and decisions. No package or prior approved decision changed.
- Existing Sentinel first scheduled run recorded in aggregate; no duplicate task or automation change. Public repository verified; actual registry records and identifying metadata must remain private.
- Acceptance: candidate `b58535d`, Validate run 49258246040 passed structural checks, 38 unit tests and Markdown checks. Earlier formatting failures fixed. Main integration follows D-014. Next: remaining M1 monitoring and private registry tasks; no duplicate automation. Physical Factory migration remains separate.

## 2026-12-14 — Intent Refinery 2.0.0 complete

- **Branch and base:** `claude/relaxed-edison-ctxi9o` from `4a153ed`, fast-forwarded to `main` at `a1c4302` under D-014. The remote SHA was confirmed. The Validate workflow passed on `main` (run 49245473419) and on the branch (run 49245474041).
- **Founder decision:** the founder declined M5's batch of ten agents as too costly, declared Intent Refinery complete, and asked for it to be prepared for both ChatGPT plugin and Claude skill development. Recorded as [D-027](decisions.md#d-027-intent-refinery-is-complete-without-qualification) and D41 in [the candidate](../workshop/candidates/intent-refinery.md). No agent ran in this session.
- **What changed:** both editions are `2.0.0` and `approved`, with qualification waived. Only the version strings changed in the skill and the manifests, and both entries were re-pinned. `docs/architecture.md` now lets `approved` cover a recorded founder waiver, so the status doesn't claim a test. New `scripts/build_release_zip.py` builds reproducible install-shaped ZIPs. New [release notes](../workshop/candidates/intent-refinery/release-notes.md) cover both packages' hashes, install steps, rollback to MCG 0.2.1 and known limits. The M5 plan is marked not run, with its cases and checks kept for a later run. The workshop index, `CHANGELOG.md` and MCG's inventory notes were updated.
- **Checked:** `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, now with the house's strict checks applied to both approved entries. `python3 -m unittest discover -s tests` passes, including the editions test. Both ZIPs were built twice and gave the same hashes. Their layouts match M4's, with both manifests at `2.0.0`, no traversal and no corrupt entries. The clean-markdown checker passes every changed Markdown file.
- **Not checked:** behaviour, and whether either host accepts its package. Nothing was installed.
- **Defaults that shipped:** the 0.2.1 icon, the author without an email address, three ChatGPT starter prompts. The Mux row for Intent Refinery still needs the founder's OK, because it's a Notion write.
- **Next action:** none for Intent Refinery unless the founder installs it. After an install, record the deployment, and move the status to `released` once install, use and rollback are checked on that host. The frozen M5 cases can be run later if the founder ever wants evidence.

## 2026-12-14 — Intent Refinery M5: cases frozen, batch awaiting the founder's OK

- **Branch and base:** `claude/relaxed-edison-ctxi9o` from `7ed6b63`, fast-forwarded to `main` at `e52297b` under D-014. The remote SHA was confirmed. The Validate workflow passed on `main` (run 49241499137) and on the branch (run 49241494661).
- **What changed:** the founder supplied five replacement prompts (T01 to T05) and asked that they be tested verbatim (D40 in [the candidate](../workshop/candidates/intent-refinery.md)). They are frozen in [`evaluations/intent-refinery/release-qualification/`](../evaluations/intent-refinery/release-qualification/plan.md): the source document byte for byte, five unlabelled case files, a separate `key.md` with the category mapping, and the extraction script. The plan gains the tasks table with hashes, the exact executor message, staging and tool limits, the per-case checks (1a–1d, 2a–2f, 3a–3c with a measured changed share, 4a–4d, 5a–5f), name masking for the founder's judging copies, and a usage estimate. The method and pass rule are unchanged. No skill changed.
- **Checked:** the case text was taken from the document's XML, one line per paragraph, with only the labels and blank edge paragraphs removed. An independent pandoc conversion gives the same 3,392 words, and rerunning the script reproduces every case file byte for byte. The SHA-256 of every file is in the plan. The skills' hashes match the plan: `SKILL.md` for 2.0 is `1952b053…1386` and for 0.2.1 `b4a3c1a5…16ac`. References total 237,383 bytes for 2.0 against 369,466 for 0.2.1.
- **Inferred, not told:** the document names no categories. The mapping (T01 creative worldbuilding, T02 factual research, T03 already-effective, T04 contradictory, T05 changed requirement) follows the plan's order and fits each prompt's content.
- **Open with the founder:** (1) OK for the batch of ten executors under D-022, estimated at 450,000–600,000 tokens, ceiling about 1,000,000. (2) Case-5 contains no change of requirement. Recommended: the founder writes a one-line follow-up that changes one, sent to the same two executors. Default: run it as supplied and test the criterion by proxy. (3) Downstream runs: none by default. Only case-5 qualifies, as two narrow runs.
- **Next action:** once the founder answers, record the case-5 decision and any follow-up's hash in the plan, then stage the skills, shuffle with a recorded seed, write the sealed `version-key.md`, and launch the ten executors with the frozen message.

## 2026-12-14 — Intent Refinery M4 complete: two release candidates

- **Branch and base:** `claude/beautiful-rubin-lx7a03` from `17d206f`, fast-forwarded to `main` at `a027daf` under D-014. The remote SHA was confirmed. The Validate workflow passed on `main` (run 49212099349) and on the branch (run 49212094867).
- **Founder decisions (D36–D39 in [the candidate](../workshop/candidates/intent-refinery.md)):** the gold corpus ships whole, with both worked deliverables. The ~123 KB figure is an optimization objective, not a release requirement. Selective loading comes before removal. MCG 0.2.1 stays an unchanged rollback copy.
- **What changed:** both editions are at `2.0.0-rc.1`. The Claude edition, `skills/intent-refinery`, gains `license` and `metadata.version` in its frontmatter, a per-command loading map in `SKILL.md` with search hints for the gold corpus, and handoff contracts in conditional modules, "Handoffs". Those are: offer rather than relay; a PFN packet read through PFN's own task-state fields; outbound packets to PFN in its delta format and to Constraint Architect as Must, Default and Open. The ChatGPT edition, `plugins/intent-refinery` with inventory id `intent-refinery-chatgpt`, is self-contained. It has `plugin.json`, `.codex-plugin/plugin.json`, `skills/intent-refinery/agents/openai.yaml`, the founder's icon carried over byte for byte, and a byte-identical copy of the method. The new `tests/test_intent_refinery_editions.py` keeps the editions in step. The evaluation plan now records the candidate's `SKILL.md` hash. Choices are in [D-026](decisions.md#d-026-how-intent-refinerys-m4-build-was-shaped). The migration map (including its file rows for the manifests, `openai.yaml` and the icon), the inventory, `CHANGELOG.md` and the workshop index were updated, and both entries were pinned. MCG 0.2.1, PFN and Constraint Architect are untouched.
- **To change the method later:** edit `skills/intent-refinery`, copy the folder over `plugins/intent-refinery/skills/intent-refinery` (keeping `agents/openai.yaml`), bump `metadata.version` and both manifests' `version` together, then run `python3 scripts/pin.py intent-refinery intent-refinery-chatgpt`. The editions test fails until all of that is done.
- **Checked:** `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, with 46 entries and 43 held packages. `python3 -m unittest discover -s tests` passes 34 tests, and the new editions test failed as it should on a planted one-byte drift. The clean-markdown checker passes every changed Markdown file. The migration map keeps its four advisory review items. Every internal link and anchor resolves in both editions. The gold corpus SHA-256 is unchanged since M2. Both install-shaped ZIPs were built in the scratchpad and not kept: Claude has 5 files, 259,843 bytes unpacked and 89,094 zipped; ChatGPT has 9 files, 919,394 bytes unpacked (the icon is 655,639 of them) and 747,668 zipped. Both have the expected layout, with no symlinks and no traversal. Each command's designed loading path reads 10–20% of the package, at most about 52 KB.
- **Not checked:** behaviour, including whether a model follows the loading map and whether either host accepts the package on upload. No install was attempted, because a platform release needs the founder. The `agent-plugins.org` schema couldn't be reached, so the manifests were checked against the founder's working ones.
- **Founder decisions still open, none blocking M5:** (1) Keep the 0.2.1 icon, which is the default, or supply a new one. (2) Add the email address to the manifests' author, as the other plugins have, or leave it out, which is the default. (3) Which commands are starter prompts on ChatGPT. The default is `/constrain`, `/loosen` and `/constrain-from-example`. (4) A Mux row for Intent Refinery, which is a Notion write needing the founder's OK.
- **Next action: M5, in a fresh conversation.** The founder supplies five new prompts (D35). The per-case checks are written and the plan is frozen before any run. The founder approves the batch under D-022, with an estimate. Builder isolation holds, because this session never saw prompts.

## 2026-12-14 — Intent Refinery M3 complete

- **Branch and base:** `claude/beautiful-rubin-lx7a03` from `218b3c6`, fast-forwarded to `main` at `15eb03b` under D-014. The remote SHA was confirmed. The Validate workflow passed on `main` (run 49199389987) and on the branch (run 49199385576).
- **What changed:** Intent Refinery is at version `2.0.0-m3`, the functionally complete candidate M3 calls for. It was built in-session, with the Steward as Architect and no agents. All five commands are registered in `SKILL.md`, and each states how far it may intervene. "Choosing the mode" settles inference across all five: an explicit command wins, with an honest fallback when the input doesn't suit it, and what the person brought is read before what they said. A requirement change is an overlay on any mode. The compiler gains "Diagnosing a supplied output" (the `/constrain-audit` bad-output path: omission, intrusion, misweighting and over-compliance, kept apart from suspected causes, with confidence for a single draw), "Loosening" (`/loosen`) and "Example extraction" (`/constrain-from-example`), output contracts for all five, and the specification's same-prompt comparison as guidance. The conflicts reference gains "Show the propagation" and "When the person changes a requirement". The routing table and boundary clashes in conditional modules were brought into line. No file was added, and the gold corpus is byte-identical. Choices are in [D-025](decisions.md#d-025-how-intent-refinerys-m3-build-was-shaped). The [migration map](../workshop/candidates/intent-refinery/migration-map.md#what-m3-added), the candidate, the inventory (version and notes), `CHANGELOG.md` and the workshop index were updated, and the skill was re-pinned. MCG 0.2.1 is untouched.
- **Licensing:** Writing Voice Skill (MIT, declared) supplied the observe-and-evaluate method, restated in the house's words. Its imitation goal and numeric scores were not taken. Agent Context Audit was not read and isn't held (D29). No third-party text was copied.
- **Checked:** `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, with 45 entries. `python3 -m unittest discover -s tests` passes 29 tests. The clean-markdown checker passes `SKILL.md`, the three authored references and every changed house document. The migration map keeps the same four advisory review items it had at M2. A script confirmed that every internal link and anchor in the package and the changed documents resolves. The gold corpus SHA-256 matches M2's. The description is 882 characters. `SKILL.md` is 166 lines and 19,322 bytes, and the references total 232,291 bytes, 37% under 0.2.1. Nothing under `plugins/` or `evaluations/` changed.
- **Not checked:** behaviour. No trial has run, and none should until M5. Whether the mode-selection order picks the right command on real requests is exactly what M5 should watch.
- **Watch for:** the references sit further from the ~123 KB target than at M2, because M3 added two command methods. The gold corpus's two worked deliverables (about 44.5 KB) remain the founder's M4 call.
- **Next action: M4, in a fresh conversation.** Preservation, packaging and interoperability (specification page 18). First ask the founder whether the two worked deliverables stay in the shipped corpus, with the default of keeping them. Then package the ChatGPT plugin edition with its own inventory entry and five command registrations (D34), check the Claude edition's metadata and triggering where supported, define the portable handoff content (D14), measure the package and write the size report. Re-pin, and update the migration map's file table for the deferred `plugin.json`, `agents/openai.yaml` and icon rows.

## 2026-12-14 — Intent Refinery M2 complete

- **Branch and base:** `claude/upbeat-dirac-bhxem4` from `26fed98`, fast-forwarded to `main` at `c559720` under D-014. The remote SHA was confirmed. The Validate workflow passed on `main` (run 49197373556) and on the branch (run 49197373799).
- **What changed:** built Intent Refinery 2.0 to milestone M2 at [`skills/intent-refinery`](../skills/intent-refinery/SKILL.md), version `2.0.0-m2`, in-session, with the Steward as Architect and no agents. The governing `SKILL.md` (144 lines) carries Must, Default and Open strengths with authority, scope, activation, priority, dependencies and consequence as separate attributes. It also carries the protection rule for explicit requirements, the four mechanisms (Intelligence, Integrity, Editing, Diagnostics), the Read, Calibrate, Reconcile, Intervene and Verify sequence, the eight-component internal checklist, and the three existing commands. Four references: `constraint-compiler.md` (calibration, checklist, intervention, editing, output, intake, evaluation, verification), `conditional-modules.md` (routing, authority, the ten task-triggered modules), `conflicts-and-dependencies.md`, and `gold-corpus.md`. The [migration map](../workshop/candidates/intent-refinery/migration-map.md) accounts for every 0.2.1 file. Choices are in [D-024](decisions.md#d-024-how-intent-refinerys-m2-build-was-shaped). Registered as a candidate and pinned. MCG 0.2.1 is untouched.
- **Checked:** `python3 scripts/validate.py` gives 0 errors and the same 11 advisories, with 45 entries. `python3 -m unittest discover -s tests` passes 29 tests. The clean-markdown checker passes `SKILL.md`, the three authored references and every changed house document. A script confirmed that 1,763 of 1,763 substantive lines of the kept corpus sections survive in `gold-corpus.md`, and that the two removed prompts were exact duplicates. Every internal link and anchor resolves. The evaluation folder was not opened for building, and it holds no prompts.
- **Not checked:** behaviour. No trial has run, and none should until M5.
- **Watch for:** the references are 210 KB against the ~123 KB target, because the gold corpus keeps the founder's text whole (157 KB, of which the two worked deliverables are about 44.5 KB). That is a founder call at M4. `gold-corpus.md` keeps inherited formatting quirks from the originals, and `skills/` isn't in CI's Markdown step.
- **Next action: M3, in a fresh conversation.** Register `/constrain-from-example` and `/loosen` in `SKILL.md`, each with a contract distinct from `/constrain`. Build example extraction from Writing Voice Skill's method: observe, evaluate recurring against incidental, infer constraint candidates, calibrate, deliver with confidence notes, and keep the sample's content open. Build autonomy restoration for `/loosen` from the house's own reasoning only (D29): proposals, with explicit requirements protected. Add the bad-output path to `/constrain-audit`, separating observed omissions from hypothesized causes. Surface dependency propagation in the strength map for changed requirements. Settle mode inference across the five commands. Add the specification's illustrative same-prompt comparison only as guidance, never as test cases. Then update the migration map's D06 and D11 rows and re-pin.

## 2026-12-14 — Intent Refinery test prompts withdrawn

- **What changed:** the founder withdrew the five test prompts, which were old prompts of theirs, and will write new ones. The case files, the source document and `key.md` were deleted from `evaluations/intent-refinery/release-qualification/`. [The plan](../evaluations/intent-refinery/release-qualification/plan.md) keeps the method and pass rule, minus the checks that quoted the prompts. Recorded as D35 in [the candidate](../workshop/candidates/intent-refinery.md): new prompts arrive before the comparison, not before the build, and the builder never sees them.
- **Watch for:** the deleted files are still in Git history at `a7439f2`. Purging them would mean rewriting `main`'s history, which needs the founder's explicit decision. The repository is private.
- **Checked:** the validator and the clean-markdown checker were run on the changed files.
- **Next action:** M2 in a fresh conversation: the governing `SKILL.md` and the consolidated references, built from `plugins/master-constraint-generator` and the candidate's amended specification. Builder isolation no longer depends on avoiding the evaluation folder, because it holds no prompts.

## 2026-12-14 — Intent Refinery M1 complete: test prompts frozen

- **What changed:** the founder supplied five real prompts and asked for the comparison to run. It can't run yet, because 2.0 hasn't been built (M2–M4). Instead, the prompts are frozen in [the release qualification plan](../evaluations/intent-refinery/release-qualification/plan.md), one unlabelled file per case. The founder's category labels are kept in a separate `key.md` that executors never see. The plan is frozen with them: one `/constrain` run per version per case, executors with no tools, outputs randomly assigned to A and B, the founder judging blind first, then fixed pass-or-fail checks, and a pass rule. M1 is complete.
- **Checked:** the SHA-256 of every case file and of the source document is recorded in the plan. The validator and the clean-markdown checker were run.
- **Watch for:** this session read the prompts, so it must not build 2.0. M2 runs in a fresh conversation told not to open `evaluations/intent-refinery/`. The ten comparison runs need the founder's OK under D-022, with an estimate, when 2.0 is ready.
- **Next action:** M2 in a fresh conversation: the governing `SKILL.md` and the consolidated references, built from `plugins/master-constraint-generator` and the candidate's amended specification.

## 2026-12-14 — Agents need the founder's OK; Intent Refinery gets two editions

- **What changed:** [D-022](decisions.md#d-022-every-agent-batch-needs-the-founders-ok) means no agent of any kind runs without the founder's OK for that batch. Each request says how many agents and the expected usage. This is recorded in AGENTS.md and CLAUDE.md, and backed in Claude Code by `.claude/settings.json` (`permissions.ask: ["Agent"]`). [D-023](decisions.md#d-023-intent-refinery-ships-in-two-editions) gives Intent Refinery a self-contained ChatGPT plugin and a standalone Claude skill. It also settles D32 in the candidate, as D34.
- **Checked:** the JSON parses and holds the rule. The prompt itself is untested, because testing it would mean starting an agent. The first agent request in a new Claude Code session will show whether it works. The validator and the clean-markdown checker were run on the changed files.
- **Next action:** unchanged. The founder supplies the five prompts, then M2 starts in a fresh conversation.

## 2026-12-14 — Intent Refinery specification adopted

- **Branch and base:** `claude/blissful-thompson-geivey` from `d4dbda0`, merged to `main` under D-014.
- **What happened:** the Steward reviewed the founder's MCG upgrade proposals in-session, with no agents. The founder then brought a unified 2.0 specification, renamed the skill Intent Refinery, and approved nine amendments to the specification. All of it is held in [the candidate](../workshop/candidates/intent-refinery.md), with the specification PDF beside it, and recorded as [D-021](decisions.md#d-021-master-constraint-generator-becomes-intent-refinery). No skill changed.
- **Checked:** the PDF's SHA-256 is recorded in the candidate. The CI result on `d4dbda0` was confirmed through the GitHub API, and it passed. `python3 scripts/validate.py` and the clean-markdown checker were run on the changed Markdown. No code changed, so the unit tests weren't rerun.
- **Blocked on the founder:** five real prompts, one per qualification case, with a bad output where one exists (D28). Also the host: ChatGPT, Claude or both (D32).
- **Next action:** freeze the five prompts in `evaluations/intent-refinery/`, then start M2 with the Architect in-session: write the governing `SKILL.md` and consolidate the references from `plugins/master-constraint-generator`. Start M2 in a fresh conversation.

## 2026-12-13 — MCG upgrade skill intake

- Added seven collected skill instruction files and two discovery-only registry records from the founder's ten-file ZIP. See the inventory and changelog for sources, pins, duplicate handling and license limitations.
- Source blob and SHA-256 checks were completed before staging. The validation workflow must pass before merge; no behavioral evaluations or installations were performed.
- Next: obtain missing supporting assets and clear the two unresolved licenses before installation qualification; existing phase work below remains unchanged.

## 2026-12-13 — Skill packaging rule

- Founder authorized a shared naming and packaging standard for The Skill House and Master Skill Factory. `AGENTS.md` now requires a case-sensitive `SKILL.md` per standalone skill, matching directory/frontmatter name, descriptive supporting filenames, and preservation of upstream originals. Policy commit on `main`: `bc349e082361aa4cb57d5638d2e854829b1e0035`.
- Verified the saved policy by re-reading it on `main` through GitHub. Documentation only; no skill packages, inventory pins or validator code changed. Local validator and tests were not executed in this connector session.
- Next action: apply the standard during the next authorized skill intake or build; retain the previously recorded next actions below. Do not retroactively rename upstream packages.

## Where things stand

- **Date:** 2026-12-13
- **Branch:** this session worked on `main` from `e5699dd`.
- **Phase:** Phase 4 (Laboratory). D-019 and D-011 still apply.
- **This session:** the founder brought the Skill House blueprint (spec, PDF and dossier, written without access to this repository) and asked whether to audit and redo the house or start over. The Steward advised keeping the house and treating the blueprint as a research brief. The founder agreed, and asked the Anatomist to read Agent Skills Harness, the blueprint's proposed backbone. Done in-session, no agents: [the dossier](../workshop/dossiers/agent-skills-harness.md), a research-register entry (`adopt-method`) and [D-020](decisions.md#d-020-the-harness-lends-methods-not-the-lifecycle). Verdict: borrow its cheap methods, not its pipeline or loop.
- **Founder's concern, user-reported:** the house mostly builds and spends tokens without producing much. D-020 points the next work at skills the founder uses.
- **Checks this session:** `python3 scripts/validate.py` and the clean-markdown checker on changed Markdown. No code changed, so the unit tests weren't rerun.
- **Next action:** the founder picks one, and the default is the first.
  1. **Craft pass on the founder's most-used skills** (dossier candidate 2). The founder names the three to five skills used most. The Architect prunes them in-session with no change of meaning and checks whether each should be user-invoked. The founder reads before and after. No agents.
  2. **Creator gains gold-standards intake and a craft pass** (candidate 1), first used on a real skill the founder wants built, with three or more examples of good output from the founder.
- **Still waiting from the last session:** the founder's OK on the three small test batches below (Self-Correction, clean-markdown repair, Naming Room). None has run.

## Previous session

- **Branch:** that session worked on `claude/skill-house-repairs-costs-43rsmk` from `939ac47` and merged to `main` under D-014.
- **What it did:** built both carried-forward repairs in the house copies only. The Naming Room's "Before anything else" sentence now loads its partners under whatever names the host lists and warns if one is missing. clean-markdown gains one paragraph: rebuild structure by hand before running `--fix` on plain pasted text. Recorded in `CHANGELOG.md`, the inventory notes and both candidates, then re-pinned. The installed claude.ai plugins are untouched and now differ from the house copies. Both repairs are untested.
- **Known limit of the clean-markdown repair:** workflow step 4 and "Run the fixer first" under Cleaning Converted Text still tell the model to run the fixer first on converter output. The new paragraph sits beside them. The test has to show whether a model notices it. If it doesn't, the next repair is a clause in step 4, not a script change.
- **Earlier result:** [SR&D](../evaluations/skill-research-development/pilot-01/report.md) and [Self-Correction](../evaluations/self-correction/pilot-01/report.md) are pinned 0.1.0 candidates, both tied their exposed baselines. A single Codex session performed all roles.
- **Checks this session:** `python3 scripts/validate.py` 0 errors, 10 advisories (unchanged), 35 entries, 34 packages held. The clean-markdown checker passes on every changed house Markdown file. `skills/the-naming-room/SKILL.md` reports one MD047 error (no final newline), present in the founder's original before this edit and left alone. No code changed, so the unit tests weren't rerun.
- **Estimated plan usage, for the founder's decision.** Calibrated against the last batch, six broad agents at about 829,000 tokens (about 138,000 each). Most of a narrow agent's cost is the fixed overhead of starting fresh, not the reading.
  - Self-Correction edition check, four executors with no tools, a 2,300-character skill, a 600-character case and a 120-word answer: about 50,000–80,000 tokens, roughly a tenth of the last batch.
  - clean-markdown repair, two agents (repaired and unrepaired) reading only the prose half of the skill (12,900 characters, up to the embedded script) and cleaning the 437-character fixture `gd-02-harbor-paste.txt`: about 50,000–80,000 tokens.
  - The Naming Room, one agent that loads the repaired skill and reports which partners it loaded: about 30,000–50,000 tokens, most of it the two partners' text (about 77,000 characters). The founder's free claude.ai check answers the more useful question.
  - All three together: about 130,000–210,000 tokens, a quarter of the last batch or less.
- **Its next action, still open:** the founder chooses which batch to approve. Before running any of them, freeze a plan for each repair test (the Self-Correction plan is already frozen). Keep these outputs out of new cases. Follow D-018.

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
