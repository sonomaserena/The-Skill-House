# Skill House Master Plan v1.1 (SH-MP-001)

> Markdown conversion of [the original Word document](sources/Skill_House_Master_Plan_v1.1.docx) (sha256 `9abab9ce637bc94624ca8c3e0ec48ae9acadb3db32445c57ba6f004982d6984b`), dated December 12, 2026. It is the founding proposal, kept as written. Where the house departs from it, [decisions.md](decisions.md) says so and why; [recommendations.md](recommendations.md) gives the review.

## 01 / Executive charter

Skill House is proposed as a private, platform-neutral GitHub repository for acquiring, preserving, developing, evaluating and distributing reusable AI expertise. It will serve ChatGPT, Claude Code, Codex and compatible custom agents through canonical skill packages and explicit platform adapters.

## Why build it?

| Objective | Practical value |
| --------------- | ------------------------------------------------------------------------------------- |
| Preserve      | Keep one authoritative, versioned source for each skill.                            |
| Discover      | Find capability gaps and useful external methods.                                   |
| Develop       | Convert research, workflows and reverse-engineered principles into reusable skills. |
| Evaluate      | Measure whether a candidate improves task performance.                              |
| Distribute    | Prepare compatible, pinned releases for authorized consumers.                       |

## Operating principles

- Owner-controlled; private by default; portable formats; minimal paid
  infrastructure.

- Evidence before release; explicit permissions; reproducible changes;
  provenance and licensing recorded.

- Start with a small functioning repository. Expand only when the
  preceding phase has passed its acceptance criteria.

Status: proposed design for cross-platform implementation. No repository, agents, integrations or scheduled workflows have been created by this document.

## System architecture

The repository is the shared source of truth. Its Workshop develops skills, its Laboratory evaluates them, and its distribution layer exports approved releases. The registry connects these components.

| Path | Purpose |
| -------------------------- | --------------------------------------------------------------------------------------- |
| skills/\<slug\>/SKILL.md | Canonical Agent Skills package; optional references/, scripts/ and assets/.           |
| registry/                | Machine-readable inventory, capability taxonomy and consumer/version mappings.        |
| workshop/                | Research dossiers, experiments, capability-mining reports and candidate proposals.    |
| evaluations/             | Fixtures, rubrics, baseline comparisons, results and regression tests.                |
| agents/                  | Portable role specifications and delegation contracts.                                |
| .claude/agents/          | Claude Code project subagent definitions generated or maintained from portable roles. |
| adapters/                | Platform-specific mappings and export logic; no divergent canonical copies.           |
| distribution/            | Package manifests, checksums, release instructions and compatibility reports.         |
| docs/                    | Master plan, architecture, governance, decisions and HANDOFF.md.                      |
| .github/workflows/       | Validation, packaging and later authorized scheduled jobs.                            |

## Cross-platform design

Use Agent Skills-compatible frontmatter (name and description) and Markdown instructions. Add registry metadata outside the portable skill body when appropriate. Claude Code requires a supported loading location, such as .claude/skills/; generate or synchronize that view explicitly. ChatGPT and Codex adapters must be validated independently; a GitHub file does not install a skill automatically.

Root files: README.md, AGENTS.md, CLAUDE.md (explicitly references shared rules), LICENSE or per-asset licensing policy, CONTRIBUTING.md and CHANGELOG.md. Use one canonical instruction set and avoid duplicating policy across platform files.

## Agent organization

Eight roles define the proposed institution. Begin with four specialists and have the main session act as Steward; add dedicated coordination and remaining specialists only after the first end-to-end pilot.

| Role / rollout | Responsibility and output |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| Skill Steward / lead         | Prioritize, delegate, resolve conflicts and maintain phase gates; produces work orders and decision records.                 |
| Skill Librarian / founding   | Inventory, classify, track dependencies and versions; produces registry changes and gap reports.                             |
| Skill Anatomist / founding   | Reverse engineer authorized assets, distinguish evidence from hypotheses, abstract mechanisms; produces capability dossiers. |
| Skill Architect / founding   | Create, adapt and compose skill candidates; produces packages and design rationale.                                          |
| Skill Evaluator / founding   | Run baseline comparisons and regression tests; produces reproducible evidence and pass/fail recommendation.                  |
| Skill Scout / expansion      | Discover external skills, methods and research; produces source-qualified leads.                                             |
| Skill Auditor / expansion    | Review provenance, licenses, security, contradictions and portability; produces audit findings.                              |
| Skill Integrator / expansion | Prepare versioned adapters and consumer updates; produces compatibility and deployment reports.                              |

