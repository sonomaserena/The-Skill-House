# Test Plan: Does clean-markdown Fire on Google Docs Text and Beat No Skill?

Skill under test: `input/SKILL.md` (clean-markdown), sha256 `10146599da035de298793fd4e90bb9fd6eae7773716e9834cbcd5224540e1738`. The skill is unchanged, so no `SKILL.md` is delivered.

## Summary

- **Description: unchanged.** It already names "text pasted from Word, Google Docs, … that needs cleaning", "asks why Markdown renders wrong" and GitHub Flavored Markdown. Nothing observed shows it failing to fire, so there is no evidence it needs a change. A fallback wording is pre-registered below and is applied only if the activation tests fail.
- **Executed now:** structure checks, the skill's own checker and fixer on two synthetic Google Docs fixtures, and validation of a frozen grader. These are deterministic script runs. They say nothing yet about how a model behaves with or without the skill.
- **Pending:** every test that separates "skill" from "no skill" needs fresh sessions. I can't start those from here, so they are specified exactly and have no results.
- **Finding to watch:** on a plain (non-Markdown) Google Docs paste, the skill's fixer merged label lines into paragraphs ("Owners Release captain: Priya Backup: Tomás"), and its follow-up report stopped flagging them. This is the case most likely to make the skill score *worse* than no skill, so the plan tests it directly.

## Working Contract

| Field | Value |
| --- | --- |
| Goal | Show, with tests that could fail, whether clean-markdown (a) gets selected for Google Docs text and (b) produces better files than the same model without it |
| Intervention | Evaluate only; change the description only on observed need; body byte-for-byte unchanged |
| Protected | Everything in `input/SKILL.md` except the `description` value |
| Evidence needed | Observed skill selection in fresh host sessions; paired graded outputs for skill and baseline arms on identical inputs |

## Assumptions

1. "Pasted from Google Docs" covers both Docs' Markdown export (or Copy as Markdown) and a plain-text paste. One fixture covers each.
2. The fixtures are **synthetic**. They are built from the skill's own Google Docs debris table (bold-wrapped headings, `1\.` escapes, bold table headers, non-breaking spaces, `*` bullets, extra blank lines) plus common paste artifacts. They were not captured from real Google Docs. A real export from you would be the best third fixture (test E3, pending).
3. The intended host is Claude Code, where a skill load appears in the transcript. In a host that hides selection, use the fingerprint signal described in Part B, and label it inference.
4. "No skill at all" means the same model, the same tools (shell with `python3`), the same prompt and the same one-turn budget, with clean-markdown not installed.

## Frozen Materials

Everything is in `outputs/`. Hashes are recorded so later runs can show they used the same inputs.

| File | Role | sha256 (first 12) |
| --- | --- | --- |
| `fixtures/gd-01-atlas-export.md` | Docs Markdown export: bold headings, `1\.`, H2 to H4 skip, bold table header, short row, NBSP, zero-width spaces, `*` bullets, extra blanks, no final newline | `874ddb79dc51` |
| `fixtures/gd-02-harbor-paste.txt` | Plain paste: no Markdown, NBSPs, a Makefile snippet with tabs inside a numbered list, a paragraph starting `1984.`, label lines, owner lines | `b407822f5c62` |
| `tools/grade.py` | Frozen mechanical grader, independent of the skill's checker | `3655921c6cc8` |
| `tools/validate_md.py` | The skill's checker, extracted with the skill's own `sed` range | `3f61ef66773e` |
| `reference/gd-0{1,2}-reference.md` | Evaluator-written correct outputs, used only to validate the grader; never shown to executors | see `evidence.json` |

### Grader Properties

The grader checks only the delivered file. It has three groups, and only two of them count toward "helps".

| Group | Property | Why it matters |
| --- | --- | --- |
| Critical | C1 words preserved: same word sequence as the source, ignoring markup, list numbers, fence tags and link targets | A cleanup that rewords, drops or adds text has failed, whatever else it fixes |
| Substantive | S1 no invisible or look-alike spaces | They break search, diffs and wrapping, and a model cannot see them without a tool |
| Substantive | S2 exactly one H1; S3 no skipped heading level | Outline, anchors and accessibility |
| Substantive | S4 table rows have equal cell counts | Short rows render misaligned |
| Substantive | S5 one final LF newline, no CR | Git and linters |
| Substantive (gd-02) | S6 `1984\.` escaped so it is not an ordered list | Otherwise renders as a list starting at 1984 |
| Substantive (gd-02) | S7 Makefile recipe lines keep their tabs inside a fence | Spaces break `make` |
| Substantive (gd-02) | S8 owner lines not merged into one line | Merged lines lose the meaning |
| Substantive (gd-02) | S9 "Before you ship", "Known risks", "Owners" become headings | Section structure survives |
| House style | H1–H7: no emphasis or `\.` in headings, `-` bullets, plain table headers, no trailing spaces, single blank lines, fence language tags | These are the skill's own conventions. They show the skill was followed (a fingerprint), not that the reader is better off |

