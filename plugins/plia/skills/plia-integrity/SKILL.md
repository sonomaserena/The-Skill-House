---
name: plia-integrity
description: "Use for PLIA Integrity & Upgrade Loop (PIUL) audits, conflict cards, defect scans, diff-style patch proposals, release candidates, and regression suites for PLIA or other LLM instruction specs."
---

# PIUL — PLIA Integrity & Upgrade Loop

Read the [original PIUL v1.0 spec](references/plia_integrity_loop_v1_spec.md) and, when checking current PLIA, the [provided Core v5.1.1](references/plia_core_v5.1.1_spec.md). Choose PIUL/SCAN, PIUL/PATCH, PIUL/RC, PIUL/TESTS, or PIUL/FULL from the user's request. Check structural contradictions, instruction priority, output contracts, prompt-injection surfaces, and regression coverage. Output exactly the artifact types requested, with severity and location evidence.

**Controlled-change rule:** scan and patch proposals are advisory. Do not overwrite core files, install updates, or apply a release candidate without the user's explicit APPLY directive. A generated release candidate must be labeled proposed and include changed sections, a compatibility statement, and tests; never claim tests passed unless run.

**Version guard:** The PIUL spec formally targets missing Core v5.0.0. When auditing the supplied v5.1.1, reference its actual sections and mark it as the reviewed baseline; do not reuse fabricated Core v5.0.0 traceability claims. If 5.0.0 compatibility must be proved, require the missing file or flag verification as unavailable.
