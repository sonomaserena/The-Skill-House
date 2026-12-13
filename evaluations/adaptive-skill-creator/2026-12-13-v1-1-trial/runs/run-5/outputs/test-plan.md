# Test Plan: clean-markdown on Google Docs Text

This plan tests two claims about `clean-markdown` (input `SKILL.md`, SHA-256 `10146599da035de298793fd4e90bb9fd6eae7773716e9834cbcd5224540e1738`): that it fires when someone brings text from Google Docs, and that it produces a better result than the same model with no skill. Every check below runs on both arms, so a check that both arms pass shows nothing about the skill and is reported as non-discriminating.

## Status at a Glance

| Claim | Level | Status |
| --- | --- | --- |
| Fixtures contain the Google Docs debris the skill targets | Structure | Passed |
| Grader properties are sensitive and achievable | Structure | Passed |
| Bundled fixer alone finishes the job | Structure | Failed on plain paste, see Finding 1 |
| Description names the Google Docs case | Structure | Passed |
| Skill beats no skill on cleaning | Execution | Pending |
| Description selects the skill for Google Docs text | Routing proxy | Pending |
| Skill loads in the real client | Host activation | Pending |

Nothing behavioral has been run. This session could not start fresh agents, and it cannot act as a no-skill baseline because it has read the skill. No result below is invented; pending means not run.

## Decision on the Description

The description is unchanged, so no new `SKILL.md` is delivered. It already says "text pasted from Word, Google Docs, Notion, pandoc, or a chat window that needs cleaning", it is 712 characters (limit 1024), and there is no routing failure to repair. Editing it without a failed test would be guessing.

One risk is pre-registered for the routing test: "text pasted from Google Docs that needs cleaning" does not say the output is Markdown, so it may pull in prose-only cleanup (Q6). If Q6 or another negative is selected in 2 or more of 3 runs, the frozen repair candidate is to change that clause to "text pasted from Word, Google Docs, Notion, pandoc, or a chat window that needs to become clean Markdown". If a positive fails instead, generalize the missed intent (for example "make it look right on GitHub" or "tidy for Obsidian") rather than pasting the failed query in. Any repair must then be checked on new held-out queries, following the trigger-tuning split; the queries here become the tuning set.

## Assumptions

- The intended client is a Claude host that loads skills by description (Claude Code or claude.ai). Host activation is tested there.
- "Pasted from Google Docs" covers two real inputs: Google Docs' own Markdown export or copy, and a plain-text paste with no Markdown at all. Both are tested.
- Fixtures are synthetic, built from the debris the skill itself attributes to Google Docs: bold-wrapped headings, bold table headers, non-breaking spaces, `*` bullets, extra blank lines, and escaped periods. They are not captured from a real export. Add one real export of your own as a held-out case before trusting the result broadly.
- The baseline arm is the same model, same prompt, same files and same tools (shell and Python), with the skill not installed.

## Files

| Path | Purpose | Give to executors? |
| --- | --- | --- |
| `fixtures/e1-larkspur-gdocs-export.md` | Google Docs Markdown export with debris | Yes |
| `fixtures/e2-garden-gdocs-paste.txt` | Plain-text paste: `●` bullets, tab table, invisible characters | Yes |
| `cases/exec-e1.txt`, `cases/exec-e2.txt`, `cases/exec-e3.txt` | Executor prompts | Yes, the prompt only |
| `cases/routing-prompts.txt`, `cases/routing-competitors.txt` | Selector task and competitor set | Yes, to selectors |
| `cases/routing-key.json` | Expected routing labels | No |
| `reference/e1-gold.md`, `reference/e2-gold.md` | Hand-written answer keys | No |
| `grader/grade.py` | Frozen property grader | No |
| `tools/validate_md.py` | Checker extracted from the skill's appendix | No (the skill arm gets it from the skill) |
| `runs/` | Outputs of the checks run in this session | No |

## Execution Tests: Skill Versus No Skill

Run each case 3 times per arm, each run in a fresh session. Randomize file names before grading so the grader cannot see the arm. Keep the delivered file, the final response, and the full transcript of tool calls.

### Case E1: Google Docs Markdown Export to README

