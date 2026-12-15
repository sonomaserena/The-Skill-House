# Handoff

The current state of the house and the exact next step. Update it before ending any session.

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
