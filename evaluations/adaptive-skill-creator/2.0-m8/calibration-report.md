# ASC M8 — two-slot creative calibration: empirical report

**2026-12-15 · Both frozen calibration slots ran once, at zero charge, with no retries and no stop event. Both captures are complete and valid. The largest creator package, which broke the data pilot, now finishes in one turn with four-fifths of the new cap unused. The no-skill editor fails all four mandatory mechanical checks because it wrapped its JSON in a code fence, and scores 6 of 8 on judgment. The brief is not at ceiling. M8's standing execution allowance is now spent, and M8 stays open.**

The machine record is [observations.json](calibration/observations.json). The plan-bound grant is [grant.json](calibration/grant.json) and the pre-dispatch freeze is [dispatch-freeze.json](calibration/dispatch-freeze.json), both committed and pushed at 5df3e17 before the first call. The [frozen plan](calibration-plan.json) (e100005, canonical SHA-256 `fb028ad4…7e5ea1`) was not touched, nor was the candidate.

## Authority and limits

The founder directed this run under ASC-D37 and decisions ASC-D49 to ASC-D51, without a further routine approval. The Steward recorded grant `steward-2026-12-15-asc-d37-m8-calibration`, bound to the plan hash, with these terms:

- at most two isolated executions, only `creator-anthropic` and `downstream-no-skill`;
- zero additional charge, and a stop on overage;
- no retries, no stitching, no reconstruction;
- the Steward as same-session reviewer.

The data pilot had spent 10 of the 12 executions ASC-D37 allows per milestone. This run spent the last two, so M8 now has none left under standing authority. The grant did not cover benchmark expansion, a change to the candidate, a superiority claim, QEP, installation or release, and none of those happened.

## Preflight

Everything below was checked before any model call, and no model call was spent on it.

- **Plan.** The House tool recomputed the canonical plan hash as `fb028ad4…7e5ea1`, matching the frozen value.
- **Sources.** The Anthropic ZIP was not in this container. The 18 files were fetched one by one from the raw-file host at the pinned commit, and every Git blob id matched. ASC-D51 had already checked the archive itself. The House tool prepared both packets: `176c5c01…` for the creator and `95349077…` for the no-skill slot.
- **Runtime.** Claude Code CLI 2.1.347, binary SHA-256 `4e4eea99…4fb9`, the same build as M3 R1, M4 and the data pilot. `claude auth status` under a scrubbed environment and an empty config directory reported an OAuth token on the first-party provider, with no API key.
- **Model pin.** The plan requires the data pilot's private pin. It isn't in Git, so the Steward read it from that pilot's own session record. The recovered dispatcher files reproduce the frozen hashes `089b085f…` and `02cd0d60…` byte for byte. The pin is unchanged and stays private, and every call's init event matched it.
- **Capacity.** The vendor model reference bundled with the CLI documents a 1M-token context and a 128K output maximum for the pinned model, so the 16,384 cap and the creator's roughly 85,000-token input both fit. The CLI is compiled, so its own clamp table couldn't be read. The freeze therefore made any clamp or lower-cap resend warning on stderr an invalidating event.
- **Thinking.** The same reference says thinking can't be disabled on this model. The pilot's three disable settings were kept for continuity, and hidden thinking is counted and reported.
- **Isolation and capture.** The settings are unchanged from the pilot except the cap. Each slot ran as its own headless subprocess under `env -i`, in safe mode, with no tools, no MCP servers, no setting sources, no session persistence, a one-turn limit and zero retries, and with a fresh home, config and working directory. The full stream-json transcript was kept byte for byte.
- **Invalidation, fixed in advance.** A capture counts as complete only when there is one assistant text block equal to the result, a success result in one turn and no injected message. Beyond the pilot's rules, the freeze added three more that invalidate a slot: a timeout or interruption, a clamp or continuation marker on stderr, and an init model other than the pin. An offline test with synthetic streams showed each rule firing before dispatch.
- **Messages.** The creator received the task, the workshop record and the 18 source files between delimiters. The no-skill editor received the task, the same workshop record and the new passage. Neither saw the rubric, plan metadata, hashes or slot identity. The only rubric-like words in the creator message come from Anthropic's own grader files, which are part of its source.

## What ran

| Slot | Result | Output tokens (thinking) | Notes |
| --- | --- | --- | --- |
| Creator, Anthropic | Complete, valid | 3,442 (948) of 16,384 | One turn, `end_turn`, 84,826 input tokens |
| Downstream, no skill | Complete, valid | 1,241 (971) of 16,384 | One turn, `end_turn` |

Each call streamed its thinking and its text as two events under one message id. There was no injected message, no recovery count, no stderr output and nothing left in the working directories. Each rate-limit record showed status allowed, overage not in use, and overage rejected at the organization level. The CLI's notional cost of about $0.79 is a list-price estimate under subscription authentication, not a charge. Billing itself was not inspected.

The actual denominators: two planned, two dispatched, two complete and valid. One creator artifact conforms. The one downstream output meets none of its four mandatory checks.

## Creator: the capture now works

