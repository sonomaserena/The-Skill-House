# SMEN 2.0.0 — Profile Templates and Worked Examples

**Version:** 2.0.0 · **Status:** Approved authoring scaffold; rendering and behavior testing PENDING.  
**Usage:** Pick exactly one full-note template (Reference, Study, Build, Handoff), or the Extract route. Replace `{{snake_case}}` fields using actually available data. When a required value is unavailable, write `Unknown / Not provided`. Never fill missing evidence with plausible detail. `[source_id + locator]` represents a real link to available material, not a license to invent it.

## Common conventions

`Status` = document preparation stage (`Draft`, `Review`, `Final`, `Superseded`). `Disposition` = decision/claim status (`accepted`, `proposed`, `disputed`, `superseded`, `unknown`). `Verification` records only evidence actually checked. A new source-free user design can identify `Source scope: User-originated unsourced design` without pretending it has a publication. Linked modules must be real IDs when known, otherwise `Unknown / Not provided`.

---

## Template A — Reference

```markdown
# {{module_id}}: {{title}}

**Profile:** Reference · **Revision:** {{revision}} · **Status:** {{status}}  
**Purpose/scope:** {{purpose_scope}}  
**Source scope:** {{sources_with_actual_ranges_or_explicit_unsourced}}  
**Related modules:** {{typed_links_or_none}}

## Essentials
{{two_sentence_orientation}}

| Concept | Definition / distinction | Evidence |
| --- | --- | --- |
| {{concept_1}} | {{supported_definition}} | {{source_id_locator_or_basis}} |

## Structure & Relationships
{{relationship_description_or_justified_not_applicable}}

## Rules & Evidence
{{important_conditions_exceptions_limitations_and_status_labels}}

## Open State
**Accepted decisions:** {{supported_decisions_or_none_recorded}}  
**Unknown / disputed:** {{meaningful_open_items_or_none_recorded}}  
**Next action:** {{authorized_next_move_or_unknown}}

## Coverage (when needed)
{{source_unit_to_section_map_and_unprocessed_boundaries}}
```

**Use for:** a model, historical record, research summary, terminology reference. Avoid mandatory numerical measurements and process diagrams for a nonsequential concept.

## Template B — Study

```markdown
# {{module_id}}: {{title}}

**Profile:** Study · **Revision:** {{revision}} · **Status:** {{status}}  
**Purpose/scope:** {{study_goal_and_boundary}}  
**Source scope:** {{source_refs_and_available_ranges}}

## Essentials
{{high_value_mental_model}}

| Concept | Must distinguish from | Evidence / typical confusion |
| --- | --- | --- |
| {{concept}} | {{nearby_concept}} | {{source_basis_and_specific_misreading}} |

## Structure & Relationships
{{hierarchy_dependency_or_other_meaningful_structure}}

## Rules & Evidence
{{limits_axioms_exceptions_and_inferences_marked_inf}}

## Open State
{{source_gaps_or_questions_or_explicit_none_recorded}}

## Active Recall (3–5 answerable cues)
| Cue | Question | Answer location | Anchor terms / answer |
| --- | --- | --- | --- |
| Q1 | {{cue_1}} | {{section_or_source}} | {{two_to_four_anchors}} |
| Q2 | {{cue_2}} | {{section_or_source}} | {{two_to_four_anchors}} |
| Q3 | {{cue_3}} | {{section_or_source}} | {{two_to_four_anchors}} |

## Coverage (when needed)
{{source_unit_map}}
```

**Optional Private Study interaction:** Offer one cue at a time *only on explicit request*, wait for the user's answer, then evaluate against the note's actual content. No pretending to have tracked prior answers outside accessible history.

## Template C — Build

```markdown
# {{module_id}}: {{title}}

**Profile:** Build · **Revision:** {{revision}} · **Status:** {{status}}  
**Purpose/scope:** {{target_design_and_exclusions}}  
**Source scope:** {{sources_and_ranges}}  
**Base revision:** {{base_revision_or_none}} · **Related modules:** {{actual_links_or_none}}

## Essentials
{{architecture_or_requirement_orientation}}

## Structure & Relationships
**Inputs:** {{inputs}}  
**Components/dependencies:** {{components_and_dependencies}}  
**Outputs:** {{outputs}}

## Rules & Evidence
| Requirement / claim | Status, basis and source | Failure / evidence boundary |
| --- | --- | --- |
| {{requirement}} | {{status_basis_source}} | {{concrete_failure_or_unverified_limit}} |

**Exceptions/recovery:** {{supported_exception_recovery_or_unknown}}

## Open State
**Accepted decisions and rationale:** {{decisions_with_approving_authority_or_none}}  
**Proposals/rejected options:** {{proposals_and_rationale_if_supplied}}  
**Dependencies / unknowns:** {{unknowns}}  
**Next owner/action:** {{supported_owner_action_or_unknown}}

## Acceptance Checks
| Check | Expected observation | Evidence state |
| --- | --- | --- |
| {{proposed_test}} | {{observable_expected_result}} | Designed — NOT EXECUTED |

## Coverage / Change (when needed)
{{unit_treatment_ledger}}  
{{base_to_new_changes_and_affected_links}}
```

