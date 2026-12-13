# Evidence vocabulary

One set of words for how we know something, used in the registry, dossiers, evaluations and handoffs. It merges three vocabularies the founder already uses: the URESE specification's provenance classes, Mux's evidence labels, and the Adaptive Skill Creator's claim levels.

## How a claim is known

| Label | Means | Example |
| --- | --- | --- |
| verified | Confirmed directly from source material you can point to: a file, a hash, a log. | The SKILL.md at this path has this hash. |
| observed | Seen happen, in a named environment on a named date. | The plugin appeared in a Claude Code session on 2026-12-13. |
| user-reported | The founder said so. Record the date. | "Kepler is at 1.2.1," per the Mux registry. |
| inferred | Reasoned from evidence. Say what it rests on. | The zip only points at an app, so the runtime lives elsewhere. |
| hypothesized | Plausible, unchecked. | This skill may be the master copy. |
| unknown | Not enough to say. Leave the field empty rather than guess. | License of a third-party fork. |
| proposed | A recommendation, not yet adopted. | Split clean-markdown's reference material out of SKILL.md. |

Mux writes these labels in capitals and also uses PLACEHOLDER. Read PLACEHOLDER as `unknown` when the value is missing and `proposed` when it is a suggested value.

## How far a skill has been tested

These are separate claims. Passing one says nothing about the next.

1. **Structurally valid:** the package passes `scripts/validate.py`.
2. **Behavior tested:** an executor ran it on real tasks and the outputs were judged against a frozen plan.
3. **Routing tested by proxy:** a selector chose it from descriptions alone, with nearby distractors and a "none" option.
4. **Activation observed:** it was selected without being named, in a fresh conversation in the real host.
5. **Installed:** it is available in a named product, confirmed by looking there.

## How a trial was executed

From the Inner Workshop's execution-integrity rule. Every evaluation case says which.

- **in-session:** one model played several parts. Useful, but contaminated.
- **fresh-subagent:** a new agent that saw only the skill and the task.
- **independent-runtime:** a separately invoked model, with a record of the call.
- **human:** a person did or judged it.
