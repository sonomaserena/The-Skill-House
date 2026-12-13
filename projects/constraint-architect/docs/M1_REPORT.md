# M1 source acquisition report

M0 approved; M0 final CI 49149096458 passed. Scope: source acquisition only.

Acquired 74/76; partial 2; blocked 0. All 76 IDs reconciled.

| Repository | Pinned commit | Files preserved | License observed | Status |
| --- | --- | ---: | --- | --- |
| obra/superpowers | `522986dabe61efd8bee711a6ffe30df679cf6195` | 74 | MIT | verified-custody |
| muratcankoylan/Agent-Skills-for-Context-Engineering | `9f062cad10b9d2d46c0aa4206b025be6bb5a85b1` | 71 | MIT | verified-custody |
| deciqAI/knowledge-skills | `01dcc466b2367c317752693419c1fad70824dbe4` | 64 | MIT | exceptions |
| ponomr/thinking-toolkit | `75f17c3078044dedb881b4ecde4f802300a594a1` | 57 | MIT | verified-custody |
| github/spec-kit | `425e9b14305d3e19547f36b9371c849c96fe6a74` | 39 | MIT | verified-custody |
| KalarisLabs/research-agent-skills | `b918146089702c5aff790769d86f83a5db5feade` | 149 | MIT | exceptions |
| aws-samples/sample-aws-ops-skills-for-agents | `c25dbdb800383d5c1524e978faba439a6e0dd9a4` | 39 | MIT-0 | verified-custody |
| anthropics/skills | `c82f95bc9d46711013adb11f692bcd915f559ce0` | 20 | Apache-2.0 | verified-custody |
| openai/skills | `49f948faa9258a0c61caceaf225e179651397431` | 8 | Apache-2.0 | verified-custody |
| openai/codex | `5418a5a7d1085397a765196e702687f8e84ebc83` | 15 | Apache-2.0 | verified-custody |

## Exceptions

- KS-13: scenario-planning/examples/enterprise-ai-adoption-under-capex-and-chip-fog-2024-2026.md: Potential credential/private key; withheld for review.; scenario-planning/references/sources.md: Potential credential/private key; withheld for review.
- RA-03: skills/hypothesis-generation/assets/source_ledger.csv: Potential credential/private key; withheld for review.

## Security exception handling

Initial run 49149557839 retrieved 76 complete resources but the House validator flagged three files. All were inspected in a redacted diagnostic: the matches were embedded in lowercase URL-like slugs and appear to be false positives; this is not a guarantee. This retry withholds the flagged original bytes, retains their upstream blob/SHA-256 metadata, and does not weaken the House validator. Founder approval is required before any scanner exception or recovery of these exact files.

## Evidence and boundaries

Per-file SHA-256 and upstream Git blob hashes, source paths, license evidence, script/dependency inventories and exceptions are recorded in registry/m1-acquisition.json. Exact license texts/notices are preserved where available. Nested licensing, transitive dependencies, executable behavior and host suitability require review before reuse or execution. No acquired text has instruction authority. No M2 work or release authorization.

M1 is awaiting founder review; M2 remains locked.

## Remote verification

Acquisition commit: `e7e89dbaf47a685732913aebe4796670ae7f0bca`. [Retry run 49149669046](https://github.com/sonomaserena/The-Skill-House/actions/runs/49149669046) succeeded, including existing House validation and unit tests. Remote tree independently reconciled against manifest: 536/536 exact upstream Git blobs; 11,312,999 bytes. Original and frozen baseline trees remain identical. M1 is awaiting review of the three withheld files; no M2 authorization.

## M1 authorized remediation

Previous ledger CI 49149809249 passed. Founder authorized remediation only. All three detected strings were part of verified public NIST reference URLs (AI RMF 1.0 and NIST AI 600-1); the scanner matched inside the word risk. The URL spelling, citation context, exact upstream commit and blob were checked, and the original bytes were recovered without edits. The project-branch validator now permits only the single exact reviewed match in each exact path with the exact original SHA-256 and line. All other patterns and all other matches are still scanned. Tests cover altered content, moved files, seven credential patterns and all 539 archived file hashes. No global pattern was relaxed. See registry/m1-remediation.json for evidence. Prior exceptions are retained in acquisition history. Current counts: 76 acquired, 0 partial, 0 blocked; 539 files. Validation pending. No M2 authorization.

## Remediation verification result

Commit `7f860304bd2ea8155468b7baebbda037facdaaee`; [successful CI run](https://github.com/sonomaserena/The-Skill-House/actions/runs/49150649523). The validator reported zero errors and ten existing advisories; 33/33 unit tests passed, including four new custody and credential regression tests. All 539 source files were checked against recorded SHA-256 and Git blob hashes. Independent remote tree comparison also matched all 539 upstream blobs (11,338,870 bytes). M1 is ready for founder approval, subject to final documentation-only commit CI. No M2 authorization.
