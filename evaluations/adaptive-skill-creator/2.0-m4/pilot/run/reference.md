# Knowledge and reverse engineering

Use when ASC learns from outside sources or recovers a workflow from finished work. It covers how to keep only useful knowledge, how to settle it against existing guidance, and how to record recovered behavior so each requirement can be checked.

Status: a proposal for ASC 2.0, not part of the held skill. Founder approval is required before adoption.

## Filter and place what you learn

- Test each insight twice: would it have been known without the source, and would keeping it change what an agent does on a recurring or risky task? Keep only what passes both. (trace C09)
- Before adding guidance, check what the target already says about that behavior. Skip exact duplicates, replace a superseded rule with both sources cited, qualify a rule for a context-specific exception, put an equal-confidence contradiction to the owner, and move a rule repeated across skills into a shared reference. (trace C12)
- Send one-off tasks to a plain prompt, unclear goals back for clarification, and high-risk professional judgment to an assisting role with its limit stated; none of them becomes a skill. (trace C13)

## Recover behavior

- Model a workflow by its entry points, phases, branching signals, tool preferences, loop conditions, exit criteria and pain points. (trace C06)
- Recover each behavior as its trigger, preconditions, main, alternate and error flows, side effects and observable output, written as behavior rather than implementation detail. (trace C02)
- Every recovered requirement gets a row holding its ID, the evidence it came from, how it will be verified and the risk if it is wrong. (trace C03)

## Keep decisions apart from inference

- Keep facts, the owner's decisions, the agent's inferences, conflicts, transcription doubts and open questions under separate labels, and never let an inference pass as a decision. (trace C15)

## Source trace

| Trace | Source | Lines | Blob |
| --- | --- | --- | --- |
| C09 | S09 `reverse-engineering/upstream/garyblankenship/SKILL.md/examples/learn/skills/skill-learning/SKILL.md` | 102–108 | `91e06b4e2e08` |
| C12 | S09 `reverse-engineering/upstream/garyblankenship/SKILL.md/examples/learn/skills/skill-learning/SKILL.md` | 224–232 | `91e06b4e2e08` |
| C13 | S10 `reverse-engineering/upstream/tentenco/skills/skills/engineering/content-to-skill/SKILL.md` | 80–87 | `63e99c5947b6` |
| C06 | S11 `reverse-engineering/upstream/magnus919/agent-skills/workflow-architect/SKILL.md` | 104–117 | `2b928c41d22d` |
| C02 | S13 `reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec/SKILL.md` | 44–54 | `9bdbc1e2e15f` |
| C03 | S13 `reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec/SKILL.md` | 237–244 | `9bdbc1e2e15f` |
| C15 | S12 `reverse-engineering/upstream/tentenco/skills/skills/engineering/voice-ramble-spec-agent/SKILL.md` | 13 | `2f196065c080` |

## Sources and notices

- S09, revision `a4fe0af65225`, `reverse-engineering/upstream/garyblankenship/SKILL.md/examples/learn/skills/skill-learning/SKILL.md`. License: MIT (`reverse-engineering/upstream/garyblankenship/SKILL.md/LICENSE`). Notice: MIT License; Copyright (c) 2026 The OpenCode Authors.
- S10, revision `a4fe0af65225`, `reverse-engineering/upstream/tentenco/skills/skills/engineering/content-to-skill/SKILL.md`. License: MIT (`reverse-engineering/upstream/tentenco/skills/LICENSE`). Notice: MIT License; Copyright (c) 2026 Tenten Co.
- S11, revision `a4fe0af65225`, `reverse-engineering/upstream/magnus919/agent-skills/workflow-architect/SKILL.md`. License: MIT (`reverse-engineering/upstream/magnus919/agent-skills/LICENSE.md`). Notice: MIT License; Copyright (c) 2026 Magnus Hedemark.
- S12, revision `a4fe0af65225`, `reverse-engineering/upstream/tentenco/skills/skills/engineering/voice-ramble-spec-agent/SKILL.md`. License: MIT (`reverse-engineering/upstream/tentenco/skills/LICENSE`). Notice: MIT License; Copyright (c) 2026 Tenten Co.
- S13, revision `a4fe0af65225`, `reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec/SKILL.md`. License: MIT (`reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec/LICENSE.md`). Notice: MIT License; Copyright (c) 2026 Yohan Lasorsa.