## Role boundaries

Each agent receives a task, permitted sources, tools, output location and acceptance criteria. Scout and Anatomist treat external content as data; Architect writes candidates; Evaluator independently assesses them. The lead owns merging and approvals. Until dedicated Auditor and Integrator exist, the lead performs those checks explicitly.

Subagents are invoked during an authorized session and consume that runtime’s resources. They do not become always-on simply by being stored in GitHub. Portable role specs support other runtimes without assuming identical tool permissions or orchestration features.

## Capability mining & quality gates

## Capability Mining Protocol (CMP)

The Anatomist studies authorized repositories, skill packages, agents, scholarly sources and documented workflows. The aim is to identify transferable mechanisms and convert them into independently testable capability proposals.

| Step | Required output |
| ----------------- | ------------------------------------------------------------------------------- |
| 1. Intake      | Source locator and revision; authorization, license and scope.                |
| 2. Decompose   | Inventory functions, inputs, outputs, dependencies and nested mechanisms.     |
| 3. Verify      | Evidence for each mechanism; label observed, inferred or unknown.             |
| 4. Abstract    | Platform-neutral principles, constraints and reusable methods.                |
| 5. Compare     | Existing registry matches, gaps, duplication and potential composition.       |
| 6. Propose     | Candidate skills with use cases, provenance and proposed tests.               |
| 7. Reconstruct | Architect builds permitted candidates; Evaluator tests; Auditor/lead reviews. |

## Evaluation and release policy

Lifecycle: discovered → assessed → candidate → evaluated → approved → released → deprecated. Keep failed and inconclusive results in the evaluation history; do not label an untested skill as validated.

For each candidate, freeze a baseline, task set, rubric, model/configuration and test conditions. Compare baseline and skill-enabled outputs on representative tasks and edge cases; measure task quality, instruction adherence, regression risk and resource use. Repeat where feasible; log sample size, costs and uncertainty. Define pass thresholds before running tests; reject regressions in critical requirements.

Static checks cover metadata, required files, links, dependencies, licensing, unsafe scripts and reproducible packaging. Never execute untrusted imported code during discovery; sandbox any later approved execution. Do not bypass access controls or reconstruct proprietary internals from unsupported guesses.

## Implementation roadmap

The milestones below are proposed gates, not claims of completed work. Each phase should end with a concise evidence-backed handoff before the next begins.

| Phase | Deliverables | Exit criteria |
| ------------------ | ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- |
| 1. Foundation   | Private repo, shared instructions, folder scaffold, registry schema, initial validation. | Repo passes structural checks; canonical paths documented.                  |
| 2. Collection   | Inventory accessible existing skills; provenance and version records; gap report.        | Pilot inventory reconciles with sources; unclear licenses quarantined.      |
| 3. Workshop     | Four founding agents, CMP, candidate template, development workflow.                     | One authorized source decomposed into a traceable skill candidate.          |
| 4. Laboratory   | Baseline fixtures, rubrics, static tests, comparative evaluation.                        | Pilot result reproducible or explicitly limited; release decision recorded. |
| 5. Distribution | Versioned package, consumer map, Claude adapter and one other feasible target.           | Install/use/rollback verified for each tested platform.                     |
| 6. Autonomy     | Scheduled registry checks and, if authorized, AI-assisted discovery and evaluation.      | Permissions, budget ceiling, logs, failure handling and stop switch tested. |

## First pilot

Use a naming-related capability, such as phonesthetics or linguistic signature extraction, as the first candidate. Select an owned or appropriately licensed source. Test candidate quality on a small set of fictional naming briefs against a no-skill baseline. Record originality, fit, linguistic consistency and adherence to constraints; treat subjective scoring as such.

## Cost and security defaults

