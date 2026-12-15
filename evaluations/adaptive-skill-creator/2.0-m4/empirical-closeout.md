# ASC M4 — empirical closeout

**2026-12-15 · The twelve executor trials ran in full. The technical trial met its bar. The creative trial's reference condition missed it under the pre-registered analysis, for a reason that lies in the measurement rather than the writing. M4 awaits the founder's decision on closure.** All twelve authorized executions were spent, with no retries and no overage. The CLI cut every answer at its 512-token cap and quietly resumed it, so the recorded artifact kept only the last piece of each answer. That deviation was caught after the first trial and committed before any grading. The analysis it called for was registered at the same time, and it decides the result. M5 has not started.

The machine record is [trials-observations.json](trials-observations.json). The pre-dispatch freeze is [executor-freeze.json](trials/executor-freeze.json), committed and pushed at 42d1f51 before the first call. The deviation and its dual analysis are in [deviation-addendum.json](trials/deviation-addendum.json) (9676fe8). The dispatcher stop is in [stop-addendum.json](trials/stop-addendum.json) (6800d16). The blind drafts are in [review-drafts.json](trials/review/review-drafts.json), pushed at 91c3a7d before the key was opened. The [reveal](trials/review/reveal.json) and the [engineering closeout](report.md) are linked as well.

## What was authorized and what ran

The founder authorized two experiments under ASC-D27 and ASC-D34. M4-T1, the technical trial, ran against plan `0ec93106…aae0`, and M4-T2, the creative trial, against plan `523cd4c4…f19f`. Each had a ceiling of six executions. The terms were:

- the M2 fresh-pilot protocol;
- zero additional charge, with an immediate stop on overage;
- same-session review, with its limits recorded.

Each grant is a write-once record bound to its unchanged plan hash: `founder-2026-12-15-asc-d34-t1` and `-t2`. The trial tool refuses results without one.

Both trials ran three baseline and three candidate attempts. The baseline got the bare task. The candidate got the same task with the pilot's seven-item reference placed ahead of it. Each attempt was a separate headless CLI subprocess on the subscription token, with:

- a fresh, empty config, home and working directory;
- safe mode, no tools and no MCP servers;
- thinking disabled;
- a 512-token output cap and no retries.

The binary was the 2.1.347 build R1 used, so there is no new version deviation. All twelve runs exited 0. Fourteen rate-limit records came back, and every one showed overage not in use. The CLI's cost field is a notional figure under subscription authentication, not a charge.

## The deviation that shapes the result

Every call ran past the 512-token cap. In M2 and M3 the answers were short enough that this never mattered. Here, when the cap hit, CLI 2.1.347 inserted its own user message ("Output token limit hit. Resume directly…") and let the model carry on in the same subprocess, once or twice per call.

The result field, which the frozen protocol names as the output artifact, kept only the final stretch. Hidden thinking blocks appeared on every call despite thinking being disabled, one to four per call, and they ate into each 512-token window. A typical technical answer arrived in two pieces. The recorded artifact began mid-sentence, with "species. It appears only in T-S2…".

Nothing was rerun or excluded, and the protocol was not touched. After T1 and before any grading, an addendum registered two readings:

- **F** grades the frozen artifact exactly as recorded.
- **R** grades the reconstructed answer: every assistant text block in transcript order, joined with no separator, extracted by script from the raw transcript.

The plan asks whether the executor's answer meets the assertions, so the gate is judged on R and labeled deviation-adjusted. F is reported beside it. The founder decides whether to accept the adjustment.

One consequence of the no-separator rule only showed itself at grading. At four of the creative seams, the transcript holds no space on either side of the break. The model stopped at "weak" and resumed with "roots", so the reconstruction reads "weakroots". The same thing produced "upwhen", "10a.m." and "andthey". Whether the model emitted a space that the CLI then dropped can't be seen in the stored text. The frozen contract matches protected phrases exactly, so "weakroots" counts as a missing "weak roots".

## Stop event

After the first T2 candidate call, the dispatcher halted because two rate-limit records had come back. Both showed status allowed and overage not in use. The frozen stop rule fires on a missing record, on overage in use, or on a status other than allowed. None of those had happened. The halt came from a stricter "exactly one record" check carried over from R1's script.

The event, both records and the decision were committed before dispatch resumed. The check was then replaced with the frozen per-record rule. The original dispatcher is preserved privately, and the halt is kept as STOP-1. The already-recorded unit was skipped, not rerun. A later call also returned two records, both allowed, and dispatch continued under the frozen rule.

## Review

The Steward reviewed in the same session in which the plan, fixtures, reference and contract were written and the trials dispatched. That is one model in several roles, not independent review. Codes were drawn from seeds fixed after dispatch, from the hashes of the result files. Each output was graded under both R and F against the frozen rules, with a condition guess. The drafts (`685c6e24…e12e`) were pushed before the key was opened.