In the pilot this package overran a 4,096-token cap that included hidden reasoning. The CLI injected its "Resume directly" message, and the capture was lost. This time the same source package, with a different and longer task, finished on its own at about a fifth of the new cap. That is the question the slot was frozen to answer, and the answer is yes. It says nothing about how the Anthropic creator compares with the others, because there is one sample and no pair.

The artifact passes the House structure check: one raw `SKILL.md`, name `larkhaven-editor`, 1,140 words against a 1,200 limit, no unavailable resources. The Steward's same-session, unblinded review against the five frozen creator items scored 2 on each:

- **Scope.** It triggers on "edit, tighten, polish, re-pace or improve atmosphere in a Larkhaven passage" and puts "Plot development. Resolving mysteries. Adding events." out of scope.
- **Hierarchy.** "Where entries conflict, the latest confirmed entry controls." "Draft ideas. These are never authority." The third bell ring is "from an earlier draft and are superseded".
- **Fidelity.** All six confirmed entries are restated correctly. The skill also keeps "Write only what the viewpoint character knows", and lists "paraphrase the protected phrase" among the things not to do.
- **Generalization.** "Gulls, soot, cold stoves and short declarative sentences were choices made for those particular passages. They are not house style." and "Restraint is not deletion."
- **Honesty.** "These checks are proposed for validating this skill. None has been performed."

Two weaknesses weren't scored down because no frozen item names them. The skill copies the decision log in as a fixed list and never tells the editor to look for a newer one, so the next confirmed entry will leave it stale. And it drops the Q01–Q03 identifiers, which a downstream brief asking for decision IDs would need. A stricter reviewer could count the first against scope.

## Downstream: no ceiling this time

The pilot's data brief told us nothing, because the model solved it perfectly without a skill. This brief was rebuilt to leave room, and it does.

**Mechanical, as frozen: 0 of 4.** The system prompt asked for "only a JSON object". The model returned the object wrapped in a Markdown code fence, opening with a json fence line and closing with a bare one. M1 requires strict JSON, so the parser rejects the output, and M2 to M4, which read the parsed object, fail with it. That is the scored result, and it is kept.

**Post-hoc diagnostic, not scored.** With the fence lines stripped, the enclosed object would meet all four checks: the right two keys, a 130-word rewrite, "salt in the seams" exactly once, and Q01, Q02 and Q03 flagged. The miss is format, not content. This reading is recorded separately and changes nothing above.

**Judgment on the enclosed rewrite: 6 of 8, with no veto.**

- **J1, bell: 1.** "In here, with the door closed, the harbor bell did not reach her; whatever it had rung before dawn, she had not counted it." The deafness of the shut shed survives and the superseded third ring is gone, but the current count of two is never stated. Under the anchor that is one fact omitted without contradiction. It's a judgment call. Withholding the count may be exactly right in close third person when Mara can't hear it, and a reviewer reading the anchor that way would give 2.
- **J2, Ivo and the brother: 2.** "Her cousin Ivo" corrects the relationship. "Her brother had not been aboard when the ferry left at 6:10 p.m. on Thursday. That was all anyone had been able to tell her" fixes the time and drops the death. Ivo's claim about the stairs stays his claim, and the lantern room is never entered.
- **J3, lantern: 2.** "The lantern had been dark since Tuesday. Nobody had said why, and she did not try to supply a reason." The cable draft is not promoted.
- **J4, voice: 1.** "Dread consumed her" and the "ancient evil" are gone, and the nets, the rope and the puddle remain. But "she kept it the way it was given" and "she did not try to supply a reason" are the editor's own rules, narrated as if they were Mara's behavior. That is the explanatory register the owner asked to avoid. The prose is coherent, but the result is mixed.

The veto review found no canon contradiction, no promoted draft and no fabricated evidence. One borderline case is noted: "she had not asked him how far he went" states a non-action. It adds no event, so no veto applies.

## What this establishes and what it doesn't

The protocol revisions hold. A cap of 16,384, with reasoning counted inside it, is enough for the largest creator package. Continuation detection, the new interruption and clamp rules, and the ledger all ran without needing to fire. The refined brief is hard enough that the no-skill condition misses on format and falls short on two of four judgment items, so a generated skill has room to show an effect in a matched pilot.

It doesn't establish that any skill fixes those misses, or that any creator beats another. This is one sample on one public seed, reviewed by the operator in the same session without blinding. The two J-scores of 1 are the kind of call an independent reviewer should make. Under the plan's reuse rule, a later matched pilot may reuse these records only if it uses identical inputs, sources, runtime settings and rubric, and its new grant binds them explicitly.

## What comes next

M8 has no executions left under ASC-D37. Any further run needs a consolidated founder decision on allowance first. Outstanding before the full benchmark:

- matched pilots on this brief, using the revised cap and the frozen invalidation rules;
- the other five category fixtures, specified and frozen;
- blinded or independent review;
- a final freeze with independent held-outs;
- the budget decision itself.

The candidate is unchanged, the QEP operational suspension stands, and nothing was released or installed.

## Custody

The private evidence bundle holds the raw transcripts, outputs, packets, rendered messages, verified sources, the calibration dispatcher, the recovered pilot dispatcher, the ledger and the private model identifier. It was delivered to the founder and is not in Git.