Prefer local scripts and ordinary CI within available quotas. Model-driven evaluation and unattended research require a configured runtime, credentials and owner-approved budget. Keep secrets out of Git; use scoped credentials, read-only discovery, protected release operations and explicit approval for external plugin changes or paid execution.

## Cross-platform handoff protocol

GitHub should hold the authoritative plan and state once created. ChatGPT and Claude can alternate implementation and review without relying on either chat’s memory.

## Required handoff record: docs/HANDOFF.md

- Current phase, last verified commit/branch, active work item and
  acceptance criteria.

- Changes made, files touched, test commands and evidence, including
  failed or skipped checks.

- Decisions and rationale, unresolved blockers, permissions and budget
  constraints.

- Exact next action, outstanding approvals, and rollback instructions if
  applicable.

## Initial instruction for Claude Code or Codex

Use this master plan as the proposed implementation specification for Skill House. Inspect the authorized repository first; if it does not exist, report that and create it only if repository creation is authorized. Implement Phase 1 only. Establish the platform-neutral folder layout, shared operating instructions, registry schema, validation workflow and handoff ledger. Keep the repository private, use no paid services, and preserve existing files if present. Do not install or modify external plugins or enable scheduled AI jobs. Run available checks, report verified results and limitations, update the handoff ledger, and stop at the Phase 1 gate. Record proposed departures from the plan for review.

## Decisions to confirm before later phases

Repository owner/name and access; exact initial skill inventory; pilot source; supported platform adapters; release approval policy; runtime and budget for model evaluations. Proposed defaults: private repo named skill-house, semantic versioning, branch-based development, manually approved releases, no unattended AI spend.

## Technical references

Agent Skills specification — <https://agentskills.io/specification>

Claude Code subagents — <https://code.claude.com/docs/en/sub-agents>

Claude Code skills — <https://code.claude.com/docs/en/skills>

GitHub Actions workflow triggers — <https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows>

## External repository research register

Initial discovery shortlist: 32 candidate repositories for the Capability Mining Protocol. These are research targets, not approved dependencies or verified integrations. Study transferable mechanisms before deciding whether to adapt, reuse or independently implement them.

## 1 / Skill creation and infrastructure

