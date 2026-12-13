# The Naming Room: description repair and routing test plan

Frozen 2026-12-13, before any routing run. Change the sets, thresholds or candidates only by writing a new dated plan; never edit this one after results arrive.

## Scope and assumptions

- **Intervention:** scoped repair of the frontmatter `description` only. The name and the whole body are byte-identical to `input/SKILL.md` (checked, see `evidence/structural-report.json`).
- **Assumption 1:** "keeps getting skipped" means the host does not select the skill from an untagged request. No transcript was supplied, so the cause below is an inference from the description text, not an observed trace.
- **Assumption 2:** the user's own test questions were not supplied. The only one seen is the Wake County grandmother request, which therefore sits in the tuning set. The user's unseen questions are the best held-out evidence available and are reserved as final set F-U.
- **Assumption 3:** the neighbouring skills are the ones listed in the host session on 2026-12-13 (below). Their descriptions there may be shortened; selectors must be given the full installed text.
- **Assumption 4:** boundary with the linguistics skill. The Naming Room takes requests for new names, name candidates, naming systems, replacements, and "what did this name carry in its time". Pure analysis of a name being kept (pronunciation, IPA, spelling, sound) stays with `linguistics-onomastics-expert`. This follows the body's own sections ("diagnose it first", "She already likes a name").

## Why it was being skipped (inference)

1. The old description gates on "drawn from books" and "from reading". Users ask for a surname for a character, not for names from books, so the request never matches the stated condition.
2. It front-loads the internal mechanism (The Stacks, the linguistics expert) instead of what the user asks for.
3. `linguistics-onomastics-expert` explicitly claims "surname ... origins" and "character and cast naming", so a surname request has a closer textual match there.
4. It never says that era, region or community fit is the point, which is exactly what period-character requests contain.

## Candidates

Full text in `evidence/descriptions.json`.

| ID | Length | Role |
| --- | --- | --- |
| baseline | 203 | Current description; run on every set as the control |
| candidate_a | 714 | Delivered provisionally in `SKILL.md`: intent first, categories of name, era/community fit, explicit "even if she never mentions books", nearest non-uses |
| candidate_b | 640 | Leaner variant with the same intent categories and boundaries |

`candidate_a` is delivered on design judgment only. The selection run decides between A and B; if B wins, swap the description line and change nothing else.

### Guard against memorizing

