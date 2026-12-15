# M8 — Comparative benchmark preparation

The [evaluation candidate](evaluation-candidate/adaptive-skill-creator/SKILL.md) retains the held identity and core, with one additional conditional reference. It is a Workshop snapshot, not the active skill or a full native installation. The benchmark runs the prescribed four creators and a current House regression control. The [frozen pilot plan](../../../evaluations/adaptive-skill-creator/2.0-m8/pilot-plan.json) is a one-category public feasibility experiment, not the final qualification suite.

## Offline preparation

In a House checkout with existing dependencies, inspect the exact plan and candidate:

```sh
python -m scripts.asc.m8_pilot inspect
```

The plan records exact source file Git blob identities and archive SHA-256 for the three supplied packages. Prepare a private selection JSON mapping original-1.0.0, openai and anthropic to their exact supplied ZIPs or exact pinned extracted directories. Obtain source snapshots using authorized read-only access if archives are not locally present. Do not change the frozen source files or substitute newer upstream versions. Candidate and House control use the verified local checkout.

```sh
O=$(mktemp -d)
python -m scripts.asc.m8_pilot prepare /private/source-selection.json "$O/packets"
```

This prepares five packets and an eleven-slot pending record; no calls occur. Only each packet's messages fields are given to its executor. The common protocol is text-only; record unavailable resources honestly, and do not execute upstream code. No answer key or downstream input is supplied at the creator stage. Keep captures and transcripts in the existing private custody location.

## Runtime and capture

The operator must preflight the actual authenticated CLI, exact model, settings, matched budget, no tools/network, zero charges, stop on overage and full capture without auto-resume. Freeze the concrete grant tied to plan hash and ASC-D37 before any call. No calls if this cannot be verified. Up to eleven single attempts: five creators, five generated-skill downstream and one no-skill downstream. A malformed or incomplete creator capture blocks its downstream slot. No retries, silent stitching or repair. Do not expose the grader's expected output.

For each actual captured creator output, record plan_hash, packet_hash, variant, mode (fresh-external), runtime, output_sha256, transcript_sha256, complete, resumed and overage in a private JSON capture record. These are operator attestations, not independent runtime verification. Use the actual full raw output and transcript, not a reconstruction or authored replacement:

```sh
python -m scripts.asc.m8_pilot downstream asc-2.0 --creator "$O/packets/asc-2.0.json" --capture /private/capture.json --output /private/creator-output.txt --transcript /private/transcript.txt
python -m scripts.asc.m8_pilot downstream no-skill
python -m scripts.asc.m8_pilot grade /private/downstream-output.txt
```

Send only messages, not variant metadata, and preserve exact input/output and raw transcripts. Grade every creator against frozen criteria using quoted evidence, review critical vetoes, and report downstream mechanical checks separately from creator judgment. Mark nonconforming/missing slots explicitly; report observed denominators and limitations. No independent or superiority claim. A complete full benchmark still requires six-category pilots, a separate final freeze with independent held-outs, repetitions where justified and authorized, and a consolidated budget decision. Preserve QEP operational suspension. See [preparation report](../../../evaluations/adaptive-skill-creator/2.0-m8/preparation-report.md) and [observations](../../../evaluations/adaptive-skill-creator/2.0-m8/preparation-observations.json).

## Data pilot result

The frozen data pilot ran on 2026-12-15 under grant `steward-2026-12-15-asc-d37-m8-data-pilot`. See the [pilot report](../../../evaluations/adaptive-skill-creator/2.0-m8/pilot-report.md). Two lessons apply to the remaining category pilots. A 4,096-token cap that includes hidden reasoning is too small for the largest creator package, and the CLI's continuation cannot be switched off, only detected. A downstream brief the model already solves without a skill cannot separate conditions.
