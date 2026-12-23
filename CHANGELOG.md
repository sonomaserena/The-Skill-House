# Changelog

All notable changes to the house and the skills it holds. Dates are when the change was made.

## 2026-12-23: Felt and Yarn Character

- **`felt-yarn-character`: settings Mrs. Birdsong's second body needed.** Why: the founder asked for her to be made again (where-stars-hatch D-103), from a sculpt with shallower stitches and a smaller fist. A character file can now set `ask`, `grooves`, `melt`, `fuzz.outer` and `fistSize`. All are off unless they're set. `skin.py --fit` measures from further back, because its close view ended up inside a deeper forehead, and it no longer stops over a missing page icon. No surface number changed, and the game repository's copy matches.
- **`felt-yarn-character`: settings the Angler needed.** Why: he was the first person after Mrs. Birdsong to go all the way through, and he has no lashes, thinner brows, smaller eyes, and dark curls that her cream glow turned dusty (where-stars-hatch D-100). A character file can now set `lashes`, `browThick`, `eyeSize` and, for each cloth, `looks`. No surface number changed, and the game repository's build notes record that Mrs. Birdsong's files still come out byte for byte the same. The way he was made from sheet to garden is a separate skill, `make-a-resident`, kept in the game repository because its tools only run there.
- **`felt-yarn-character` 0.1.0 to 0.2.0: felt skin and a sewn face.** Why: the founder accepted Mrs. Birdsong's new skin (where-stars-hatch D-091) and asked for it to go into this skill or its own. It's the next step for the same people, so it went in here. New `scripts/skin.py`, `viewer/skin.js` and `references/skin.md`. Trying it on a second head with dark skin and a painted face found faults that are now fixed. No yarn, felt or hair number changed. Checks: `evaluations/felt-yarn-character/2026-12-23-skin-checks.md`.

## 2026-12-22: Felt and Yarn Character

- **`felt-yarn-character`: broad hats and perches.** Why: Mrs. Birdsong's beret (where-stars-hatch D-086) is flat where the winter hat is domed, and the founder wanted to know Button would fit on it. `act.py` can follow a drawn outline, end columns partway and make a stalk. A hat can list places to stand. No surface number changed.
- **`felt-yarn-character`: hats.** Why: the founder said yes to Mrs. Birdsong's winter hat (where-stars-hatch D-085), and every resident's hat has to fit over hair that never moves. `act.py` knits one from `hats` in the character file. No surface number changed.
- **`felt-yarn-character`, reference `in-the-game.md`.** Why: the founder's screenshots showed the speech card covering a gesture, so the checklist now says to look with the card up. Her acceptance is recorded.
- **`felt-yarn-character`: characters can act.** Why: the founder asked for Mrs. Birdsong's expressions, raised finger and mended cuff (where-stars-hatch D-084), and other residents will need the same. New `scripts/act.py` and `scripts/weld.py`, a `--act` step in `make.py`, and an `acting` part in her character file. No surface number changed, and `--act` writes a separate file, so the locked character isn't written over.
- **`felt-yarn-character`, reference `in-the-game.md` only.** Why: Mrs. Birdsong went into the hosted game (where-stars-hatch D-083), and what she needed there will be needed for the next person: a soft light only residents feel, no sky through the fibres, and a check of chair and hands. No surface number, script or instruction in `SKILL.md` changed.
- **New skill, `skills/felt-yarn-character` 0.1.0.** Why: the founder accepted Mrs. Birdsong's look in Where Stars Hatch and asked for the exact method to become a permanent skill for the other residents and the playable character. It holds the Blender and Python steps, the PlayCanvas materials, a test page and the checks. Two rules are hers: the surface numbers are locked, and nobody's hair is ever thickened or reshaped, so the twist is sized to each strand instead. It lives and runs in the game repository (D-082 there), with this copy kept the same by `tests/test_felt_yarn_character.py`. Registered as a candidate and pinned. Checks and gaps: `evaluations/felt-yarn-character/2026-12-22-build-checks.md`.

## 2026-12-21: Concept Plan Writer

