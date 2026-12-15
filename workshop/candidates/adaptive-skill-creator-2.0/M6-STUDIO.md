# M6 — Evaluation Studio

The [local operator](../../../scripts/asc/studio.py) produces a self-contained offline reviewer page and separate revealed evidence view using the [trusted viewer assets](../../../evaluations/adaptive-skill-creator/studio/viewer.html). No server, external dependencies or model calls. Existing Laboratory workspaces stay unchanged. Use an explicit selection JSON file outside the checkout. For example, select two historical public-safe M4 records using the same adapter that was tested:

```json
[
  {"historical": "asc-m4-t1-technical", "attempt": 1},
  {"historical": "asc-m4-t2-creative", "attempt": 1}
]
```

For a private Laboratory workspace use an object with laboratory (its local directory path) and pair (the frozen pair ID). Select up to 32 distinct plan/pair combinations; the overall page payload is capped at 2 MiB. Missing sides appear in inventory but cannot be reviewed as a complete pair.

## Operator workflow

```sh
python -m scripts.asc.studio inventory /tmp/selection.json
python -m scripts.asc.studio prepare /tmp/selection.json /tmp/asc-review
```

Open review.html from the new private directory in a local browser. Share only that HTML file with a reviewer, never operator.json. The review includes the frozen task and input, A/B outputs, assertions, vetoes, quote evidence, preference and notes. Fill every selected pair, identify reviewer role and limitations, and download the feedback JSON. Nothing is automatically uploaded or stored in a remote service. Export before closing the browser; unsaved edits are in memory only.

```sh
python -m scripts.asc.studio commit /tmp/asc-review /tmp/studio-feedback.json
python -m scripts.asc.studio export /tmp/asc-review /tmp/asc-revealed --historical-routing
```

Use --routing with an existing local Routing workspace instead of --historical-routing if desired. Open evidence.html locally. The exported evidence.json is schema-checked and retains original normalized records and review separately. A/B identities are revealed only after feedback is validated and committed. The operator may retrieve an exact evidence file by plan hash, pair, baseline or candidate, and item (output_ref, transcript_ref, record_ref or fragment_ref):

```sh
python -m scripts.asc.studio retrieve /tmp/asc-review PLAN_HASH PAIR baseline output_ref /tmp/output.bin
```

Private historical transcripts absent from the checkout remain unavailable in this adapter. The evidence view gives their recorded hash and custody limitation. Do not publish actual reviewer pages, export files or private inputs. Use owner-controlled private storage. See the [Studio contracts](../../../evaluations/adaptive-skill-creator/studio/contracts.schema.json), [frozen plan](../../../evaluations/adaptive-skill-creator/2.0-m6/plan.md), [observations](../../../evaluations/adaptive-skill-creator/2.0-m6/observations.json) and [closeout](../../../evaluations/adaptive-skill-creator/2.0-m6/report.md).

The Studio is a review and evidence surface. It cannot grant qualification, approval, native activation or independent review. The local operator retains access to the blind key and may see identities in output text; masking alone is not independence. Current browser testing is Chromium on CI, not an installed or hosted mobile experience.
