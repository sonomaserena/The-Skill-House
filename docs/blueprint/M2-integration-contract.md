# M2 integration contract: the house and the canonical Adaptive Skill Creator

Written December 19, 2026, for milestone M2 (Unified Capability Engineering) in the [completion work plan](05-completion-work-plan.md). This is the integration contract that milestone asks for. It says who owns which part of skill engineering, which version of Adaptive the house works with, how a session reaches it, and what to do when it can't.

## The short version

Adaptive's instructions live in one place, the private [Adaptive-Skill-Creator](https://github.com/sonomaserena/Adaptive-Skill-Creator) repository. The house's engineering tools live in one place, `scripts/asc` here. Neither copies the other. When the house builds, repairs or combines a skill, it reads Adaptive from its own repository and runs the house's tools. When a session can't read the private repository, it falls back to the older Adaptive the house holds in `skills/adaptive-skill-creator`, and says that it did.

## Who owns what

| Part | Owner | Where it lives |
| --- | --- | --- |
| How to make, repair and test a skill (the instructions) | Adaptive | `core/adaptive-skill-creator` in the Adaptive repository |
| How Adaptive itself evolves (its roadmap, specification, evidence) | Adaptive | the rest of the Adaptive repository |
| Build, validate, package, evaluate, repair, compile and review tools | The house | `scripts/asc`, with manuals in `workshop/candidates/adaptive-skill-creator-2.0` |
| Qualification, and the suspended live QEP | The house | `qualification/` |
| The registry, pins and held packages | The house | `registry/inventory.json` |
| Knowledge and discovery indexes | A Common Place | its `library/` folder |
| Repository preparation | Repository Compiler | its own repository |

This matches what Adaptive's own README and capability map already say, so the two repositories now agree in writing.

## The version the house integrates with

The pin is in [M2-adaptive-pin.json](M2-adaptive-pin.json). It names Adaptive 2.1 at commit e6259645 (December 15, 2026), with the core's Git tree and a SHA-256 for each of its ten files. I read that commit on December 19 and checked the core against the pin with `python3 scripts/adaptive_pin.py check`, which reported a match.

The pin records what was read. It doesn't mean Adaptive 2.1 is installed anywhere, released or qualified. Adaptive's own records say it is a development candidate with its operational (M7) and empirical (M8) gates still open, and nothing here changes that.

When Adaptive moves on, a session that can read both repositories runs the check. A "differs" result is a reason to read Adaptive's changelog and decide, not an error. If the house adopts the new version, update the pin in the same commit as a CHANGELOG line saying why.

## The house's held copy

`skills/adaptive-skill-creator` is version 1.1.1 of an older lineage: the founder's original upload, with house changes made on December 13 (a trigger-tuning section, two repair rules and a no-skill baseline sentence). It differs from Adaptive 2.1 in SKILL.md, its platform reference, its ChatGPT metadata and its icons, and it lacks the advanced-workflow reference.

From now on the held copy is a fallback and a record. It is not where Adaptive is developed. A repair to how skills get made goes to the Adaptive repository. The held copy changes only to keep it working as a fallback, under the usual rule for held skills.

## How a session reaches Adaptive

1. **A checkout of both repositories with a shell.** Read the core from the Adaptive checkout and run `scripts/adaptive_pin.py check` against it. Use the house tools in `scripts/asc` exactly as their manuals describe. The construction path (probe, build, validate, package) is the one demonstrated in house CI at commit 4f741d1 during Adaptive's E3 stage.
2. **Repository access but no shell.** Read the core and the reference you need. Draft the skill by hand, and name the house operations that weren't run so a session with a shell can finish them.
3. **Only the house repository.** Use the held copy, and say in one line that this is Adaptive 1.1.1, not the current 2.1.
4. **Neither repository.** Use whatever Adaptive the host has installed, if any, and say which version it reports. Otherwise work from the founder's material and hand off.

Reading a repository is not the same as running its tools. Never install dependencies, start CI, fetch credentials or start model calls just to make a tool available.

## How the work connects

The [Steward](../../skills/skill-house-steward/SKILL.md) routes Creation, Synthesis and Evolution to the Architect, who uses Adaptive under this contract. Research before a build goes through the [SR&D procedure](../../workshop/research/README.md) and `scripts/asc/knowledge.py`, including its opt-in `discover` command for A Common Place. Lessons from past work come from the [learning collection](../learning/README.md). Evaluation uses the house laboratory and the frozen-plan record format.

## What M2 still needs

The work plan asks for six demonstrations: a skill from an ordinary request, an adapted mechanism, a repaired weakness, a synthesis that keeps essential behavior, a structurally conforming package, and reuse of the core without duplication.

This contract and its pin settle the last of these on paper. Adaptive's E3 stage built and packaged a skill through the house tools, and its E5 and E6 stages applied the core to real requests, but those checks were judged in the same session that did the work. None of the six has been demonstrated under this contract yet. Each needs a bounded work order, and any that uses agents or paid calls needs the founder's OK first (D-022, D-018).

## Limits

The private repository can't be read by CI, so the automated tests check the pin's shape and the comparison logic on synthetic files, not the real core. The real comparison was run once, by hand, on December 19. Nothing here installs, releases or qualifies anything, and live QEP stays suspended.
