# The Inner Workshop — Runtime contract and integration state

## What is deployed, and what is not

There are two separate connected ChatGPT plugins:

- **The Fiction Workshop**: the author's central fiction partner, original literary-reading app, and installed skills including Inner Workshop and Cognitive Orchestration.
- **The Inner Workshop Runtime**: a separate Railway-hosted, Auth0-protected remote MCP service exposing `list_inner_workshop_agents`, `plan_inner_workshop`, and `run_inner_workshop`.

Connected host ChatGPT conversations have successfully called the runtime's **free** `list` and `plan` tools. The authenticated service is therefore reachable. **A paid live independent agent execution has not yet been verified.** The two app bindings remain separate: app-backed Plugin Creator updates may change skills but may not alter the Fiction Workshop's existing app binding. Adding this skill enables *opportunistic delegation when the runtime tools are exposed in the same conversation*, not an assured hard-wired single-app connection.

## In-session automatic delegation

The author has explicitly asked for The Fiction Workshop to decide when specialized agents would improve its work, without asking them to invoke the Inner Workshop by name. Follow `../../cognitive-orchestration/SKILL.md` for routing and billable-usage limits. The prompt from the author initiates the work; no autonomous background agents run when the author is away. Use genuine connected tools to make separately attributed model calls and clearly distinguish their results from single-model roleplay. Do not imply a plugin skill by itself provisions, authenticates, or links the independent service.

## Execution interface

Accepted runtime tool inputs: a bounded `question`, `mode` (`whisper`, `conversation`, `deep`), and optional comma-separated `agents` chosen from the six founding agent IDs. `plan_inner_workshop` is free of model charges and returns planned calls; `run_inner_workshop` makes separately invoked agent calls and one coordinator call and **is billed via the author's API account**.

When an actual run completes, inspect: the run ID, timestamp, selected agents, public contributions by named agent and round, synthesis, status, and model_call_count. The live return supports verification at the tool-output level; provider API traces/receipts should be checked for rigorous cost and call accounting. Do not fabricate successes on errors, and do not save private chain-of-thought.

## Limits, information control and persistence

The live server's initial implementation limits agents, total model calls, elapsed time and runs per process-hour. It does **not** implement a reliable monetary ceiling or automated GitHub journal persistence. Preserve API and OAuth secrets solely in Railway/Auth0. Only forward minimal creative task context. GitHub saving, journal metadata, and Notion canon approvals occur through separately available and authorized tools; a runtime synthesis alone must not modify canon.

## Tests

1. No-charge: list six agents and validate a Whisper plan through the actual runtime tools in a chat where both plugins are installed.
2. Real invocation: on a substantive ordinary fiction-development request that doesn't name the agents, determine whether a single bounded runtime call adds value; if so, verify an actual completed, separately attributed result rather than a simulated debate.
3. Non-invocation: confirm routine chat, simple edits and sensitive/off-topic questions do not trigger paid consultations.
4. Failure path: when runtime tools aren't available, produce an honest useful response and no claims of independent agent calls.
5. Persistence and canon: verify that any saved GitHub knowledge or journal has been read back and that no speculative result was promoted to Notion canon.

Only after the genuine independent runtime tool has completed and these integration checks are recorded should the feature be marked **live end-to-end verified**.
