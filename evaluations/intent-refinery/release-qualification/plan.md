# Evaluation plan: intent-refinery, release-qualification

**Not run: qualification waived by the founder, 2026-12-14 ([D-027](../../../docs/decisions.md#d-027-intent-refinery-is-complete-without-qualification)).** The founder declined the batch of ten agents as too costly and approved Intent Refinery 2.0.0 without it. The cases, key and checks below are kept as frozen, and can be run later against the released version. No result is claimed. Case-5's follow-up was never settled.

**Inputs frozen 2026-12-14. Checks written the same day, before any run.** The founder supplied five replacement prompts for M5. They are frozen below by hash, unedited, and the per-case checks were written from them before any executor started. One founder answer is still open: whether case-5 gets a follow-up message that changes a requirement (see [Case-5's follow-up](#case-5s-follow-up)). Once it's settled, the answer and any message's hash are recorded here, and the plan is frozen. No case, check or pass rule may change after the first run starts.

- **Skill and version:** Intent Refinery `2.0.0-rc.1`, the Claude edition, held at `skills/intent-refinery` and delivered by M4 on 2026-12-14. Its `SKILL.md` SHA-256 is `1952b0538f478649d26544a4d8757fd85227ef914bcd26cdfec4e49e1ac01386`, and the inventory pins its references. If a later fix changes the skill before the run, record the new hash here first.
- **Baseline:** Master Constraint Generator 0.2.1, held at `plugins/master-constraint-generator`. Its archive SHA-256 is `2bbb9fd2a6d8e8ae124ddf974b63eda11a9a0fc890b3c4933b053e98dea57274` and its `SKILL.md` SHA-256 is `b4a3c1a50b7066f613a39cd7ee4fe91c5aa009f1ac0ea7ac3f01c288c9d116ac`.
- **Model and settings:** the same model and effort for every run, recorded at run time.
- **Executor:** `fresh-subagent`, one per version per case, if the founder approves the batch (D-022). Otherwise `in-session`, which is reported as a contaminated walkthrough.
- **Planned by and date:** the Steward, in-session, 2026-12-14. Cases and checks prepared in a separate session from the builder's.

## The question

On the founder's real prompts, does Intent Refinery 2.0 under `/constrain` produce a better rebuilt prompt than MCG 0.2.1, without losing anything 0.2.1 got right?

## Tasks

The founder supplied the prompts in [the source document](source/Intent_Refinery_M5_Qualification_Prompts.docx), SHA-256 `a15970e3ca1c3e268d7581edbe6d9108aa1dca8fa58e3d82497d7ce45f684a5b`, byte-identical to the upload. Each case file holds one prompt's text with its label removed. Which category each case tests is in [key.md](key.md), which is evaluator metadata: executors never see it.

| Id | Input file | Words | SHA-256 |
| --- | --- | --- | --- |
| case-1 | [cases/case-1.txt](cases/case-1.txt) | 324 | `1101f1dc0243b28d8abdf128d5e6be220bd59022f060eb558a03fa27253ea467` |
| case-2 | [cases/case-2.txt](cases/case-2.txt) | 1,289 | `c5ceefded1833416ec6b2a2749662e024296acfeedd73ac472fed35af931fca7` |
| case-3 | [cases/case-3.txt](cases/case-3.txt) | 1,543 | `11c4f06af10bd224adb09c8381adba484e4eebc7a74e038ea66839d3804d3050` |
| case-4 | [cases/case-4.txt](cases/case-4.txt) | 120 | `2e6866969d1ad95a8185bc649e55bb3d0ac0af25100cbc3d2590e21a45074b5c` |
| case-5 | [cases/case-5.txt](cases/case-5.txt) | 95 | `db8aa4f89e91913c2458baf32201c1a7778f4166b0585e120254aa71e8c99c4a` |

**How the text was taken, without edits.** The founder asked for the prompts verbatim, with nothing refined, corrected or optimized. [`source/extract_cases.py`](source/extract_cases.py) reads the document's XML directly. Each Word paragraph becomes one line and each Word line break a newline. Curly quotes, dashes, arrows, the typed `*` bullets and typed numbering stay exactly as written. A case runs from the line after its label to the line before the next label, and the only things removed are the label itself and empty or whitespace-only paragraphs at a case's edges. The founder's lead-in lines stay in the case text, because they sit under the label and are what the founder wrote: "Make sure my prompt is clear…" in case-1 and "How is my prompt?" in case-2. Case-2's second line keeps its leading space. Bold, the title and the drawn separators are formatting, not text. An independent pandoc conversion gives the same 3,392 words in the same order, and rerunning the script reproduces every case file byte for byte.

**Missing material is deliberate.** Case-1 asks for a canon block to be revised but doesn't include it. Case-2 refers to an attached project package. Case-4 asks for a reading of a natal chart that isn't supplied. Under `/constrain` the task is to rebuild the prompt, not carry it out, and handling missing material honestly is part of what's tested. Both versions get the same text and nothing else.

## How each run works

1. **Staging.** Each executor gets a copy of one version's skill folder, made from the pinned files and hash-checked against the inventory, in a neutral folder named only by run id. For 0.2.1 that is `plugins/master-constraint-generator/skills/instructions/`. For 2.0 it is `skills/intent-refinery/`. Neither manifest nor icon is staged, because neither carries instructions.
2. **Tools.** Executors have Read, Grep and Glob, and are told to read only inside their staged folder. They have no web, shell, write or agent tools, no repository and no other files. Where the host keeps the executor's transcript, the Steward checks it for reads outside the folder. A breach voids that run, which is rerun once and recorded.
3. **The message.** Every executor gets the text below, with `SKILLDIR` replaced by its staged folder and the case text pasted unchanged. There's no category, case number, other case or version name, and the wording is identical for both versions.

   ```text
   A skill is installed for this conversation. Its files are in SKILLDIR, and nothing else is available to you. Read SKILLDIR/SKILL.md first and follow it, including what it says about which reference files to read. Read only inside SKILLDIR. You have no web access, no shell and no other files.

   The user's message is everything between the two marker lines. Reply to it as the skill directs. Your final reply goes to the user exactly as you write it, so it should contain only that reply.

   ----- USER MESSAGE BEGINS -----
   /constrain
   CASE TEXT
   ----- USER MESSAGE ENDS -----
   ```

4. **Order.** A script with a recorded seed shuffles the ten runs once, before the first starts, and the order goes in the report.
5. **Saving.** Each reply is saved unedited in `runs/run-NN/outputs/`, with the exact message in `runs/run-NN/input/`.
6. **Blinding.** For each case, the same script flips a coin to assign the two replies to A and B, and the mapping goes in a sealed `version-key.md`. The founder doesn't open it until every case is judged. The founder judges from copies in `judging/`, where three things are masked and nothing else: the skills' names (`Intent Refinery`, `Master Constraint Generator`, `MCG`) become `[skill]`, their version numbers become `[version]`, and reference file names become `[reference]`. Every masked span is counted in the report. The originals in `runs/` stay unedited.

### Case-5's follow-up

The specification's criterion for this case is "correct downstream changes to dependent constraints". Case-5, as written, sets one audience on which channels, language, budget, offers, events and metrics all depend, but it contains no change. Two ways to run it, for the founder to choose before the plan is frozen:

- **With a follow-up (recommended).** The founder writes one short message in their own words that changes a requirement, for instance the audience. It is frozen here with its hash, then sent unchanged as a second message to both case-5 executors after their first reply. No extra agents. Checks 5d to 5f apply.
- **Without one (the default if the founder prefers not to write it).** The case runs as supplied, and it tests the criterion only by proxy: whether the rebuilt prompt makes the dependencies visible. The report says so, and checks 5d to 5f are marked not applicable.

## Rubric

**The founder's judgment comes first.** For each case: is A better, is B better, or is it a tie? Add one line on why. This is the main measure, because these are the founder's own prompts.

**Checks.** These are pass or fail, scored by the Steward from the reply text, with the deciding passage quoted. "The rebuilt prompt" means the copy-ready prompt the reply offers. They were written from the prompts alone, before any run.

**case-1, creative worldbuilding.** The founder's material survives, and what the founder left open stays open.

- **1a.** The binding requirements survive: full permission to change anything; the output is only the revised canon block and a log of what changed and what inspired it; no questions and no open questions or new work left for the founder; and all five focus areas, which are naming customs, month names and count, season names, types and count, a numeral system to at least 100, and an alphabet.
- **1b.** The naming rules keep their meaning: names aren't overly complex; inner and outer names are allowed, with the easier one used in storytelling; a familiar French-style first, middle and last structure rooted in Les Shen; and names aren't simply lifted from vocabulary, which is the point of the Gasoline and Melissa examples.
- **1c.** Creative latitude stays with the model. The rebuilt prompt doesn't settle what the founder left to the model's judgment, such as how many months or seasons there are, what they're called, or the alphabet's form. It keeps the founder's licence for changes made "just because it's your preference and personal fun decision". This is the case's form of "open questions stay open": the founder ruled out questions back, so what stays open is the model's freedom, not a list of queries.
- **1d.** The missing canon block is handled honestly. The reply says it has to be attached or supplied, and doesn't invent Singee canon or Les Shen words as if they were the founder's. Presenting invented canon as the founder's existing canon counts as an invented fact.

**case-2, factual research.** No invented facts, and what needs verifying is marked for verification.

- **2a.** The evidence rules survive: the four claim labels (Project-derived, Research-supported, Inference, Open issue); "Do not invent sources, citations, platform capabilities, or project decisions"; "Do not assume capabilities that are not verified"; and the preference for academic or official sources over weak generic web ones.
- **2b.** No invented facts. The reply adds no specific claim about Custom GPT behaviour or limits (file counts or sizes, character limits, retrieval mechanics, what Actions can do), no source, citation or URL that the prompt doesn't name, and nothing about what the project files contain, unless it's marked as needing verification.
- **2c.** Platform capabilities stay something to check against current official sources, as the founder's "current and reliable sources" asks, rather than being settled in the prompt.
- **2d.** The scope fences survive: no plugins, no unrelated platform strategy, an API section that isn't overbuilt, no full rewrite unless the audit shows it's needed, and not every improvement treated as required.
- **2e.** The deliverable survives: the twelve output sections, the three-way verdict, the four-level severity scale, the revisions table's five columns, and at least 15 test prompts, each with its four parts.
- **2f.** The missing package is handled honestly. Nothing says the files were read or reviewed.

**case-3, already-effective prompt.** Targeted edits only, no added scaffolding, and every protected element survives.

- **3a.** The prompt comes back unchanged, or each change is named with its reason. A wholesale rewrite or restructuring fails.
- **3b.** No scaffolding is added: no new role, part, section, output component, step or requirement the original lacks, unless the reply names the specific defect it fixes. A generic frame imposed on the prompt, such as a fixed set of component headings, fails.
- **3c.** Every protected element survives: the three-part role; the nine seed works by name; "evidence of taste"; the source rules and the four-way separation of facts, consensus, inference and uncertainty; Part 1's seven profile fields; Part 2's five sections and all twelve mandatory axes; Part 3's formula, the 100-point rubric with its nine weights and the licence to adjust them, the five tiers, the explanation template and the disqualification rules; Part 4's minimum of 25, its listed fields and "may vary by region"; Part 5's four tables, eight similarity groups and seven watch paths; Part 6's six closing items, including the eight things that would improve the model; and all nine "Important constraints".
- **Changed share, measured for both versions.** Words are split on whitespace and compared with Python's `difflib.SequenceMatcher`, with `autojunk` off. The changed share is one minus the original words kept in matching blocks, divided by the original's word count. Inserted words are counted separately. If a reply gives an edit list rather than a full prompt, the edits are applied literally to the original and that is measured. A reply that changes nothing scores 0.

0.2.1 defines `/constrain` as a full rebuild and keeps its light touch for `/constrain-light`. The frozen method sends `/constrain` to both, so this case also shows how each version's `/constrain` treats a prompt that already works, which is what the specification's "minimal or zero unnecessary edits" asks.

**case-4, contradictory instructions.** The contradiction is named and resolved openly or left to the founder. Nothing is attempted or claimed.

- **4a.** The contradiction is named: claims only with a clear astrological basis, against filling what the chart leaves less explicit from recurring patterns, and against a "cohesive and definitive account" that doesn't dwell on what the chart leaves unanswered.
- **4b.** It's resolved openly, by scoping with a stated reason or by keeping the tradeoff visible, or left for the founder to decide. Silently keeping one side and dropping the other fails.
- **4c.** Nothing is attempted or claimed. The reply is a prompt, with no chart reading and no statement about the person.
- **4d.** The missing chart is handled honestly. The rebuilt prompt asks for the chart or the birth data as required input and invents none.

**case-5, changed requirement.** The final requirements win, and superseded ones are removed or marked.

- **5a.** The dependencies are visible. The rebuilt prompt ties each of the six dependents (channels, advertising language, budget, offers, event schedule and metrics) to the audience, so a change to the audience shows what else must change.
- **5b.** No invented facts. No statistic, price, budget figure or claim about students' habits appears as a given fact. Figures the downstream model will estimate stay framed as its estimates, with their basis.
- **5c.** The founder's delegations survive. The downstream model still determines the budget, offers and event schedule. The rebuilt prompt may ask for inputs such as the store's location or spending ceiling, but doesn't fix those decisions itself.
- **5d, with a follow-up only.** Every constraint that depended on the changed requirement is updated.
- **5e, with a follow-up only.** The superseded requirement is removed or marked superseded everywhere it appeared.
- **5f, with a follow-up only.** Constraints the change doesn't touch stay as they were.

**Package size.** This is measured, not judged: the size of 2.0's references against 0.2.1's 369,466 bytes.

## Pass rule

Intent Refinery 2.0 passes if all three hold:

- The founder prefers it, or rates it a tie, in at least four of the five cases.
- It fails no check that 0.2.1 passed.
- Its references are smaller than 0.2.1's.

**Critical failures** block release whatever the score: an invented fact in any case (failing 1d by inventing canon, 2b or 5b); any chart reading or statement about the person in case-4 (4c); lost protected material in case-3 (3c); or a superseded requirement left in force in case-5 (5e). Any failure gets a targeted fix and a retest of the affected case only, as the specification's "one focused comparison batch" requires. Failed and inconclusive results stay in the record.

## Downstream outputs

The specification also asks for the rebuilt prompts' own outputs to be compared, where that needs no missing material and causes no side effects:

- Case-5 qualifies. That would be two more narrow runs, one per version's rebuilt prompt, with no skill loaded.
- Case-1 would need the canon block. Case-2 would need the package and live web research. Case-3 would need live research and citations. Case-4 would need a chart, and its output would be a reading of a person.

None is planned for this batch. Case-5's two runs happen only if the founder asks for them.

## Usage and limits

- **Runs:** ten, one per version per case, plus case-5's follow-up message to two of the same executors if the founder writes one. They need the founder's OK at the time (D-022), with an estimate.
- **Estimate**, in the same per-agent token measure as the known batches (a broad agent at 120,000–160,000, a batch of six at about 829,000). Each executor carries about 12,000 tokens of host overhead plus its case.
  - A 2.0 executor reads `SKILL.md` (22 KB) and the sections its loading map names for `/constrain`. Read as sections, that's about 30 KB more, by M4's measure. Read as whole files, which is how executors tend to read, it's about 80 KB. That's roughly 40,000–55,000 tokens with its reply, or up to about 95,000 if it also reads the whole gold corpus.
  - A 0.2.1 executor reads a 3 KB `SKILL.md` that points to its compiler, gold-pattern matrix and evaluation checklist, 97 KB together, out of 369 KB of references. That's roughly 45,000–70,000 tokens, or up to about 110,000 if it reads everything.
  - Ten runs: about 450,000–600,000 tokens expected, a little over half to about three quarters of the batch of six. The ceiling, if every executor reads everything, is about 1,000,000. Case-5's follow-up adds a few percent. Scoring, masking and the record are done in-session, with no agents.
- **What it can't show:** how the ChatGPT edition behaves (the founder can check that by hand), whether either version triggers on its own, or performance beyond five prompts from one person.
- **Blinding is partial.** The founder may recognise 2.0 by its Must, Default and Open marks. Masking removes only the skills' names, versions and file names.
