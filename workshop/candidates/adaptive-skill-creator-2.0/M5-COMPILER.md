# M5 — Canonical Skill IR and compiler

The compiler is a local deterministic utility in [scripts/asc/compiler.py](../../../scripts/asc/compiler.py). It reuses M1's validation, package writer and resource rules. Its input is a version 2 envelope with four keys: schema_version (2), kind (compiler_ir), contract (the entire M0 v1 skill IR), and packaging (explicit description, interface, frontmatter, dependencies and notice_paths). Behavior rules are the ordered, authored Markdown blocks. Do not edit generated instructions as a separate master.

## Use

From the House checkout with existing development dependencies installed, set a scratch output path outside the checkout. The example is intentionally synthetic.

```sh
E=evaluations/adaptive-skill-creator/2.0-m5/example
O=$(mktemp -d)
python -m scripts.asc.compiler probe codex
python -m scripts.asc.compiler build "$E/canonical.json" codex "$E/resources" "$O/codex"
python -m scripts.asc.compiler validate "$E/canonical.json" codex "$E/resources" "$O/codex"
python -m scripts.asc.compiler package "$E/canonical.json" codex "$E/resources" "$O/codex" "$O/editorial.zip"
```

Choose generic, codex or claude as the target. The output contains canonical.json and compiler-report.json outside the runtime package, a verified workspace with candidate-manifest.json, and an archive. A blocked target has only the two sidecars. For actual private inputs, keep the scratch location private. Exit codes: 0 for successful structural operations, 1 for rejected/malformed input, 2 for blocked or unsupported operations.

To migrate a v1 IR, supply a separate JSON document containing all five packaging fields. The CLI prints the v2 envelope; redirect it to a new private file. The split command emits both original parts. Neither operation guesses missing values.

```sh
python -m scripts.asc.compiler migrate IR-v1.json packaging.json
python -m scripts.asc.compiler split canonical.json
```

## Authority and loss

Target declarations in the canonical IR must name the current adapter version 2.0.0-m5. The local profiles cover portable instructions and resources; Codex additionally supports explicit OpenAI interface metadata. A capability's dependency and permission class must match that limited profile. Unknown mandatory capabilities block; optional ones require a specific fallback. Degraded targets report every declared and computed loss. The compiler never grants tools or installs packages. Native execute_case and observe_activation return unsupported; the probes report structural capability only.

Verification requires the original canonical record and resource bytes. It rebuilds the expected content and archive digest, checks generated workspace, manifest, sidecar and report, and refuses divergence. Reconcile changes into the canonical record and regenerate. This is byte/text preservation, not a behavioral guarantee. Scope, provenance, license declarations, acceptance IDs and lineage stay in the external canonical record. Existing v1 contracts are unchanged.

See the [frozen plan](../../../evaluations/adaptive-skill-creator/2.0-m5/plan.md), [example](../../../evaluations/adaptive-skill-creator/2.0-m5/example/canonical.json), [observations](../../../evaluations/adaptive-skill-creator/2.0-m5/observations.json) and [closeout](../../../evaluations/adaptive-skill-creator/2.0-m5/report.md).
