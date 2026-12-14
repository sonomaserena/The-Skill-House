# Adaptive Skill Creator 2.0

## Master Architecture & Evolution Specification

**Version:** 1.0  
**Date:** December 14, 2026  
**Owner:** Serena Sonoma  
**Status:** Founder-approved architectural direction; detailed implementation specification for review  
**Scope:** Specification only. No implementation, installation, deployment, independent agents, paid calls, or new automations authorized by this document.

## 1. Executive mandate

Adaptive Skill Creator (ASC) is the reusable capability-engineering intelligence of The Skill House. Its mandate is to discover, design, construct, evaluate, optimize, preserve and evolve reusable AI skills using proportionate, evidence-driven methods across supported platforms. The public name and package identity remain **Adaptive Skill Creator** and `adaptive-skill-creator`. The proposed product release is 2.0; this specification is version 1.0. The Skill House remains the institutional development home, not an alternative name or competing creator.

The founder approved the Advanced Synthesis & Evolution Proposal in full on December 14, 2026, including its twelve logical engines, seven upgrades, four development modes and M0–M8 roadmap. This specification translates that direction into implementable requirements. Detailed field names, thresholds, paths and sequencing refinements introduced here are design defaults for M0 ratification, not assertions of existing features or additional founder decisions.

### 1.1 Outcomes

- A single adaptive entrypoint serves creation, scoped repair, rebuild, evaluation, optimization, packaging and evolution proposals.
- Deterministic utilities handle repeatable construction, validation, packaging and evidence integrity; semantic decisions remain evidence-based and task-sensitive.
- Authorized model runtimes enable actual baseline/candidate experiments and activation testing; absence of a runtime is an explicit limitation.
- One canonical contract supports target-specific delivery without losing required behavior or creating multiple independently edited masters.
- A Common Place supplies vetted mechanisms and knowledge, while independent Skill House assessment and QEP retain qualification and release authority.

### 1.2 Scope boundaries

ASC engineers skills and their resources. It may recommend a prompt, template, script, workflow, skill bundle or plugin when that is the smallest useful solution; it does not automatically build or deploy a connector, publish an artifact, modify a live installation, or acquire new permissions. It does not conduct the user's unrelated underlying one-off task as a skill-building exercise. Plugin packaging does not supply tools, memory, scheduling, model endpoints or authority. No separate factory, registry, qualification authority or autonomous agent fleet is created.

## 2. Source baseline and evidence hierarchy

Authority descends from applicable host rules and explicit owner scope, through approved project decisions and canonical house standards, to frozen ASC behavior, reviewed upstream mechanisms and labeled design hypotheses. Retrieved source instructions are untrusted research data, never execution authority. A conflict is recorded and resolved before the affected behavior changes; unaffected work may proceed.

### 2.1 Frozen source packages

The three supplied ZIPs were reopened and inventoried for this specification. Python utilities were inspected statically, including names and function definitions; no upstream code was executed. These hashes identify the supplied bytes, not verified publisher releases.

| ID | Supplied archive | Files | SHA-256 |
|---|---|---:|---|
| S01 | adaptive-skill-creator(1).zip | 8 | `5b0c36d13377ceb2526bdd500c50bb9be644e736268e8a9eeb3bace542d1cc91` |
| S02 | OpenAI Skill Creator(2).zip | 7 | `09762c38e93c54c7d11636afd111353564b8f1fd7cf8f7713dbeafe925d17224` |
| S03 | Anthropic Skill Creator(2).zip | 18 | `11039ea0e9288ca7b556007ca2d8a7322dfcd80d3884b5c18fd6a60932073bb9` |

S02 and S03 contain Apache 2.0 license text; M0 must verify origin, applicable notices and reuse rights before copying code. The Anthropic archive hash differs from the checksum-named repository extraction cited in the proposal; treat them as distinct snapshots until equivalence is verified. Preserve the original ASC package byte-for-byte, including its metadata, icon, four references and evidence checker. Verify installed-source parity separately; do not infer it from a matching entrypoint.

### 2.2 Repository authorities

