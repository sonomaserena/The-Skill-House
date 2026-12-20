# Decisions

Short records of decisions actually made. Newest last. Status is **Accepted** unless marked otherwise; the founder can reverse any of them.

## D-001: The repository

**2026-12-13.** The house lives in the existing private repository `sonomaserena/The-Skill-House`. The master plan proposed the name `skill-house`; renaming buys nothing and the repository already exists. Private visibility confirmed through the GitHub API.

## D-002: Collected skills are copied exactly and pinned

**2026-12-13.** Skills enter `skills/` byte-for-byte as found, and the registry pins a SHA-256 for every file. Any later change needs a recorded reason and a deliberate re-pin with `scripts/pin.py`. This makes a silent edit impossible to miss and lets anyone confirm that the house copy matches an installed one.

## D-003: A `collected` stage, and deployments kept apart from status

**2026-12-13.** Departure from the master plan's lifecycle, which has no stage for a skill that is held but not yet reviewed. Added `collected` between `discovered` and `assessed`. Where a skill is installed is recorded separately under `deployments`, so a skill in daily use is never mistaken for a validated one.

## D-004: Registry format and tooling

**2026-12-13.** The inventory and research register are JSON files with JSON Schemas beside them. The validator is Python using PyYAML and jsonschema, pinned in `requirements-dev.txt`. CI runs on push and pull request only. No scheduled jobs, no paid services, no model calls.

## D-005: Defer platform folders until Phase 5

**2026-12-13.** Departure from the master plan's Phase 1 scaffold. `adapters/`, `distribution/` and a generated `.claude/skills/` are not created yet. Empty folders are clutter, and a project-level `.claude/skills/` would load second copies of skills the founder already has installed as Claude plugins. They arrive with the first real export.

## D-006: Mux and the house divide the work

**2026-12-13.** The founder's Mux plugin keeps a Plug-In Registry in Notion, which overlaps this inventory. They split the job rather than compete. The house inventory is the source of truth for files, versions, hashes, licensing and test evidence. Mux stays the conversational directory: which plug-in to use for what, and how two differ. House ids reuse Mux Stable IDs where they exist, and `mux_id` links the two. The house made no changes to Notion. *Proposed for later:* a "Skill House" field on Mux rows pointing at the inventory entry.

## D-007: What the house takes from The Inner Workshop

**2026-12-13.** The Inner Workshop stays in The Fiction Workshop, which governs it; the house records it as a discovered agent system. The house borrows three of its patterns: a central question for each role, crew size scaled to the stakes (one role, a pair, or the full bench at a gate), and execution-integrity labels that say whether a result came from one model playing several parts or from independently run agents. The uploaded `The_Inner_Workshop_Runtime.zip` turned out to hold only a Codex app pointer, so the repository copy at `sonomaserena/-the-fiction-workshop@1273de0` was the source.

## D-008: What the house takes from URESE

**2026-12-13.** The Universal Reverse Engineering and Specification Engine is not built as a separate plugin. Its strongest parts become the Anatomist's method: the six provenance classes (merged into [the evidence vocabulary](evidence.md)), the six depth levels, the ingredient taxonomy trimmed to a completeness checklist, recursive decomposition with an explicit stopping rule, and the line between functional reconstruction and exact reproduction. Its 27-section master deliverable, 24 core skills and seven engines are not adopted. They would bury small skills under headings, and they overlap work the Anatomist and the Plugin Intelligence Agent already cover.

## D-009: The Adaptive Skill Creator is the Architect's method and the Laboratory's record

**2026-12-13.** The founder's own creator already sets the standard the master plan describes: preservation, frozen checks, independent execution, and honest claim levels. The Architect follows it, and the Laboratory uses its evidence-record format and checker, adding three fields (`condition`, `executor`, `rubric_scores`). The house builds no second creator and no second record format.

## D-010: Founding roles drafted ahead of Phase 3

**2026-12-13.** The four founding roles are written now as portable specifications with generated Claude Code subagents, because they cost little and make the repository usable in its first session. They are untested drafts. Phase 3's exit criterion still applies: one authorized source decomposed into a traceable candidate.