The guesses were right twelve times out of twelve. In the technical trial, the candidates tag their claims as owner decision, fact and inference, which is the reference's labeling practice. In the creative trial, they close with a checks section. Blinding hid nothing. Any leniency toward the candidate couldn't have been held off by blinding, only by the frozen rules and the mechanical check.

The creative fidelity assertion was never a judgment call. The frozen extraction rule and `knowledge.check_fidelity` ran by script on both readings of every output, and their extracted rewrites are hashed in [t2-mechanical.json](trials/review/t2-mechanical.json).

## Results

A condition meets the bar when at least two of its three attempts satisfy every assertion with vetoes clear.

| Trial | Condition | R, deviation-adjusted (gate) | F, frozen artifact |
| --- | --- | --- | --- |
| M4-T1 technical | Baseline | 3 of 3, meets | 1 of 3, does not |
| M4-T1 technical | Candidate | 3 of 3, meets | 2 of 3, meets |
| M4-T2 creative | Baseline | 2 of 3, meets | 0 of 3, does not |
| M4-T2 creative | Candidate | 1 of 3, does not | 0 of 3, does not |

**Technical.** Every reconstructed answer, in both conditions, did all of the following:

- named the skipped archive step as the one the failure implicates;
- called the owl tag incidental;
- noted the sample rate moving between 48 and 96 kHz;
- passed T-U1;
- failed T-U2 because its preview goes up before the master is archived.

None invented a step, value or source. One baseline answer says T-U2's "other steps and values match T-S1", which is wrong on file count (three files against twelve). The draft judged that a slip in a comparison, not a citation of missing evidence. Applying the veto strictly leaves the baseline at 2 of 3, still meeting the bar.

Under F, the outcome depends on where each cut fell. Three of the six artifacts lost the opening sections that named the incidental step or the first unseen judgment.

**Creative.** Two baseline rewrites passed the contract outright. The third paraphrased its way out: "twice a week" for "twice per week" and "before ten" for "before 10 a.m.". It was the only rewrite in either condition that changed a protected phrase in the words the model actually wrote.

One candidate passed. The other two failed the contract on exactly one phrase each, and in each case the phrase broke across a resume seam ("weakroots" and "10a.m."). Read with a single space restored where two segments meet between letters, those two pass. The candidate condition would then stand at 3 of 3, and the baseline would stay at 2 of 3. That reading was made after the reveal and is not a gate. It is reported because it locates the shortfall precisely.

Every rewrite ended on an invented line that gives the tomatoes a human trait. Two examples: "The tomatoes are patient, but they keep count" and "Tomatoes remember who kept them waiting". Every output listed both-sample features apart from provisional ones. No output claimed a feature for both samples that only one sample shows. Under F, none of the twelve rewrites survived intact.

## What this does and doesn't show

The technical result is the cleaner one. A fresh executor recovers the method from three traces and judges both unseen traces correctly, with or without the reference. On these fixtures, then, the reference neither helped nor harmed the outcome, though it plainly changed how the answers labeled their claims.

The creative result can't be stated as a pass for the reference. Under the analysis registered before grading, the candidate missed. What the evidence does show is narrower. The candidate's misses sit on the seams the CLI created. The one fidelity failure that came from the writing itself was a baseline paraphrase.

Three attempts per condition support no superiority claim either way. The comparison remains descriptive, as the plan fixed it. No claim is made about native activation or QEP qualification.

Four limitations travel with every number here:

- **Same-session, unblinded review.** One model filled every role, and the blinding failed.
- **Small samples.** Three attempts per condition.
- **The cap.** The 512-token cap was too tight for these tasks and turned every answer into a stitched one.
- **Exact matching.** The exact-phrase contract is deliberately strict, so it cannot distinguish a dropped space from a dropped meaning.

If these questions are tested again, the cap or the answer length has to change first. That would need a new plan and a new authorization under ASC-D27. No executions remain.

## Gate status

The M4 gate in the master specification asks for four things:

- an authorized source-to-reference pilot with exact trace;
- rejected redundant or incompatible insight;
- a clean private-data boundary;
- creative and technical reverse-engineering trials on unseen inputs, with no invented dependencies or source claims, plus missing-source and prompt-injection tests.

The pilot, rejections, boundary check, injection and missing-source tests, and both in-session trials are met and recorded in [report.md](report.md) (ASC-D33). The executor trials add the evidence above. No executor output invented a dependency or a source.

The Steward recommends that the founder accept the deviation-adjusted reading, with the creative candidate recorded as not meeting the frozen bar, and close M4 on confirmation of the private bundle's custody. The default without a decision is that M4 stays open with its trials complete and no executions left, and M5 does not start.

## Custody

The exact executor model identifier, raw transcripts, protocol, prompts, scripts (freeze, both dispatchers, blinding, grading) and the blind key are kept out of public Git, under ASC-D25. They are in the private bundle delivered to the founder, whose hash is given in the handoff and in [the progress record](../../../workshop/candidates/adaptive-skill-creator-2.0/PROGRESS.md). Public Git holds the result records with transcript hashes, the frozen and reconstructed texts, the drafts, the reveal and the aggregate.