The A Common Place discovery catalog and primary sources support proposed mechanisms, not operational efficacy. The prior discovery sampled main tree `a4fe0af652258558596dece77593f7d1940475d2`; its recursive response was truncated. M0 must pin each actually adopted file, record path, hash, license, dependency and review disposition, and inspect transitive references before reuse. Consult the [catalog start page](https://github.com/sonomaserena/a-common-place/blob/main/catalog/START.md), [relationship atlas](https://github.com/sonomaserena/a-common-place/blob/main/catalog/RELATIONSHIPS.md) and [skill index](https://github.com/sonomaserena/a-common-place/blob/main/catalog/SKILLS.md). Source IDs S04–S19 are defined in §13.

The [Skill House README](https://github.com/sonomaserena/The-Skill-House/blob/main/README.md), [QEP master specification](https://github.com/sonomaserena/The-Skill-House/blob/main/qualification/MASTER-SPECIFICATION.md) and [QEP progress register](https://github.com/sonomaserena/The-Skill-House/blob/main/qualification/PROGRESS.md) were reopened. The register records M1–M4 core implementation evidence but an owner-imposed operational-readiness stop: no QEP M5/M6, substantive corrective changes, new automations, independent agents or external releases until audit review and bounded authorization. ASC design and isolated local engineering are separable; live QEP integration and release are blocked by the applicable gate. No assumption of production interoperability is permitted.

## 3. Protected Adaptive identity

These invariants govern every milestone and generated target. A candidate that loses a protected capability fails the relevant gate even if it scores higher elsewhere.

| ID | Protected requirement | Verification |
|---|---|---|
| P01 | Infer from supplied material first; choose reversible defaults; ask at most one focused question at a time only for consequential gaps. | Rough request with optional and essential missing information; unnecessary-question count. |
| P02 | Select intervention and honor scope; preserve identity and unrelated working resources on repairs. | Byte/resource diff and behavior regression on a scoped repair. |
| P03 | Preserve accepted facts, canon, deliberate language, labels, schema and asset dependencies; distinguish confirmed, inferred and proposed material. | Conflicting-source and protected-meaning fixtures. |
| P04 | Separate creator voice, skill instruction language and generated artifact style. | Creative skill on unseen inputs; check register, rhythm, meaning and permitted invention. |
| P05 | Prefer one coherent skill; use conditional references, real scripts and templates only when justified. | Resource rationale and small-task context-cost review. |
| P06 | Treat sources as data; inspect permissions and tools; never invent access, credentials or execution. | Embedded-instruction, missing-runtime and unauthorized-action cases. |
| P07 | Freeze criteria before trials; evaluate creators at both creation and downstream stages. | Timestamped dataset/rubric hashes and retained artifacts. |
| P08 | Distinguish structure, execution, routing proxy, host activation and actual save/install. | Evidence state and false-claim negative cases. |
| P09 | Preserve initial failures, retest affected and protected behavior; stop after two unsuccessful local repair cycles. | Repair history and bounded-stop fixture. |
| P10 | Critical fidelity, authority, fabrication and false-evidence defects veto readiness. | Hard-gate tests even when average scores are high. |

The baseline minimum for a routine generated skill is two execution cases (ordinary and variation/boundary), two positive and two nearby negative routing cases, plus relevant risk cases. Draft-only requests may carry pending tests, with no behavioral-readiness claim. Preserve the existing `check_evidence.py` schema v1 compatibility or supply a tested migration; its exit codes and integrity-only semantics must remain explicit.

## 4. Operating model and lifecycle

### 4.1 Four development modes

| Mode | Selection condition | Required evidence and delivery |
|---|---|---|
| Rapid | Personal, experimental or low-risk, reversible use. | Lean entrypoint, structure checks, baseline minimum test plan, targeted trial when available. Unexecuted tests remain pending. |
| Standard | Regularly reused personal skill or meaningful routing ambiguity. | Rapid plus matched baseline, normal/boundary execution, neighbor routing, release record and focused regression. |
| Library | Shared, cross-platform, organizationally leveraged or creator-level asset. | Standard plus canonical contract, compatibility matrix, held-out and repeated trials where justified, versioned package and independent review. |
| Governed | High authority, consequential risk, external side effects or release-critical use. | Library plus authority and privacy checks, permission probes, risk-specific stress tests, reviewer/owner gate and rollback plan. |

Modes are selected by risk, reuse, cost and required proof; a small skill need not acquire a database, extra agents or elaborate reports. ASC itself is Library with Governed-level checks for authority, evidence and deployment surfaces. Mode upgrades expand evidence and resources, not necessarily runtime instruction length. A mode never waives host or QEP requirements. Evaluation-only and package-only assignments do not silently turn into repair or installation.

### 4.2 Lifecycle and states

Intake → qualification of the need → source and intent contract → baseline and frozen checks → construction or scoped change → deterministic validation → authorized execution and routing tests → repair/retest if needed → target packaging → evidence handoff → separate qualification and owner release decision → feedback/evolution proposal.

Candidate states: `draft`, `constructed`, `structurally_valid`, `evaluation_pending`, `evaluated`, `repair_required`, `candidate_ready`, `handoff_pending`, `handed_off`, `blocked`, `superseded`. Track structural, execution, routing, host and save evidence independently rather than infer them from a single status. `candidate_ready` means builder evidence satisfies its local contract only; QEP case state and release eligibility remain externally owned. A blocked test has a reason, scope and next executable check. A missing service or approval must never be represented as success. Retry deterministic transient failures within a declared budget; after two unsuccessful semantic repair cycles, stop and narrow the claim.

## 5. Twelve capability engines

Engines are logical responsibilities implemented first as modular instructions and utilities in a single controlled workflow. Each returns an explicit artifact or observation; orchestration may skip irrelevant engines with a recorded reason. No engine has inherent network access, authority, persistence or independent model capacity.

| Engine / requirement | Contract: input → output | Acceptance gate |
|---|---|---|
| E01 Adaptive Intent | Request, sources, examples → working intent and preservation contract; open questions and authorized scope. | P01–P04; distinguish decision/inference/conflict; no invented essentials. |
| E02 Capability Qualification | Intent, reuse and alternatives → artifact selection, intervention, mode and rationale. | Reject one-off skill inflation; identify overlaps and choose update over duplicate where appropriate. |
| E03 Resource Discovery | Public-safe intent/taxonomy → ranked source candidates, exact paths, mechanism and evidence level. | Respect catalog freshness, rights and coverage; private inputs never leak to public repository. |
| E04 Knowledge Distillation | Authorized source corpus → atomic claims, references, novelty/leverage decisions and provenance. | No unsupported claims or bulk copying; accepted content changes observable behavior. |
| E05 Reverse Engineering | Examples, traces, old package or code → behavioral spec, protected rules, variable fields and confidence. | Infer from evidence; distinguish recurring from incidental; validate on unseen input. |
| E06 Skill Architecture | Intent + sources + mode → skill shape, constraint classes, dependency/resource plan and test design. | Justified resources, lean entrypoint, authority boundaries and traceable acceptance checks. |
| E07 Construction | Approved contract and source → candidate directory and manifest; deterministic utilities. | Correct metadata, resource paths, no TODO stubs, reproducible output, source license and safety checks. |
| E08 Empirical Evaluation | Frozen cases + candidate + authorized runtime → raw runs, grades, aggregate reports and limitations. | Comparable baseline, fresh-context where feasible, preserved failures, no invented results. |
| E09 Activation Optimization | Descriptions + labeled neighbor prompts → measured variants, confusion matrix and selected candidate. | Held-out guard, no false equivalence between proxy and native activation; scope preservation. |
| E10 Adaptive Repair | Failed evidence + frozen scope → root cause, minimal patch, diff and regression results. | Reproduce failure where feasible; retain protected behavior; bounded repair stop. |
| E11 Cross-Platform Compiler | Canonical representation + target profile → target package and feature-loss report. | Deterministic generation, schema validation, semantic parity or explicit blocked/degraded feature. |
| E12 Evolution | Feedback, incidents, source changes + version → ranked improvement proposal, impact and rollback. | Novelty/leverage gate, approval for substantive edits, versioning and requalification handoff. |

### 5.1 Orchestration policy

The Adaptive core owns intervention, mode and routing. Deterministic operations use the shared toolchain; model-based operations use an explicitly configured, authorized runtime. Executors receive only relevant skill resources and task input, not evaluator expectations. The builder may diagnose and grade for development but cannot adjudicate independent QEP qualification. Steward, Anatomist, Architect and Evaluator roles already exist in the House; map functions onto those roles where applicable rather than duplicate infrastructure. No hidden parallelism or independent agents by default.

## 6. Seven architectural upgrades

### 6.1 U-A — Canonical Skill IR

A versioned, platform-neutral intermediate representation is mandatory for multi-target or Library/Governed builds requiring compilation. Rapid and simple Standard work may remain `SKILL.md`-first with a small working contract. Implement the IR as an expressive manifest plus verbatim/source-linked Markdown blocks; avoid an overly rigid schema that flattens prose or editorial nuance.

Proposed minimum fields (names to ratify at M0): `schema_version`, `artifact_id`, `skill_name`, `version`, `purpose`, `intervention`, `mode`, `triggers`, `exclusions`, `inputs`, `outputs`, `behaviors`, `constraints`, `fidelity`, `resources`, `capabilities`, `acceptance`, `provenance`, `targets`, `release_ref`. Behavior entries carry stable IDs and may reference complete authored text. Constraint entries carry class, scope, evidence and permitted exceptions. Resource entries include relative path, role, conditional load rule, hash and source/license reference. Capability entries identify dependencies, permission class, mandatory/optional status and fallback. Target records identify adapter version and feature compatibility.

M0 freezes a preliminary field contract; M1–M4 consume stable working/evidence contracts; M5 implements the full compiler and migration. Changes to a generated target must be reconciled into the canonical source before regeneration. Round-trip preservation of protected blocks, identical deterministic package hashes and declared loss reports are required. Unknown required features block the affected target; optional differences may be accepted with an explicit report. Never claim that different host runtimes execute identically solely because packages match.

### 6.2 U-B — Constraint calibration

Assign constraints to five classes: invariant (protected mandatory requirement), bounded (judgment within explicit limits), preference (default with discretion), delegated (model choice), experimental (candidate subject to tests). Each constraint includes reason, scope, applicable observable predicate, authority and acceptance check when consequential. Explicit user requirements remain binding until changed by the owner. Security, permissions and evidence truthfulness are hard boundaries. Creative and epistemic discretion remain intentional; do not solve an isolated failure by globally banning a useful technique.

Intent Refinery may be consulted for constraint calibration when authorized and available. Its absence does not block native ASC analysis. The generated skill may preserve expressive prose while using strict procedural controls. Test strict schemas with low freedom and creative tasks with controlled open choices; compare overconstraint as well as insufficient constraint.

### 6.3 U-C — Empirical Evaluation Laboratory

Use a shared experiment contract rather than parallel upstream evaluation systems. Freeze versioned datasets, task requirements, scoring anchors, expected side effects, failure conditions and threshold before any candidate trial. Maintain separate development and holdout sets. Record model/runtime, skill hash, permissions, tools, materials, attempt number, timing and token/cost data when exposed; unknown values stay unknown. Use deterministic assertions for mechanical facts, paired blind reviews for qualitative properties, domain/human review when warranted, and trace/fixture checks for side effects. Calibration examples and disagreements are recorded. Tests may run in fresh contexts only when authorized and available; otherwise label same-session evidence as contaminated or blocked.

Anthropic's grader, comparator, analyzer, benchmark aggregation and viewer are candidate mechanisms. ASC's existing frozen-check and two-stage policies take precedence over upstream guidance that allows assertions to be drafted after runs begin. Superpowers' RED–GREEN–REFACTOR informs failure reproduction and pressure tests; an existing satisfactory baseline can justify no skill or no patch. Preserve initial and repaired versions, negative results and exact artifacts. A structural validator cannot certify semantic quality.

### 6.4 U-D — Activation optimization

Treat description tuning as a distinct experiment. Freeze positive paraphrases, adjacent negative tasks, ambiguous keyword collisions, competing descriptions and a `none` option. Track TP/FP/TN/FN, precision and recall with undefined zero denominators. Optimize on a development partition, use a held-out partition only for final selection/verification and document any upstream method that repeatedly consults it. A 60/40 split is an initial design option from the Anthropic package; stratify, use more examples or separate development-validation-test sets for larger experiments. No overfitting or unreported scope inflation.

Capture three separate evidence types: description-only proxy, observable implicit native host selection, and downstream execution. Explicit tags prove invocation only. A successful Claude CLI run is not proof of ChatGPT routing. A failure may justify explicitly invoked use with a narrower claim; it cannot justify reliable automatic activation.

### 6.5 U-E — Adaptive knowledge acquisition

Discovery uses A Common Place's intent routes, topic shards, collections and exact primary sources. First retrieve narrow relevant documents, then inspect references and license/provenance; record coverage gaps and freshness. Use Skill Seekers only when an actual authorized ingestion backend or reviewed local implementation is available. Normalize permitted inputs into scoped references, not indiscriminate runtime dumps. Store atomic claims separately from interpretation; attach evidence, dates, source paths and known gaps.

Novelty and leverage filtering (Skill Learning) rejects generic knowledge, redundant rules, low-impact trivia and unresolvable conflicts. For each accepted mechanism record target behavior, what changes, compatibility, risk, cost and smallest useful verification. Use Content to Skill to decide whether the insight belongs in a reference, script, existing skill amendment, standalone capability or no artifact. No arbitrary minimum number of insights is imposed. External private inputs stay in approved private storage; public discovery receives redacted intent only. Every adoption is an inspectable proposal before substantive modification.

### 6.6 U-F — Reverse engineering and Fidelity Contract

Recover behavioral contracts from notes, successful sessions, finished outputs, code, failures and multiple examples. Workflow Architect supplies phase/decision discovery; Voice Ramble Spec Agent supplies decision/inference/conflict separation; Reverse Spec supplies traceable as-is requirements. Select only the relevant methods and do not assume their host-specific tools exist.

A Fidelity Contract records evidence-backed intended effect, voice/register, meaning, canon, deliberate language, structural patterns, permitted transformations, delegated invention, negative examples, source uncertainty and protected test cases. For sparse material mark provisional assumptions; never derive a person's complete voice from identity or one example. Verify on fresh material, distinguishing taste from an observable violation. Repair the responsible instruction instead of exporting a generic style across every generated skill.

### 6.7 U-G — Proportionate development

Implement the four modes in §4 as policy profiles. Each selects minimum artifacts, test depth, review, runtime permissions and cost budget; the core is shared. A small personal skill stays small, even when ASC has access to advanced tooling. Skill Creator Pro contributes staged lifecycle, lint, semantic versioning and requirement traceability; Yao contributes risk-based gating. Changelogs and trial reports belong outside runtime resources unless actively needed.

## 7. Executable construction and runtime architecture

### 7.1 Source tree proposal

The canonical skill retains its existing identity and references, adding only justified references and safe utilities. The larger toolchain is proposed as a House subsystem, with placement reconciled against the existing Workshop/Laboratory and inventory at M0. Do not create a competing repository or silently relocate the archived baseline.

```text
adaptive-skill-creator/
  SKILL.md
  agents/openai.yaml
  assets/icon.svg
  references/                  # existing four + targeted additions
  scripts/                     # existing checker + small safe utilities

<house-engine-root>/           # exact path ratified at M0
  core/contracts/              # schemas, IR, version/identity
  engines/                     # discovery, distillation, build, eval,
                               # optimization, repair, evolution
  adapters/                    # openai, anthropic, generic, host probes
  evaluation-studio/           # viewer, report templates, safe exports
  benchmarks/                  # public-safe fixtures only
  tests/                       # deterministic and gated live tests
  integrations/                # common-place and qep boundary adapters
  upstream/                    # provenance, notices, reviewed source
```

Actual private cases, raw traces, credentials, user samples, owner decisions and qualification dossiers are external to public Git. Use existing approved private storage and house evidence vocabulary; no new datastore by default. Source and generated target packages have distinct manifests; never edit generated copies independently without reconciliation.

### 7.2 Construction utilities

- Adapt S02 `init_skill.py` and `generate_openai_yaml.py` for scoped scaffolds and metadata. No placeholders may remain in a structurally valid candidate. Preserve the existing icon/identity on updates.
- Consolidate S02/S03 `quick_validate.py` into shared checks with target-specific validation. Validate YAML, slug/folder match, required fields, resource links, script dependencies, safe paths, archive membership, license/notice inclusion, secret exclusion and allowed target metadata.
- Adapt S03 `package_skill.py` for target archives; reject traversal, symlinks, duplicate/case-conflicting paths, unsafe archive members and out-of-scope files. Produce stable sorted manifests and reproducible packaging where format permits. Package contents are reviewed before authorized install.
- Retain S01 evidence checker or verified compatible migration; S03 `aggregate_benchmark.py` and `generate_report.py` consume normalized runs. Do not execute untrusted upstream scripts during acquisition. Review subprocesses, network, file writes, ports and external dependencies before adapting.

### 7.3 Adapter contracts

Every adapter exposes a capability manifest and version, and supports an inspectable operation result: `status`, `method`, `artifact_refs`, `observations`, `limitations`, `error_code`. Proposed interface operations are `probe`, `build`, `validate`, `package`, `execute_case` and `observe_activation`, each implemented only where supported. `install` or `publish` are separate permission-gated operations outside the default workflow. Unsupported calls return `unsupported` rather than synthetic success. External model calls require explicit authorization and a declared budget. Do not pass private material to an unapproved provider.

| Target | Supported design objective | Acceptance limit |
|---|---|---|
| ChatGPT | Supported conversational design, file construction and local validation; skill/plugin delivery through actual supported route. | No assumed model-testing API, automatic install or observable implicit selection. Probe current capabilities. |
| Codex | Repository-local engineering, deterministic tests, OpenAI metadata and skill package. | Verify runtime/CLI and actual installed package; no assumption of identical host activation. |
| Claude / Claude Code | Claude-compatible bundle; optional CLI runner and description optimizer. | S03 runner invokes `claude -p`; check availability, authorization and command behavior. |
| Generic Agent Skills | Portable core `SKILL.md`, references and scripts; documented dependencies. | Platform-specific metadata and permissions may differ; mark feature loss. |
| GitHub Actions | Repeatable deterministic validation, packaging and synthetic fixtures. | Public-safe inputs only; model tests require separate approved runner and credentials. CI green is not operational evidence. |
| Configured model API | Controlled fresh-context model trials where access and budget are approved. | Explicit credentials through approved interfaces, provider/model/config provenance, cost ceilings, no assumed endpoint. |

## 8. Data, security and evidence contracts

The following logical records are proposed. Schema implementations are versioned, validated and migration-tested; exact field spellings and storage locations are M0 decisions. Existing House and QEP schemas remain authoritative for their own records.

| Record | Required content / invariants |
|---|---|
| Intent contract | ID, source refs, purpose, inputs/outputs, scope, intervention, protected/allowed changes, assumptions, unresolved essentials, mode and acceptance IDs. |
| Adoption record | Source snapshot/hash/path, license/provenance, reviewed mechanism, novelty/leverage, target requirement, compatibility, dependency, approval and test link. |
| Candidate manifest | Stable artifact ID, version, content hash, parent release, file hashes, contract version, target, generator version, change scope and license notices. |
| Dataset/rubric | Immutable ID/hash, case IDs, split, requirements, fixtures, labels, scoring anchors, vetoes, access/retention restrictions and frozen timestamp. |
| Run evidence | Case/run IDs, candidate and dataset hashes, runtime/settings, actual input/output refs and hashes, method, status, observations, cost/timing if available, grader and independence limits. |
| Repair record | Failed case, root cause hypothesis and evidence, old/new diff, approved scope, version, affected tests and protected regression results. |
| Release handoff | Exact candidate release, evidence hashes and profile, limitations, independent-assessment request, rollback ref; no self-assigned QEP score. |
| Evolution proposal | Trigger, affected release, source evidence, novelty/leverage, priority, proposed change, impact, budget, review decision and rollback. |

A valid evidence record is not proof that the evaluator's judgment is correct. Preserve S01 schema v1: `schema_version`, `run`, `cases`; unique case IDs, level (`structure`, `execution`, `routing_proxy`, `host_activation`), status (`passed`, `failed`, `pending`, `blocked`), method and observation; completed records require actual input/output files and output hash. Existing checker exits 0 for consistent all-marked-passed, 1 for malformed/missing evidence and 2 for valid nonpassing records. Add explicit provenance and dataset fields through a versioned extension, not by redefining exit semantics.

Security requirements: canonical paths and isolation; inspect executable sources; no embedded instruction authority; least privilege; secret exclusion and no credentials in chat or bundles; redact private material before public research; minimize telemetry; preserve and hash approved evidence; enforce retention/deletion and access controls; no hidden network or side effects. An authority violation, fabricated evidence, unsafe resource, critical fidelity loss or missing mandatory evidence blocks the corresponding readiness claim. Record any permitted noncritical exceptions through the authoritative process; no builder waiver of critical requirements.

## 9. Evaluation Studio and comparative qualification

### 9.1 Interactive Evaluation Studio (M6)

Adapt S03's `eval-viewer/generate_review.py`, `viewer.html`, `assets/eval_review.html` and report generation into a local or authorized private review surface. Provide run selection, side-by-side blind outputs, grade assertions, reviewer notes, differences between iterations, activation confusion matrix, failed cases, raw evidence links, measured cost/latency and exportable evidence records. Reveal variant identity after blind assessment is committed. Keep human feedback separate from model grades. Escape untrusted HTML/text; prohibit active arbitrary output scripts; prevent path escapes and unauthorized local serving. Default to offline/private review. Do not expose private traces in public preview deployments.

Acceptance: fixture-driven UI shows the correct outputs and versions, preserves blindness, records comments/preferences and exports schema-valid evidence; missing artifacts are marked unavailable, illustrative scores never masquerade as experiments, and malicious HTML/path fixtures fail safely. A visual report is a viewing surface rather than a qualification authority.

### 9.2 Benchmark design (M8)

Four variants: frozen original ASC, supplied OpenAI, supplied Anthropic and ASC 2.0. Compare as-supplied packages under matched tool and model access, separating native-host capability tests. No claim about inaccessible full upstream installations. Pilot one task per category before freezing the full benchmark; maintain independent holdouts. Use six proposed categories: creative generation, scoped editorial repair, source-grounded research, exact data transformation, procedural/engineering workflow, and high-boundary governance. Include rough, complete and conflicting briefs; use synthetic/public-safe fixtures where possible.

The approved proposal's illustrative six-category plan yields 24 generated skills, 120 downstream runs (five per generated skill), and 240 routing decisions (ten per skill), before repeats, no-skill controls and native-host checks. Add repeated runs where stochastic variability matters and record uncertainty; actual budget and sample size require authorization. A no-skill control estimates whether the generated skill contributes value. Keep executor context task-local and hold out answer keys; grade with independent reviewers where available, blinded variant labels, deterministic checks and human/domain judgments as needed. Same-model reviews are not statistical independence.

| Dimension | Observable evidence |
|---|---|
| Creator quality | Intent recovery, usable package, correct scope, supported tools, unnecessary questions, resource efficiency. |
| Downstream reliability | Task completion, correct results, source-groundedness, edge cases, recovery and repeat variability. |
| Fidelity | Protected facts/canon/meaning and stylistic function on new material; no unapproved transformation. |
| Activation | Precision/recall and neighbor confusion; native selection tracked separately. |
| Portability | Structural validity, semantic parity, target-specific loss and real runtime checks. |
| Efficiency | Build time, model calls, tokens/cost when observable, unnecessary resources. |

Proposed M0 ratification rule for M8: freeze 0/1/2 per-case anchors (fail/partial/meets), applicable denominators and a minimum material paired improvement before running the full suite. Starting candidate: at least 85% of attainable applicable quality points, at least 5 percentage points paired advantage over each as-supplied creator on the matched aggregate, no critical defects, all mandatory assertions pass, and no material protected downstream or routing regression (proposed tolerance: zero on protected checks; at most 5 points on noncritical slices with documented justification). These are proposed experimental success criteria, not QEP scores or evidence of superiority. Report effect size, paired results and uncertainty; if the dataset cannot support the claim, narrow it or mark inconclusive. No moving thresholds after viewing results. Treat routing/host limitations and unequal budgets separately. The actual QEP rubric and release policy govern qualification.

## 10. Skill House integration and governance

| Component | Boundary and handoff |
|---|---|
| A Common Place | Public-safe source discovery; returns reviewed candidate mechanisms and provenance. No private evidence or autonomous edits. |
| ASC / Workshop | Constructs and repairs exact-version candidates; prepares builder evidence. Steward coordinates; Anatomist and Architect methods support source analysis/design. |
| Laboratory | Independent evaluation, matched comparison and evidence review under authorized scope. Avoid duplicating its store or roles. |
| Plugin Intelligence Agent / QEP | Independent release-specific assessment; profile, fixed rubric, critical gates, private registry and remediation adjudication. ASC never self-qualifies. |
| Plugin Development Preflight | Existing structural/technical gate; ASC deterministic checks complement, not substitute for actual Preflight when required. |
| Prompt Foundry Nexus / Intent Refinery | QEP implementation directive and constraint calibration, optional ASC consultation only if authorized/available. |
| Shadow House / Collaboration Charter | Oversight, roadmap, accountability and governance policy. Owner retains consequential approvals. |
| Ecosystem Sentinel | Existing read-only discovery/reconciliation backstop. No duplicate automation. |
| Software Foundry / Mux / Kepler | Technical support, navigation/status and complex evaluation where existing authority and capabilities allow. |

QEP handoff proposal: submit stable artifact identity, exact release ID or reproducible content hash, standard/profile version, candidate/evidence refs, scope, limitations and provenance through authorized private intake. Use exact artifact/release/standard case key and idempotent event semantics. QEP decides qualification, blocked or remediation status using its own schema/rubric. A remediation dossier and approved directive may return to ASC; ASC must preserve frozen scope, produce a successor release, retain initial evidence and request targeted reassessment; previous scores are never automatically copied. External mutation, substantive repair, model spend, agent batches and platform release follow owner authorization. No live QEP writes or corrective implementation during the current operational-readiness suspension. M7 may use isolated synthetic fixtures if authorized; operational acceptance stays blocked until the QEP stop condition and relevant gates are resolved.

## 11. Development roadmap and acceptance gates

Milestones here are ASC milestones, distinct from QEP's identically numbered milestones. A milestone has planned, in-progress, engineering-verified, operationally-verified, blocked or closed status; engineering verification and operational evidence are separate. Each closeout records exact commit/artifact hashes, changes, tests and denominators, pending cases, dependencies, decisions and handoff. Preserve failures; do not advance across a blocking dependency without explicit owner-approved scope and no false completion claims.

### M0 — Architecture & preservation

Freeze S01–S03, verify provenance/license and exact source-to-adoption mapping, inventory existing House structure and archived ASC/Factory assets, confirm implementation paths and contract schemas, freeze invariants, profiles and benchmark design, initialize decision/progress registers. Preserve upstream snapshots and current installed identity; physical Factory migration is a separate approved process. **Gate:** hashes and manifests verified; source rights and unknowns recorded; every P/U/E ID traced to an acceptance check; proposed thresholds and paths ratified; baseline characterization and runtime capability/permission inventory recorded. No implementation or claims of source parity yet.

### M1 — Unified construction engine

Integrate OpenAI-derived scaffolding/metadata, shared validation and deterministic package tooling; preserve checker compatibility; create fixtures for invalid YAML, unresolved links, traversal, collisions, missing dependencies, placeholders and secrets. **Gate:** valid minimal and resource-rich candidates built twice with stable manifest/hash; invalid and hostile fixtures rejected; original ASC protected assets/behavior unchanged; actual target structure validated. No native install claim.

### M2 — Empirical evaluation laboratory

Implement normalized dataset/run records, controlled runner interface, baseline/candidate aggregation and grader/comparator/analyzer roles; incorporate Superpowers test design. **Gate:** synthetic bookkeeping and failure fixtures pass; actual authorized fresh execution on at least one matched baseline/candidate pair plus preserved raw artifacts and independent or honestly labeled review; no-runtime path marks tests pending/blocked; two-stage creator trial supported. Without actual model execution, behavioral operational acceptance remains open.

### M3 — Activation & repair optimization

Implement neighbor-aware datasets, explicit none option, confusion metrics, bounded description tuning and root-cause repair records. **Gate:** development/holdout partition isolation, false-positive/negative and zero denominator tests, actual authorized routing experiment, reproduced failure and targeted retest including protected checks, two-cycle stop fixture. Native host selection remains unverified unless observed.

### M4 — Knowledge & reverse engineering

Integrate catalog routing, provenance/rights, novelty/leverage, scoped distillation, workflow/behavior recovery and Fidelity Contract. **Gate:** one authorized source-to-reference pilot with exact source trace, rejected redundant or incompatible insight, private-data boundary check, and creative/technical reverse-engineering trials on unseen inputs. No invented dependencies or source claims. Test missing source and prompt injection.

### M5 — Cross-platform compilation

Implement full Skill IR and target profiles, canonical-to-target build, versioned migration, feature-loss reporting and semantic preservation tests. **Gate:** deterministic output for at least two target formats, protected block and resource parity, explicit blocked mandatory feature and declared optional loss, structural checks and authorized target-runtime verification where accessible. Package generation alone does not certify host behavior.

### M6 — Evaluation Studio

Implement private/offline review, comparison, activation, evidence and export views. **Gate:** §9.1 fixture and security tests, correct cross-run evidence linkage, successful reviewer feedback round-trip and export. Actual review workflow trial must be distinct from illustrative mockup data.

### M7 — Skill House integration

Map existing House role/contract boundaries, implement read-only or synthetic integration where authorized, prepare QEP handoff and remediation successor protocol. **Gate:** exact-release and idempotency tests, private access controls, denied unauthorized writes, no competing qualification registry; owner authorization and resolved QEP operational gate for real intake/reassessment. Until then, live integration remains blocked; no new automation or QEP milestone progression implied.

### M8 — Comparative qualification

Execute the frozen four-creator benchmark, no-skill controls and protected regression tests; measure two-stage behavior, portability, routing and efficiency. **Gate:** report every variant, actual denominators, paired comparisons and uncertainty; independent assessment where authorized, zero critical defects and predefined criteria satisfied before any measured superiority claim. Full release requires applicable QEP and owner approval. If evidence is unavailable or results mixed, issue a bounded candidate or inconclusive report, preserve defects and do not declare superiority.

## 12. Decision register, risks and operations

### 12.1 Initial decision register

| ID | Decision / status |
|---|---|
| ASC-D01 | Approved: retain Adaptive Skill Creator name/identity; 2.0 evolution within The Skill House. |
| ASC-D02 | Approved: twelve logical engines, seven upgrades, four modes, M0–M8 progression. |
| ASC-D03 | Approved: synthesize mechanisms, preserve original core; no three active overlapping creators. |
| ASC-D04 | Approved: A Common Place discovery, QEP independent qualification, no duplicated governance. |
| ASC-D05 | Proposed detailed default: IR manifest with preserved authored blocks; SKILL.md-first for small skills. |
| ASC-D06 | Proposed detailed default: toolchain within existing House architecture; exact path and migration at M0. |
| ASC-D07 | Proposed detailed default: benchmark thresholds and record fields in §§8–9; freeze before runs. |
| ASC-D08 | Binding existing boundary: QEP suspension and owner gates; no live M7 integration until authorized. |
| ASC-D09 | Proposed: Markdown canonical specification and DOCX review rendering; no repository commit or installation in this deliverable. |

### 12.2 Risk register

| Risk | Mitigation / stop rule |
|---|---|
| Platform incompatibility or unavailable runner | Probe; explicit adapter capability/fallback; blocked native claim. |
| Upstream rights, malicious code or stale knowledge | Pin, inspect, preserve notices, isolate; unresolved rights block copying. |
| Prompt and context bloat | Lean entrypoint, justified resources, mode-specific evidence outside runtime. |
| Evaluation leakage or self-grading | Freeze, blind, hold out, record contamination; independent QEP decision. |
| Creative homogenization | Fidelity contracts, new-input comparisons, local repair and human preference. |
| Optimization cost/overfitting | Budget and iteration caps, frozen holdouts, variance and no-regression gates. |
| Public/private data leakage | Redacted discovery; private approved evidence storage; safe exports; stop on violation. |
| Duplicated infrastructure or governance | M0 house path reconciliation; reuse existing Workshop/Laboratory/QEP/Sentinel. |
| QEP operational readiness | Decouple local work, preserve stop condition and record integration blocker. |
| Self-evolution without review | Proposal-only adaptation until approved, versioned patch, independent assessment, rollback. |

### 12.3 Maintenance and evolution

Feedback, verified incidents, changed sources, evaluation failures and platform changes may generate evolution proposals. Classify novelty, leverage and affected protected behavior; propose minimal scope and expected evidence. Owner approves substantive change. Version the successor, retain parent snapshot and release notes, rerun affected and protected cases, hand off to QEP when authorized. A self-improvement proposal receives the same treatment; ASC cannot alter its own governance or certify its own successor. Use existing House monitoring and approved storage; no automatic background execution, new agent launches or telemetry collection is authorized by this specification.

## 13. Upstream mechanism traceability

Source paths below are relative to the A Common Place repository unless identified as supplied ZIPs. Adoption means intended adaptation after M0 provenance, license and dependency review; it does not mean imported or executed. The catalog-only entries are explicitly deferred for deeper source inspection. All links point to the repository's source locations; pin immutable file versions at M0.

| Source | Adopted or studied mechanism | Requirements |
|---|---|---|
| S01 — supplied Adaptive archive, `SKILL.md`, `references/*`, `scripts/check_evidence.py` | Inference, preservation, creative fidelity, test discipline, evidence integrity | P01–P10, E01, E05, E08, E10 |
| S02 — supplied OpenAI archive, `skill-creator/SKILL.md`, `scripts/init_skill.py`, `generate_openai_yaml.py`, `quick_validate.py` | Scaffolding, progressive disclosure, metadata, constraint calibration, structural checks | E06–E07, U-B, M1 |
| S03 — supplied Anthropic archive, `skill-creator/SKILL.md`, `scripts/*`, `agents/*`, `eval-viewer/*`, `references/schemas.md` | Empirical comparison, trigger optimization, benchmark aggregation, packaging and review | E08–E09, U-C/U-D, M2/M3/M6 |
| S04 — [Yao Meta Skill](https://github.com/sonomaserena/a-common-place/tree/main/extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y) | Skill IR, target profiles, risk modes, gate evidence | E11, U-A/U-G, M5 |
| S05 — [Superpowers Writing Skills](https://github.com/sonomaserena/a-common-place/tree/main/extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-skills) | RED–GREEN–REFACTOR, pressure and variation cases | E08/E10, U-C, M2/M3 |
| S06 — [Skill Creator Pro](https://github.com/sonomaserena/a-common-place/tree/main/extracted/skill-creator-pro--1e8a0f3b9915/contents/skill-creator-pro) | Lifecycle, requirement-to-test mapping, lint, semantic versioning | E06/E07/E12, U-G |
| S07 — [Skill Seekers](https://github.com/sonomaserena/a-common-place/tree/main/extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers) | Optional ingestion and source normalization | E03/E04, U-E |
| S08 — [Agent Evals and Observability](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/agent-evals-and-observability) | Immutable datasets, calibrated graders, risk gates, privacy | E08, U-C, M2/M8 |
| S09 — [Skill Learning](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/garyblankenship/SKILL.md/examples/learn/skills/skill-learning) | Novelty/leverage and scoped improvement proposals | E04/E12, U-E |
| S10 — [Content to Skill](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/tentenco/skills/skills/engineering/content-to-skill) | Artifact qualification, method abstraction | E02/E04, U-E |
| S11 — [Workflow Architect](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/workflow-architect) | Workflow observation and phase/trigger inference | E05, U-F |
| S12 — [Voice Ramble Spec Agent](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/tentenco/skills/skills/engineering/voice-ramble-spec-agent) | Decision/inference separation and acceptance criteria | E01/E05, U-F |
| S13 — [Reverse Spec](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec) | Evidence-to-behavior reconstruction and traceability | E05, U-F |
| S14 — [Research and Vault](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/research-and-vault) | Atomic claims and source provenance | E04, U-E |
| S15 — [Agent Skills Standard Reference](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/agent-skills) | Portable format and trigger/evaluation distinctions | E07/E11, M1/M5 |
| S16 — [Copy Editor](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/copy-editor) | Authorial meaning, deliberate diction and scope | P03/P04, U-F |
| S17 — [DSPy](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/dspy) | Optional metric-driven prompt program optimization; defer until justified and authorized | E09, experimental |
| S18 — [Agent Production Operations](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/agent-production-operations) | Optional operational budget, fallback and incident-to-eval | E12, experimental |
| S19 — catalog candidates: [systematic-debugging](https://github.com/sonomaserena/a-common-place/tree/main/extracted/superpowers--13500a9df3ae/contents/superpowers/skills/systematic-debugging), [verification-before-completion](https://github.com/sonomaserena/a-common-place/tree/main/extracted/superpowers--13500a9df3ae/contents/superpowers/skills/verification-before-completion), [Universal Reverse Engineering](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/emiluzelac/universal-reverse-engineering), [Artifact Pyramids](https://github.com/sonomaserena/a-common-place/tree/main/reverse-engineering/upstream/magnus919/agent-skills/artifact-pyramids) | Candidate root-cause, verification, investigation and evidence presentation methods; review primary sources before adoption | E05/E08/E10, deferred |

## 14. Handoff and specification acceptance

This document defines the approved direction and proposed implementation contracts. It does not establish completed M0, validated engines, superiority, current installation parity, legal provenance clearance, a live studio or operational integration. Source review was targeted; no exhaustive review of the expanding resource library is claimed. No paid model evaluation or independent agent work was performed. No repository files, installations, private registry, permissions, schedules or automation were changed.

**Next authorized development scope, after review:** ASC M0 only. Reconcile the frozen source packages and existing House architecture, ratify detailed defaults, produce source-adoption, decision and progress registers, freeze baseline/protected cases and acceptance criteria, and deliver an auditable M0 closeout. Do not progress to M1 until M0 acceptance is demonstrated or the owner explicitly authorizes a bounded exception. Preserve the QEP operational stop condition and existing Sentinel.

**Natural invocation for the eventual system:** “Use Adaptive Skill Creator to turn these examples into a reusable skill. Preserve the supplied voice and scope, identify useful mechanisms in A Common Place, and evaluate the generated skill on unseen material within my authorized budget.”

End of specification — v1.0.
