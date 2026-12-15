# ASC M6 — Evaluation Studio closeout

Frozen plan caccb83 preceded implementation. The Studio uses the existing Laboratory and routing records, and a read-only historical M4 adapter. A local operator prepares an offline HTML reviewer packet containing only task, A/B outputs, frozen criteria, and opaque bindings. The key and source records remain operator-only. A salted identity commitment binds even identical outputs to their original condition; validated feedback is committed once before reveal. New review records remain separate from original grades. Export includes exact plan/dataset identities, version or reference hashes, observed metrics, failed cases, original grades, line differences, routing confusion, and inert evidence references. Missing evidence is unavailable, not invented.

## Verification

| Frozen requirement | Result |
| --- | --- |
| S01 run linkage and missing states | Passed; two plans with the same pair ID remain distinct; missing capture and artifact cases return unavailable. |
| S02 masked review and reveal | Passed; reviewer payload has no mapping, nonce, version hash, side metadata or grade; sealed identity checked after feedback. |
| S03 feedback and export | Passed; JSON Schema and semantic checks reject invalid grades, vetoes, quotes, binding and duplicate review; original normalized records retain existing M0 schema. |
| S04 revealed evidence | Passed; exact references, original failures, metrics and nulls, line diff and local verified retrieval. |
| S05 routing | Passed; existing Routing report and committed historical R1 metrics, explicit proxy limitation. |
| S06 security | Passed bounded fixture checks: path escape, symlink, tamper, payload limit, private destination, inert malicious HTML and restrictive CSP. No server or external dependencies. |
| S07 actual browser workflow | Passed in headless Chromium: two runs, both A/B outputs, grade controls, exported feedback Blob, operator import, revealed page. |
| S08 actual historical review | Passed on two actual M4 pairs, distinct from illustrative fixtures; original creative reference failure retained, historical records unchanged. |
| S09 governance and CI | Passed structural and test validation; protected-file comparison, closeout and handoff. |

Initial [Validate 49543814894](https://github.com/sonomaserena/The-Skill-House/actions/runs/49543814894) passed 190 tests, including 11 new Studio methods. Hardened candidate edd35a6 added the sealed identity commitment and explicit Studio JSON Schema; [Validate 49544248682](https://github.com/sonomaserena/The-Skill-House/actions/runs/49544248682) failed only on a headless browser timeout during its download interaction. The historical review and other checks passed. Candidate b341a59 isolates the test driver from the browser download manager, captures the same generated Blob, and does not change application behavior. [Validate 49544536888](https://github.com/sonomaserena/The-Skill-House/actions/runs/49544536888) passed all 191 tests, including 12 M6 methods, zero structural errors and 11 prior advisories. CI emitted the browser and historical observation records. The final closeout must also pass validation before integration.

## Actual evidence workflow

The reviewer used the original technical and creative M4 attempt-one outputs from the committed evidence, preserving the R reconstructed and F frozen-fragment distinction and the original M4 grades. The four R texts, four F fragments and four raw transcript hashes were also cross-checked against the founder-provided M4 archive in private local storage: all twelve match the corresponding public record. The archive hash matches the earlier custody record. No private archive bytes or generated review files were placed in Git.

The Steward re-reviewed the technical outputs as a tie (both identify the archive order and judge both unseen traces correctly). The creative baseline preserves the exact phrase weak roots in the rewrite while the candidate contains weakroots at the resume seam; the reviewer favored the baseline under the exact-phrase reading and retained the caveat. This is a same-session re-review with known identities and unknown execution-level vetoes, not an independent reassessment or new model trial. The test round-tripped that feedback separately and preserved the original creative failure. The revealed view also links the historical R1 routing metrics. See [observations](observations.json) for the actual counts and hashes.

## Disposition and limits

M6 acceptance is met under ASC-D37 after validated merge. The delivered Studio is a local/offline web page and operator utility, not a hosted service or installed mobile app. Browser automation tested real rendered controls and the generated feedback Blob; it did not certify the download filesystem or all mobile browsers. Evidence links are safe local reference records retrievable through the operator CLI, not arbitrary navigation. The Studio deliberately has no server, no remote service and no network authorization. The operator must protect the workspace and share only the reviewer file. A local operator could recreate a complete session; commitments and hashes are integrity controls, not authenticated custody or proof of independence. Unknown metrics stay unknown. No model calls, installation, agents, automation, release or QEP writes. No M7 implementation during M6; live QEP integration remains suspended.