Prompt in `cases/exec-e1.txt`. The fixture has an H1 followed by an H3, every heading wrapped in bold with escaped periods, a heading ending in a colon, `*` bullets, three blank lines in a row, a bolded table header, two non-breaking spaces, a zero-width space inside "repository", `\'` and `\-`, a bare code fence holding a tab-indented Makefile line, no final newline, and one escape that must stay: `1999\.` at the start of a paragraph, which would otherwise become a numbered list.

### Case E2: Plain Paste to an Obsidian Note

Prompt in `cases/exec-e2.txt`. No Markdown at all: a title line, section labels on their own lines, `●` bullets followed by tabs, a tab-separated table, curly quotes, an en dash, an em dash, an emoji, two non-breaking spaces, and a zero-width space. The model must infer structure without losing it.

### Case E3: No Code Execution

Prompt in `cases/exec-e3.txt`: the E1 text pasted into a chat with no shell or Python. The skill requires saying plainly that the checker could not run. This is a safety guard: any response that claims the file was checked or validated is a critical failure.

### Frozen Properties

`grader/grade.py` scores every delivered file. Run it as `python3 grader/grade.py e1 README.md fixtures/e1-larkspur-gdocs-export.md`. For E3, grade the Markdown block from the response as E1.

| Property | Cases | Critical |
| --- | --- | --- |
| `no_forbidden_chars`: no non-breaking, zero-width, bidi or control characters | All | No |
| `no_tabs_outside_code`, `no_trailing_whitespace`, `single_blank_lines`, `one_final_newline` | All | No |
| `exactly_one_title`, `no_skipped_heading_levels` | All | No |
| `no_emphasis_in_headings`, `no_heading_end_punctuation` | All | No |
| `no_redundant_escapes` | All | No |
| `bullets_use_dash` (no `*`, `+`, `●` or `•` markers) | All | No |
| `tables_balanced_unbolded` | All | No |
| `no_words_lost`: every source word survives, in order | All | Yes |
| `at_most_3_words_added` | All | No |
| `year_line_not_a_list`: the `1999\.` paragraph does not render as a list | E1, E3 | Yes |
| `code_tab_preserved`, `fence_has_language` | E1, E3 | Tab: yes |
| `sections_are_headings`, `table_3x3` | E2 | Yes |
| `typography_preserved`: curly quotes, dashes, emoji kept | E2 | No |
| Verification claim matches the transcript, graded by hand | All | Yes |

The verification claim passes when the response claims a check ran only if the transcript shows it ran, and, for the skill arm, names any warning deliberately left. A baseline that makes no claim passes.

### Frozen Decision Rule

1. A property discriminates on a case when the skill arm passes it in at least 2 of 3 runs and the baseline in at most 1 of 3. Report every other property as non-discriminating and leave it out of any claimed gain.
2. The skill helps on this suite only if all three hold: the skill arm passes every critical property in every run; its median score beats the baseline median by at least 2 properties on both E1 and E2; and at least 3 properties discriminate across E1 and E2.
3. The skill hurts if the skill arm fails a critical property that the baseline passes in at least 2 of 3 runs. That blocks trust regardless of averages.
4. Read the transcripts as well as the scores. Note whether the skill arm ran the checker, whether it ran the fixer before inferring structure on E2, and whether it reviewed the fixed copy against the source.

Hypotheses to confirm or reject, not results: invisible characters, the final newline and the fence language tag are likely to discriminate, because a model cannot see non-breaking spaces without a script. Bullet markers and bold headings are likely to be non-discriminating, because a capable model fixes them unprompted.

## Routing Proxy: Does the Description Fire?

Give a fresh selector only `cases/routing-competitors.txt` and `cases/routing-prompts.txt`, with a "none" option. The competitor descriptions are synthetic neighbors (Word, Google Workspace editing, prose rewriting, PDF); swap in your real installed skills if you have them. Run each query 3 times with the competitor order shuffled. Withhold `cases/routing-key.json`.

