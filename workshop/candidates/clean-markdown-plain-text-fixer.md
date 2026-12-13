# Candidate: clean-markdown restores structure before it fixes plain pasted text

- **Proposed id:** `clean-markdown`, unchanged
- **Kind:** scoped repair of an existing skill
- **Proposed by and date:** the Steward, 2026-12-13
- **Provenance:** found by both clean-markdown agents in the [creator 1.1.0 trial](../../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md), then reproduced by the Steward with the house copy of `validate_md.py` on run 6's fixture `gd-02-harbor-paste.txt`

## The job

The skill's fixer joins short consecutive lines into one paragraph. In real Markdown that's harmless, because those lines render as one paragraph anyway. But text pasted from Google Docs often isn't Markdown yet. Its line breaks are the only trace of the headings and lists. Run the fixer first, and "Owners / Release captain: Priya / Backup: Tomás" becomes one line. Nobody can rebuild the structure from that afterwards.

The skill tells the model that "the fixer only makes changes that keep the meaning intact." For plain text that isn't true, and nothing warns against running the fixer before the structure is restored.

## When it should and shouldn't activate

Unchanged. This repair touches the order of work, not triggering.

## What must be preserved

Everything else: the rules, the checker, the fixer's behavior on real Markdown, and the founder's wording. The script doesn't change.

## Shape

The smallest repair is one instruction, placed right after the paragraph that describes the fixer:

> Plain text isn't Markdown yet. When the source is a paste with no Markdown markup (from Google Docs, Word or an email), rebuild its headings, lists and tables by hand first, then run the fixer. Run first, `--fix` joins the very line breaks that show where those structures were.

A larger repair would teach the script to leave short-line runs alone in files with no Markdown markers. That changes code the founder tests, so it isn't proposed now. The instruction is enough to stop the damage, and the script change can follow if the instruction proves too easy to miss.

## How we'll know it works

- **Free, already done:** the reproduction is recorded. It shows the defect the instruction must prevent.
- **Cheap:** one narrow agent with the repaired skill and the plain-paste fixture, asked only to clean it. Pass means the owners and risks sections come back as a heading and a list, not as run-on lines. A second narrow agent with the unrepaired skill is the baseline. Two small agents.
- **Free, by the founder:** paste a real Google Doc into a chat with the skill and see what comes back.

## Risks and costs

Low. One paragraph in a founder-owned skill, recorded, re-pinned and reversible. No money. The usage is two small agents, only with the founder's OK.

## Decision

**Build after the founder has read it.** Steward, 2026-12-13. The default if the founder says nothing is to build it in the house copy only.

**Built 2026-12-13** at the founder's direction, in the house copy only (one paragraph), recorded in `CHANGELOG.md` and the inventory notes, and re-pinned. The installed copy is unchanged. Not yet tested.
