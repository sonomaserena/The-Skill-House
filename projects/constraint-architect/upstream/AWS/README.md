# AWS Ops Skills for Agents

A collection of AI agent skills for AWS operations — environment discovery, health checking, log diagnosis, incident triage, and troubleshooting. Each skill is a self-contained module with workflows, shell scripts, and reference materials that turn an AI coding agent into an AWS operations specialist.

The collection also includes four cross-cutting skills that aren't AWS-specific: `api-to-agent-cli`, which helps you transform internal APIs (including AWS service wrappers and internal control-plane APIs) into agent-friendly CLIs; `animated-aws-arch`, which draws animated AWS architecture diagrams as self-contained SVGs that move inside a GitHub README; `finding-your-unknowns`, a method for surfacing the gaps between what you tell an agent and where the work actually happens — before, during, and after implementation; and `fact-check-loop`, which verifies a generated document against its source using fresh subagents, so the check isn't done by the agent that wrote it.

These skills follow the [Claude Code skill format](https://docs.anthropic.com/en/docs/claude-code/skills) and are compatible with any agent runtime that supports the SKILL.md convention.

## Skills

### Operations skills

| Skill | Purpose | How it works |
|-------|---------|--------------|
| **env-discovery** | Account-wide resource scanning | Tag-based Fleet Intelligence: discovers tag taxonomy, aggregates resource counts by service tag, checks alarm status. Does NOT enumerate individual resources. |
| **health-check** | Proactive health inspection & SLO tracking | Queries CloudWatch metrics directly — works even without alarms configured. |
| **log-diagnosis** | CloudWatch log search & error pattern matching | CloudWatch Insights via CLI with pre-built query templates for Lambda, EKS, ALB, RDS, API Gateway, and CloudTrail. Multi-service scope fans out to a parallel workflow (see [below](#log-diagnosis-multi-service-workflow)). |
| **incident-triage** | Alert triage (first 5 minutes) | Severity classification, blast radius scoping, and routing framework. |
| **aws-troubleshooting** | Universal AWS troubleshooting | Cross-service investigation framework with hallucination guardrails. Queries real-time documentation rather than embedding facts. |

### Design & methodology skills

| Skill | Purpose | How it works |
|-------|---------|--------------|
| **api-to-agent-cli** | Transform internal APIs into agent-friendly CLIs | 5-phase wizard (Inventory → Workflow Merge → Stub → SKILL.md → Audit) enforcing workflow-first design. Synthesizes Anthropic's "Writing effective tools for agents" guidance, Justin Poehnelt's Google Workspace CLI lessons, AXI benchmark data, and CWC 2026 Session #14. Includes a runnable Python+Typer reference example demonstrating all 10 principles end-to-end. |
| **animated-aws-arch** | Animated AWS architecture diagrams as SVG | You author a small JSON spec (nodes + edges + groups + journeys); a bundled Python generator computes a light-theme, left-to-right SVG with official AWS service icons, marching-ants connectors, and dots that ride real request journeys. One self-contained file that animates when embedded in a GitHub README. Ships 56 official AWS icons and a complete reference example. |
| **finding-your-unknowns** | Surface unknowns before a long agentic task goes wrong | A pre / during / post workflow for clarifying the gap between the "map" (what you tell the agent) and the "territory" (where the work runs). Four-quadrant framing, a copy-paste prompt library (blind-spot pass, brainstorm/prototype, interview, references, implementation plan; implementation-notes log; pitch + self-quiz), and templates. Faithful packaging of Thariq Shihipar's field guide "Finding your unknowns". |
| **fact-check-loop** | Verify a generated document against its source | Each round spawns a subagent in a **fresh context** to check every claim against the original source, classify findings (factual error / misleading omission / imprecise wording), and report. The main agent fixes, then a new subagent re-checks — up to 6 rounds until zero issues. Structurally prevents the agent that wrote the document from grading its own work. Runtime-agnostic: text extraction and source fetching use whatever tools your agent has. |

## Repository structure

```
sample-aws-ops-skills-for-agents/
├── env-discovery/
│   ├── SKILL.md                     # Skill definition and workflow
│   ├── scripts/discover-account.sh  # 3-phase scanner (tags → resources → alarms)
│   ├── references/service-checklist.md
│   └── assets/report-template.md
├── health-check/
│   ├── SKILL.md
│   ├── scripts/check-health.sh
│   ├── references/health-metrics.md
│   ├── references/slo-targets.yaml
│   └── assets/health-report-template.md
├── log-diagnosis/
│   ├── SKILL.md
│   ├── scripts/query-logs.sh
│   ├── references/query-templates.md
│   ├── references/error-patterns.yaml
│   ├── references/log-source-map.md
│   └── assets/
│       ├── diagnosis-template.md
│       └── multi-service-scan.workflow.js  # opt-in parallel fan-out for multi-service scope
├── incident-triage/
│   ├── SKILL.md
│   ├── references/severity-matrix.md
│   └── assets/incident-report-template.md
├── aws-troubleshooting/
│   ├── SKILL.md
│   └── references/
│       ├── hallucination-patterns.yaml
│       ├── investigation-framework.md
│       ├── mcp-query-patterns.md
│       └── stable-guardrails.md
├── api-to-agent-cli/                # Design skill: API → agent-friendly CLI
│   ├── SKILL.md                     # 5-phase prescriptive wizard
│   ├── references/                  # Principles, merge examples, audit rubric, etc.
│   │   ├── principles-checklist.md
│   │   ├── workflow-merge-examples.md
│   │   ├── antipatterns-quickref.md
│   │   ├── audit-rubric.md
│   │   ├── error-schema.md
│   │   └── cli-template-python.md
│   └── assets/
│       ├── inventory.template.md           # Phase 1 output
│       ├── commands.spec.template.md       # Phase 2 output (workflow-merged design)
│       ├── SKILL.template.md               # Phase 4 output (agent guide)
│       ├── audit-report.template.md        # Phase 5 output
│       └── example-hello-cli/              # Runnable Typer reference impl
├── animated-aws-arch/               # Design skill: animated AWS architecture SVGs
│   ├── SKILL.md                     # Spec schema, layout conventions, verify loop
│   ├── scripts/gen_arch.py          # JSON spec → self-contained animated SVG
│   ├── icons/                       # 56 official AWS service icons (inlined at render)
│   └── references/
│       └── example-chatops-agent.json   # Canonical worked example (all fields in use)
├── finding-your-unknowns/           # Methodology skill: surface unknowns pre/during/post
│   ├── SKILL.md                     # pre → during → post workflow
│   ├── references/
│   │   ├── four-quadrants.md        # unknowns model → which pattern to use
│   │   ├── prompt-library.md        # copy-paste prompts (verbatim + templates)
│   │   └── phase-playbook.md        # per-pattern rationale & when to use
│   └── assets/
│       ├── implementation-notes.template.md  # during-phase deviation log
│       └── handoff.template.md               # post-phase pitch / explainer
├── fact-check-loop/                 # Methodology skill: verify a document vs its source
│   ├── SKILL.md                     # loop protocol, classification, tooling matrix
│   └── references/
│       └── subagent-prompt.md       # per-round fact-checker prompt template
├── LICENSE                          # MIT-0
├── NOTICE
├── THIRD-PARTY-LICENSES
└── README.md
```

## Prerequisites

- An AI coding agent that supports the SKILL.md format (e.g., [Claude Code](https://docs.anthropic.com/en/docs/claude-code))

For the operations skills (`env-discovery`, `health-check`, `log-diagnosis`, `incident-triage`, `aws-troubleshooting`):

- [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) configured with credentials
- [jq](https://jqlang.github.io/jq/download/) 1.6+
- Bash 4+

The design and methodology skills need no AWS access. `fact-check-loop` additionally needs a runtime that can spawn subagents, plus a converter such as [`markitdown`](https://github.com/microsoft/markitdown) if you check `.pptx`/`.docx` files.

## Installation

Copy the skill directories into your agent's skill location. For Claude Code:

```bash
# Install a single skill
cp -r env-discovery/ /path/to/your-project/.claude/skills/env-discovery/

# Install all skills
cp -r env-discovery health-check log-diagnosis incident-triage aws-troubleshooting \
  /path/to/your-project/.claude/skills/
```

## Usage

Once installed, the agent automatically activates the appropriate skill based on your request:

```
> "What services are running in my account?"       → env-discovery
> "Is my payments-api healthy?"                     → health-check
> "What errors happened in the last hour?"          → log-diagnosis
> "An alarm fired, what do I do?"                   → incident-triage
> "My ECS task keeps failing"                       → aws-troubleshooting
> "Wrap our internal API as an agent-friendly CLI"  → api-to-agent-cli
> "Audit our existing CLI for agent-readiness"      → api-to-agent-cli
> "Draw an animated architecture diagram for this"  → animated-aws-arch
> "Starting a big refactor — what am I not seeing?" → finding-your-unknowns
> "This long task keeps coming back wrong"          → finding-your-unknowns
> "Fact-check this deck against the source paper"   → fact-check-loop
> "Check that report for hallucinations"            → fact-check-loop
```

### env-discovery example

The scanner runs three independent phases per region and produces structured output:

```bash
# Run directly (without agent)
./env-discovery/scripts/discover-account.sh <account-id> ap-northeast-1

# Output structure:
# environments/<account-id>/regions/<region>.json   ← source of truth
# environments/<account-id>/regions/<region>.md     ← human-readable
# environments/<account-id>/services/<service>.md   ← cross-region per-service view
# environments/<account-id>/account.md              ← cross-region index
```

### log-diagnosis multi-service workflow

For a single service, `log-diagnosis` runs **inline**: the agent locates the log groups, runs `query-logs.sh`, matches errors against `error-patterns.yaml`, and writes the report in one pass.

When the scope is **multiple services or the whole account**, the skill delegates the fan-out to a workflow script (`log-diagnosis/assets/multi-service-scan.workflow.js`) — a deterministic orchestration that diagnoses each service in its own isolated agent context, in parallel.

**Data flow:**

```
main agent (in skill)                      workflow script (fan-out engine)
─────────────────────                      ────────────────────────────────
Step 0  scope with the user
  • which services, time window
  • resolve log groups from
    environments/<acct>/account.yaml
        │
        │  args = { account_id, region, hours_back, skill_dir, services[] }
        ▼
   invoke workflow ──────────────────►   pipeline(services) — one lane per service:
                                           Stage 1  SCAN
                                             run query-logs.sh
                                             → match error-patterns.yaml
                                             → classify severity + time distribution
                                                 │  (unmatched errors only)
                                                 ▼
                                           Stage 2  ENRICH
                                             query aws-knowledge MCP for likely cause
                                             cite docs, or say "not found" (no guessing)
        ┌──────────────────────────────   returns { scope, services: [findings...] }
        ▼
   render report
     • assets/diagnosis-template.md
     • route DEGRADED → aws-troubleshooting
```

**Why a workflow instead of an inline loop:**

- **Reasoning, not just CLI calls.** Each service needs an agent to read logs, match patterns, and judge severity and time distribution — work that benefits from a clean, isolated context per service rather than one agent juggling every service's logs at once. (Pure CLI fan-out — run a command, aggregate JSON — is better left to a shell script; the workflow is reserved for the parts that need an LLM.)
- **Pipeline, not barrier.** Services flow through SCAN → ENRICH independently: one service can be enriching while another is still scanning. This overlaps CloudWatch Insights' slow (up to 15-minute) queries instead of waiting for every scan to finish first.
- **Enrich only the unknowns.** Errors that match a known pattern in `error-patterns.yaml` skip enrichment. Only unmatched errors go to the aws-knowledge MCP — and if the docs turn up nothing, the agent says so and marks low confidence rather than inventing a cause (the same anti-hallucination discipline as `aws-troubleshooting`).
- **Knowledge in prose, orchestration in code.** Query templates, error patterns, and report format stay editable Markdown/YAML; only the fan-out control flow lives in the workflow script. The script hard-codes no account numbers or paths — `account_id` and `skill_dir` are passed in at call time.

> The workflow is **opt-in**: the skill uses it only when the user asks for multi-service/global scope. Single-service requests stay on the fast inline path.

## Design principles

- **Read-only by default** — All operations are describe/list/get queries. No write operations unless explicitly confirmed.
- **Tag-based navigation** — Discovers environment structure through tag taxonomy rather than enumerating individual resources. Scales to large accounts.
- **No embedded facts** — The troubleshooting skill queries real-time documentation via MCP rather than embedding AWS service facts that become stale.
- **Traceable conclusions** — Every finding in a report must link back to the specific scan data that produced it. No conclusions from stale cache or memory.
- **Fan-out when it pays** — Multi-service log diagnosis delegates to an opt-in workflow that scans each service in an isolated agent context (parallel pipeline); single-service stays inline. Orchestration lives in code, while query templates, patterns, and report format stay in editable prose.

## Security

See [CONTRIBUTING](CONTRIBUTING.md#security-issue-notifications) for more information.

## License

This library is licensed under the MIT-0 License. See the [LICENSE](LICENSE) file.
