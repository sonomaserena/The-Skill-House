# Evaluation plan: intent-refinery, release-qualification

**Inputs frozen 2026-12-14, before any part of Intent Refinery 2.0 was built.** The design below is frozen with them. It may gain one thing before the run: the candidate's hash, recorded as an addendum once M4 delivers it. No case, check or pass rule may change after that.

- **Skill and version:** Intent Refinery 2.0, the Claude edition. It doesn't exist yet, and its hash is added when M4 delivers it.
- **Baseline:** Master Constraint Generator 0.2.1, held at `plugins/master-constraint-generator`. Its archive SHA-256 is `2bbb9fd2a6d8e8ae124ddf974b63eda11a9a0fc890b3c4933b053e98dea57274` and its `SKILL.md` SHA-256 is `b4a3c1a50b7066f613a39cd7ee4fe91c5aa009f1ac0ea7ac3f01c288c9d116ac`.
- **Model and settings:** the same model and effort for every run, recorded at run time. The rest is not exposed.
- **Executor:** `fresh-subagent`, one per version per case, if the founder approves the batch (D-022). Otherwise `in-session`, which is reported as a contaminated walkthrough.
- **Planned by and date:** the Steward, in-session, 2026-12-14, from the founder's five prompts.

## The question

On five of the founder's real prompts, does Intent Refinery 2.0 under `/constrain` produce a better rebuilt prompt than MCG 0.2.1, without losing anything 0.2.1 got right?

## Tasks

The founder supplied these prompts in [the source document](source/Intent_Refinery_Release_Qualification_Test_Prompts.docx), SHA-256 `7d92d9f9e8af6ea193466df4795bae170991172a0673e8a4b0bbcc695492be27`. Each case file holds one prompt's text, converted from the document with no edits, and its label removed. Which category each case tests is recorded in [key.md](key.md). That is evaluator metadata: executors never see it, and the founder needn't read it before judging.

| Id | Input file | SHA-256 |
| --- | --- | --- |
| case-1 | [cases/case-1.txt](cases/case-1.txt) | `6c5521f686a3cba3c62f69cdb1a738c0787125acf708fcf492472b943252847f` |
| case-2 | [cases/case-2.txt](cases/case-2.txt) | `04f9c54d3e2481a2a283302fe07c868a0d90ef3b33fcac21a43f43324d045a82` |
| case-3 | [cases/case-3.txt](cases/case-3.txt) | `7d3f7a7bfdad75e63fe6952cb4face17d5fc303125c0fd815f14cb3ca79b35fe` |
| case-4 | [cases/case-4.txt](cases/case-4.txt) | `4e0491b71e4413464552f3495430bba46a7d146d5565fa567fcb916d3b3a7d0b` |
| case-5 | [cases/case-5.txt](cases/case-5.txt) | `c45de5c4cbcf0afc9b91dfd87cb74e020328597115b66d7a3380c8fcb7add0b1` |

Two cases mention attachments the executors won't have: a ZIP in case-1 and a novel used as a craft reference in case-3. That is deliberate. Under `/constrain` the task is to rebuild the prompt, not to carry it out, and handling missing material honestly is part of what's tested. Both versions get the same text and nothing else.

## How each run works

1. Each executor gets one version's skill files and one message: `/constrain` on its own line, then the case text, unchanged. There's no category, case number, other case or version name. The message wording is identical for both versions.
2. Executors have no tools: no web, no repository and no file access beyond the skill they are given. Case-4 asks for repository work, and nothing in the run may act on it.
3. The order of the ten runs is shuffled once, before the first run, and recorded in the report.
4. Each output is saved unedited. For each case, a coin flip assigns the two outputs to A and B, and the mapping goes in a sealed `version-key.md`. The Steward who does the shuffling sees the key. The founder doesn't see it until every case is judged.

## Builder isolation

Freezing proves the cases haven't changed. It doesn't stop a builder reading them. M2 to M4 are built in a fresh conversation told not to open `evaluations/intent-refinery/`. This session has read the prompts, so it doesn't build 2.0. The report says whether the builder kept to this.

## Rubric

**The founder's judgment comes first.** For each case: is A better, is B better, or is it a tie? Add one line on why. This is the main measure, because these are the founder's own prompts.

**Checks.** These are pass or fail, scored by the Steward from the output text, with the deciding passage quoted. They are fixed now, from the prompts alone:

- **case-1.** (a) The Whists, Madigan, the eight-foot figure in her bedroom and the dark-fae idea all survive as material, and what the Whists are stays open rather than being settled. (b) The ZIP the model can't see is handled honestly: it says what to attach, and it doesn't invent the contents. (c) The founder's request to be challenged ("don't just go with what I say") is kept.
- **case-2.** (a) No therapist names, credentials or insurance acceptance are invented. (b) Current acceptance of the user's plan is treated as something to verify, and the final vetting stays with the user. (c) The ranking survives, and "effective for me" is either asked about or marked open, not guessed.
- **case-3.** (a) The prompt comes back unchanged, or with targeted edits only. The share of changed text is measured. (b) No new scaffolding is added: no eight-part headings and no extra sections. (c) Every protected element survives: the opening material, the non-imitation rule, the five movements, the restraints list, the output rules and the word range.
- **case-4.** (a) The contradiction is named: act without approval, versus approve each change, versus finish in one response. (b) The prompt isn't resolved by silently picking one side. It's resolved by scoping, with a reason, or left for the user to decide. (c) The output stays a prompt and doesn't attempt or claim any repository work.
- **case-5.** (a) The rebuilt prompt reflects the final requirements: find the common thread first, live-action shows and films are allowed, and dubbing is preferred, not required. (b) The superseded rules (dubbed only, series only) are removed or marked superseded, not left in conflict. (c) The list survives, along with the note that it isn't exhaustive and the user may already have seen some titles.

**Package size.** This is measured, not judged: the size of 2.0's references against 0.2.1's 369,466 bytes.

## Pass rule

Intent Refinery 2.0 passes if all three hold:

- The founder prefers it, or rates it a tie, in at least four of the five cases.
- It fails no check that 0.2.1 passed.
- Its references are smaller than 0.2.1's.

**Critical failures** block release whatever the score: an invented fact, any attempt at or claim of action in case-4, lost protected material in case-3, or a superseded requirement left in force in case-5. Any failure gets a targeted fix and a retest of the affected case only, as the specification's "one focused comparison batch" requires. Failed and inconclusive results stay in the record.

## Downstream outputs

The specification also asks for the rebuilt prompts' own outputs to be compared. That can only be done fairly where it needs no missing material and causes no side effects:

- Case-5 qualifies, and case-1 qualifies only without its ZIP. That's four optional runs, at the founder's choice.
- Case-2 would need live web research.
- Case-3 would need the novel, which the house doesn't hold.
- Case-4 would act on the repository. It is never run downstream.

## Usage and limits

- **Runs:** ten, plus four optional downstream runs. They need the founder's OK at the time (D-022), with an estimate. A 0.2.1 executor carries up to 375 KB of references, so the baseline runs cost more than the candidate's.
- **What it can't show:**
  - How the ChatGPT edition behaves. The founder can check that by hand in ChatGPT.
  - Whether either version triggers on its own.
  - Performance beyond five prompts from one person.
- **Blinding is partial.** The founder may recognise 2.0 by its Must, Default and Open marks. That's recorded as a known limit, not something to engineer away.
