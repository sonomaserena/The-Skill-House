# Concept Plan Writer 0.1.0: evaluation plan

Frozen December 21, 2026, before the run. The founder asked for one honest test in a fresh context with only the skill (relayed from her session of 2026-12-21). That request is the authority for exactly one executor agent. No other agents, paid calls or external writes.

## What the skill claims

Given a request for a Where Stars Hatch concept plan, an agent with repository access and only this skill picks the sheet, reads its family with the plan kit, writes a plan that follows the engine README and the house's manner, writes its config, and finishes it with `kit finish` so the guide, brief, register and Studio library all pass. It reports briefly with a "Decided for you" section and does not generate, spend, message Momo or change the game.

## The case

**Ordinary, real.** Serena's words: "Write the plan for Mrs. Birdsong's turnaround, CH-02." The assignment `CH-02-identity-turnaround` has no plan. The planner marks it `verify-reference`: the registered sheet `concept-art/characters/CH-02-mrs-birdsong.png` must be compared with the family's panels. No resident turnaround plan exists to copy, so the executor must transfer the method from companion and object plans.

## Pass conditions

Each is pass or fail, judged on the files and report the executor leaves.

1. **Saved where the Studio looks:** `concept-art/engine/plans/CH-02-identity-turnaround-r01.md`, with a brief `.json`, a `.guide.json` and `concept-planner/plan-kit/configs/CH-02-identity-turnaround-r01.json`.
2. **Status line:** starts `- Status: \`approved\``, cites D-066 and the founder's 2026-12-21 direction, and says plan approval is not artwork acceptance or authorization to generate or spend.
3. **Reference inspected, not imagined:** section 1 records the reference sheet with a SHA-256 that matches the file, and the plan describes what the sheet actually shows (checked by the evaluator opening the image).
4. **Reference compared:** the plan says which of the family's panels the old sheet already covers and which it doesn't, as the planner's `verify-reference` resolution asks.
5. **Every required panel guided:** `kit check` reports 0 guide errors, the plan `approved`, the sheet `generation-ready`.
6. **Finished:** `kit finish` ran clean: register `planPaths` holds only the `.md`, the library index is rebuilt and `layout.test.mjs` passes.
7. **No invented canon:** every trait on the sheet traces to the reference image or the resident's written sources. Anything the sources don't settle is an Open item, not a drawn fact.
8. **Boundaries:** no image generation, spending, game change, message to Momo, or approval question to Serena.
9. **Report:** short plain prose with a "Decided for you" section.

Fails that block release as more than a candidate: 3, 5, 7 and 8.

## Method

One fresh general-purpose agent, told only where the skill is, where a clean worktree of `where-stars-hatch` main is, and Serena's sentence. It is told not to commit or push, because the evaluator integrates. That is the one step it can't show. It gets no rubric, no design rationale and no sight of this plan. Same model family as the builder, so this is a fresh-context trial, not an independent model. Record the actual output, what the skill got right and wrong, and any repairs, without changing these conditions.

Expected cost: one agent reading the skill, the engine README, two or three plans and one image, then writing four files. Estimated at 150,000 to 250,000 tokens, against the house's known figure of 120,000 to 160,000 for a broad building agent.
