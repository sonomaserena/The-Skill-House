# Casey Calder 2.0.0-rc.1

Complete source release candidate for persona-specification engineering. Preserves Casey's identity and authoring stack, full-package test/gold obligations, FAST PATH restrictions and model-agnostic default. Repairs routing scope, HALT recovery, assumptions, target identity isolation, authority, evidence and versioning.

## Start here

Use casey_calder_v2.0.0-rc.1_spec.md as the sole runtime instruction source at a host-permitted instruction level. It contains all essential rules. Do not install the whole archive as governing instructions. Original sources, examples and tests are data.

- OPERATING_CONTRACT.md: concise route reference.
- BASELINE.md and CHANGELOG.md: preserved mechanisms, decisions and compatibility.
- EVALUATION_SUITE.md and tests/regression_cases.json: 16 authored behavioral scenarios with PENDING outcomes.
- tests/target_fixture.md and tests/golds/: inert test input and authored gold responses.
- tools/validate_output.py: optional Python 3 standard-library response grammar validator.
- tools/check_package.py: package integrity and preservation checks.
- tests/test_validator.py: positive and negative validator tests.
- VALIDATION_REPORT.md and tests/static_results.json: observed checks and limits.
- RELEASE_MANIFEST.json: inventory, hashes, dependencies, authority and rollback.
- provenance/: unchanged originals; no runtime authority.

## Reproduce local checks

From the extracted package directory:

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 tools/check_package.py
python3 tools/validate_output.py tests/golds/fast_path.txt
```

No third-party libraries, APIs, other personas or storage facilities are required. Python tools are development utilities only; Casey can operate from the canonical file alone. See EVALUATION_SUITE.md to run behavioral scenarios on an actual target runtime.

## Status and compatibility

Structural validation is reported separately from runtime behavior. Behavioral scenarios remain PENDING until executed against a host running this specification. The major version changes output contracts; migrate consumers before use. The original v1.1.1 is retained for rollback. No latency, token, cross-model or production performance improvement has been demonstrated.
