# Team Convening — Activation and Routing Examples

These are design fixtures for testing. They demonstrate the expected interpretation of user requests. They are not host activation traces or evidence that separately invoked plug-ins executed.

## Intended positive triggers

1. **Exact official roster, no number.** “@PLIA @Kepler @Integration Guide with Bea: jointly evaluate this MCP integration plan.” → Intentional Team 4; active PLIA, Bea, Kepler; default lead Bea; PLIA owns contracts, Kepler test design, Bea integration. Execution limited to available tools.
2. **Explicit team with subset.** “Team 1: have Research Architect and Brainstorming System develop three evidence-informed options; Kepler can sit this out.” → Working subset drawn from Team 1; default lead Brainstorming System if participating; Kepler stays an official member but is not activated for the task.
3. **Exact pair with qualified status.** “@PFS @Master Constraint Generator: collaborate to repair this prompt’s separate structural and constraint defects.” → Official ranked pairing #16, **Conditional**; verify two distinct defects before splitting labor.
4. **Additional unranked relationship.** “@Research Architect @Serena O.: collaborate on a sourced essay.” → Established partnership in compatibility map, unranked; no invented compatibility rating.
5. **Ad hoc cross-team group.** “@Kepler @Casey Calder @Pandoc — work together on a persona test report.” → Intentionally convened ad hoc group; do not invent an official team or pair ranking.
6. **Selection/advisory.** “Which of my existing teams should build a coherent plugin architecture?” → Recommend Team 4 or Team 3 depending on deliverable; advisory only, not active multi-plugin execution.
7. **Cross-team special case.** “Team 4 plus Research Architect should assess technical feasibility with sources.” → Team 4 with invited Research Architect; preserve official roster; Bea remains default unless task-level leadership shifted.

## Nearest negatives

8. “What is the difference between Kepler and PLIA?” → Comparison, not convening.
9. “Here are all of my plugins: PLIA, Bea, Kepler, Serena O.” → Inventory, not convening.
10. “Do I have a Team 6?” → Roster lookup/advisory. Official membership exists; implementation remains pending, do not assert active Mux runtime.
11. “What do you think of adding Bea to Team 1?” → Proposal to discuss, not an approved membership change; no automatic registry mutation.
12. “Research Architect says X. What do you think?” → Single-assistant analysis of another plugin's claim, not a fresh convening.

## Acceptance criteria

- The standing rosters and ranked pairs stay byte-for-byte derivable from the charter.
- At least two clear shared-task triggers route to an appropriate team or pair and don't expand members without authorization.
- At least two near negatives do not trigger spurious team execution claims.
- The charter's Team 4 default lead is Bea; Team 5's is Pandoc; Team 6 is official but has pending implementation.
- An unranked partnership never receives a fabricated rank, and potential/conditional status is preserved.
- No test can be marked host activation verified without an observed fresh installed-host selection trace.
