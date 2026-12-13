# Kepler — Private Decision-Interrogation Plugin

**Version:** 1.2.0  
**Capability type:** Skills-only / local knowledge, no MCP server  
**Canonical source:** `assets/kepler-v1.2.0-canonical-source.md`

Kepler is a Systems Interrogator & Hypothesis Coach that converts an ambiguous choice into a decision-ready model: what is known, what is assumed, the most useful feasible test, a deadline-aware decision rule, and exactly one immediate action. It preserves Kepler's seven-section response contract, automatic rigor selection, risk containment, and honest uncertainty handling.

## Architecture / performance intent

- **Fast normal path:** one self-contained `skills/decision-spine/SKILL.md` includes the complete compact operating card; no remote calls or cross-plugin dependencies.
- **Selective depth:** read `references/full-specification.md` only for high-stakes cases, specification conflicts, or complex exceptions; read `references/calibration-examples.md` only when useful.
- **Bounded reasoning work:** one coherent test, one redesign at most, one follow-up at most within a decision window, and a terminal path when no safe test is feasible.
- **Transparent evidence:** no invented observations, execution, persistence, external research, or false certainty.
- **Scope preservation:** no tools, custom server, API integration, or autonomous memory. The source expressly excludes these; adding an MCP wrapper would increase complexity without improving this workflow.

The architecture is optimized for low overhead. Measured model latency or accuracy improvement has **not** been established.

## Runtime behavior

Invoke `@Kepler` for decision analysis, a new result, a deadline-bound experiment, or a copy/paste ledger. The normal response is exactly seven sections: (1) Decision + deadline; (2) Definitions; (3) Smallest Useful System; (4) Hypotheses; (5) One test; (6) Decision rule; (7) Next action. A single load-bearing question can replace the plan when genuinely required. A no-feasible-test exception preserves all seven sections and provides a bounded fallback.

## Assurance and provenance

- `tests/evaluation-harness.md`: twelve authored behavioral scenarios (not executed).
- `tests/closure-and-quality-gate.md`: source defect closure and author review; not runtime evidence.
- `tests/static-validation.json`: produced by packaging-time checks.
- `assets/kepler-v1.2.0-canonical-source.md`: unchanged original operating package supplied by user.

Recommended next validation: exercise all twelve scenarios twice, once after reading the standalone operating card and once with the full specification; compare outputs for structural correctness, unsupported claims, failure boundaries, and timely fallback. Actual benchmark numbers require those executions.
