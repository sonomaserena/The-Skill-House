# Recommendations for The Skill House

*Review of the Skill House Master Plan v1.1, with the URESE specification, the Adaptive Skill Creator and The Inner Workshop. December 13, 2026.*

> **Since this review:** the founder supplied fifteen of the plug-in archives the same day, and they are now collected. The [gap report](../registry/gap-report.md) carries the findings from that collection, and the [handoff](HANDOFF.md) has the current state.

## What I looked at

Four things arrived with the assignment: the [master plan](master-plan.md), the [URESE specification](sources/URESE_Reverse_Engineering_Plugin_Specification.pdf), the Adaptive Skill Creator package, and a zip labeled The Inner Workshop Runtime. The zip held only a pointer to a Codex app, so I read the real Inner Workshop in The Fiction Workshop repository instead.

Before judging the plan I went looking for what it would govern. Ten of your own skills were sitting on disk as synced Claude plugins. The Mux registry in Notion lists eighteen more rows, most of them ChatGPT-side plugins whose files I can't reach from here. Together that's roughly twenty-five skills, plugins and agent systems you already own. The plan never mentions any of them, and that gap shapes most of what follows.

## The short verdict

The plan's bones are good. It puts evidence before release. It freezes the baseline and the rubric before a test runs. It keeps failed results instead of burying them, and it refuses to call anything validated that hasn't been tested. Those are the habits that make a library of skills trustworthy, and I've built the repository around them.

Where it goes wrong is in sequence and in scale. It was written as if the house were empty. So it plans eight agents, thirty-two outside repositories to study, and a first pilot that would build a phonesthetics skill from scratch, while a mature linguistics skill of yours, one that already handles sound symbolism with checked citations, sits uncollected and untested. The first job isn't to mine the world for capabilities. It's to bring home the ones you've already made and find out which of them actually work.

## Recommendations

### 1. Collect before you mine

Phase 2 is the most valuable phase in the plan, and it should start now. I've done the part I could reach: the ten Claude-side skills and the Adaptive Skill Creator are in `skills/`, copied byte for byte and pinned by hash. The ChatGPT-side plugins are in the inventory as `discovered`, known only from Mux: Kepler, PLIA, Research Architect, Serena O., Casey Calder, Bea, and the rest. You have their zips. The Mux rows name them. Dropping those archives into a session is the single most useful thing you can do for the house next, because until the files are here, nothing about them can be checked.

### 2. Change the first pilot

The plan proposes building a naming capability such as phonesthetics as the first candidate. You already have it. `linguistics-onomastics-expert` carries a whole reference file on sound symbolism, and on December 12 someone checked its bouba/kiki figures against the full Ćwiek paper and corrected a number the source skills had wrong. A new phonesthetics skill would compete with that one and leave it untested.

Run the pilot on the naming stack you have instead. Take six fictional naming briefs: a grandmother in 1950s Wake County, a timber-town surveyor, a forest that names its own dead, an invented culture, a cast that keeps blurring together, a name that has stopped working. Run each one three ways: no skill, the linguistics expert alone, and The Naming Room. Freeze the rubric first and judge originality, fit, linguistic consistency and constraint adherence. You judge the creative quality, because a model's favorable reading isn't a reader's response. Whatever fails becomes the first Workshop candidate, handled as a scoped repair through the Adaptive Skill Creator. That tests the Workshop and the Laboratory on something you care about, and the result improves a tool you actually use. ([D-011](decisions.md#d-011-the-first-pilot-tests-the-naming-skills-the-founder-already-has))

### 3. Decide who holds the truth