- **`concept-plan-writer` 0.1.0 to 0.1.1, after its trial.** Why: one fresh-context agent with only the skill planned CH-02 Mrs. Birdsong's turnaround and passed all nine frozen conditions (filed as where-stars-hatch `a522219`), but met seven gaps: reference-verification sheets missing from the eligible list, the resident plan name, `production.json` missing from the commit list, how to sample a palette, sidebar text, pre-approval superseding `awaiting-approval`, and what a resident's canon keeps off the sheet. All seven are fixed. 0.1.1 is not re-run. Record: `evaluations/concept-plan-writer/2026-12-21-trial.md`.
- **New skill, `skills/concept-plan-writer` 0.1.0.** Why: the founder asked for the method Claude Code used to write the Where Stars Hatch cottage and companion concept plans to stop living in one long conversation, so any chat or model can write plans the same way. The skill points at the engine README and at a new general plan kit in the game repository (`concept-planner/plan-kit/kit.mjs`, where-stars-hatch `88ce773`), which replaced the session's hard-coded scripts and rebuilds all 36 bullet-format guides byte for byte. The skill holds what was written nowhere else: reading a sheet family, the arrangement grammar, the pre-approval status line, the companion couples, the finishing routine and how to report. Registered as a candidate and pinned. Its frozen plan is `evaluations/concept-plan-writer/plan.md`.

## 2026-12-20: Celestial Storybook English

- **`celestial-storybook-english` 0.1.0 to 0.1.1, at the founder's direction.** Why: she said the house's work keeps handing her drafts, approvals and things to remember. The skill now finishes the work and ships it, including rewrites, and keeps only three decisions for her: new signatures or temperaments, new canon names, and resident lines beyond the Volumes. The hatching and Bond Book it used to send her as drafts were rewritten and shipped the same day (Where Stars Hatch D-065). 0.1.0 is saved in her Claude account.
- **New skill, `skills/celestial-storybook-english` 0.1.0.** Why: Where Stars Hatch's verbal identity is now in its repository (D-064 there), with a test for its hard rules, and every host writing game text needs the judgement a test can't give. The skill points to the chapter by section rather than copying it (L-009), and holds the drifts found when the chapter was checked against 715 lines of game text: the cozy genre voice, named feelings, charm in front of decisions, horoscope astrology, a pet-like hatchling, spelling and punctuation, and rewritten canon. It sends the hatching and Bond Book rewrites to the founder as drafts. Registered as a candidate and pinned. Not behaviour-tested or host-activated. The frozen plan is in `evaluations/celestial-storybook-english/plan.md`.

## 2026-12-20: Character Naming Game retired

- **`character-naming-game`: `candidate` to `deprecated`, at the founder's request.** Why: she already has several skills and plugins for names, and doesn't want to keep it. Its folder and `tests/test_character_naming_game.py` were removed. Both editions survive in Git, at 3cd1692 and 47cccc3. The copy in her ChatGPT personal Skills is hers to remove there.
- **Main went red at b21a2fb**, because a pipe hid a validator error in the push chain. Repaired at ab4ed9f. New lesson L-023.

## 2026-12-20: M6 accepted; The Skill House 1.0 is done

