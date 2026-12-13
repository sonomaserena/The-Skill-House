# M2 — Mechanism engineering report

M1 approved; final M1 CI 49150726537 passed before M2. This is an in-session source analysis and proposed engineering design, not an implementation or independent trial.

| Measure | Count |
| --- | --- |
| Registered primary sources inspected | 76 |
| Native targets mapped | 12 |
| Source-specific proposed acceptance cases | 76 |
| End-to-end proposed cases | 12 |
| Upstream custody files preserved | 539 |
| Factory | 13 |
| Host | 13 |
| Core | 24 |
| Reference | 26 |
| Isolate | 22 |
| Adapt | 33 |
| Retain | 10 |
| Synthesize | 11 |

## Results and limitations

All register IDs have a source-specific extraction, treatment, overlap/authority decision, target and test. The nine Spec Kit templates are designated for adaptation, never direct installation. The full collection remains inert. Primary text review is grounded in retrieved source content, especially operative headings and passages. Supporting file manifests and subsequent static inspection cover all 539 original files. Individual companion bodies, nested licenses and transitive network/credential behavior are not exhaustively semantically audited. No source scripts were run; code reuse requires targeted security, semantic and licensing clearance. The per-entry dossier and proposed mapping are complete at primary mechanism level and ready for founder review within that scope. Existing runtime and security protections unchanged. No M3 started.

## Deliverables

- analysis/M2_DISPOSITION_MATRIX.md: 76 source-specific rows.
- registry/m2-dispositions.json: exact provenance, companion inventory and test mapping.
- analysis/M2_CAPABILITY_MAP.md: twelve contracts and overlap rulings.
- evaluations/M2_ACCEPTANCE_PLAN.md: 76 source cases, twelve end-to-end cases, matched evaluation framework.

## Next action

Founder review of proposed dispositions and explicit approval or narrow M2 companion review before M3. No build without separate authorization.

## Static companion inspection and verification

| Check | Result |
| --- | --- |
| Original file integrity | 539/539 SHA-256 and Git blob hashes |
| Text files scanned | 537 |
| Binary files hash-checked | 2 |
| Python AST parsed | 88/88; zero syntax failures |
| Dependency declarations inventoried | 7 |
| Source-level risk summaries | 76/76 |

[Static inspection workflow](https://github.com/sonomaserena/The-Skill-House/actions/runs/49151570182) passed; evidence commit `415d78bdaea512d2896d949ab1a0ce619489ca4a`. The scanner reports line numbers for potential network, credential, process, filesystem, dynamic execution, host/delegation, installation and authority signals, Python imports and sensitive call sites. A URL is not proof of network use; parsing is not security clearance. RA-02 imports urllib; RA-05/06 include requests/subprocess; AN-01 and TT tooling include subprocess; Spec Kit helpers include subprocess/filesystem access. None authorized to execute. Initial matrix [CI 49151467301](https://github.com/sonomaserena/The-Skill-House/actions/runs/49151467301) passed; House validator and 33 tests passed in static workflow. No candidate, behavioral trial or M3 work.
