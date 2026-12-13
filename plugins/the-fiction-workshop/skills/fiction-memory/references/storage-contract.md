# Fiction Memory storage contract — 2026-10-26

Private root page: `405b9042-c3af-8196-b809-d20fce551812`

## Projects

Data source: `collection://b701a01d-6853-469a-85d4-2e9b0f64df6f`
- `Name` — title
- `Project ID` — stable immutable text, unique by process rather than database enforcement
- `Status` — `Test`, `Active`, `On hold`, `Archived`
- `Universe` — concise scope/boundary text
- `Source` — provenance / author instruction
- `date:Last Verified:start` and `date:Last Verified:is_datetime` — set if verified
- Page body: author-approved overview, constraints, source links; for fixtures make test-only scope explicit.

## Story Records

Data source: `collection://464385f4-797a-4a6f-ae56-72c80627310a`
- `Name` — title
- `Record ID` — stable immutable text prefixed by exact Project ID
- `Project ID` — exact, not a nickname
- `Record Type` — `Character`, `Relationship`, `Worldbuilding`, `Timeline`, `Scene`, `Rule`, `Question`, `Other`
- `Canon State` — `Established`, `Provisional`, `Open`, `Rejected`, `Superseded`
- `Evidence` — author-provided passage, source label, record reference, or test declaration
- `Approval Reference` — actual acceptance instruction/decision reference, or `None` when provisional
- Date optional; page body holds complete accepted detail, conflicts, history, and bounded inferences.

## Decision Log

Data source: `collection://18e6d37d-f8bc-45c3-801e-654884c0ba01`
- `Name` — event title
- `Decision ID` — stable immutable text
- `Project ID` — project scope
- `Action` — `Approved`, `Proposed`, `Rejected`, `Corrected`, `Created`, `Test`
- `Approval` — `Explicit author approval`, `Test authorization`, `Not approved`
- `Source` — concise provenance (chat request/date, source page)
- `Saved State` — `Pending verification`, `Saved and verified`, `Not saved`
- `date:Date:start` and `date:Date:is_datetime` — event date
- Page body — exact previous/new detail and affected records; retain a reference to original accepted text.

## Search/write reality checks

- Before any write, use Notion `search` with the specified data source when it helps find candidates and `fetch` for identity/content confirmation. `query_data_sources` may have plan-specific limitations; don't claim completeness from partial search.
- Search `record_id` / `project_id` exact terms where possible, then inspect fetched properties. Never assume the backend enforces unique human-created IDs; do the check yourself.
- Use native `create_pages` with `parent:{data_source_id:"<uuid>"}` only when permitted. Use `update_page` after fetching page and parent schema. Never use Mux's registry source ID.
- Notion Markdown formatting must follow current `notion://docs/enhanced-markdown-spec`; read the spec through Notion fetch before content edits if unavailable in the session.
- Avoid automatic promotion. The author can explicitly approve a group of records, but name the exact items and target scope.
- Read-back after mutation is necessary. Cross-chat retrieval inside the actual Fiction Workshop is a separate release gate, currently pending.