Right now a skill of yours can exist in four places: the copy you author in ChatGPT's Plugin Creator or in claude.ai, the installed copy, Mux's row in Notion, and now this repository. Four records of the same thing will drift. I'd split them by job. The repository holds the files, the versions, the hashes and the test evidence. Mux stays what it's good at, the conversational directory that answers "which one should I use for this, and how do these two differ?" House ids already reuse Mux's Stable IDs, so the two link cleanly. Later, a "Skill House" field on each Mux row would let Mux point straight at the evidence. I haven't touched Notion. ([D-006](decisions.md#d-006-mux-and-the-house-divide-the-work))

The harder question is authorship. For the plugins I collected, the house copy is a snapshot of what's installed, not necessarily the master you edit. Once a skill has been assessed here, I'd make the repository the place where changes start, and treat every installed copy as an export from it. That's the real payoff of the house, and it's worth deciding deliberately when the first skill reaches `assessed`.

### 4. Use the Adaptive Skill Creator as the house method

Your creator already says most of what the plan's Workshop and Laboratory sections want to say, and says it more precisely. It infers before it asks. It protects what makes a skill yours. It freezes checks before running them, wants fresh executors, and keeps "structurally valid," "behavior tested," "routing tested by proxy" and "activation observed" as separate claims. The Architect now follows it directly, and the Laboratory uses its evidence-record format and checker with three added fields. Building a second creator or a second record format would mean maintaining two standards that slowly diverge. ([D-009](decisions.md#d-009-the-adaptive-skill-creator-is-the-architects-method-and-the-laboratorys-record))

### 5. Four roles, each with a question

The plan's eight roles are more institution than one person's library needs. Its own rollout already starts with four, and I'd hold there until a pilot shows a real gap. I've written the Librarian, Anatomist, Architect and Evaluator as portable specifications, with Claude Code subagents generated from them, and the main session acting as Steward.

This is where the Inner Workshop earned its place. Its specialists don't just have job titles. Each carries a question: the Observer asks what we're overlooking, the Challenger asks what doesn't hold up. A question tells an agent what to look for when its instructions run out, so each house role now has one, and the Evaluator inherits the Challenger's outright. I also borrowed the Workshop's sense of proportion: one role for routine work, a pair when one checks another, the full bench only at a lifecycle gate. And I borrowed its execution-integrity rule. Every evaluation now records whether one model played every part or whether independently run agents did the work. One model voicing four critics is useful, but it isn't four opinions, and the record should say so.

One overlap to watch: your Plugin Intelligence Agent already evaluates plugin sources and writes evidence-linked reports. Once its files are here, compare it with the Anatomist and Evaluator before building either further.

### 6. Take URESE's discipline, not its size

URESE is right about the thing that matters most: a reverse-engineering tool must never present a guess as a finding. Its six provenance classes are the best part of the document, and they're now part of the house's [evidence vocabulary](evidence.md), merged with Mux's labels and the creator's claim levels so there's one set of words everywhere. The six depth levels, the recursive decomposition and the line between a functional reconstruction and an exact reproduction all went into the Anatomist's role and the [dossier template](../workshop/templates/capability-dossier.md). The ingredient taxonomy survives as a completeness checklist rather than a set of required headings.

I'd leave the rest. A 27-section master deliverable for a seventy-line skill is mostly empty headings. Twenty-four core skills, twelve meta-skills and seven engines describe a large product, and that product would overlap both the Anatomist and the Plugin Intelligence Agent. If URESE is ever worth building on its own, the evidence for that will show up in the dossiers. ([D-008](decisions.md#d-008-what-the-house-takes-from-urese))

### 7. Treat the research register as a queue, not a reading list

All thirty-two repositories now resolve to a pinned commit with their license as first read, which is Phase 2's verification done early. One entry was wrong: `repomix/repomix` doesn't exist, and the project lives at `yamadashy/repomix`. Two matter more than they look. Neither `anthropics/skills` nor `openai/skills` has a root license file, so anything you'd adapt from them has to be checked skill by skill.

Work the queue from the top and stop after two. Anthropic's skills repository is the right first study because it's closest to what the house does. I'd move GEPA, the second in the queue, until after the Laboratory has run its pilot. Reflective optimization needs a trustworthy evaluation to optimize against, and without one, the loop has no floor.

### 8. Note the repairs in your own skills, but hold them until assessment

The validator flagged a few things in the skills I collected. I've recorded them and changed nothing, because a collected skill should arrive exactly as it was. `clean-markdown` runs to about 1,100 lines and `novel-building-templates` to about 625, against the specification's guidance of 500. Both would load faster with their detail moved into reference files. `the-naming-room` calls scripts that live inside `linguistics-onomastics-expert`, so the two must always be installed together. The registry records that dependency. The folder organizer's manifest points to a repository I couldn't reach, so which copy is its master is still unknown. And Mux marks an update to The Stacks as staged, which means the copy here may predate it.

### 9. Keep the gates, lose the ceremony

The phase gates are worth keeping, because they stop the house from growing faster than its evidence. Inside a phase, though, the Steward should make routine, reversible decisions without stopping to ask, and bring you only what's expensive, irreversible, public, or a change to what a skill fundamentally is. That's the working rule in your other projects, and it fits here.

### 10. Make autonomy last and narrow

When Phase 6 arrives, the first scheduled job should cost nothing: a weekly CI run that re-validates the repository and checks whether any pinned research revision has moved. AI-driven discovery and evaluation should wait until there's a budget ceiling, a log, and a tested stop switch, exactly as the plan says.

## What's in the repository now

Phase 1 is done and verified. The house has its layout, its shared instructions, two schemas, a validator with tests, CI, and a handoff ledger. Phase 2 is partly done: eleven owned skills are collected and pinned, fifteen more are inventoried from Mux and elsewhere, and the research register is pinned and licensed. Phase 3's four roles exist as untested drafts. [HANDOFF.md](HANDOFF.md) has the exact state and the next steps.

## What I need from you

The zips for your ChatGPT-side plugins, whenever it's convenient, so the Librarian can collect them. That's the only thing blocking the next phase. Everything else above I can carry forward on my own.