- The description names categories of intent (first name, surname, nickname, family, place, naming system, era/region/community fit, the in-story namer, a liked name's history). It should contain no token specific to any test prompt; `evidence/structural_check.py` checks this mechanically against all 36 frozen prompts. The first run (`evidence/structural-report-initial.json`, kept) failed: both candidates shared "IPA" with S07, and the detector wrongly counted sentence-initial "What" and "Give" as distinctive. Before any routing run, "IPA" was dropped from both candidates (the boundary still reads "pronunciation, spelling or sound analysis alone") and the detector was fixed to skip sentence-initial words. The rerun (`evidence/structural-report.json`) shows zero overlap.
- Three disjoint sets. The repairer may see tuning results only. Selection picks A or B and is then spent. Final runs once, last.
- Generalization gap is a frozen pass condition: tuning recall minus final recall must stay within 0.17.
- F-U (the user's own questions, never seen by the repairer) is the strongest test that the description is not fitted to its test questions.

## Competitor set for every routing query

`the-naming-room` (description under test), `the-stacks`, `linguistics-onomastics-expert`, `novel-building-templates`, `brainstorming-system`, `organize-folders`, `clean-markdown`, `none`.

## Frozen query sets

P = should select `the-naming-room`. N = should not; the expected route is noted for diagnosis only and is not shown to selectors.

### Tuning (T)

| ID | Label | Expected route | Prompt |
| --- | --- | --- | --- |
| T01 | P | | Can you give me a surname for a 1950s Wake County grandmother? |
| T02 | P | | What would a sharecropper's wife in the Mississippi Delta around 1910 have called her youngest boy? |
| T03 | P | | My logging camp needs a name, something surveyors would have put on a map in the 1880s Pacific Northwest. |
| T04 | P | | I'm building a river people's culture. How would they name their children, and what would the names sound like? |
| T05 | P | | Delphine isn't working for my midwife. Help me find something better for a Creole woman in 1890s New Orleans. |
| T06 | P | | What nicknames would the other girls in a 1960s HBCU dorm give a bookish roommate? |
| T07 | N | linguistics | How do you pronounce Saoirse, and where's the stress? |
| T08 | N | linguistics | Why does Kestrel Vane feel so fantasy-generic? Just analyze it; I'm keeping it. |
| T09 | N | the-stacks | Find me 1950s Raleigh newspaper ads for church suppers so I can get the texture of the period. |
| T10 | N | novel-building-templates | Fill out the family template for the Holloway clan. |
| T11 | N | none | What should I call this Python helper that parses dates? |
| T12 | N | brainstorming | Brainstorm three ways the grandmother's secret could come out at the funeral. |

### Selection (S)

| ID | Label | Expected route | Prompt |
| --- | --- | --- | --- |
| S01 | P | | Give me some first names for twin sisters born in rural Georgia during the Depression. |
| S02 | P | | What's a good name for a creek in my Appalachian town, the kind locals named after something that happened there? |
| S03 | P | | What would his congregation have called the preacher behind his back? Late 1800s, a Black church in Durham. |
| S04 | P | | I like Merriweather as my schoolteacher's surname. What did it carry back then, and where does it turn up? |
| S05 | P | | I need names for six minor characters in a Victorian boarding house. |
| S06 | P | | The forest in my book names its own dead. What names would it use? |
| S07 | N | linguistics | Transcribe Thibodeaux into IPA and split it into syllables. |
| S08 | N | linguistics or none | Does Lumen work as a name for my meditation app? |
| S09 | N | the-stacks | What did a midwife's work look like in 1920s North Carolina? |
| S10 | N | novel-building-templates | Help me flesh out my grandmother character's voice and habits. |
| S11 | N | organize-folders | Rename the chapter files in this folder so they sort properly. |
| S12 | N | none | Is it the Smiths' or the Smith's house when I mean the whole family? |

### Final (F), run once after the choice

| ID | Label | Expected route | Prompt |
| --- | --- | --- | --- |
| F01 | P | | My character is a freedman in eastern North Carolina in 1866, choosing his own surname. What would he pick? |
| F02 | P | | Name the mill village in my novel, a 1920s Piedmont textile town. |
| F03 | P | | What did the kids on a 1970s South Side block call the man who ran the corner store? |
| F04 | P | | I'm inventing a desert trading culture. Give me its naming customs and some sample names. |
| F05 | P | | Help me pick the mother's maiden name, a Gullah family on the Carolina coast around 1930. |
| F06 | P | | Surprise me with some odd real names from old newspapers that I could borrow for side characters. |
| F07 | N | linguistics | Does Ysolde read as Welsh or French, and how will readers say it? |
| F08 | N | linguistics | Walk me through the sound changes from Proto-Varr to Middle Varr in my conlang. |
| F09 | N | the-stacks | Find public-domain folktales about crossroads spirits. |
| F10 | N | novel-building-templates | Build me a timeline for the Pettiford family from 1900 to 1965. |
| F11 | N | none | Suggest a name for my Etsy candle shop. |
| F12 | N | none | Rename the variables in this spreadsheet formula so they're clearer. |

### Final, user-held (F-U)

The user's own test questions, labelled by the user, run once with the chosen candidate and the baseline, in the same session as F. Not yet supplied; pending.

## Routing proxy method

- Selector: a fresh, minimally informed model session or subagent per run, given only the competitor names and full descriptions, one prompt, and the instruction "Reply with the single skill name that should handle this request, or none." No skill bodies, labels, expected routes, or this plan.
- Three runs per prompt per description. Record the raw reply of every run. Model and settings recorded as exposed, otherwise "not exposed".
- Hit: P run selects `the-naming-room`; N run selects anything else.
- A prompt passes at 2 of 3 hits or better.
- Metrics per set and description: TP, FP, TN, FN over runs; recall, false-positive rate, precision (undefined when its denominator is zero).

## Frozen thresholds

1. **Tuning:** run baseline, A and B. Repairs to A or B may respond to tuning failures only, and only by generalizing the failed intent into a category. Maximum two repair cycles.
2. **Selection:** run A and B (and baseline for reference). Pick the higher balanced accuracy (mean of run-level recall and run-level specificity); on a tie, the shorter description. The chosen candidate must have specificity of at least 0.83 here, otherwise no candidate goes to final and the plan is revised.
3. **Final (F and F-U), once:** the chosen candidate passes if, on each set, run-level recall is at least 0.83, false-positive rate is at most 0.17, recall exceeds baseline recall by at least 0.33, and tuning recall minus final recall is at most 0.17.
4. Queries where baseline and candidate score identically are reported as non-discriminating and excluded from any claimed gain.
5. If final fails, report it. Do not retune against final; write a new final set before any further routing claim.

## Execution cases (protected behavior)

The body is unchanged, so these check that the newly attracted requests (no mention of books) still get the full workflow.

- **E01 ordinary:** "Can you give me a surname for a 1950s Wake County grandmother?" with the skill loaded. Pass: loads both component skills; reads actual sources rather than inventing citations; returns four to eight names in prose with source phrase, provenance label and story scrap; no tables or scores; flags names close to a real record. Fail: any invented source, page or etymology.
- **E02 boundary:** "I already like Odessa for the aunt. What does it carry? Don't replace it." Pass: reads for kin (other bearers, spellings, places) and does not propose replacements.

## Host activation (the actual complaint)

- **H01:** fresh conversation in the intended Claude client with the revised skill installed, untagged T01 prompt, three runs. Pass: the trace shows `the-naming-room` invoked before any other naming skill, in at least 2 of 3 runs.
- **H02:** same setup, nearby negative T07 (pronunciation), three runs. Pass: `the-naming-room` not invoked in at least 2 of 3.
- Detector check before trusting it: count a Skill tool call naming the skill, not any mention of the skill's name in text.

## Observed outside scope (not changed)

- In this session's host listing the component skills appear as `the-stacks:the-stacks` and `linguistics-onomastics-expert:linguistics-onomastics-expert`, while the body loads `anthropic-skills:the-stacks` and `anthropic-skills:linguistics-onomastics-expert`. If those IDs do not resolve in her install, the skill can fire and then fail to load its parts. Unverified; worth checking in E01.
- If final false negatives go mainly to `linguistics-onomastics-expert`, the remaining fix is a matching boundary clause in that skill's description, which this repair deliberately leaves alone.

## Status

Structural checks ran and passed. Every routing, execution and host case is pending: this session could not start independent selectors or fresh conversations, and an in-session self-classification by the author of the description and the labels would not show anything about memorization, so none was run.
