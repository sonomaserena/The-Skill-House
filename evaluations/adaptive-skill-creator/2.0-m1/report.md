# ASC M1 — engineering closeout

The exact hardened, documented candidate 0e50a65 passed [Validate run 49310882400](https://github.com/sonomaserena/The-Skill-House/actions/runs/49310882400), after initial and hardening runs also passed. The [hardened run](https://github.com/sonomaserena/The-Skill-House/actions/runs/49310654885) executed 91 tests, 15 new M1 methods, zero structural errors and 11 existing advisories. The [observations](observations.json) retain actual emitted content and archive hashes; no generated skill was installed or distributed. The M0 frozen ASC-C17 already required these construction checks before implementation; the detailed M1 verification-plan document records their specific engineering implementation rather than claiming a separate pre-execution freeze.

| Specification M1 gate | Disposition and evidence |
| --- | --- |
| Minimal and resource-rich candidates built twice | Pass; three minimal target profiles and one resource-rich Codex profile, eight builds and eight archives in the repetition fixtures; equal file bytes, manifests and archive hashes within each pair |
| Invalid/hostile fixtures rejected | Pass; all 15 M1 test methods pass, including negative subcases, exact membership, destination isolation and scope checks |
| Protected original assets and behavior unchanged | Source preservation verified by Git tree comparison; original and current ASC entrypoints, metadata, references, checker and assets unchanged. Description-only copy fixture retains all other file bytes, body and metadata. Historical checker exits exercised. No new empirical claim about creator behavior |
| Actual target structure validated | Pass; generic ZIP, Codex ZIP with validated interface metadata and Claude .skill ZIP; inspect names, entry types, lengths and actual contents against validated snapshot. Native install and host behavior not tested |
| Provenance and license review | Pass; selected mechanism review and both exact Apache license blobs retained. No upstream script copied into runtime or executed |

Unresolved: dynamic script behavior, undiscoverable credentials in opaque assets, concurrent filesystem adversaries, native clients, unsupported metadata and full compiler, actual model behavior and activation. These are bounded limitations, not approvals. No M2 implementation, QEP release or integration, new automation, independent agent or paid model call. Existing M0 behavioral acceptance cases remain planned.
