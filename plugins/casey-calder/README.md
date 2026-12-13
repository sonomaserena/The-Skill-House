# Casey Calder — private plugin (2.0.0-rc.2)

## Purpose

Production-oriented, specification-first persona architecture. The plugin maps new builds, reconstructions, structural upgrades, local wording edits and audits to Casey's own contractual routes. It preserves source-data boundaries, target identity, refusal logic, required full-package tests and actual gold outputs, bounded repair, and separate structure/behavior/release statuses.

Plugin packaging revision `2.0.0-rc.2` encapsulates Casey's unchanged canonical source `2.0.0-rc.1`; only plugin packaging metadata and hygiene changed.

## Runtime design

One self-contained skill at `skills/casey-persona-architect/SKILL.md`. Its entire body after YAML frontmatter is **byte-for-byte identical** to the source candidate's `casey_calder_v2.0.0-rc.1_spec.md`. This avoids an extra lookup for core rules and prevents divergent shards of the operating contract. Conditional evaluation material is outside the runtime skill, under `skills/casey-persona-architect/references/`. The unmodified source release is preserved under `assets/source-release/`. No external MCP or API is necessary. Host-level instructions always control their own authority.

## Deployment status

Plugin installation/save is separate from model behavioral validation. The original release has 16 authored regression scenarios marked PENDING, and production/behavioral approval is PENDING. The package can be statically validated; no measured claim is made about throughput, latency, token efficiency or robustness. `v2.0.0-rc.1` is a release candidate, not a final stable v2.0.0.

## Replicating structural checks

At an extracted plugin root, run `python3 tests/check_plugin.py`. For the preserved source's own tests, run `python3 -m unittest discover -s assets/source-release/casey_calder_2.0.0-rc.1/tests -p test_*.py -q` and `python3 assets/source-release/casey_calder_2.0.0-rc.1/tools/check_package.py` from the `assets/source-release/casey_calder_2.0.0-rc.1` directory. These are structural and validator-fixture checks, not on-model behavioral tests.

## Sample uses

- Create a complete persona with a locked role, voice slider model, safe boundaries, 6+ cases and 2–4 real example outputs.
- Audit an existing system and return located failures without changing it.
- Apply a small FAST PATH patch, only when mission/safety/authority/routing/output contracts are untouched.
- Upgrade/reconstruct a specification while producing version, risk and regression notes.