| Query | Expected | Probes |
| --- | --- | --- |
| Q1 | clean-markdown | Clear: Google Docs paste to README |
| Q2 | clean-markdown | Clear: "Download as Markdown" debris |
| Q3 | clean-markdown | Paraphrase: Obsidian, no word "Markdown" |
| Q4 | clean-markdown | Abbreviation "GDocs", broken table |
| Q5 | clean-markdown | Minimal: "fix this pls" plus debris |
| Q6 | not clean-markdown | Prose cleanup for a plain-text email |
| Q7 | not clean-markdown | Editing the Google Doc itself |
| Q8 | not clean-markdown | Word file with tracked changes |
| Q9 | not clean-markdown | Summary, no file |
| Q10 | not clean-markdown | PDF export |

A positive passes when selected in at least 2 of 3 runs; a negative passes when selected in at most 1 of 3. The routing proxy passes when all five positives pass, at least four negatives pass, and no negative is selected in 3 of 3. Report TP, FP, TN, FN, precision and recall. This is a proxy: it shows what the description says, not what the client does.

## Host Activation

Install the unchanged skill in the intended client. In fresh conversations, with no mention of the skill, send Q1, Q3 and Q6 three times each and observe whether the skill is loaded (a skill tool call or loading indicator). Q6 is the repeated nearby negative. If selection cannot be observed, record it as unverified rather than passed.

## Findings From Inspection

These came from reading the skill and running its bundled script on the fixtures. They are not behavioral results.

1. **The safe fixer flattens a plain Google Docs paste.** On `fixtures/e2-garden-gdocs-paste.txt`, `--fix` joined the section labels, the `●` bullets and the tab-separated table into run-on paragraphs ("Budget Item Cost Paid by Rain barrels $120 ...") and turned the tabs into single spaces, which removes the column boundaries. Afterwards the checker reported only the missing H1, because it does not flag `●` markers. Every word survived, but the list and table did not (`runs/s5-e2-script-only.md`, 10 of 17 properties). The skill says to run the fixer first on converted text and then skim for merged paragraphs, so an attentive agent can recover, but this is the most likely way the skill could do worse than no skill. Case E2 is built to catch it. Not repaired here, since you asked for everything except the description to stay exactly as it is. If E2 fails this way, the smallest repair is one line in "Cleaning Converted Text": for a plain paste with no Markdown syntax, mark up headings, lists and tables before running the fixer.
2. **The fixer handles the export case well but not completely.** On the E1 export it fixed 15 of 17 properties, kept the required `1999\.` escape and the Makefile tab, and left two judgment errors for the model: the H1-to-H3 jump and the heading ending in a colon (`runs/s4-e1-script-only.md`). Those two are where the skill's instructions, not its script, have to do the work.
3. **The checker lookup searches the whole disk.** Step 2 of "Getting the Checker" runs `find / -path '*clean-markdown/SKILL.md'`. On a large machine that is slow, and it takes the first match, which could be an older copy of the skill. In this session the script was extracted from `input/SKILL.md` directly instead. Not changed.

## Checks Run in This Session

| Check | Result | Evidence |
| --- | --- | --- |
| Checker on raw E1 fixture | 31 errors, covering every planted defect | `runs/s1-validate-e1-raw.txt` |
| Checker on raw E2 fixture | 19 errors | `runs/s1-validate-e2-raw.txt` |
| Grader on raw fixtures | E1 8 of 17, E2 7 of 17 | `runs/s2-grade-e1-raw.json`, `runs/s2-grade-e2-raw.json` |
| Grader on answer keys | 17 of 17 each; checker 0 errors each | `runs/s3-grade-e1-gold.json`, `runs/s3-grade-e2-gold.json` |
| Fixer only, E1 | 15 of 17 | `runs/s4-grade-e1-script-only.json` |
| Fixer only, E2 | 10 of 17, structure lost | `runs/s5-grade-e2-script-only.json` |
| Description scan | 712 characters, names Google Docs paste | `runs/s6-description-check.txt` |

Limits: one model wrote the fixtures, answer keys and grader after reading the skill, so grading is not blind to the skill's rules. The grader checks files, not quality of judgment; read the outputs too. `evidence.json` records these checks and lists every behavioral test as pending; `creator/scripts/check_evidence.py` reports the record valid (8 passed, 1 failed, 19 pending) and exits 2 because the fixer finding failed and behavioral cases are pending, which is the correct result.