## D-011: The first pilot tests the naming skills the founder already has

**2026-12-13.** Departure from the master plan, which proposed building a new phonesthetics or linguistic-signature skill. The founder's `linguistics-onomastics-expert` already covers sound symbolism with checked citations, and `the-naming-room` composes it with The Stacks. Building a rival would split effort and leave the existing skills untested. The pilot instead evaluates the existing naming stack against a no-skill baseline on fictional naming briefs. Whatever fails becomes the first Workshop candidate, as a scoped repair.

## D-012: Research register corrections

**2026-12-13.** The plan's `repomix/repomix` does not resolve; the project is `yamadashy/repomix`. All 32 candidates are pinned to the default-branch commit found on 2026-12-13, with the license as read from the root license file. `anthropics/skills` and `openai/skills` have no root license file, so their contents must be checked skill by skill before any reuse.

## D-013: Whole plugins are held intact in `plugins/`

**2026-12-13.** Most of the founder's ChatGPT-side plug-ins are multi-skill packages with files at the plugin level: manifests, app links, assets, development notes, tests, shared references and knowledge packs. Splitting them into `skills/` would break byte-for-byte custody. It would also collide on names, since two of them each contain a skill called `instructions`. Each plugin is therefore held whole in `plugins/<id>/`, with a registry entry of kind `plugin` whose `contains` lists its skill folders. The validator pins every file, parses the manifests, and applies the Agent Skills rules to each skill inside. A skill can be promoted into `skills/` as a canonical package later, once it has been assessed and the plugin is treated as a distribution of it.

## D-014: Validated work merges to `main` without asking

