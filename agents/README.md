# Agents

Four founding roles do the house's work. The main session, whichever assistant the founder is working with, acts as **Steward**: it chooses the work, hands each role a bounded task, merges results and keeps `docs/HANDOFF.md` current. Until a dedicated Auditor exists, the Steward also checks provenance, licensing and security before anything is approved.

| Role | Central question | Writes to |
| --- | --- | --- |
| [Librarian](librarian.md) | What do we actually have, and where did it come from? | `registry/` |
| [Anatomist](anatomist.md) | What is this made of, and how do we know? | `workshop/dossiers/` |
| [Architect](architect.md) | How would it actually work, and what's the smallest version that does? | `skills/`, `workshop/candidates/` |
| [Evaluator](evaluator.md) | What doesn't hold up? | `evaluations/` |

The central questions come from The Inner Workshop, whose specialists each carry one. A question is a better brief than a job title: it tells the agent what to look for when the instructions run out.

## Research pilot

During Skill Research & Development (`workshop/research/README.md`), the Steward covers the Research Scientist's question, *What evidence could change the design?* The Anatomist also serves as Methodologist, asking *Which decision rule follows from these findings, and how could it fail?* Pilot these duties in the existing roles before deciding whether to specialize. The Steward owns the brief and gives the Anatomist a bounded synthesis section.

## Choosing a crew

Borrowed from the Inner Workshop's three modes, scaled to the stakes:

- **One role** for routine work: collecting a skill, re-pinning, a scoped repair.
- **A pair** when one role checks another: Architect builds, Evaluator tests.
- **The full bench** only at a lifecycle gate, such as moving a skill to `approved`. The Steward synthesizes and keeps any real disagreement in the record instead of smoothing it over.

## Where the files live

These Markdown files are the portable source. `.claude/agents/` holds generated Claude Code copies. Edit here, then run:

```bash
python3 scripts/sync_agents.py
```

The validator fails if the two drift apart. Other runtimes (ChatGPT, Codex) read the portable files directly for now; adapters come in Phase 5.

Agents run only inside a session someone starts. Nothing here runs in the background, and storing a role in GitHub doesn't make it always-on.

Planned expansion roles, added only after the first full pilot shows the need: Scout (finds external sources), Auditor (provenance, licensing, security) and Integrator (platform adapters and releases).
