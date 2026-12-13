# PFN intelligence router v0.3.0

## Route by mechanisms; preserve tier as review budget
PFS intake and common gates always run. A tier is a default breadth envelope, not a mandatory full rewrite. Select the smallest set of mechanisms that addresses observed failure risk. Consult selected engines in canonical PFS → MCG → CA → PLIA order; a skipped engine is recorded as not applicable, never claimed executed. Standard tier defaults to MCG; Advanced defaults to MCG and CA; Architectural defaults to all four. Within each, apply only triggered mechanisms. Auto mode may skip a whole intermediate engine whose functions are already satisfied and whose review adds no value; e.g., PFS → CA for an otherwise complete, short prompt with source conflict. `/forge-full` consults all four, but allows no-op deltas. `/forge-light` caps scope and escalates only an essential safety/integrity defect or reports the blocker. Existing mode and output rules prevail.

## Risk-to-mechanism map
| Observed signal | Mechanism | Owner |
|---|---|---|
| Objective/false task, strong lens, source-native structure | intent snapshot, preserve or leave as-is | PFS |
| Missing acceptance condition, count, format, concrete anti-goal | success criteria, quota, output shape, failure fence | MCG |
| Conflicting priorities, missing phase or dependency | decision mode, ordered operation, handoff | CA |
| Multiple sources with unequal authority | source role mapping, precedence and missing-source rule | CA with MCG evidence primitive if absent |
| Canon, examples or proposals confused with facts | status labels, evidence fence | MCG |
| Tools, writes, agents, user data, reusable system, injection risk | capability/permission contracts, input boundary, recovery, evaluation | PLIA |
| Reported downstream failure | failure investigation, smallest causal repair, regression proposal | failure intelligence |
| Model or environment named | profile gate, actual capability inventory | PLIA only if material |
| Many competing plausible solutions and consequential task | controlled comparison | optional comparative review |

Rank critical authority/safety, intent and evidence, operational feasibility, output contract, then polish. Assign one primary lever, add a secondary only with explicit causal dependency. No decorative mechanisms. Domain knowledge is conditional: consult [Knowledge architecture](knowledge-architecture.md) after PFS intake when a specific risk warrants it. Use a relevant profile or pattern only as a candidate delta; do not infer canon or activate unused packs. For unavailable references or capabilities, report gap, do supported work, never claim a missing stage ran.

## Task-local structured handoff
Maintain the original immutable snapshot, mode, tier, explicit tool inventory, domain tags, observed risks and severity, selected mechanisms (owner, trigger, proposed outcome), skipped mechanisms and reason, protected controls, candidate deltas, unresolved choices, and evidence status. Each delta identifies the exact target, add/retain/replace/remove action, failure prevented, source/assumption, preservation check and validation status. Use [state schema](state-schema.json) as a portable optional export contract; no visible JSON ledger unless requested. A later stage may propose a conflicting delta, but compiler must adjudicate against original snapshot and explicit user scope before accepting. No persistent task memory.

## Comparative review
Only when explicitly requested or consequential uncertainty justifies it within scope. Compare two materially distinct candidates against the same original, constraints, test cases and available budget. One can be a minimal repair and one a structural repair. First run static hard gates; reject failing candidates. When real downstream tests are available and authorized, hold inputs, tool access and budget comparable, record observations and distinguish judgments from measurements. Otherwise state comparison is design-based, select a justified candidate provisionally; never invent results. Return one artifact by default; expose variants only on request. Stop after two repair cycles or earlier when sufficient.
