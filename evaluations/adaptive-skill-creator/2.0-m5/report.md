# ASC M5 — cross-platform compilation closeout

The plan was frozen at e1893b4 before implementation. The new compiler uses the complete M0 v1 skill IR in a v2 envelope with explicit authored packaging configuration; the original schema, evidence and held skill stay unchanged. Migration and split preserve both records. The compiler renders canonical behavior blocks and supplemental constraints without paraphrase, builds through M1, writes separate canonical and target records, and verifies target bytes against the authoritative source. It never treats a generated copy as a second master.

## Gate evidence

| Frozen check | Result |
| --- | --- |
| C01 migration and semantic validation | Passed. All v1 fields preserved; missing configuration, invalid version, duplicate IDs and paths, dangling acceptance IDs, unresolved source identity and authority-bearing metadata rejected. |
| C02 reproducibility | Passed. Six main fixture builds (two per target); matched full archive hashes within each target. |
| C03 protected content and resources | Passed. All three instruction bodies are byte-identical, with protected Markdown, five constraint classes, fidelity and conditional links present. Resource bytes and source hash match. |
| C04 feature loss | Passed. Unknown mandatory capability blocks without an archive; optional loss records a fallback; non-Codex targets report omitted interface metadata. |
| C05 integrity and reconciliation | Passed. Tampering with canonical sidecar, report, manifest, skill, resource, metadata or archive rejected; changed ZIP comment also rejected. Round trip requires authoritative canonical input. |
| C06 safety | Passed. Missing files, wrong resource or blob digest, absent notice, undeclared actual Python import, malformed metadata, traversal and unsafe destination rejected. |
| C07 adapter and runtime boundary | Passed for structural operations and explicit unsupported runtime operations. Native execution and activation remain unverified: local PATH probe found neither CLI; no installation or model dispatch authorized or attempted. |
| C08 governance | Passed for frozen plan, evidence and unchanged protected files; existing CI validated code and fixture. No new agent, automation, charge, release or live QEP write. |

Initial candidate a9a983a passed [Validate 49541192351](https://github.com/sonomaserena/The-Skill-House/actions/runs/49541192351) with 176 tests (19 new M5 methods). Hardened candidate 1104443 passed [Validate 49541477040](https://github.com/sonomaserena/The-Skill-House/actions/runs/49541477040) with 179 tests (22 new M5 methods), zero structural errors and 11 pre-existing advisories. The exact CI-emitted hashes are in [observations](observations.json). The main fixture is [canonical.json](example/canonical.json) and its authored [resource](example/resources/references/notes.md); the test asserts it matches the constructed fixture. The final closeout commit is subject to existing validation before merge.

## Result and limitations

| Target | Structure | Archive SHA-256 prefix |
| --- | --- | --- |
| Generic Agent Skills | Degraded: Codex interface omitted | 0853a9ee1b34 |
| Codex | Supported structurally | f81fc5f59e75 |
| Claude | Degraded: Codex interface omitted | 0853a9ee1b34 |

Generic and Claude have the same ZIP bytes with different filename suffixes, consistent with their identical core files; Codex contains additional authored interface metadata. Native ChatGPT import, Codex/Claude execution, tool permissions and activation are not certified. Source provenance checks validate declared identity and bytes, not legal title. The M1 bounded resource and link restrictions still apply; unsupported required metadata or capabilities block rather than being rewritten. A v1 migration requires explicit configuration and current target versions; arbitrary existing SKILL.md prose is not automatically reverse-engineered by this compiler. The compiler is not a model and cannot establish behavioral equivalence. CI archives are scratch fixtures, not published or installed releases. Source and output sidecars may contain private material; keep actual user inputs and exports in approved private storage.

M5's required deterministic engineering criteria are met, including the explicit inaccessible-runtime limitation in the approved specification. Close M5 under ASC-D37, preserving unverified native behavior for later qualification. No M6 implementation in this milestone. QEP suspension unchanged.