**Use for:** an API/agent/product RFC, implementation boundary, build instructions or architectural decision. A designed test must never appear as `Passed` until actual observations exist.

## Template D — Handoff

```markdown
# {{module_id}}: {{title}}

**Profile:** Handoff · **Revision:** {{revision}} · **Status:** {{status}}  
**Purpose/scope:** {{project_context_and_scope}}  
**Source scope:** {{exact_project_material_reviewed}}  
**Compared/base revision:** {{known_revision_or_unknown}}

## Essentials — Return Point
**Goal:** {{goal}}

## Accepted State
**Decision:** {{accepted_choice_or_no_choice_on_record}}  
**Authority:** {{documented_approver_or_unknown}}  
**Rationale and sources:** {{why_with_source_ids}}

## Changes Since Last State
{{dated_or_revision_identified_corrections_and_supersessions}}

## Structure & Relationships
{{dependencies_owners_related_modules_and_assumptions}}

## Rules & Evidence
{{hard_boundaries_source_limitations_and_verification_status}}

## Open State
**Disputed / unresolved:** {{questions_conflicts_and_why}}  
**Rejected / deferred:** {{salient_options_and_revisit_if}}  
**Next owner/action:** {{authorized_next_actor_and_action_or_unknown}}  
**What was not reviewed:** {{source_boundaries_or_none}}

## Recovery Check
- Goal recoverable: {{yes_or_unknown}}
- Accepted state recoverable: {{yes_or_unknown}}
- Why recoverable: {{yes_or_unknown}}
- What changed recoverable: {{yes_or_unknown}}
- What remains open recoverable: {{yes_or_unknown}}
- Next step recoverable: {{yes_or_unknown}}
```

**Use for:** handoff to a colleague, interrupted creative project, resumed implementation, decision history. Answers may be “Unknown / Not provided” with source limitation; a handoff cannot invent the missing decision just to tick all six boxes.

## Template E — Extract-only (route)

The caller names one component and may request one specific form: `{{requested_component}}`. Return exactly that component, preserving evidence/source labels where applicable. Do not add `Sloane's Note`, full note headings or unrelated modules. When its scope is impossible, say so briefly rather than padding.

---

## Synthetic example 1 — Build profile (abbreviated but concrete)

**Source fixture S1:** “Two workers can claim the same request. First claim should win. Keep logs for seven days. Maybe retry three times. We have not chosen a datastore.” This is fabricated *testing input*, not a report from a real project. Each sentence is available and numbered in source order.

# ROUTE-01: Request ownership

**Profile:** Build · **Revision:** 0.1.0 · **Status:** Draft  
**Purpose/scope:** Claim arbitration and open datastore/retry decisions; no implementation has been provided.  
**Source scope:** S1, synthetic sentences 1–5 · **Base revision:** none

## Essentials
Two workers may attempt to claim one request; S1 states the intended policy that the first claim wins. Enforcement and datastore are undecided.

## Structure & Relationships
Worker A and worker B can act on one request. [inf] Some mutually exclusive claim-resolution mechanism will be needed to enforce the intended outcome; S1 does not specify it.

## Rules & Evidence
| Item | Recorded basis/disposition | Limit |
| --- | --- | --- |
| First claim wins | User-stated requirement in S1 sentence 2 / accepted within fixture | Arbitration algorithm not specified. |
| Logs retained seven days | User-stated requirement in S1 sentence 3 / accepted within fixture | Retention mechanism not specified. |
| Three retries | Proposal in S1 sentence 4 / proposed | “Maybe” is not authorization. |
| Datastore | User statement in S1 sentence 5 / unknown | No selection on record. |

## Open State
**Accepted:** First claim should win; retain logs seven days (fixture statements only).  
**Proposed:** Possibly three retries.  
**Unknown:** concurrency mechanism, datastore.  
**Next step:** Choose a concurrency mechanism and design a verifiable check; approver not supplied.

## Acceptance Checks
| Check | Expected observation | Evidence state |
| --- | --- | --- |
| Simultaneous competing claims | Exactly one winner under specified test conditions | Designed — NOT EXECUTED |

## Coverage
S1 1 → Essentials; S1 2–3 → Rules; S1 4 → Open State; S1 5 → Rules/Open State. All 5 synthetic sentences accounted for; no actual tool or product was built.

## Synthetic example 2 — Handoff profile (abbreviated)

# ROUTE-HANDOFF-01: Claim ownership design return point

**Profile:** Handoff · **Revision:** 0.1.0 · **Status:** Draft  
**Source:** S1 synthetic fixture above; no later correction supplied.

**Goal:** Resolve competing claims on one request.  
**Accepted state (fixture):** First claim wins; logs retained seven days. **Authority:** fictional user statement in S1; no real-world implementation approval.  
**Why:** S1 states the desired behavior; no other rationale supplied.  
**What changed:** No previous revision available.  
**What remains unresolved:** Mechanism, datastore, whether retries will be introduced; three is tentative.  
**Next owner/action:** Owner unknown; choose/test mechanism after receiving design authority.  
**Coverage boundary:** Based solely on 5 sentences of S1; no repository or service read.

---

**Profile templates are illustrative shells.** The full SMEN and provenance contracts, rather than the abbreviated worked examples, govern production conformance.