| GitHub repository | Capability to investigate |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------- |
| [anthropics/skills](https://github.com/anthropics/skills)             | Skill creation, packaging, benchmarking and trigger optimization. |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | Platform-neutral skill specifications and validation.             |
| [openai/skills](https://github.com/openai/skills)                     | Skill cataloguing and Codex integration.                          |
| [vercel-labs/skills](https://github.com/vercel-labs/skills)           | Cross-platform skill discovery and installation.                  |
| [obra/superpowers](https://github.com/obra/superpowers)               | Skill composition and coordinated development workflows.          |
| [sollexia/agent-skills](https://github.com/sollexia/agent-skills)     | External skill discovery and collection.                          |

## 2 / Autonomous skill improvement

| GitHub repository | Capability to investigate |
| ---------------------------------------------------------------------------- | ---------------------------------------------------- |
| [gepa-ai/gepa](https://github.com/gepa-ai/gepa)                     | Reflective optimization and iterative improvement. |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)             | Programmatic optimization of AI instructions.      |
| [zou-group/textgrad](https://github.com/zou-group/textgrad)         | Feedback-driven textual optimization.              |
| [microsoft/PromptWizard](https://github.com/microsoft/PromptWizard) | Automated prompt refinement.                       |
| [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua)       | Instruction and context compression.               |
| [MineDojo/Voyager](https://github.com/MineDojo/Voyager)             | Continual learning and reusable skill libraries.   |

Priority inspection: Anthropic Skills for skill engineering and GEPA for iterative optimization. Inspect the actual implementations and evaluation evidence before adopting their methods.

## External repository research register, continued (2)

## 3 / Reverse engineering and capability extraction

| GitHub repository | Capability to investigate |
| ------------------------------------------------------------------------------ | ------------------------------------------------ |
| [github/codeql](https://github.com/github/codeql)                     | Structural and semantic code analysis.         |
| [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter) | Recursive source-code decomposition.           |
| [joernio/joern](https://github.com/joernio/joern)                     | Code property graphs and relationships.        |
| [repomix/repomix](https://github.com/repomix/repomix)                 | Repository preparation for AI analysis.        |
| [Aider-AI/aider](https://github.com/Aider-AI/aider)                   | Repository mapping and codebase understanding. |

## 4 / Skill evaluation and quality assurance

| GitHub repository | Capability to investigate |
| ------------------------------------------------------------------------------------------------ | ----------------------------------------------- |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)                           | Comparative testing and regression detection. |
| [openai/evals](https://github.com/openai/evals)                                         | Reusable evaluation frameworks.               |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)           | Structured model and agent evaluations.       |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval)                       | LLM output evaluation.                        |
| [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | Standardized benchmarking.                    |

## Research ownership

The Skill Anatomist leads capability extraction; the Skill Architect turns suitable mechanisms into candidates; the Skill Evaluator tests them against predeclared criteria. The Steward coordinates source review and release decisions until the Scout and Auditor are available.

## External repository research register, continued (3)

## 5 / Multi-agent collaboration

| GitHub repository | Capability to investigate |
| -------------------------------------------------------------------------------------- | --------------------------------------------- |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)                       | Specialized agent teams.                    |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)           | Stateful workflows and conditional routing. |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)       | Role-based collaborative production.        |
| [camel-ai/camel](https://github.com/camel-ai/camel)                           | Multi-agent cooperation.                    |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Agent handoffs, guardrails and tracing.     |

## 6 / Institutional knowledge and memory

| GitHub repository | Capability to investigate |
| -------------------------------------------------------------------------- | ---------------------------------------- |
| [microsoft/graphrag](https://github.com/microsoft/graphrag)       | Knowledge relationships and synthesis. |
| [mem0ai/mem0](https://github.com/mem0ai/mem0)                     | Persistent agent memory.               |
| [getzep/graphiti](https://github.com/getzep/graphiti)             | Evolving temporal knowledge graphs.    |
| [run-llama/llama_index](https://github.com/run-llama/llama_index) | Knowledge indexing and retrieval.      |
| [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG)               | Graph-based knowledge retrieval.       |

## Verification status

Preliminary shortlist inherited from the repository discovery discussion. No repository in this register has been comprehensively audited. Repository ownership, current availability, licensing, maintenance, source revision and implementation details must be verified before adoption.

## Repository research priorities

## Initial Capability Mining Protocol queue

| GitHub repository | Capability to investigate |
| ------------------------------------------------------------------------------ | ---------------------------------- |
| [anthropics/skills](https://github.com/anthropics/skills)             | 01 / Skill engineering           |
| [gepa-ai/gepa](https://github.com/gepa-ai/gepa)                       | 02 / Skill evolution             |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 03 / Canonical standards         |
| [MineDojo/Voyager](https://github.com/MineDojo/Voyager)               | 04 / Continual skill acquisition |
| [stanfordnlp/dspy](https://github.com/stanfordnlp/dspy)               | 05 / Instruction optimization    |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)         | 06 / Evaluation                  |
| [obra/superpowers](https://github.com/obra/superpowers)               | 07 / Skill composition           |
| [vercel-labs/skills](https://github.com/vercel-labs/skills)           | 08 / Distribution                |
| [repomix/repomix](https://github.com/repomix/repomix)                 | 09 / Capability mining           |
| [microsoft/graphrag](https://github.com/microsoft/graphrag)           | 10 / Institutional knowledge     |

The order reflects preliminary architectural relevance, not measured repository quality or performance. Start with the first two candidates; the remaining queue may be reprioritized after source review.

## Research register requirements

Maintain the register under workshop/ and link it to the canonical registry. For each candidate, record source URL, pinned revision, license, access status, maintenance evidence, mechanisms observed, dependencies, evidence locations, risks, applicability, proposed tests and disposition. Use the Capability Mining Protocol described above; retain rejected and inconclusive findings.

Phase integration: establish the register in Phase 1; verify and classify sources in Phase 2; perform authorized capability mining in Phase 3; evaluate reconstructed candidates in Phase 4. Preserve the existing pilot, approval gates and cost constraints.
