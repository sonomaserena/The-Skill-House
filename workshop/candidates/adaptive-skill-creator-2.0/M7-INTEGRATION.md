# M7 — Pending handoff and integration boundary

The [integration module](../../../scripts/asc/integration.py) prepares a private local pending handoff, not a submission. It reuses the existing compiler and M0 release_handoff schema. The only command-line operations are probe, prepare and verify. There is no production transport, credential argument, release operation or database destination.

From the repository, with the existing development dependencies, build the public-safe M5 example into an isolated scratch directory:

```sh
E=evaluations/adaptive-skill-creator/2.0-m5/example
O=$(mktemp -d)
python -m scripts.asc.compiler build "$E/canonical.json" generic "$E/resources" "$O/build"
python -m scripts.asc.integration probe
python -m scripts.asc.integration prepare "$E/canonical.json" generic "$E/resources" "$O/build" previous-fixture-release "$O/handoff"
python -m scripts.asc.integration verify "$E/canonical.json" generic "$E/resources" "$O/build" previous-fixture-release "$O/handoff"
```

The rollback argument must match the canonical parent release reference, or none:new-candidate when absent. The handoff contains canonical.json, compiler-report.json, candidate-manifest.json, the exact archive, and handoff.json. The four evidence refs bind the copied bytes. Verify requires the authoritative input, resources and compiled workspace and refuses altered bytes, scope, permissions or identity. Keep all actual private materials outside Git in approved private custody. The proposed Workshop namespace and content identity need real QEP reconciliation; do not send it to a live registry or substitute it for a native release or registered package Git tree.

## Synthetic integration and remediation

The test-only exercise_fixture function accepts designated synthetic fixture records and manifests, an explicit synthetic marker and fixture operator role, and memory as the only destination. It creates and destroys a fresh in-memory registry using existing QEP services. It cannot accept a database handle or transport. The successor_scope function produces a proposal, not an approval. It requires stable identity, distinct content, rollback to exact parent, manifest digests, bounded changed paths, protected checks, explicit affected criteria and no inherited score. Existing QEP services enforce synthetic owner approval and reassessment. Local role strings are not production authentication.

The real QEP case remains pending. Existing registered House event detection remains in scripts/qep_development_events.py. Production namespace mapping, access control, delivery, qualification and release authority stay with QEP; no additional registry or automation is created. See the [role map](M7-BOUNDARIES.md), [frozen plan](../../../evaluations/adaptive-skill-creator/2.0-m7/plan.md), [observations](../../../evaluations/adaptive-skill-creator/2.0-m7/observations.json) and [report](../../../evaluations/adaptive-skill-creator/2.0-m7/report.md).