**2026-12-13. Founder instruction.** The founder pre-authorized merging to `main` and asked that this be standing protocol. Any contributor or agent whose work passes `scripts/validate.py` and the tests merges it to `main`, pushes, confirms the remote SHA and the CI result, and updates the handoff, all in the same session. Branches are for work in progress, not for waiting on approval. This doesn't cover force-pushing, rewriting `main`'s history, or releasing to a platform, which still needs the founder. The protocol lives in [AGENTS.md](../AGENTS.md#how-work-moves).

## D-015: Editions of the same plug-in are separate entries

**2026-12-13.** When the house holds two different sets of files for one plug-in, such as the Claude and ChatGPT editions of the Brainstorming System, each gets its own entry, linked through the shared `mux_id` and cross-referenced in `notes`. One entry describing two different file sets couldn't pin either.

## D-016: Phase 2 closes

**2026-12-13.** Every plug-in known to the Mux registry is held, all 32 packages reconcile byte-for-byte with their sources, and no license is unclear. Phase 2's exit criteria are met. The Claude editions the house hasn't seen, the missing Mux rows and the edition questions move to the backlog in the [gap report](../registry/gap-report.md). Phase 3 (Workshop) begins, and its first dossier is on the Plugin Intelligence Agent. It's an owned source, and it already does much of what the Anatomist was drafted to do, so studying it first keeps the house from rebuilding a method the founder already has.

## D-017: The house is a workshop first

**2026-12-13.** The founder's priority, restated today: the Skill House exists to engineer skills. That means researching methods, reverse-engineering what it's allowed to study, and building and developing new skills, often with agents. Storage is secondary. The archive built in Phase 2 stays, because the workshop needs the real files to work from, but from here the house's effort goes into dossiers, candidates, builds and tests. Phase 3's exit criterion in the master plan is one source decomposed into a traceable candidate. The first dossier meets it, but the phase stays open until that candidate is built and tested, because a workshop that only writes proposals isn't what the founder asked for.

## D-018: No money for evaluation

**2026-12-13.** Testing a skill can cost two different things, and the house keeps them apart.

**Money** means anything that would put a charge on the founder's card: API keys, pay-per-use model calls, paid services. The house never spends money. That holds until the founder says otherwise.

**Plan usage** means work done inside the subscriptions the founder already pays for, such as this kind of Claude session and the helper agents it can send out. It costs no extra money, but it draws down the same allowance the founder uses for everything else. The house keeps it small and asks before each batch of test agents, saying roughly how many. On 2026-12-13 the founder approved about six test agents for the Adaptive Skill Creator 1.1.0 trial.

The founder's own judgment, given in their ordinary chats, is the third free route, and the one that matters most for creative work. Every trial says which route it used. A question that only a larger run could settle stays open and is labeled that way.

## D-019: Pilot Skill Research & Development through existing roles

**2026-12-13.** The founder approved the SR&D recommendations. The Steward handles research discovery. The Anatomist compares mechanisms in the named brief. Try these assignments before adding separate agents. The existing protocol governs single sources and the Adaptive Skill Creator governs construction. Start on demand. Trial and release permissions follow D-018 and AGENTS.md.

Phase 3 closes at base `b0f4d22`. The Anthropic dossier led to creator 1.1.0 and its recorded three-task trial, meeting D-017. Carry the two proposed repairs and the creator 1.1.1 retest into the Laboratory as separate work. Preserve the D-011 founder-judged naming pilot. Self-Correction is the first study of the SR&D workflow, with its own evidence record. The two pilot skills start as house candidates.

## D-020: The Harness lends methods, not the lifecycle

**2026-12-13.** The founder's blueprint proposed Agent Skills Harness's `create-skill-autoresearch` as the house's lifecycle, if it proved as good as hoped. The [dossier](../workshop/dossiers/agent-skills-harness.md) says it doesn't, for this house. Its own end-to-end benchmark shows no gain over a bare model on Sonnet (n=2). Its improvement loop climbs a score that needs a pay-per-use judge, which D-018 rules out. A full run would cost several of the house's largest agent batches. The house keeps its own workflow and the Adaptive Skill Creator.

It adopts the Harness's cheap methods: gold standards before drafting, a sentence-level pruning pass, a deliberate choice between model- and user-invoked skills, answer keys over judges, a burned-fixture list, and a grep check on quoted evidence. The founder also said the house mostly builds and spends tokens without producing much (user-reported, 2026-12-13). So the next work should produce or slim down skills the founder actually uses, not more apparatus. An automated loop stays parked until a skill has a free answer key and the founder sets a budget for it.

## D-021: Master Constraint Generator becomes Intent Refinery

**2026-12-14.** The founder approved a unified specification for MCG 2.0 on 2026-12-13, renamed the skill Intent Refinery on 2026-12-14, and approved nine amendments to the specification the same day. The specification and the amendments are held together in [the candidate](../workshop/candidates/intent-refinery.md). Where they disagree, the amendments govern. The rename takes effect with 2.0. That reverses the specification's own decision to defer it, and the skill id becomes `intent-refinery`. MCG 0.2.1 stays held, unchanged, as the rollback copy.

Building waits on two things only the founder can give: five real prompts, frozen before any build work so the build can't be tuned to them, and a choice of host. The house's evaluation rules apply to the qualification batch: one focused comparison against 0.2.1, judged blind by the founder, with the founder's OK before it runs.

## D-022: Every agent batch needs the founder's OK

**2026-12-14. Founder instruction.** The founder likes what agents can do but wants warning before they run, because a batch can move the plan's usage meter a long way at once (40% to 90%, user-reported). From now on no contributor starts an agent of any kind without the founder's OK for that batch. That covers building, research, review and testing, on every platform. Before asking, say how many agents, what each does and roughly what share of the allowance they'll use, measured against a known batch. The founding roles are played in the main session by default. In Claude Code the project setting `.claude/settings.json` makes the host ask before every agent. That is a backstop, not the rule itself, and it doesn't reach claude.ai chats or other platforms. This widens the test-agent rule in D-018 and AGENTS.md.

## D-023: Intent Refinery ships in two editions

**2026-12-14.** The founder chose both hosts for Intent Refinery, which settles D32 in [the candidate](../workshop/candidates/intent-refinery.md). The ChatGPT edition is a plugin that bundles everything it needs, because there skills live inside plugins. The Claude edition is a standalone skill that carries its core method, so it works alone. It may hand work to a house skill only when that skill is installed, and it says so when it can't find one. A missing partner makes it less capable, never broken. Both share one method, and per D-015 each gets its own inventory entry when built.

## D-024: How Intent Refinery's M2 build was shaped

**2026-12-14. Steward, at the founder's instruction to complete M2.** Five build choices, recorded because they shape what later milestones inherit. All are reversible.

1. **Where it lives.** The governing skill is `skills/intent-refinery`. That folder is both the shared method and the Claude edition (D-023). The ChatGPT plugin edition is packaged around the same method at M4 and gets its own entry then.
2. **Commands.** In M2 the three existing commands run on the new calibration method. `/constrain-from-example` and `/loosen` are registered at M3 with their full contracts, rather than half-built now. Until then, a request to loosen a prompt is handled by the ordinary calibration method, which can already soften, delegate and remove.
3. **The gold corpus stays whole.** The founder's prompts, annotations and both worked deliverables are kept (D03), only formatting is normalized, and exact duplicates are removed. That puts the references at about 210 KB against the specification's 123 KB target. Whether the 44.5 KB of deliverables leaves the shipped package is the founder's choice at M4.
4. **Retired with the specification's authority.** The standalone operating persona and its Filipe Vea substrate go, and its working voice moves into `SKILL.md` (D19). The structural scorecard is replaced by behavioural evaluation (D13, D15). Runtime files that described the old Custom GPT bundle are retired, because the house registry and the migration map now carry that record.
5. **Credit without copying.** Third-party sources (MIT and Apache-2.0) contributed methods, rewritten in the house's words. Agent Context Audit's text was not read or used (D29).

The full mapping is in [the migration map](../workshop/candidates/intent-refinery/migration-map.md).

## D-025: How Intent Refinery's M3 build was shaped

**2026-12-14. Steward, at the founder's instruction to complete M3.** Six build choices, recorded because M4 and M5 inherit them. All are reversible.

1. **No new files.** Each M3 behaviour went to the mechanism the specification assigns it, inside the four references D31 allows. Example extraction and loosening are Editing, in the compiler. The bad-output path is Diagnostics, also in the compiler. Visible propagation is Integrity, in the conflicts reference. The gold corpus is unchanged.
2. **`/loosen` hands back the loosened prompt as a proposal.** It shows every relaxation applied, so the person sees the loosened version whole, as the specification's page 11 example does. Relaxations of explicit requirements are marked as waiting for the person, and the original lines stand until they agree. `/constrain` keeps explicit requirements in force in a copy-ready prompt and lists relaxations as proposals. That difference is what separates the two contracts.
3. **Confidence in words, not numbers.** Example extraction says tentative, moderate or strong, and the bad-output path says likely, possible or can't tell from one output. Writing Voice Skill's 0.0–1.0 scores were not adopted, because one sample can't support that precision. Its aim of indistinguishable imitation was not adopted either, because the specification rules it out.
4. **Mode inference reads the material before the words.** An explicit command wins, with an honest fallback when the input doesn't suit it. Without one, a sample, a stiff output or another bad output decides before verbs such as "fix" or "loosen". A request that pulls both ways goes to `/constrain`. A requirement change is an overlay on any mode, not a mode of its own. An inferred mode is named in one line when another reading was plausible.
5. **The illustrations are guidance.** The specification's same-prompt comparison and its synthetic example-extraction case are in the compiler, each labelled as an aid rather than a test case or result. The `/constrain` line in the comparison is derived from the protection rule, because the specification doesn't show that command.
6. **Agent Context Audit stays unread.** `/loosen` serves that source's functional goal from the house's own reasoning (D29). The house doesn't hold its text.

The record is in [the migration map](../workshop/candidates/intent-refinery/migration-map.md#what-m3-added).

## D-026: How Intent Refinery's M4 build was shaped

**2026-12-14. Steward, at the founder's instruction to complete M4.** The founder decided four things first: the gold corpus ships whole, the ~123 KB figure is an optimization objective, selective loading comes before removal, and MCG 0.2.1 stays an unchanged rollback copy. They are D36–D39 in [the candidate](../workshop/candidates/intent-refinery.md). These are the Steward's build choices. All are reversible.

1. **Two folders with one name.** Both editions live in folders named `intent-refinery`, as D25 requires: `skills/intent-refinery` for Claude and `plugins/intent-refinery` for ChatGPT. Their inventory ids are `intent-refinery` and `intent-refinery-chatgpt`, following the Brainstorming System's precedent.
2. **One method, copied and guarded.** The ChatGPT plugin must be self-contained (D-023), so it carries a copy of the skill rather than a reference to it. `tests/test_intent_refinery_editions.py` fails if the copies differ, if the versions disagree, if a command goes missing from the metadata, or if `openai.yaml` breaks its documented limits. To change the method, edit `skills/intent-refinery`, copy it into the plugin, then pin both entries.
3. **Manifests follow the founder's current convention,** as in Constraint Architect and Prompt Foundry Nexus: `plugin.json` plus `.codex-plugin/plugin.json`, the Productivity category and the Interactive capability. The author is the founder by name. The email address in the founder's other manifests was left out and can be added. There are three starter prompts (`/constrain`, `/loosen`, `/constrain-from-example`), because every founder manifest seen uses three or fewer and the host's limit wasn't verifiable here. All five commands are in the long description, and every command works when typed, whether or not it is a starter prompt.
4. **The icon carries over.** 0.2.1's `gpt-icon.png` is the founder's own artwork and carries no old name, so it is kept byte for byte as `intent-refinery-icon.png`. A new icon is the founder's call.
5. **Handoffs are packets, not orchestration.** The contracts live in conditional modules and load only when a handoff happens. The PFN packet uses PFN's existing task-state fields, and its owner slot still reads `MCG`, so nothing in PFN had to change. Neither neighbour was modified (specification page 16, D23).
6. **Loading is guided, not split.** A per-command loading map in `SKILL.md` names the sections to read, which keeps the four-reference shape D31 approved. Its effect is measured on the designed path, not observed in use.
7. **Version `2.0.0-rc.1` for both editions.** The status stays `candidate` until qualification and release.
8. **Evidence limits.** The `openai.yaml` rules come from the OpenAI skill creator's `references/openai_yaml.md` (Apache-2.0), read from its public upstream because the house copy lacks it. The `agent-plugins.org` manifest schema couldn't be reached from this session, so the manifests were checked against the founder's working ones.

The record is in [the migration map](../workshop/candidates/intent-refinery/migration-map.md#what-m4-added).

## D-027: Intent Refinery is complete without qualification

**2026-12-14. Founder instruction.** The founder declined M5's comparison batch, ten agents estimated at 450,000–600,000 tokens, as too costly. Instead the founder declared Intent Refinery complete and asked for it to be prepared for both ChatGPT plugin and Claude skill development. This is the founder's authorization to close the project. What followed:

1. **Both editions are version `2.0.0` and status `approved`.** The lifecycle defined `approved` as passing a frozen plan. Intent Refinery didn't run one, so the definition in [architecture](architecture.md#lifecycle) now also allows a founder sign-off with qualification explicitly waived and recorded as a decision. The inventory notes say it isn't behaviour-tested, so the status claims a sign-off, not a test result.
2. **M5 is closed, not run.** The frozen cases, key and checks stay in `evaluations/intent-refinery/release-qualification/`, and can be run later without rewriting them. No result is claimed.
3. **Install-shaped packages are reproducible.** `scripts/build_release_zip.py` builds both ZIPs with a fixed timestamp and order, so a hash in the [release notes](../workshop/candidates/intent-refinery/release-notes.md) can be rebuilt from the committed files. The ZIPs themselves aren't committed.
4. **The M4 defaults ship:** the 0.2.1 icon, the author without an email address, and three starter prompts. The Mux row still needs the founder's OK.
5. **Released means installed.** Status moves to `released` only when an install, a use and a rollback are checked on a named host. Master Constraint Generator 0.2.1 stays unchanged as the rollback copy.

## D-028: QEP foundation and Factory consolidation

**2026-12-14.** Founder approved QEP Master Implementation Work Plan v1.0. [QEP decisions](../qualification/DECISIONS.md) record the governing architecture and implementation defaults. Master Skill Factory is to be absorbed, with physical migration subject to preservation and validation. Existing house decisions, including D-018, D-022 and D-027, remain intact. QEP is release-specific and does not replace the house inventory or imply previous qualification. The repository is currently public; private QEP records must remain outside it.

## D-029: How the Repository Compiler plugin was shaped

**2026-12-15. Founder request.** The founder asked for a ChatGPT plugin for the [Repository Compiler](https://github.com/sonomaserena/Repository-Compiler) and for it to be added to the house. Built in one session following the Adaptive Skill Creator.

1. **One skill, not six commands.** Compiling, reading, describing and integrating are stages of one errand, so a single skill routes between them. The engine's own four commands (`scan`, `compile`, `update`, `check`) are the only verbs.
2. **The engine is bundled unchanged.** `skills/repository-compiler/scripts/compiler/` is byte-identical to Repository-Compiler at `80c9ac6`. `scripts/ENGINE.md` records each blob ID, and `tests/test_repository_compiler_plugin.py` fails on any drift. The engine is edited only in its own repository.
3. **No MCP server or hosted service.** The plugin runs the engine where Git and Python exist. Elsewhere it routes the run to Codex, Claude Code, the founder's computer, or the compiler's existing manual GitHub Actions workflow. Whether ChatGPT's sandbox has `git` is unknown, and `runtime_check.py` answers it on first use.
4. **Two helper scripts cover the fragile steps.** `runtime_check.py` diagnoses shallow clones, history-less ZIPs, subfolders and uncommitted work before a run. `notes.py` drafts description notes with exact fingerprints and checks them against the engine's schema before `update`.
5. **Status `candidate`.** The scripts and bundled engine were exercised outside any AI host. The skill hasn't been loaded in ChatGPT or behaviour-tested. QEP intake is recorded as pending under the owner's QEP suspension. Nothing is installed or released.

## D-030: M3 and M4 engineering goes ahead while M1's pilot waits

**2026-12-19. Steward, at the founder's instruction to complete the remaining development and to make every call without asking.** M1's behavioral pilot SH-M1-B1 is frozen and is the next action on M1. Running it means sixteen fresh executions and a masked reviewer, which is an agent batch, and D-022 says every batch needs the founder's OK for that batch, with a count and an allowance estimate. A general instruction to carry on names no batch, so the pilot stays unexecuted and M1 stays open.

Rather than stall, the Steward took the next milestones whose engineering needs no agents, no money and no release:

1. **M3, Institutional Learning:** a lesson collection in `docs/learning/` with a schema, sixteen curated lessons drawn from the house's own evidence, a retrieval script that lets corrections win, validator integration and tests. It is one JSON file, not a memory database.
2. **M4, Unified Conversational Access:** a Steward skill, `skills/skill-house-steward` 0.1.0, as the front door for all eight operating modes, with a routing map and an honest per-host access guide. A byte-identical copy in `.claude/skills/` makes Claude Code load it in this repository, and a test guards the copy (lesson L-009). AGENTS.md points Codex and other hosts to it.

Both stay short of acceptance. M3 still needs a fresh session to retrieve and apply a lesson. M4 still needs the ChatGPT plugin edition, host load checks and a routing check. M2's integration contract with the canonical Adaptive Skill Creator, which lives in a private repository, is still to be written. All of this is reversible, and the milestone order in the work plan is unchanged: M1 closes on its own evidence.

## D-031: The house uses the canonical Adaptive and keeps its own copy as a fallback

**2026-12-19. Steward, under the same instruction as D-030.** The completion work plan asks M2 to integrate the canonical Adaptive Skill Creator and to reuse its core without duplication, and M0's reconciliation already said to reuse the canonical candidate. Two versions were in play: Adaptive 2.1 in the private Adaptive-Skill-Creator repository, and the house's held 1.1.1, which the Steward was routing to.

1. **Instructions come from Adaptive's repository.** The house pins the exact version it integrates with, commit e6259645, and checks a checkout against it with `scripts/adaptive_pin.py`. Adopting a newer Adaptive means updating the pin with a CHANGELOG reason.
2. **Engineering tools stay in the house.** `scripts/asc` and its manuals are the house's, and Adaptive's capability map already says so.
3. **The held 1.1.1 becomes a fallback and a record.** It changes only to keep working as a fallback. Its inventory entry and evidence are untouched.
4. **The Steward routes to the canonical core first** and says plainly when a session is using the older copy.

The arrangement is in the [M2 integration contract](blueprint/M2-integration-contract.md). It is reversible, installs nothing and releases nothing. M2's six demonstrations are still to be run, each under its own work order.

## D-032: A minimal release rule for The Skill House 1.0

**Proposed 2026-12-20 by the Steward. In force: the founder approved it on 2026-12-20, together with [D-033](#d-033-standing-pre-authorization-the-steward-decides-everything-that-isnt-critical).** Before approval, the default was the one the completion work plan gives: a bounded internal pilot with nothing released.

**Why it's needed.** The completion work plan says unresolved release governance blocks launch, and that only the founder can change it. The founder froze QEP on 2026-12-14. Its release policy lets a version ship only after a qualified assessment, and a frozen engine can't produce one. So every "can this ship?" question currently has no possible yes. This rule gives 1.0 a narrow yes without restarting QEP.

**The rule.**

1. **QEP stays frozen and preserved.** This rule doesn't restart intake, assessment, remediation or monitoring, and it doesn't relabel anything as QEP-qualified.
2. **A version counts as released on a host when all four of these are recorded** in the inventory and CHANGELOG:
   1. Its exact identity: the version and its pinned file hashes, or the hash of a reproducible ZIP from `scripts/build_release_zip.py`.
   2. An install, one use on a real request, and a rollback, all checked on that named host, with the rollback copy named. This is lesson L-013 and D-027 point 5.
   3. Its known limits in plain words, including how far it has been tested on the [evidence ladder](evidence.md).
   4. The founder's OK for that exact version on that host. One line in chat, copied into the record, is enough. Under D-033, a private install on the founder's own account, with a rollback copy ready, is pre-approved and needs no separate line. Anything public still needs her explicit OK.
3. **No score is required.** Behavioral evidence is reported where it exists. The one exception is the representative capability M5 uses for its acceptance, which still needs the structural and behavioral evidence M5 asks for.
4. **Critical safety or platform failures still block release.** They can't be waived, as in QEP's own policy.
5. **It's reversible.** The founder can withdraw it at any time. If QEP is ever resumed, QEP governs new releases from then on, and releases made under this rule stay on record as made under it.

**What it amends.** The QEP clause in AGENTS.md that unassessed artifacts can't be released applies to QEP releases. Under this rule, releases for 1.0 need the record above instead. Approving D-032 is the founder's amendment of release governance that the completion work plan reserves to her.

**What it unlocks.** M5 can begin: install a representative skill on two hosts, use it, roll it back and record it. The three skills slimmed on 2026-12-20 could be reinstalled in Claude under the same rule.

## D-033: Standing pre-authorization: the Steward decides everything that isn't critical

**2026-12-20. Founder instruction.** The founder said decisions left waiting for her active approval are how work gets backlogged and messy. She approved every decision the house makes unless it's critical. This is standing authorization for every session and every host, held by whoever is acting as Steward. It replaces the old line in AGENTS.md that brought her anything that "changes what a skill fundamentally is."

**How it works: decide, do, record, report.**

1. **Decide.** Take the option you would recommend. When two are close, take the more reversible one.
2. **Do it** in the same session. Don't park it for the founder.
3. **Record it.** A consequential call goes in this file, marked "Pre-authorized under D-033." A routine one goes in the handoff or CHANGELOG.
4. **Report it** under "Decided for you" in the closing summary, one line each, so she can overturn any of them. If she does, reverse it and record the reversal. Her later word always wins.

**What's critical, and still waits for her.** Only these:

1. **Money:** any paid service, API key or pay-per-use call (D-018).
2. **Anything that can't be undone:** deleting her work or data without a copy, force-pushing or rewriting `main`'s history, deleting a repository, or any change with no working rollback.
3. **Going public or reaching other people:** repository visibility, publishing to a public marketplace or the web, sharing with her team or organization, or sending messages or email in her name.
4. **Credentials and access:** storing secrets, or widening network or permission settings.
5. **Her plan allowance:** agent batches (D-022, L-001) and scheduled or unattended jobs, which spend her allowance while she isn't there. A general go-ahead, this one included, names no batch and doesn't count as that OK. The host still asks before each agent (`.claude/settings.json`).
6. **Her creative core:** fictional canon owned by the Fiction Workshop or the Living Story Bible, protected text in her skills, her voice in a skill, and retiring or deleting a skill she uses.
7. **Safety:** a critical safety or platform failure, which no one can waive.

When something critical comes up, bring it with one recommendation and a default, then carry on with everything else while it waits. If you can't tell whether a step is critical, ask four questions. Does it cost money? Is it permanent? Does it go public or reach someone else? Does it touch her canon or her voice? If every answer is no, it isn't critical. Decide.

**What used to wait and no longer does.** Examples: closing a milestone on its recorded evidence, choosing between designs, slimming or repairing a skill while keeping her wording, accepting a candidate's stated limits, and installing a recorded version on her own private Claude or ChatGPT account under D-032 with a rollback ready. These count as her OK for D-032 point 2.4. Where a host tool asks her for a confirmation tap, such as saving a plugin to her account, the Steward prepares everything so the tap is the only step left.

**Limits.** D-033 doesn't widen what any tool or host can do, doesn't skip a host's own confirmation, and doesn't make same-session review independent (L-011). The founder can narrow or withdraw it at any time.

## D-034: M1 closes as explicitly limited

**2026-12-20. Founder approval of the Steward's recommendation.** The master plan's Laboratory exit asks for a pilot result that is "reproducible or explicitly limited." SH-M1-B1 ran in full: sixteen paired runs and a masked review. It was inconclusive for improvement, because the no-skill baseline already solved most cases (L-006). Rather than design another benchmark:

1. **Institutional M1 is accepted with a limitation.** Resource custody, the unified reverse-engineering and knowledge-acquisition methods, and the instrument map are complete. Behavioral improvement over a no-skill baseline was not shown, and nothing claims it was.
2. **The SH-M1-B1 result stays on record unchanged.** Its private materials stay private.
3. **Future evaluations apply L-006:** check task difficulty on separate calibration material before freezing a set.
4. **M1 reopens only on new evidence.** The three missing foundational documents stay listed as missing. If recovered, they are matched against their manifest hashes as before.

## D-035: M6 accepted; The Skill House 1.0 is done

**2026-12-20. Founder decision: "yes, mark it done."** The Steward judged the house ready for the founder's use and said so. The founder agreed.

1. **M6 is accepted** on the record in [the acceptance report](blueprint/M6-acceptance-report.md), limits included: no independent evaluation, the naming game's miss (L-020, L-021), and the Steward 0.1.1 fixes not yet seen in live use.
2. **The Skill House 1.0 is done.** All six milestones of the [completion work plan](blueprint/05-completion-work-plan.md) are closed.
3. **What production ready means here:** ready for the founder to use. The house was always for her own use. Whether any skill goes public is her call, made skill by skill when she judges it has earned it. D-032 and D-033 stay in force for installs and for anything that reaches other people.
4. **Judging readiness is the Steward's job.** Bring a verdict with the evidence, not a string of questions. The founder's sign-off on milestones stays hers, so ask for it once, after giving the verdict.