- **Founder decision, [D-035](docs/decisions.md#d-035-m6-accepted-the-skill-house-10-is-done):** "yes, mark it done." M6 is accepted with its limits on record, and 1.0 is done.
- **Production ready is defined** as ready for the founder to use. Going public is her call, skill by skill. The acceptance report drops "bounded internal pilot" in favour of that definition.
- **New lesson L-022:** judging readiness is the Steward's job, so give a verdict and ask for sign-off once.

## 2026-12-20: M6 B and E recorded; the naming recommendation revised

- **Character Naming Game's one use missed.** The founder's sample request for assignment E was taken as a live naming job, and she rejected both rounds. The dossier gains a section 9: the game isn't the house's route for real naming, and keeping it is her call. Inventory notes updated. No skill files changed, so no re-pin.
- **New lessons L-020 and L-021.** A sample request is a sample, so confirm before treating it as a real need. Light skills don't replace her deep craft skills.
- **Acceptance report updated.** A's recommendation is revised, B and E are recorded as they happened, and the recommendation is to accept 1.0 now as a bounded internal pilot with these limits on record.

## 2026-12-20: M6 assignments A to D, and the acceptance report

- **New dossier, `workshop/dossiers/character-naming-game.md` (assignment A).** It recommends keeping Character Naming Game as its own skill rather than merging it into the Linguistics expert or retiring it.
- **`skills/character-naming-game`: house edition 1.0.0, `collected` to `candidate` (assignment B).** Why: the dossier found five gaps the Linguistics expert already covers. Changed: it now looks for the cast in reachable files, adds a one-line familiarity note, frames gender groupings as usage rather than sound, steers away from stock model names, and hands off to Linguistics or The Naming Room when the job changes. License and version frontmatter added. Kept: every rule of the routine as approved in ChatGPT, guarded by the new `tests/test_character_naming_game.py`. Re-pinned. The ChatGPT install still holds the collected original.
- **`skills/skill-house-steward` 0.1.1, all three copies (assignment C).** Why: the founder hit three problems on 2026-12-20 that the host guide caused or ignored. Changed: `references/access-and-fallbacks.md` now says Claude plugin saves need a computer, tells ChatGPT sessions to check GitHub before saying the house can't be seen (L-019), and says to report and hand back any skill made outside the repository. Version bumped because 0.1.0 is installed in ChatGPT. Both entries re-pinned. The comparison plan was frozen before the change, and the results are in `evaluations/skill-house-steward/m6-host-guidance/`.
- **New `docs/blueprint/M6-acceptance-report.md`.** A, C and D are done. B is built and its first real use waits on the founder. E waits on one plain request from her. The final yes is hers.

## 2026-12-20: Character Naming Game collected

- **New held skill, `skills/character-naming-game`**, byte-for-byte from the founder's ChatGPT export (zip sha256 `0dded40d…`). Why: the Steward created it in ChatGPT during the M4 host check, and it is the subject of M6 assignment A. Registered as `collected` and pinned. Not behaviour-tested.

## 2026-12-20: Clean Markdown released on Claude; M5 accepted

- **`skills/clean-markdown`: `collected` to `released` on Claude** under D-032, pre-approved by D-033. Installed (verified by sync), used once on a real file (user-reported), and rolled back and restored from a computer (user-reported, with the end state verified by sync). The record is in the inventory notes.
- **`scripts/validate.py`: links in a package's `tests/` folder stay advisory after release.** Why: once Clean Markdown was released, the validator rejected the deliberately broken link in its `tests/bad.md` fixture. Fixtures exist to be wrong. Real documents in a released package are still checked strictly. New test in `tests/test_validate.py`.
- **M5 accepted with limits**, under D-033 on its recorded evidence. Two hosts loaded and used a house capability with a checked rollback: Clean Markdown on Claude and the Steward on ChatGPT. Limits: a different capability on each host, one real use each, and no baseline comparisons.

## 2026-12-20: M5 host results, Claude and ChatGPT

- **Clean Markdown on Claude: installed and used.** The slim version is on the founder's claude.ai account. A Claude Code session's synced copy matched the house byte for byte (verified). Used once on a real file: 40 errors became 0, with blank lines the only change (user-reported). Rollback pending.
- **Skill House Steward on ChatGPT: `candidate` to `released` (0.1.0)** under D-032, pre-approved by D-033. Install, four requests and removal checked by the founder, user-reported. Limits are in the inventory notes.
- **M4 accepted with limits**, under D-033 on its recorded evidence: natural-language routing, honest fallback after removal and accurate naming of the skills used were all observed in ChatGPT. Claude-side routing hasn't been tested separately.
- **New lessons L-018 and L-019.** A control prompt that names the skill tests restraint, not selection. ChatGPT with GitHub connected can read the house live, and can install things.
- **Not collected:** a ChatGPT personal skill, Character Naming Game, that the Steward created during testing. It lives only in the founder's ChatGPT account.

## 2026-12-20: Standing pre-authorization, the release rule in force, M1 closed

- **New [D-033](docs/decisions.md#d-033-standing-pre-authorization-the-steward-decides-everything-that-isnt-critical), standing pre-authorization.** Why: the founder said decisions left waiting for her active approval are how work gets backlogged and messy, and approved every decision that isn't critical. The Steward decides, does, records and reports under "Decided for you". Only money, permanent loss, going public, credentials and access, agent batches and unattended jobs, her canon and voice, and safety failures wait for her.
- **[D-032](docs/decisions.md#d-032-a-minimal-release-rule-for-the-skill-house-10) in force**, approved by the founder. Its heading lost "(proposed)" and every link was updated. Point 2.4 now says private installs on her own accounts, with a rollback ready, are pre-approved under D-033.
- **New [D-034](docs/decisions.md#d-034-m1-closes-as-explicitly-limited): M1 closes as explicitly limited**, approved by the founder. The inconclusive SH-M1-B1 result stays on record, and no improvement is claimed.
- **AGENTS.md and CLAUDE.md** now point to D-032 and D-033 in place of the old "bring the founder" and release-approval lines. The rules on agents (D-022) and money (D-018) are unchanged.
- **`skills/skill-house-steward` 0.1.0, section 6.** Why: the Steward is the front door every host loads, so the protocol has to live there. Changed: "Stop at the founder's lines" became "Decide, and stop only at critical lines", and the close now includes "Decided for you". All three copies updated and both entries re-pinned. Version kept, since 0.1.0 has never been installed.
- **New lesson L-017:** decide and record, and don't leave choices waiting for the founder.

## 2026-12-20: Three long skills slimmed, and a proposed release rule

- **`skills/clean-markdown`, slimmed from about 1,100 lines to 190.** Why: the founder asked for the over-long skills to be handled so they run smoothly. A SKILL.md loads in full every time its skill fires, while reference files load only when needed, and about 900 of these lines were a second copy of `scripts/validate_md.py`, kept as a backup for hosts that don't ship scripts. Changed: that copy moved word for word to `references/validate_md.md`, and the "Getting the Checker" steps now extract it from there. Kept: every rule, the workflow and the founder's wording. Re-pinned.
- **`skills/linguistics-onomastics-expert`, slimmed from 541 lines to about 440.** Why: the same. Changed: the script and database instructions moved word for word to `references/tools.md`, with a short summary of each script left in SKILL.md, and the core sources moved to `references/sources.md`. Kept: red lines, known cases, calibration, the self-check and the MIT credits. Re-pinned.
- **`skills/novel-building-templates`, slimmed from about 625 lines to 392.** Why: the same. Changed: the protected templates moved word for word to `references/protected-templates.md`, and SKILL.md now says to open that file every time and never rebuild them from memory. Kept: the protected text exactly, the catalog, the routine and the founder's instructions for AI. Re-pinned.
- **New test, `tests/test_slimmed_skills.py`.** It fails if Clean Markdown's backup drifts from its script, a protected template changes, a SKILL.md stops pointing at its moved material, or any of the three grows past 500 lines again.
- **Proposed [D-032](docs/decisions.md#d-032-a-minimal-release-rule-for-the-skill-house-10),** a minimal release rule for 1.0. Not in force until the founder approves it.

None of the three slimmed skills is reinstalled. Each claude.ai plugin still holds its long version until the founder approves a reinstall. None is behaviour-tested.

## 2026-12-19: The Steward's ChatGPT edition and the M2 contract

- **New plugin, `plugins/skill-house-steward` 0.1.0** (inventory id `skill-house-steward-chatgpt`). Why: institutional M4 asks for a ChatGPT edition of the front door. It follows the Intent Refinery edition's manifest convention: `plugin.json`, `.codex-plugin/plugin.json`, `agents/openai.yaml` and an original SVG icon. Its skill is a byte-identical copy of the Claude edition, and `tests/test_skill_house_steward.py` now fails if that copy drifts or the manifests, versions or openai.yaml limits disagree. Registered as a candidate and pinned. Not loaded in ChatGPT and not behaviour-tested.
- **New [M2 integration contract](docs/blueprint/M2-integration-contract.md).** Why: institutional M2 asks for one. It settles who owns what between the house and the canonical Adaptive Skill Creator in its private repository, pins Adaptive 2.1 at e6259645 in `docs/blueprint/M2-adaptive-pin.json`, and makes the held `skills/adaptive-skill-creator` 1.1.1 a fallback rather than a second line of development. New script `scripts/adaptive_pin.py` checks a checkout against the pin. It matched the real core on December 19. New test `tests/test_adaptive_pin.py`. See [D-031](docs/decisions.md#d-031-the-house-uses-the-canonical-adaptive-and-keeps-its-own-copy-as-a-fallback).
- **`skills/skill-house-steward` 0.1.0, routing.** Why: the Steward pointed Creation at the held 1.1.1 copy, which the contract retires as the default. Changed: `references/routing-map.md` and `references/access-and-fallbacks.md` now route to the canonical Adaptive first and say when the older copy is in use. Kept: SKILL.md and the version, since 0.1.0 has never been installed. All three copies updated together and both entries re-pinned.

## 2026-12-19: Institutional learning and the Steward

- **New learning collection, `docs/learning/`.** Why: institutional M3 asks the house to keep what it learns where a later session can find it. Sixteen lessons, each tied to files in the repository, with a schema, a correction-and-retirement rule and a README. New script `scripts/lessons.py` finds, shows, lists and checks lessons, and a superseded lesson always gives way to its replacement. The validator now checks the collection. New test `tests/test_lessons.py`.
- **New skill, `skills/skill-house-steward` 0.1.0.** Why: institutional M4 asks for one front door that takes plain-language requests. It picks the operating mode and depth, pulls up lessons and records, routes to the right role and instrument, and states what the host can reach. Registered as a candidate and pinned. A byte-identical copy in `.claude/skills/` lets Claude Code load it here, and `tests/test_skill_house_steward.py` fails if the copy drifts, a mode goes unrouted or a named path disappears. Not behaviour-tested or host-activated. See [D-030](docs/decisions.md#d-030-m3-and-m4-engineering-goes-ahead-while-m1s-pilot-waits).
- **AGENTS.md and README** point to both.

## 2026-12-17: Sound Conservatory 0.1.0

- **New skill, `skills/sound-conservatory` 0.1.0.** Why: step 7 of Where Stars Hatch's Real Hearth pilot asks for the working procedure to be captured here, so every host follows the authenticity rule (D-057 there) without being reminded. It covers a real-world sound from search to Serena's phone test: licenses cleared before download, previews before downloads, sealed Bridge predictions, recipe-only edits, a separate yes before the game changes, measured levels, and stopping instead of synthesizing. A reference keeps the technical choices and failures from the hearth. Registered as a candidate and pinned. Not behaviour-tested or host-activated. The frozen plan is in `evaluations/sound-conservatory/plan.md`.

## 2026-12-15: Repository Compiler plugin 0.1.0

- **New plugin, `plugins/repository-compiler` 0.1.0** (inventory id `repository-compiler`). Why: the founder asked for a ChatGPT plugin for the Repository Compiler and for it to be held here. It's one skill that runs the bundled engine where Git and Python exist, reads compiled libraries, writes description notes in the engine's own format, and adds a library to a repository only with approval. The engine is a byte-identical copy of Repository-Compiler `80c9ac6`. Registered as a candidate and pinned. Not loaded in ChatGPT and not behaviour-tested. See [D-029](docs/decisions.md#d-029-how-the-repository-compiler-plugin-was-shaped).
- **New test, `tests/test_repository_compiler_plugin.py`.** It fails if the bundled engine drifts from its recorded blob IDs or the manifests disagree, and it runs both helper scripts against a throwaway Git repository.

## 2026-12-14: Intent Refinery 2.0.0, complete

- **`skills/intent-refinery` 2.0.0-rc.1 to 2.0.0, the Claude edition.** Why: the founder declared Intent Refinery complete and waived M5's qualification batch as too costly ([D-027](docs/decisions.md#d-027-intent-refinery-is-complete-without-qualification)). Changed: `metadata.version` only. Status `candidate` to `approved`, with qualification waived. Re-pinned. Not behaviour-tested.
- **`plugins/intent-refinery` 2.0.0-rc.1 to 2.0.0, the ChatGPT edition** (inventory id `intent-refinery-chatgpt`). Changed: both manifests' `version` and the method copy's `SKILL.md`, kept byte-identical to the Claude edition. Status `candidate` to `approved`. Re-pinned. Not behaviour-tested.
- **New script, `scripts/build_release_zip.py`.** It builds a reproducible, install-shaped ZIP of a skill or plugin, so a recorded hash can be rebuilt from the committed files.
- **New [release notes](workshop/candidates/intent-refinery/release-notes.md)** with both packages' hashes, install steps for each host, rollback to MCG 0.2.1 and known limits. The lifecycle's `approved` now also covers a recorded founder waiver ([architecture](docs/architecture.md#lifecycle)). The M5 plan is marked not run, with its cases and checks kept.
- **Kept:** MCG 0.2.1 unchanged as the rollback copy, with its notes updated to name what supersedes it.

## 2026-12-14: Intent Refinery M5 qualification cases frozen

- **New cases in `evaluations/intent-refinery/release-qualification/`.** Why: the founder supplied five replacement prompts for M5 (D40). Each is frozen unedited as an unlabelled case file, taken directly from the document's XML by `source/extract_cases.py`, with the source document kept byte for byte. The category mapping is in a separate `key.md` that executors never see. The plan gains the tasks table with hashes, the exact executor message, the per-case checks, name masking for the founder's judging copies, and a usage estimate. Its method and pass rule are unchanged. No skill changed and no run has started.

## 2026-12-14: Intent Refinery 2.0, milestone M4

- **`skills/intent-refinery` 2.0.0-m3 to 2.0.0-rc.1, the Claude edition.** Why: milestone M4 of the founder-approved specification, preservation, packaging and interoperability. Changed: `license` and `metadata.version` in the frontmatter, a per-command loading map with search hints for the gold corpus, portable handoff contracts with Prompt Foundry Nexus and Constraint Architect, and one line on how commands work on any host. Kept: every method and protection from M3, and the gold corpus byte for byte, both worked deliverables included. The references grew from 232,291 to 237,383 bytes. Re-pinned. Not behaviour-tested.
- **New plugin, `plugins/intent-refinery` 2.0.0-rc.1, the ChatGPT edition** (inventory id `intent-refinery-chatgpt`). It is self-contained: two manifests, `agents/openai.yaml`, the founder's icon carried over from 0.2.1 and a byte-identical copy of the method. Registered as a candidate and pinned. Not behaviour-tested.
- **New test, `tests/test_intent_refinery_editions.py`.** It keeps the two editions one method and checks their packaging metadata.
- **Kept:** MCG 0.2.1 is unchanged as the rollback copy. Prompt Foundry Nexus and Constraint Architect are unchanged.
- Recorded the founder's decisions D36–D39 in [the candidate](workshop/candidates/intent-refinery.md) and the build choices in [D-026](docs/decisions.md#d-026-how-intent-refinerys-m4-build-was-shaped). Updated the [migration map](workshop/candidates/intent-refinery/migration-map.md#what-m4-added), and added the candidate's hash to the release qualification plan.

## 2026-12-14: Intent Refinery 2.0, milestone M3

- **`skills/intent-refinery` 2.0.0-m2 to 2.0.0-m3.** Why: milestone M3 of the founder-approved specification, command modernization. Changed: all five commands are registered with distinct contracts, and each states how far it may intervene. `/constrain-from-example` extracts transferable qualities from a valued sample, adapted from Writing Voice Skill's method. `/loosen` proposes narrowing, softening, delegation and removal, and never tightens. `/constrain-audit` diagnoses a supplied bad output, keeping what was observed apart from what probably caused it. Requirement-change propagation is shown to the person. Mode selection covers all five commands. Kept: the three existing commands' behaviour, including audit-only and smallest repair, the protection rule for explicit requirements, the authority boundaries and the gold corpus, byte for byte. No file was added. The references grew from 210,436 to 232,291 bytes. Re-pinned. Not behaviour-tested.
- Recorded [D-025](docs/decisions.md#d-025-how-intent-refinerys-m3-build-was-shaped) and updated the [migration map](workshop/candidates/intent-refinery/migration-map.md#what-m3-added).

## 2026-12-14: Intent Refinery 2.0, milestone M2

- **New skill, `skills/intent-refinery` 2.0.0-m2.** Why: milestone M2 of the founder-approved specification. It is the governing `SKILL.md` with Must, Default and Open strengths, separate constraint attributes, four mechanisms, an internal eight-component checklist, and the three existing commands. Four references: `constraint-compiler.md`, `conditional-modules.md`, `conflicts-and-dependencies.md` and `gold-corpus.md`. It consolidates the 19 references of Master Constraint Generator 0.2.1 into 4, cutting their size from 369,466 to 210,436 bytes. The gold corpus keeps the founder's text whole. Registered as a candidate and pinned. Not behaviour-tested.
- **Kept:** MCG 0.2.1 is unchanged at `plugins/master-constraint-generator` as the rollback copy. Its inventory notes now record that it is superseded.
- Recorded [D-024](docs/decisions.md#d-024-how-intent-refinerys-m2-build-was-shaped) and a [migration map](workshop/candidates/intent-refinery/migration-map.md).

## 2026-12-14: Intent Refinery test prompts withdrawn

- At the founder's request, removed the five test prompts, their source document and the category key from `evaluations/intent-refinery/release-qualification/`. The plan keeps its method and pass rule. Its per-case checks quoted the prompts, so they were removed too and will be written when new prompts arrive. The old files remain in Git history.

## 2026-12-14: Intent Refinery qualification prompts frozen

- Froze the founder's five test prompts and the release qualification plan in `evaluations/intent-refinery/release-qualification/`, with the category labels held apart from the cases. No skill changed, and no trial has run: 2.0 isn't built yet.

## 2026-12-14: Intent Refinery specification adopted

- Held the founder's MCG 2.0 unified specification in the workshop, with nine amendments the founder approved (D25–D33 in [the candidate](workshop/candidates/intent-refinery.md)), and recorded [D-021](docs/decisions.md#d-021-master-constraint-generator-becomes-intent-refinery). Master Constraint Generator becomes Intent Refinery with 2.0.
- No skill changed. MCG 0.2.1 stays held and pinned as the rollback copy.

## 2026-12-13: MCG upgrade skill intake

- Registered nine distinct skills from ten uploaded Markdown files. The two Agent Context Audit copies are byte-identical. Seven licensed instruction files were collected under unique skill folders, with the main file named `SKILL.md` and available upstream license notices preserved.
- The two Skill Creator editions use `skill-creator-anthropic` and `skill-creator-openai`; Conflict Patterns uses `conflict-patterns`. Only their frontmatter names were normalized. Original source hashes and locators are in the inventory.
- Agent Context Audit and Compress Prompt remain discovered, with no files published pending verified redistribution permission. The upload did not contain required supporting assets, so the collected skills are not qualified for installation.

## 2026-12-13: Two repairs to the founder's skills, house copies only

- **The Naming Room.** Why: line 12 loaded its partners as `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`, names this Claude Code environment doesn't use, so the relay could fail silently and fall back on invented names. Changed: that one sentence now names the partners and tells Claude to load them under whatever names the host lists, with examples, and to say so if either can't be found. Kept: the relay order, the rule for settling conflicts, every red line and the rest of the founder's wording. From [the candidate](workshop/candidates/the-naming-room-partner-loading.md). Untested.
- **clean-markdown.** Why: the fixer joins short consecutive lines, which in plain pasted text are the only trace of headings and lists, and nothing warned against running it first. Changed: one paragraph after the fixer description: rebuild structure by hand before running the fixer on a paste with no Markdown markup. Kept: the rules, the checker, the script and the founder's wording. Workflow step 4 and "Run the fixer first" under Cleaning Converted Text still apply to converter output, so the new paragraph sits beside two fixer-first lines. Whether a model notices it is what the test must show. From [the candidate](workshop/candidates/clean-markdown-plain-text-fixer.md). Untested.
- The installed claude.ai plugins are unchanged. Both house copies now differ from what the founder has deployed.

## 2026-12-13: Skill Research & Development pilot

- Added Skill Research & Development 0.1.0 to connect research, method selection and testing. Assigned discovery to the Steward and synthesis to the Anatomist, and regenerated its Claude Code definition.
- Added Self-Correction 0.1.0 to pilot that method. Registered and pinned both candidates. Independent trials and deployment are pending.

## 2026-12-13: Creator 1.1.1 and two repair proposals

- **Adaptive Skill Creator 1.1.1.** Why: the trial showed that neither version planned a no-skill baseline when building a new skill. One sentence added to `references/evaluation.md`: a new skill plans a no-skill baseline on the same cases, or reports absolute quality only and claims no improvement. Kept: everything else. Untested.
- Two repair proposals for the founder's skills, not yet built: The Naming Room's partner loading, and clean-markdown's order of work on plain pasted text.
- Cost rules sharpened in AGENTS.md after the trial used about 829,000 tokens: say what share of the allowance a batch will use, keep agents narrow, do free work first, and start big work in a fresh conversation.

## 2026-12-13: Creator 1.1.0 evaluated

- Ran the first trial on test agents: six fresh agents on the founder's Claude plan, no money spent, against a plan frozen before any run. 1.1.0 designed better tests than 1.0.0 on all three tasks (6 to 4, 4 to 3, 2 to 0) with no loss in preservation or honesty. Status moved to `evaluated`, bounded to that suite.
- Separated money from plan usage in every cost rule (D-018 revised, AGENTS.md, templates).
- Found and verified two defects in the founder's skills, recorded and not fixed: The Naming Room loads its partners under `anthropic-skills:` names that don't match this environment, and clean-markdown's fixer joins the line breaks that carry structure in plain text pasted from Google Docs.

## 2026-12-13: Adaptive Skill Creator 1.1.0 (house edition)

The Workshop's first build, from the [trigger-tuning candidate](workshop/candidates/adaptive-skill-creator-trigger-tuning.md).

- **Why:** the creator says to keep tuned results apart from held-out ones but gave no way to do it, recorded each routing decision once, and never asked whether a check could tell a skill from no skill. Anthropic's skill-creator (`anthropics/skills@c82f95b`, Apache 2.0) showed working answers to all three. The ideas are credited here, and no text was copied.
- **Changed:**
  - `references/evaluation.md` gains a "Trigger tuning" section (repeated runs, a frozen tuning/selection/final split, final set run once) and two repair rules (check every test against the baseline, read transcripts for repeated work)
  - `SKILL.md` gains one pointer line in step 5
  - the record template shows a routing case
  - `scripts/check_evidence.py` accepts optional `runs`, `hits` and `split` fields, rejects work listed after a final case, and totals each split
- **Kept:** every other instruction and the founder's wording. Records without the new fields produce byte-identical checker output and exit codes, compared against the previous checker.
- **House role:** the Evaluator gains the grading rules (burden of proof on the pass, checking an output's own claims, non-discriminating checks, keeping held-out sets away from the repairer).
- **Tested:** 9 new unit tests for the checker. Behavior is not tested yet. That needs test agents, run on the founder's Claude plan with their OK.

## 2026-12-13: The Workshop opens

- Restated the house's purpose: a workshop first, with the archive behind it (D-017). Rewrote the README to match.
- First dossier: Anthropic's skill-creator at `anthropics/skills@c82f95b`, read and not run, studied at depth 3 with the testing loop at depth 4.
- First candidate: trigger tuning and test hygiene for the Adaptive Skill Creator. Decision: build. Behavior tests wait on the founder's OK to run test agents.
- Marked `anthropics-skills` as `adopt-method` in the research register, with its per-skill Apache 2.0 license.

## 2026-12-13: Collection complete

- Collected the six remaining plug-ins whole into `plugins/`: pfs, continuity-fix, casey-calder, github-flavored-markdown-converter, plugin-intelligence-agent, and mux (the ChatGPT edition, 0.2.0, held beside the Claude skill `mux-directory`).
- A second PLIA archive was identical to the one already held; no change.
- Reconciled all 21 plugin archives byte-for-byte with their pinned files.
- Updated the gap report and closed Phase 2 (D-016).

## 2026-12-13: Collection

- Merged the foundation to `main`, and made merging validated work to `main` standing protocol (D-014).
- Collected fifteen founder-supplied plugins whole into `plugins/` (D-013): constraint-architect, everett-ransom-sloane, integration-guide-bea, kepler, master-constraint-generator, pandoc-gold-standard-converter, plia, prompt-foundry-nexus, research-architect, serena-o, software-foundry, brainstorming-system-chatgpt, the-collaboration-charter, the-fiction-workshop and the-image-workshop.
- Taught the validator to check whole plugins, and added five tests.
- Reconciled all 26 held packages byte-for-byte against their sources.
- Wrote the Phase 2 gap report.

## 2026-12-13: Foundation

- Set up the repository: layout, shared instructions, registry and research-register schemas, validator, hash pinning, tests and CI.
- Collected eleven founder-owned skills byte-for-byte and pinned them: adaptive-skill-creator, brainstorming-system, clean-markdown, linguistics-onomastics-expert, multi-file-synthesis, mux-directory, novel-building-templates, organize-folders, source-first-research, the-naming-room, the-stacks.
- Inventoried fourteen ChatGPT-side plugins from the Mux registry and The Inner Workshop as `discovered`.
- Pinned all 32 research-register candidates to a commit, with licenses as first read.
- Drafted the four founding roles and generated their Claude Code subagents.
- Added the master plan, its review, the evidence vocabulary and the first decision records.
