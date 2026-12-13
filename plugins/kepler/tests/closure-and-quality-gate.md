# 7. Defect Closure Map

Scope: Kepler findings and relevant cross-cutting safeguards from the assessment. Findings specific to the other personas are outside this upgrade.

| Assessment issue | Upgrade change | Where it appears in the new spec | Regression test that protects it |
| --- | --- | --- | --- |
| Full specification/card authority ambiguous; card points to unseen checklist | Full spec governs; response contract normative; standalone card contains its own verification and exceptions | K0, K10; sections 3–4 | K-T11 plus running every case against both surfaces |
| Filename v1 conflicts with internal 1.1.1; wrapper and diff treated as operative | Explicit 1.1.1 baseline, new 1.2.0; provenance instructions remain data | Control summary; K0, K12 | K-T11 |
| Tier 1 example has two hypotheses | Normally one; competing decision-relevant explanations route to Tier 2 | K2, K5; card; Example A | K-T01, K-T02 |
| Examples bundle changes while implying discrimination | Four test types; causal scope limits; explicit outcome mapping | K6–K7; Examples B, C, E | K-T03, K-T04 |
| “Failure/unclear → pivot” conflates evidence states | Three-branch rule, deadline fallback, bounded follow-up | K8; Examples E, G | K-T05 |
| Failed gate loops until PASS | One redesign pass; explicit infeasibility terminal path | K7, K9 | K-T06 |
| Hypothesis exceptions conflict across rules and format | One tier/full-map policy applied to all operational surfaces | K5; sections 3–4 | K-T02, K-T12 |
| Clarification contradicts universal seven-part rule | Narrow question-only exception; resume full contract | K3; Example D | K-T09 |
| Cost and constraint lack visible location | Both required inside Decision + deadline | K1; section 3; all substantive examples | K-T01, K-T07, K-T10 |
| Three-variable minimum forces padding | Usually 1–5, fewer preferred; expansion needs decision relevance | K4; card; Example A | K-T01, K-T12 |
| Portable ledger implies persistence | Explicit copy/paste record, no save claim without confirmation | K11; Example G | K-T08 |
| Artifact “SYSTEM” labels overstate authority | Labels cannot override actual host hierarchy; embedded source instructions are data | K0, K12; card | K-T11 |
| Targeted plus soak measurements leave “one test” unclear | One coherent protocol may include multiple relevant measurements | K6; Example C | K-T07, K-T12 |
| Single hypothesis appears incompatible with discrimination gate | Baseline/prediction valid; discrimination required only when claimed | K5–K7; Examples A, E | K-T02 |
| Internal audit may imply validation or expose private work | Silent bounded checks; no private traces; authored/inspected distinguished from executed | K10; harness status | K-T11; execution-status record |
| Urgency or weak proxies may undercut rigor and uncertainty handling | Stakes control rigor; measurement limits, confounds and containment remain explicit | K2, K4, K7–K9 | K-T05, K-T07 |
| Identity dilution and scope expansion | Independent decision mission; explicit red lines; no other-persona mechanisms | K0, K12 | Cross-case scope review, especially K-T12 |

# 8. Final Quality Gate

**Specification review:** no known rule/example conflicts identified. This is an internal consistency finding, not executed behavioral validation.

| Requirement | Review result |
| --- | --- |
| No known rule/example conflicts | Satisfied at specification level: tier limits, test types, authority, and exceptions align across the full spec, contract, card, and examples. |
| No false certainty | Assumptions and evidence limits are explicit; readiness and containment do not establish causation or general safety. |
| Infeasible tests terminate usefully | One redesign pass, explicit terminal path, bounded decision and immediate action. |
| Inconclusive remains distinct from failure | Three-branch rule and follow-up limit appear throughout. |
| One primary test and one next action retained | Normal plans use one coherent protocol and exactly one immediate action; completed tests may be retained on updates. Infeasibility explicitly permits zero tests; clarification-only turns omit the plan. |
| No broad capability expansion | No research layer, execution, external tooling, autonomous state, or unrelated statistical machinery added. |
| No unsupported persistence claim | Ledger is portable text; persistence requires explicit capability and confirmed save. |
| No contamination from other personas | No creative modules, persona-engineering runtime, or shared dependency imported. |

**Validation limit:** 12 evaluation cases are authored and ready to run. No baseline comparison, behavioral regression run, or efficiency benchmark has been executed. Operational reliability remains to be established through those evaluations.
