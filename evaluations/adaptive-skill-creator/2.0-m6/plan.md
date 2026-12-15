# ASC M6 — frozen Evaluation Studio plan

Date 2026-12-15. Base 984d61954bbb05c44e8c91ca4b0aabcf4774459d, M5 closed under ASC-D39. ASC-D37 covers this milestone. Freeze before implementation. Implement master specification section 9.1 and M6, using existing Laboratory and routing records; preserve their evidence and authority.

## Design

- Offline, self-contained HTML reviewer packet plus separate local Python operator utility. No server, browser network, external fonts, scripts, arbitrary HTML output, telemetry or automatic uploads. The packet contains only A/B text, prompt, shared input, frozen assertions, veto identifiers and opaque plan/pair/packet bindings. Identity key, version hashes, raw transcript, grades, cost and timing remain in the operator workspace until review is committed. Browser exports feedback JSON; operator verifies and imports it into a new studio review record. The review is separate from model grades, with self-reported reviewer role. It never modifies earlier evidence. Reveal and evidence export occur only after a validated, write-once review; include mapping and exact candidate hashes, actual output refs, known metrics, grades/failures, and line diff.
- Explicitly select Laboratory workspaces and pairs; no recursive scanning or arbitrary file serving. Use existing frozen plan validation and capture integrity. Select multiple runs by plan hash plus pair id, avoiding collisions across runs. Distinguish synthetic fixtures, in-session and fresh-external records. Missing captures or artifacts produce unavailable rows, never fabricated results. Reject inconsistent/tampered records for review. Limit packet and text sizes; path containment and no links; generated private outputs outside House checkout and source workspace. Raw evidence references are inert paths and hashes, not navigable untrusted URLs; operator can explicitly retrieve exact verified local bytes via CLI. No review or grade is claimed independent merely because it is masked.
- Provide separate revealed offline evidence view with run/version, grades, failed cases, line diff, cost/latency (unknown remains unknown) and native-vs-proxy distinction. Route metrics from existing verified Routing workspace, with split and candidate labels; no holdout access before selection/final according to existing gate. Browser shows only prepared data; all validation/authority on local operator side.
- Use S03's viewer/report mechanisms as research, independently implement minimal offline workflow. No new dependencies, private bytes in Git or platform installation. A public-safe illustrative demo is separate from a real review workflow using actual imported historical Laboratory evidence if safely available; otherwise record actual workflow gate blocked. No new model calls needed.

## Frozen checks

| ID | Acceptance |
| --- | --- |
| S01 | Multi-run selection binds exact plan and pair; different plans with same pair ID do not alias. Show exact source text and missing/tampered states honestly. |
| S02 | Blind packet excludes mapping, candidate hashes, side metadata, grades and raw transcript paths; reviewer sees A/B only. No reveal before committed review; post-commit exact mapping and capture identities verified. |
| S03 | Record every frozen assertion and veto for both sides, notes, preference, quotes and reviewer type; reject invalid values, absent/false quotes, wrong packet binding and duplicate review. Export schema-valid feedback and existing normalized run evidence without rewriting original grades. |
| S04 | Reveal exact versions, recorded metrics (including nulls), failures, evidence references, and line differences. Cross-run evidence linkage must be verifiable. |
| S05 | Activation confusion view uses existing routing metrics and shows missing/undetermined states, split and candidate; no claims of native activation. |
| S06 | Malicious output text, script closure, HTML markup, malicious paths, symlink, tamper, oversized payload and unauthorized output locations cannot trigger scripts, network, access or writes. No server or remote dependencies. |
| S07 | Browser functionality test where available: select run, inspect both outputs, fill review, download feedback, re-import, reveal and export. Deterministic tests of actual operator pipeline required. |
| S08 | Real historical evidence workflow trial separate from demo fixtures; preserve original evidence and declare reviewer limitations. No synthetic record promoted to real execution, no release or qualification. |
| S09 | Existing suite, validator and protected-file diff pass; record actual results, source review, manual and handoff. No M7 live work or QEP changes. |

No independent agents, automation, paid calls, installations or release. Use local scratch output and existing CI. Browser checks and review of historical evidence are not new isolated model executions.
