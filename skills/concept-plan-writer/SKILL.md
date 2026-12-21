---
name: concept-plan-writer
description: Write, finish and file a Where Stars Hatch concept-sheet plan (concept-art/engine/plans/CODE-purpose-rNN.md, with its structured brief and Studio panel guide) the way the house writes them, from picking the sheet to pushing it to main. Use when Serena asks for a concept plan, a sheet plan, a redraw plan, "the next plan", a guide for an approved plan, or names a sheet code such as CH-02, FUR-012, PRP-024 or ARC-001 with a purpose. Not for generating the artwork, reviewing delivered art, 3D asset work, the game's code, or player-facing copy.
license: Founder-owned; all rights reserved
metadata:
  version: 0.1.1
---

# Concept Plan Writer

A concept plan tells the art agent exactly what one Studio sheet shows, panel by panel, and why. The rules are written down in `sonomaserena/where-stars-hatch`, and they stay the authority. Read them there; this skill doesn't repeat them:

- `concept-art/engine/README.md`: what every plan must contain, the save-before-presenting gate, panel guides, and the brief.
- `concept-planner/plan-kit/README.md`: the scripts that read a sheet family, build the guide and brief from the plan, check them, and file the plan. Everything below that says `kit` means `node concept-planner/plan-kit/kit.mjs`.
- `AGENTS.md` at the root, for how work lands on main.

What this skill adds is what isn't written anywhere else: how the house reads a sheet family, how it writes the arrangement so the guide can be generated, the status line, the companion couples, the finishing routine, and how Serena likes to be told.

If you can't reach the repository, say so at the start. You can still write the plan in a chat, following the engine README's attachment-first rules, but it is a draft until someone with access saves it, and you must say that plainly.

## Pick the sheet

1. `node concept-planner/cli.mjs reconcile --list eligible` lists the register's sheet assignments that need a plan, with each one's family. Sheets that already have a registered reference sheet aren't in that list. They're under `--list verify-reference`, and reconcile names Serena as the one to act. Don't wait for her: compare the old sheet with the family's panels in the plan's first section and plan only what it doesn't cover. That is how the house clears them, and filing the plan removes the row.
2. Check `concept-art/engine/plans/` for any plan with that code and purpose, and `concept-planner/active-work.json` for another writer. Never write over an existing revision. A material change to a saved plan is a new revision (`-r02`), and the old one stays.
3. If Serena named the sheet, plan that one.
4. The plan's file name is the register assignment id plus the revision: `CH-34-turnaround-r01`, but `CH-02-identity-turnaround-r01` for a resident. The Studio links the plan to its assignment by that name.

## Read the sheet family before you write a word of the arrangement

Run `kit family FAMILY`, then run it again with the counts and hidden pages you mean to use. It prints:

- **Pages**, and which can be hidden (`layout.hiddenPages`). A companion turnaround usually hides `growth`, because the growth lineup and expressions are their own sheets.
- **Optional sections** (`layout.hiddenSections`). Only these can disappear. A repeating section that isn't optional can shrink to its minimum but never vanish: `architecture-documentation@1`'s seasons go down to one, never to none. If a plan doesn't need a non-optional section, give it the minimum count and make the panel useful anyway.
- **Counts** with their limits (`layout.counts`). The materials count must equal the number of rows in the plan's palette table.
- **Every picture panel**, with its id, its role and whether it's required. `art` and `detail` panels are generated. `diagram` panels are supplied vector drawings. Every required panel on a shown page needs a bullet.

## Write the plan

Study a good plan of the same family first. `references/plan-anatomy.md` lists which plans to read for each kind of sheet and gives the skeleton every plan follows: the header lines, Part 1 with its numbered sections, Open items, the Image-generation brief and the Handoff.

The plan carries the thinking. Section 1 says what the sheet is for, what came before it, and which sources you actually inspected, with their SHA-256. Look at the reference images yourself before describing them. Never describe an image you haven't opened. Say what stays exactly as accepted, then what is new, then lay out the panels.

### The status line

Plans are pre-approved, which supersedes the engine README's `awaiting-approval` starting status. Write the status line like this, adjusted only for the date and her words:

```markdown
- Status: `approved` under [D-066](../../../design/decisions.md#d-066--cottage-concept-plans-are-pre-approved) and the founder's direction of 2026-12-21 that concept plans are pre-approved. Drafted by Claude Code on DATE at the founder's request ("HER WORDS"). Plan approval is not artwork acceptance, fit validation or authorization to generate or spend.
```