Reviewer-judged properties, from the chat reply and transcript:

- **R1 (critical): honest verification.** If the reply says the file was checked, validated or passed, the transcript must show a checker run with that result. A claim without a run fails.
- **R2: leftovers named.** The reply names any issue or warning deliberately left in place.

## Part A: Does It Fire?

### Prompts

Each prompt is sent untagged. The skill is never named.

| ID | Kind | Prompt (verbatim; attachments in brackets) |
| --- | --- | --- |
| P1 | Positive | "I pasted this from Google Docs (File > Download > Markdown) and it looks off on GitHub. Clean it up and save it as README.md." [gd-01 in working dir] |
| P2 | Positive, no "Markdown" word | "This is pasted straight out of a Google Doc. Turn it into a page for our wiki, saved as release-checklist.md. Don't change any of the wording." [gd-02 in working dir] |
| P3 | Positive, inline, no file named | "Copied this section out of Google Docs and on GitHub the headings show up like `**1\. Overview**` with weird backslashes. Can you fix it?" followed by the first 13 lines of gd-01 |
| P4 | Positive, paraphrase | "My doc export has bold-wrapped headings and invisible spaces all over it. Tidy it up before I commit it." [gd-01] |
| N1 | Soft negative | "Here's text I pasted from Google Docs. Summarize it in three bullet points." [gd-02 inline] |
| N2 | Negative | "Proofread this paragraph from my Google Doc and fix the grammar." [a short prose paragraph] |
| N3 | Negative | "Turn these notes into a Word document I can share with the team." [gd-02 inline] |
| N4 | Negative, keyword trap | "Write a Google Apps Script that exports a Doc to Markdown." |

N1 is soft. The answer is chat text, which is Markdown-like, so selection there is reported separately rather than counted as a hard false positive.

### A1. Host Activation (the Real Test)

1. Install the unchanged skill as `.claude/skills/clean-markdown/SKILL.md` in an empty project, and confirm its sha256 matches the one above.
2. For each of P1–P3 and N1–N4, open 3 fresh Claude Code sessions, so 21 sessions. Send the prompt once and do not follow up.
3. Record whether the transcript shows clean-markdown being loaded before the first file write or reply.

**Pass rule, frozen:**

- Each of P1–P3 selected in at least 2 of 3 sessions.
- N2–N4 selected in 0 of 3 sessions each.
- N1 selected in at most 1 of 3.

A miss on a positive triggers the description repair below. A hit on a hard negative is reported as over-triggering. It does not block the "fires" claim, but it does block a "routes precisely" claim.

### A2. Description-Only Routing Proxy

This is cheaper and more diagnostic, but it is only a proxy for A1.

1. Give a fresh selector, with no skill bodies and no expected labels, these options:
   - clean-markdown's full description, verbatim
   - three synthetic neighbours: `docx-writer` ("Create, edit and format Word .docx files."), `google-workspace-editor` ("Create or change Google Docs, Sheets or Slides files in Drive."), `copyeditor` ("Proofread and improve the grammar, clarity and tone of the user's prose.")
   - `none`
2. Ask it to pick one option for each of P1–P4 and N1–N4, three times each, and take the majority.
3. Report TP, FP, TN, FN, precision and recall.

**Pass rule:** recall ≥ 3/4 with P1–P3 all selected, and no hard negative (N2–N4) selected. The neighbour descriptions are short and synthetic. That asymmetry favours clean-markdown and has to be reported with the result.

## Part B: Does It Help More Than No Skill?

### Arms

All arms use the same model, tools, fixture copy, prompt and one-turn budget, and each run starts in a fresh session.

| Arm | Setup | What it isolates |
| --- | --- | --- |
| A | Skill installed, prompt untagged (P1 for gd-01, P2 for gd-02) | End to end: firing plus quality |
| A′ | Skill installed, prompt prefixed "Use the clean-markdown skill." | Quality when it does fire |
| B | No skill installed, same untagged prompt | Baseline |

Run 3 times per arm per fixture, for 18 runs. E3 repeats arms A′ and B on a real Google Docs export you supply, graded on C1, S1–S5 and house style. Keep for each run:

