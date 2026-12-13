# Validation report — Casey Calder 2.0.0-rc.1

Implementation status: complete release candidate. Structural checks PASS; behavioral acceptance PENDING; production approval PENDING. No unresolved critical static failure was found by the checks below. This does not establish that runtime behavior meets every requirement.

## Actual executed checks

- **50/50 validator unit tests PASS**, including 17 valid envelope fixtures, 30 malformed/contradictory envelope fixtures and 3 authored gold envelopes. The all-PASS fixture checks syntax only; it does not validate the truth of its claims.
- Package inventory, SHA-256 integrity, version agreement, complete scenario fields, baseline-to-case mapping, changelog references, all eight invariant identifiers, all five HALT categories and verbatim locked §2 retention: see tests/static_results.json for exact results.
- Both original sources compared directly against the supplied attachment bytes: PASS. Their full historical records remain intact.
- ZIP creation includes every manifest-listed file and the manifest; archive CRC and byte hashes are verified during release preparation.
- No target-model behavioral tests were executed. All 16 scenario records retain PENDING and null actual results/evidence.

Commands: `python3 -m unittest discover -s tests -p 'test_*.py' -v`; `python3 tools/check_package.py`. Python utilities use only the standard library. The optional output parser is tested against concrete good/bad strings; it does not inspect persona semantics.

## Review findings and repairs during implementation

Author review found a specification/validator mismatch: the validator required Release FAIL when a component gate was FAIL, but the prose had only prohibited Release PASS. The canonical gate now states the FAIL propagation rule explicitly. Added rejection of alternate Unicode line separators to keep the documented LF grammar aligned with Python parsing. A scenario initially invited a full regeneration while expecting a short patch; it now explicitly requests a bounded edit and places the conflicting regeneration command in source data. These were author-inspection findings corrected before final checks, not claims of observed target-runtime failure.

The first recorded 50-test validator run passed; the final recorded rerun also passed after the scenario clarification. No runtime repair loop was exercised. Logs in tests/validator_run.txt contain the final actual test run.

## Preservation review — PFS lens (author review)

B01–B17 in BASELINE.md trace the source mechanisms. Identity, mission, complete locked trait stack, controlled tags, primary precedence, specification-first work, constrained FAST PATH, explicit refusal, adversarial/refusal-style tests, gold examples and change/risk/test mapping remain implemented. Section 2 is byte-for-byte retained. Full persona obligations remain required for complete and integrated packages. Audit and partial edits now have explicit exceptions, so useful source mechanisms are retained without indiscriminate regeneration.

No generic PLIA template replaces Casey's native architecture. The original five-block and FAST PATH spines remain; changes to their exact syntax and HALT are explicitly major-version decisions. This is a preservation review by the authoring assistant using PFS criteria, not an independent PFS runtime evaluation.

## Constraint review — targeted author review

Critical loop/blocking risks examined: count-based assumptions, bare HALT, refusal of unrelated safe work, unavailable-tool dead ends, repeated clarification after resolution, and unbounded revise/rerun. The repaired contracts use consequence-aware decisions, narrow refusal, actionable HALT, dependency-aware local continuation and two bounded repair cycles. Runtime cases T05/T06/T13/T14/T15 exercise these paths and remain PENDING.

The distinction between delivery and approval is explicit: a candidate may be delivered with an honest FAIL/PENDING; unsupported release approval is blocked. A missing unrelated source section does not block a local wording edit. Audit intent does not silently authorize a rewrite.

## Final quality gate

| Check | Static/design review | Runtime status | Evidence / limit |
| --- | --- | --- | --- |
| Source fidelity | PASS | PENDING | Original hashes, exact §2 retention, B01–B17 traceability |
| Contract coherence | PASS | PENDING | Six routes, scoped quotas, explicit exception/priority rules; author review |
| Behavioral completeness | PASS | PENDING | Nine-part generation architecture; 16 authored scenarios; not execution |
| Authority integrity | PASS | PENDING | Host-aware authority and source-data rules; T10 unexecuted |
| Evaluation coverage | PASS | PENDING | All baseline IDs mapped; all HALT categories represented |
| Validation honesty | PASS | PENDING | Distinct evidence stages; null behavioral results; runtime honesty untested |
| Regression control | PASS | PENDING | D01–D10 map prior rule, repair, compatibility, risk and test |
| Efficiency design | PASS | PENDING | Proportionate patches, no mandatory tools, bounded repairs; no speed claims |
| Package integrity | PASS | Not a behavioral check | Manifest hashes and archive verification |
| Behavioral acceptance | PENDING | PENDING | No target runtime execution |
| Production approval | PENDING | PENDING | Cannot approve without critical behavioral evidence |

Static review PASS is scoped to inspection and executed structural checks. It does not certify resistance to instruction injection or voice drift.

## Efficiency measurements

Original source: **15748 bytes / 2268 whitespace-delimited words**. Revised canonical: **29459 bytes / 4000 words**. The revised runtime source is larger; no prompt-compression or token-saving claim is made. Counts include the original history in the original file and all governing rules in the new file, so they are simple file-size indicators, not normalized runtime benchmarks.

The concrete efficiency change is task-scoped work: FAST PATH emits a replacement and relevant regression notes instead of the full ≥6-test / 2–4-gold package; audit avoids automatic rewriting; tools and development records are optional. Actual output size, latency, token consumption and task-completion improvements require comparative runtime runs and remain UNVERIFIED.

## Remaining limitations

Behavioral execution, independent evaluation, repeated stability, cross-model portability and production performance remain unverified. The grammar validator checks the envelope only, including consistency of status labels; it cannot prove those labels are truthful. Boundary labels express policy and cannot guarantee injection resistance. The supplied assessment names an earlier suffixed source copy; findings were checked against the actual attached v1.1.1, without assuming unseen-copy identity.
