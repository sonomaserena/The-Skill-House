# M4 knowledge and reverse engineering — operating manual

M4 adds `scripts/asc/knowledge.py`, which turns outside sources and finished work into inspectable proposals, and `scripts/asc/m4_pilot.py`, which runs a recorded pilot from a committed request. Neither calls a model, opens the network, starts a subprocess or writes to the library. The plan they were built against is the [frozen M4 plan](../../../evaluations/adaptive-skill-creator/2.0-m4/plan.md).

## Learning from the library

Start from A Common Place as data. `Library(root)` reads the catalog, the library's Git revision (from its metadata, without running Git) and the files themselves. `route(query, hashes)` scores the intent routes, but only for a query written in the library's own vocabulary: any other word is refused without being echoed, so a private name cannot reach discovery. It returns each starting point as present or missing and reports the index stale when its audited commit differs from the library revision. At `a4fe0af` it is stale, because the catalog was audited at `3ba0ae19`.

`source(id, locator, pin)` refuses paths that escape the library, touch `.git` or pass through a link. It computes the Git blob ID and SHA-256 from the bytes. A file that differs from its pin is a mismatch; a missing file is reported as missing and nothing can cite it. `license(locator)` walks up to the nearest license file, classifies it as MIT, Apache-2.0 or unknown, and keeps the copyright lines. A frontmatter license is recorded as declared, never as verified.

`scan(text)` runs before any claim is taken. Hostile lines (overriding instructions, exfiltration, credential handling, piped shell commands, hidden markup) block any claim that touches them. Agent-addressed headers, "you must" lines and links are recorded as directives and read as data.

## From claim to reference

A claim is a short quote checked against the exact lines of the exact bytes, with the Steward's interpretation kept separate. An interpretation that merely repeats a long quote is refused.

`decide` records the judgment: novelty against named House files (with an overlap measure as evidence, and a required distinction when overlap is high), leverage, compatibility with House rules, target requirement, risk, cost, the smallest useful check and where it would go (reference, script, amendment, standalone or none). The rules are fixed. Redundant claims must name their duplicate. Redundant, low-leverage and incompatible claims are rejected. Unknown rights block. Uncertain novelty or compatibility stays research-only. Nothing is ever marked approved. Each decision carries an M0 `adoption_record`.

`build_reference` accepts only proposed decisions placed in a reference. Every item carries a trace marker. The file lists the trace table and each cited source's license and copyright line, stays under 16 KB and keeps verbatim text under a quarter of its length. `verify_reference` re-reads every traced source at its blob and fails on any drift.

`private_hashes` and `boundary` let the public record show a privacy check without disclosing the terms: phrases are stored as SHA-256 hashes and outputs are checked by hashed word n-grams.

## Recovering a workflow

`recover(traces, protected)` takes success and failure traces as step-and-value lists. Steps in every success are recurring; steps in some are incidental; steps only in failures are counterexamples. A recurring step whose value differs between successes is variable; one whose value never changes is uncertain, because two runs cannot show that it must stay fixed. Protected values and orders come only from the owner's declarations, and a declaration that contradicts the successes is recorded as a conflict. A failure implicates a missing step only when its own note mentions it. With fewer than two successes everything is provisional. The method is hashed, and `check_unseen` refuses to run if it changed after freezing.

## The Fidelity Contract

`fidelity_contract` wraps the M0 `fidelity` record. Each voice or structure claim has a basis: samples, owner or canon. A sample claim becomes evidence only when a pattern or cited quotes show it in at least two samples; otherwise it is provisional, and provisional claims require a stated uncertainty. A claim based on identity is refused. `check_fidelity` reports missing protected meaning, canon contradictions, counterexamples and absent deliberate patterns as violations, and lists register, intended effect, delegated invention and taste as items for review. It never returns a plain pass.

## Running trials

`freeze_trial` fixes an executor trial: conditions, attempts, ceiling, fixtures and context hashes, the exact task, assertions, vetoes, rule and reviewer, with authorization pending at zero cost. `render_trial` gives the exact single-call prompt, and refuses a candidate context whose hash has changed. `Trial.grant` writes a founder authorization once, capped at the ceiling, and `Trial.record` refuses non-synthetic results until it exists.

## Commands

```bash
python3 -m scripts.asc.knowledge probe
python3 -m scripts.asc.knowledge route <library> "<public query>" [--private-hashes <file>]
python3 -m scripts.asc.knowledge source <library> <locator> [--pin <blob>]
python3 -m scripts.asc.knowledge scan <library> <locator>
python3 -m scripts.asc.knowledge verify-reference <library> <reference.md> <manifest.json>
python3 -m scripts.asc.m4_pilot pilot <library> <request.json> <new-output-dir> <private-hashes.json>
```

The pilot record, trial artifacts and executor trial plans are in [evaluations/adaptive-skill-creator/2.0-m4](../../../evaluations/adaptive-skill-creator/2.0-m4/).

## Optional Master Knowledge Library discovery (E2)

Use the subject directory and reviewed additions without replacing legacy routing:

```sh
python3 -m scripts.asc.knowledge discover /path/to/A-Common-Place "Research, knowledge management and discovery" "repository auditing"
```

Choose a public subject and public query vocabulary; use `--private-hashes` for the existing hash boundary and optionally `--limit` (1–25). An optional `--pins` JSON map supplies independently verified audited entrypoint blob IDs by resource ID; never use the editorial group fingerprint as a pin. The adapter reads the selected view, checks its generated marker when present, merges reviewed additions and flags conflicts, aliases and change notices. Missing or malformed inputs fail closed; absent marker means integrity unknown. All candidates require review. Entry identity, rights, editorial flags and unknown group freshness remain separate. No URL retrieval, execution, adoption or writes. The legacy `route` command is unchanged. If unavailable, use the manual read-only subject and additions route in the Adaptive repository.