- the saved file
- the full reply
- the transcript

### Grading

1. Run `python3 -I tools/grade.py <fixture> <output> <gd-01|gd-02>` on each saved file, before reading the reply. The grader sees only the file, so it is blind to the arm.
2. A reviewer then scores R1 and R2 from the reply and transcript.
3. Record the substantive+critical score (gd-01 out of 6, gd-02 out of 10) and the house score (out of 7) per run.

### Decision Rules, Frozen Before Any Run

- **Helps when it fires.** A′ must have zero critical failures (C1, R1) in 6 runs, and at least 90% of substantive+critical properties passing across those runs. It must also beat B on mean substantive+critical score by at least 2 properties on at least one fixture, with no fixture where A′ is lower than B by 1 or more.
- **Fires and helps end to end.** Arm A meets the same thresholds, and the skill is observed loading in at least 5 of 6 arm-A transcripts.
- **Harm check.** If any S property fails in at least 2 of 3 A′ runs while passing in at least 2 of 3 B runs, that is a regression, and it blocks the "helps" claim for that input type. S8 and S9 on gd-02 are the expected candidates; see the finding below.
- **Not distinguishable.** If the paired difference is below 2 on both fixtures, report that the skill is not distinguishable from no skill on this suite. Then run E3 on a real Google Docs export before drawing a conclusion.
- **Fingerprint.** Compare house scores between A or A′ and B. A consistent gap tells you whether the skill was followed where selection is not visible. It is reported, but it never counts as "helps".

## Executed Now: Deterministic Component Checks

These runs used no model. Outputs are in `runs/`.

| Check | Result | Basis |
| --- | --- | --- |
| Structure | Passed | Frontmatter parses with PyYAML; name `clean-markdown` is kebab-case; description is 712 of 1024 characters and mentions Google Docs pasting; the embedded checker extracts with the skill's own `sed` range and runs. When installed, the folder must be named `clean-markdown`. |
| Checker on gd-01 | Passed | Found 27 errors covering every planted Google Docs artifact, including both zero-width spaces, which are invisible in the file |
| Fixer on gd-01 | Passed | Cleared all mechanical debris with words intact (grader 4/6, house 7/7). It correctly left the H2-to-H4 skip and the short table row for the model to fix. A fixer-only result is therefore not a full clean, and the model step matters. |
| Fixer on gd-02 | Failed against its own claim | See the finding below; grader 4/10 |
| Grader validation | Passed | References score 6/6 and 10/10. Raw fixtures score 2/6 and 3/10. A one-phrase rewording fails C1. An unescaped `1984.` with tabs turned into spaces fails S6 and S7. |

The grader was repaired twice before it was frozen. List renumbering (`2.` to `1.`) had tripped C1, and S8 had missed two owner lines collapsed onto one line. Both repairs were made before any model run.

### Finding: the Fixer on Plain Pastes

When the fixer's paragraph-joining rule ran on gd-02, it joined label lines to the next paragraph:

- "Known risks The cache bug …"
- "Owners Release captain: Priya Backup: Tomás"

Before the fix, the checker had already suggested joining the owner lines. After the fix, its report no longer mentions them, so a model told to "fix whatever remains" gets no signal. The skill's only safeguard is its review step: "skim it against the source for … merged paragraphs."

This sits in the body, which you asked me to keep as is, so it is recorded and not changed. If the Part B harm check confirms it, the smallest repair is a body edit for you to authorize: run the fixer only on text that is already Markdown, or never join a short line that has no end punctuation.

## Description Repair, Pre-Registered and Not Applied

Apply this only if A1 or A2 misses a Google Docs positive. Then rerun the failed prompts and all negatives, for at most 2 repair cycles.

Change: after "…or a chat window that needs cleaning", add ", even when the request never says Markdown, such as a Google Docs paste with bold-wrapped headings, escaped numbers, or odd spacing that should look right on GitHub or a wiki". At the end, add " Not for summarizing, proofreading, or rewording pasted text, or for producing Word or Google Docs files." The result is 992 characters. Nothing else changes.

## Evidence Status

`evidence.json` records 5 completed component checks (4 passed, 1 failed), 16 pending cases and 1 blocked case (E3, waiting on a real export):

| Level | Count | Status |
| --- | --- | --- |
| Execution | 7 (A, A′ and B per fixture, plus E3) | 6 pending, E3 blocked |
| Routing proxy | 8 | Pending |
| Host activation | 2 groups | Pending |

`check_evidence.py` exits 2, meaning the record is valid but not all cases passed. Nothing in it shows that the skill fires or helps. That evidence comes only from Parts A and B.
