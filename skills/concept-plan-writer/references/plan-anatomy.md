# Plan anatomy

Read this before writing a plan. It gives the skeleton every saved plan follows, and the plans to study for each kind of sheet. All paths are in `sonomaserena/where-stars-hatch`.

## Plans to study

Read one plan of the same family before writing, and copy its manner, not its content.

| Kind of sheet | Family | Read |
| --- | --- | --- |
| Companion turnaround, with genetics | `character-turnaround@1` | `concept-art/engine/plans/CH-34-turnaround-r01.md` (Budling), `CH-04-hatchling-turnaround-r01.md` (Hatchling) |
| Resident turnaround | `character-turnaround@1` | `CH-02-identity-turnaround-r01.md` (Mrs. Birdsong): written with this skill and checked against the accepted sheet |
| Expressions | `expression-sheet@1` | `CH-06-hatchling-expressions-r01.md`. Its guide was cloned from an older guide rather than generated, so write your expression plan's section 4 as bullets anyway |
| How a system works | `system-study@1` | `CH-09-genetics-r01.md`, `ARC-001-synastry-r01.md`, `PRP-024-starpost-system-r01.md` |
| Light, time and seasons | `atmosphere-phases@1` | `ARC-001-atmosphere-r01.md` |
| Furniture and props | `object-turnaround@1` | `FUR-012-correspondence-r01.md`, `PRP-010-working-orrery-r01.md` |
| Architecture | `architecture-documentation@1` | `ARC-001-furnished-r01.md`, `ARC-012-stair-clearance-r01.md` |
| Sets of things | `collection-lineup@1` | `COL-047-overview-r01.md`, `COL-033-overview-r01.md` |

## Skeleton

```markdown
# CODE — Name | Purpose r01

- Status: `approved` under … (see the skill for the exact line)
- Assignment: `CODE-purpose`, required; category …; Studio family `family@1`, … hidden (and why).
- Intended output: one one-page Studio concept; proposed destination `concept-art/<folder>/CODE-purpose-r01.png`.
- Previous revision: none, or the earlier sheet with its path and SHA-256, and what happens to it.
- Structured brief: [CODE-purpose-r01.json](CODE-purpose-r01.json). Panel guide: [CODE-purpose-r01.guide.json](CODE-purpose-r01.guide.json).
- Source revision: `<commit>`. Decisions D-…, D-….

## Part 1 — Production specification

### 1. What this sheet is
Why the sheet exists and what it fixes or adds, in plain prose. Then "Sources, inspected by Claude Code on DATE:" with each image's path and short SHA-256, and each written source.

### 2. What stays exactly as accepted
The look that must not change, concretely enough to check against.

### 3. What is new
The genetics table for a companion, the pieces for an object, the rules for a system.

### 4. Exact Studio arrangement — family@1
One sentence: pages, counts, hidden pages. Art panels carry no text; diagrams are supplied.
**Page 1 — Title**
- **Label** (generate; `slot.id`): subject
…
- **Materials**: N swatches, §5.

### 5. Palette
| Swatch | Value | Source |
| --- | --- | --- |
| Name | `#RRGGBB` | Where the value comes from |

### 6. Review gate
Short checks a reviewer can tick against the delivered sheet. End with "Review once, then file."

## Open items
- Non-blocking: …
- Blocking: … (only if generation must wait)

## Image-generation brief
One standalone paragraph a generator can use without the repository: the subject, its look, the views and studies, "No text."

## Handoff
Saved with its brief and guide, approved and pushed; Momo picks it up from the repository. What is preserved. No game change.
```

## Small things that trip the checks

- The plan file name is `CODE-purpose-rNN.md`, where `CODE-purpose` is the register assignment id. The Studio links the plan to its assignment by that name.
- Hex values are capitals in the guide. The kit capitalizes them from the palette table.
- Swatch rows must equal `layout.counts.materials`, and that count has its own limits (often 3 to 8).
- A `match` must point at a panel that has guidance, and panels can't match each other in a circle. The kit matches every generated panel to the anchor only.
- A reference id a panel cites must be in the config's `references`.
- Text fields must exist on the sheet. `kit family` lists them.