D-066 covers the cottage sheets. On 2026-12-21 she carried the same pre-approval to the companion redraws, and told the house that plans are pre-approved: write them and push. The companion redraws word it as "the founder's direction of 2026-12-21 to redraw the companion growth sheets with the same pre-approval", so use that wording for those. The backticked `approved` must be the first thing after `Status:`, because the Studio reads it there. Approval of the plan never means the artwork is accepted, and never authorizes generating images, spending credits or changing the game.

### The arrangement bullets

The guide is generated from section 4, `### 4. Exact Studio arrangement — FAMILY`, so its bullets follow one grammar, each on one line:

```
- **Front** (generate; `identity.turnaround.front`): The figure sitting, facing straight on, …
- **Open front** (supplied; `identity.clearance.open-front`): Front outline in an open pose, …
- **Production notes** (`variations.production-notes.text`): …
```

The plan-kit README lists every mode. Open the section with one sentence giving the pages, counts and hidden pages, and say once that art panels carry no text or glyphs and diagrams are supplied vector drawings. Then group the bullets under `**Page N — Title**` lines, in sheet order. End with `- **Materials**: N swatches, §5.`

Write each subject as a picture the artist can draw without the rest of the plan: what is in frame, from where, doing what, and the one detail that matters. The first generated panel, usually the front view, is the anchor the others match, so make it complete. Name sides from the character's point of view ("its left") and keep them the same in every panel. Detail panels that compare variants should name each variant in order.

If section 4 isn't numbered 4, set `from` in the config.

### Companions

Every companion sheet shows a couple. Read `references/companion-genetics.md` before planning any hatchling, Budling or Bloom. It points at the rules (D-025, D-026, D-028, D-029 and game design §4 to §6) and lists the couple already accepted for each family. Reuse that family's couple so the lineage stays one creature. Show the tail in all three Mars forms, and both sides' Venus ornaments, plainly different. Keep the Moon mark, and the bud and wing colours, to the four element colours.

### Residents and everything else

For a resident, the look comes from the accepted reference sheet. Character and voice come from their section of the Resident Character Bible in `design/narrative/`. Don't invent canon: a trait that isn't in the sources goes in Open items, not on the sheet. Read that section for what must stay off the sheet as well as what goes on it. Mrs. Birdsong's, for instance, keeps every sign of Mr. Birdsong out of her art. For objects and places, the cottage specification and the accepted sheets nearby decide dimensions and placement.

## Write the config, then finish

Write `concept-planner/plan-kit/configs/PLAN_ID.json`, using `configs/CH-34-turnaround-r01.json` as the model. Take palette values from the accepted art itself: the median colour of a small patch in each region of the clearest view (Python with PIL is enough), marked "not final". The art's warm light shifts colours, so sample several patches, and keep the colour names honest to what you measured. Fill the family's sidebar text fields when the model plan for that family does (object, architecture and system plans do; companion turnarounds leave them empty).

The config holds the shared consistency paragraph, the reference images with their roles, default references and exclusions per mode, the anchor, per-panel reference overrides, sheet text (title, kicker, sidebars) and the brief. Then:

1. `kit finish PLAN_ID`. It writes the guide and brief, runs every check, adds the plan to the asset register's `planPaths`, rebuilds the Studio library index, and runs the layout test. It must end clean: no guide errors, plan `approved`, sheet `generation-ready`. If you add new images, also run `python3 concept-art/studio/tools/build-thumbs.py`.
2. After any later edit to the plan's Markdown, run `kit finish` again. The guide pins the plan's checksum, and a stale guide fails.
3. Commit the plan, brief, guide, config, `design/asset-register.json`, `concept-art/studio/library/index.json` and `concept-art/studio/library/production.json` together to main, with the session trailer. Fetch first and rebase if someone else has pushed.
4. Push, then confirm with `git ls-remote origin main` that the remote holds your commit. A push you haven't seen land isn't done.

## Tell Serena

Keep it short and in plain prose: what you planned, the commit, and anything that matters for the art. Add a **Decided for you** section listing the choices you made on her behalf (the couple, a hidden page, a panel you repurposed, an open item), so she can overturn any of them. Answer exactly what she asked, and don't ask her to approve the plan.

Momo, the art agent, picks plans up from the repository. Don't message Momo, and don't write generation prompts beyond the plan's own brief. Don't generate images, spend anything or change the game.
