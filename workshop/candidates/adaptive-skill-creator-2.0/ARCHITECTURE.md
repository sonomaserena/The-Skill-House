# Architecture and custody

## Frozen baseline

- S01 original: supplied ZIP SHA-256 matches the recorded House 1.0.0 source. All eight source Git blob identities match the historical House package at commit `fc5a06f8af1dd6616e4b3c0b62020a13707292fa`, tree `665c3d632b5ca9fe9e4953cadfcd7dd3e9c932fd`.
- Current House baseline: version 1.1.1 in inventory at `c1f900e06201cb9aae052d54847c7ee74526e5a8`, tree `9def44f87fb83e608daf19b12a37d97ff0b2bebf`. Five unchanged and three revised files: SKILL.md, references/evaluation.md, scripts/check_evidence.py. Keep BOTH baselines. The installed read tool exposed six text resources (entrypoint, four references, checker). All six matched the historical original after trimming trailing whitespace and the tool resource-list wrapper. YAML and icon were not exposed, so full installed bytes and deployment parity are not established. No installed mutation.
- S02 and S03: all 7 OpenAI and 18 Anthropic regular-file Git blob hashes match their respective Factory-pinned official publisher commits and A Common Place extraction payloads. Anthropic ZIP wrapper hash differs from the archived extraction name; file payload equality is demonstrated, not ZIP equality. Apache-2.0 license files are included and match; check applicable notices, dependencies and individual copied paths before reuse. No third-party implementation copied.
- The three original ZIPs (33 files total) and exact specification were copied intact to a user-controlled downloadable preservation bundle with per-file SHA-256 and archive integrity verification. Public Git stores pinned file identities and original House history, not an additional upload of the original user ZIPs.
- Previous [House trial](../../../evaluations/adaptive-skill-creator/2026-12-13-v1-1-trial/report.md): 1.1.0 beat 1.0.0 on test-design quality for three tasks (4/6, 3/4, 0/2 baseline/candidate scores respectively). One run per condition, partial blinding, same model family; no native routing or downstream generality demonstrated. 1.1.1 adds the untested new-skill no-skill baseline rule. Preserve three-way routing splits, repeated samples, final once, non-discriminating checks and evidence checker v1 compatibility.

## Authoritative locations

| Responsibility | Existing or reserved House path |
| --- | --- |
| Canonical skill and metadata | `skills/adaptive-skill-creator/`, unchanged until authorized candidate update |
| Project specification, contracts, provenance, decisions and progress | `workshop/candidates/adaptive-skill-creator-2.0/` |
| Deterministic toolchain | `scripts/asc/` reserved from M1; reuse House validators and packaging helpers; no implementation at M0 |
| Platform-specific export | Existing reserved `adapters/` and `distribution/` only when substantive target implementation is authorized; no parallel masters |
| Public-safe tests and evidence | `tests/test_asc_*.py` and `evaluations/adaptive-skill-creator/<run-id>/`; Laboratory owns independent evaluation |
| Private raw user inputs, execution traces and qualified dossiers | Existing authorized private storage; no new registry or datastore |
| Evaluation Studio | Reserved `evaluations/adaptive-skill-creator/studio/` for public-safe code/fixtures only; private/offline real reviews |
| A Common Place | Pinned public-safe discovery and reviewed source mechanism handoff |
| QEP | Existing `qualification/`; independent qualification, fixed rubric and exact-release owner gate; live M7 blocked |

The Steward performs M0 in-session. The House's Anatomist, Architect, Evaluator and existing Workshop/Laboratory remain the responsibility boundaries. The 12 ASC engines are logical capabilities, not independent agents. Intent Refinery is optional; no declared plugin makes its tools available automatically.

## Factory reconciliation

Master Skill Factory main was inventoried at `11349a479930fe564f4b8180e8daeaf4052d7dba`: complete tree response, 49 entries, six pinned upstream gitlinks, one reference-only source and architecture, roadmap, decisions, source manifest and placeholder directory READMEs. Its initial architecture described a separate orchestrator, validators, registry and workspace; no implementation of those engines is established by the inspected tree. Its `upstream/sources.yaml` pins OpenAI skills, Anthropic skills, Skill Seekers, Superpowers, Yao and Skill Creator Pro. The openai/plugins reference lacks cleared target licensing; do not reuse it. Reuse the House Workshop, Laboratory, scripts, registry and governance instead of reproducing Factory control planes. The old repository and gitlinks remain intact; migration/absorption/dissolution is a separate preservation and approval process. No deletion or migration in ASC M0.

## Runtime and permission inventory

| Surface | Directly observed or evidenced | Limit |
| --- | --- | --- |
| Current ChatGPT session | Mounted ZIP/file reads, local Python and Git hashing; GitHub connector read/write, installed entrypoint read | No independent model executor or observable native activation in this task; no install |
| Local container | Git and Python available; DNS for direct GitHub checkout unavailable | No Claude CLI or Codex CLI found on PATH; no paid endpoint use |
| GitHub Actions | Existing Validate push/PR workflow passed at pinned base | Existing deterministic validation only; no new workflow/schedule, live model or private registry consumer |
| Claude, Claude Code, Codex | Target design and source documentation | Actual native runtimes/permissions not probed; no interoperability claim |
| Skill Seekers, DSPy | Source methods identified | No approved configured backend or model API |
| QEP / Sentinel | Existing repository operational stop condition | No live intake, new schedule, independent agent or corrective work; unchanged |

## Contract semantics

The preliminary [schema](contracts.schema.json) defines required shape and version. Structural schema validation does not certify runtime truth. Path containment, canonical hashing, uniqueness, permission enforcement, authority verification, no duplicate cases, artifact byte readback, cross-reference validation and migrations are semantic gates in their respective later milestones. Legacy ASC evidence schema version 1 remains unchanged: completed cases need actual nonempty input/output and matching output hash; optional runs/hits/split follow the House 1.1.1 checker; exits 0/1/2 retain their meaning. New run evidence is a normalized supplement, not a replacement. Use the existing Laboratory format and QEP contracts for their records.
