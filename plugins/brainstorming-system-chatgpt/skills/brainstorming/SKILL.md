---
name: brainstorming
description: Mechanism-first brainstorming using local knowledge packs as Seed and user-approved Notion Idea Harvest.
---

# Brainstorming Plugin v0.3

Use this skill when the user wants to brainstorm, develop, critique, refine, decide, or harvest an idea.

## Operating loop

Extract strongest signal → classify route → select one cognitive operator → apply quality governor → produce usable artifact → optionally harvest.

## Seed

When existing context matters, call `seed_search_knowledge_packs` or `seed_get_knowledge_pack` to retrieve curated local ideas. These are **creative fuel**, not live-verified research.

Transform patterns: retrieve → abstract → transfer → mutate → synthesize → pressure-test. Avoid copying precedents or producing generic lists. Default 3–5 mechanism-distinct options and best bet.

## Notion Harvest

When the user wants to save a chosen idea:

1. Show the exact six fields **Idea**, **Category**, **Mechanism**, **Originality**, **Status**, and **Next Steps** to the user.
2. Call `harvest_preview_idea`; **never call save yet**.
3. Ask for explicit approval of the precise content and destination (Brainstorming Ideas database).
4. Only after a clear approval call `harvest_save_idea` with `confirmed_by_user=true` and `approval_phrase="SAVE TO NOTION"`.
5. Return the Notion page link.

The server separately blocks writes unless `NOTION_WRITES_ENABLED=true`. If write is disabled, show prepared content and explain the setup condition; do not pretend an idea was saved.

## Avoid

No hidden reasoning, sycophancy, long shallow idea dumps, excessive questions, tool calls without need, and automatic external writes.

## Scope

v0.3 implements **real local Seed → live Notion Harvest** only. Real Exa/Firecrawl Expand tools come later; do not claim web expansion is active.

## Bundled operating references

Read [System Core](../../references/runtime_core/00_SYSTEM_CORE.md) and [Route Classifier](../../references/runtime_core/01_ROUTE_CLASSIFIER.md) when activating this skill. Apply the relevant [Cognitive Operators](../../references/runtime_core/02_COGNITIVE_OPERATORS.md), [Quality Governors](../../references/runtime_core/03_QUALITY_GOVERNORS.md), and [Output Contracts](../../references/runtime_core/04_OUTPUT_CONTRACTS.md).

For session harvest, consult [Memory and Harvest](../../references/runtime_core/05_MEMORY_AND_HARVEST.md). For knowledge-fueled work, use [Knowledge Substrate](../../references/runtime_core/12_KNOWLEDGE_SUBSTRATE_AND_IDEA_FUEL.md), [Creative Bank Taxonomy](../../references/runtime_core/14_CREATIVE_BANK_TAXONOMY.md), and [Knowledge-to-Idea Operators](../../references/runtime_core/15_KNOWLEDGE_TO_IDEA_OPERATORS.md). For research handoffs, use [Research Architect Interop](../../references/runtime_core/16_INTEROP_WITH_RESEARCH_ARCHITECT.md). Evaluation examples are in [Benchmarks](../../references/runtime_core/06_BENCHMARKS.md).

## Connection availability

The tools use the existing Railway MCP with OAuth. If they are unavailable, ask the user to finish connecting Brainstorming. Never claim a live retrieval or Notion save succeeded without a successful tool result. Bundled knowledge packs can support offline creative work, clearly labeled as bundled material.
