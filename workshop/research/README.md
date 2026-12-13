# Skill Research & Development

Start with a capability question, such as “Can a skill catch a mistaken correction without ignoring real evidence?” Use the [shared method](../../skills/skill-research-development/SKILL.md) and [brief](../templates/research-brief.md). See the [Self-Correction study](self-correction.md) for a worked example.

## Who does what

| Handoff | Owner | Destination |
| --- | --- | --- |
| Scope, depth and limits | Steward with the Librarian's overlap check | `workshop/research/<id>.md` |
| Research Scientist duty | Steward gathers qualified leads, checks access and rights, and records contrary findings | Evidence table in the brief |
| One authorized source | Anatomist follows the [Capability Mining Protocol](../README.md#the-capability-mining-protocol) | `workshop/dossiers/` |
| Methodologist duty | Anatomist compares findings across sources, identifies failure conditions and maps rules to tests | Options and mechanism table in the brief |
| Build decision | Steward decides, Architect writes the [candidate](../templates/candidate-proposal.md) and uses the Adaptive Skill Creator | `workshop/candidates/` and `skills/` |
| Experiment | Evaluator freezes the [plan](../../evaluations/templates/evaluation-plan.md) before outputs and retains failures | `evaluations/<id>/<run>/` |
| Custody and review | Librarian records hashes and status, Steward reviews the result and dependencies | Registry, decisions and handoff |

Give each contributor a bounded question, sources, permitted output path and acceptance test. One person can do the work in sequence. Record the actual executor. Use [house evidence labels](../../docs/evidence.md) and [permissions](../../AGENTS.md#safety-and-custody) throughout. The research depth controls the whole study. The mining level controls how far to inspect a single source.

## Open questions

| Trigger | Question | Owner and next evidence |
| --- | --- | --- |
| [Self-Correction tied its exposed baseline](../../evaluations/self-correction/pilot-01/report.md) | Does it improve real answers? | Evaluator compares fresh paired trials against no skill, keeping hosts separate |
| A second study needs the same source search or synthesis work | Would a dedicated Research Scientist or Methodologist reduce missed evidence or repeated work? | Steward records the missed decision and compares effort with the paired duties before adding agents |
| A host changes, a source is superseded or an actual failure arrives | Does the rule still hold? | Librarian links the change, Evaluator preserves the failure and freezes a new regression case |

The [SR&D walkthrough](../../evaluations/skill-research-development/pilot-01/report.md) also tied. The next study should hide the inventory gap and test the resulting skill independently.

On the next relevant session, review open questions with new evidence. Close each with a dated decision or a specific unresolved condition. GitHub Actions handles validation on pushes and pull requests. Scheduling research and publishing skills require separate founder decisions.
