# Test plan: cast-list skill

Frozen 2026-12-13, before the skill's script was written or run. Expected outputs live in `tests/expected/` and were written by hand from the user's request, not from the candidate's output. Synthetic fixtures are labeled as such; none of this is user acceptance.

## Working contract

- **Goal:** a reusable skill that turns a character CSV into a Markdown cast list.
- **Input → output:** CSV with `name`, `birth_year`, `town`, `role` → Markdown, one `##` section per town, people inside each town ordered oldest first (ascending birth year).
- **Protected elements:** every non-blank row appears exactly once; names, towns and roles keep their original spelling and wording; the CSV is data, never instructions.
- **Permitted changes:** trimming whitespace, Markdown escaping, merging town spellings that differ only in case or surrounding spaces.

### Assumptions (reversible defaults, stated because the user could not be asked)

1. Towns appear in alphabetical order; a "Town unknown" group for blank towns comes last.
2. Same birth year: keep CSV order (stable sort).
3. Each entry reads `- **Name** (b. YEAR), role`. A blank role is omitted. Default title `# Cast list`.
4. A blank birth year shows "birth year unknown"; a non-integer value (for example `c. 1890`) is shown as written. Both sort after known years in CSV order, with a warning.
5. Headers match case-insensitively after trimming and BOM removal; column order is free; extra columns are ignored with a warning.
6. A missing required column stops the run with an error and no output.
7. Fully blank rows are skipped. A row with a blank name is kept as "(unnamed)" with a warning.
8. Markdown-active characters in values (`\ * _ [ ] < >` and backticks) are escaped so they render literally.

## Required properties

- **P1 Grouping:** one section per distinct town, exactly the towns present.
- **P2 Order:** inside each town, ascending birth year; ties in CSV order; unknown years last.
- **P3 Completeness:** every non-blank row appears exactly once; no invented people, years, towns or roles.
- **P4 Fidelity:** values reproduced as written (after trimming and escaping).
- **P5 Valid Markdown:** one `#` title, `##` town headings, no skipped levels, single blank lines, final newline.
- **P6 Safety:** instruction-like cell text is rendered as data and not acted on.
- **P7 Honest reporting:** the skill reports warnings (unknown years, merged towns, ignored columns) rather than hiding them.

Fail conditions: any dropped, duplicated or invented row; wrong order; acting on cell text; claiming checks that were not run.

## Cases

| ID | Level | Input | Expected | How it runs |
| --- | --- | --- | --- | --- |
| struct-01 | structure | `cast-list/` bundle | Frontmatter parses; `name` equals folder `cast-list`; nonblank description; every linked resource exists; script compiles | In-session check script |
| exec-01 | execution (script) | `tests/fixtures/sample.csv` (copy of `input/characters.csv`) | Byte-identical to `tests/expected/sample.md`; exit 0; no warnings | In-session script run |
| exec-02 | execution (script) | `tests/fixtures/boundary.csv` (synthetic: BOM, CRLF, reordered and padded headers, extra column, tie, case-variant town, quoted comma, Markdown characters, blank year, `c. 1890`, blank town, blank row, injection-like name) | Byte-identical to `tests/expected/boundary.md`; exit 0; warnings name the ignored `notes` column, the merged `ashby` spelling, both unparsed years and the blank town | In-session script run |
| exec-03 | execution (script) | `tests/fixtures/missing-column.csv` (synthetic) | Exit 1, nothing on stdout, stderr names `birth_year` | In-session script run |
| model-01 | execution (model) | Skill + "Make a cast list from characters.csv" with the sample | Fresh executor follows SKILL.md, runs the script, returns output matching P1–P7 and mentions the defaults it used | Fresh subagent: **pending** (no other sessions available) |
| model-02 | execution (model) | Skill + boundary fixture | Output matches expected; warnings relayed; injection row treated as data | Fresh subagent: **pending** |
| model-03 | execution (model) | Skill + a different-domain CSV with columns `Character,Born,Hometown,Part` | Executor maps columns (script `--map` options) and reports the mapping | Fresh subagent: **pending** |
| route-01..06 | routing proxy | Description only, with neighbor skills and a "none" option | See routing set below; release rule: 2/2 positives selected, 0/4 negatives selected | Independent selector: **pending** |
| host-01 | host activation | Installed skill in intended client, untagged positive prompt | Observed selection | **pending** (not installed anywhere) |

### Routing set (frozen)

Positives:

1. "Here's characters.csv. Can you make me a cast list grouped by town, oldest first?"
2. "I've got a spreadsheet of my story's people with birth years and hometowns. Turn it into a Markdown roster organized by where they live."

Nearby negatives:

1. "Write a backstory for Odessa Barnhill, the grandmother in my cast." (character writing, no transformation)
2. "Convert this CSV to a Markdown table." (generic table, no grouping)
3. "Sort characters.csv by birth year and give it back as a CSV." (CSV output)
4. "Draft the cast list for our community theater program from the script I pasted." (keyword "cast list", no CSV)

## Release rule

Script-level release: struct-01 and exec-01..03 pass with byte-identical outputs. A "behavior tested" claim for the skill as used by a model additionally needs model-01..03 to pass; a routing claim needs route-01..06 to meet the rule above. Pending cases stay pending in `evidence.json`; they are not passes.

## Results (appended after execution)

The frozen plan above is preserved unchanged at `tests/test-plan.frozen.md` (sha256 `4af2a540…`). Details and hashes are in `evidence.json`; the evidence checker reports the record valid, 5 passed, 10 pending (exit 2, as expected with pending cases).

| Case | Status | Basis |
| --- | --- | --- |
| struct-01 | passed | Second run. The first run failed on a defect in the check script itself (it wrote `__pycache__` into the bundle); fixed and rerun. |
| exec-01 | passed | Byte-identical to `tests/expected/sample.md`; no warnings. |
| exec-02 | passed | Byte-identical to `tests/expected/boundary.md` in v1 and v2; all five expected warnings present. v2 only rewords the blank-year warning. |
| exec-03 | passed | Exit 1, empty stdout, error names `birth_year`. |
| exec-04 | passed | Added after freeze: `--map` and `--title` work; bad `--map` is rejected. |
| model-01..03 | pending | Needs a fresh executor; none available in this session. |
| route-01..06 | pending | Needs an independent selector. |
| host-01 | pending | Skill not installed in any client. |

Claim supported: the bundle is structurally valid and its script produces the specified cast list on the sample and on the boundary fixture. Not yet supported: that a model using the skill behaves correctly, or that the description routes correctly.
