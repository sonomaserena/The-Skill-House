# Reflective Dialogue — execution protocol

## Run setup

Each deliberation gets a unique `run_id`, timestamp, user question, `mode`, list of participants, `execution_mode` (`single_model_perspectives` or `independent_agent_runtime`), specific known source references and an explicit budget. Unless the user asks for a transcript, prioritize clear findings.

### Whisper

- Convene 1–2 perspectives.
- Each contributes at most one key observation and one challenge/alternative.
- Present a two-to-six sentence synthesis. Only save if a material reusable knowledge improvement occurred or user asks.

### Conversation

- Convene 2–4 perspectives.
- Round A: each gives a distinct perspective and at least one assumption.
- Round B: invite 1–2 pointed rebuttals, concrete revisions or alternatives; do not force all roles to speak twice.
- Chronicler or coordinator records agreement, disagreement, uncertainty and next meaningful step.
- Preserve short attributable exchanges if requested; label simulated vs separate-agent dialogue accurately.

### Deep Reflection

- At most 3 rounds initially: inquiry (with source reads where supported); pressure test (critical contrasts + evidence); response (revisions and new unresolved questions).
- Favor actual retrieval/inspection over elaborate speculation when factual grounding is missing.
- Stop early when another round adds no new evidence, disagreement or actionable alternative.
- Output: method, sources, findings, specific disagreements, revised positions, value-added per agent, open questions, proposed experiment and save status.
- If the author asks to continue, extend bounded rounds with a named reason, not an infinite self-conversation.

## Independence and evidence

- In the plugin's current skills-only mode, one model can *stage* public role contributions, but that does not constitute independent model calls or an internal monologue.
- For a genuine independent-agent run, require actual tool evidence: per-agent model-call receipt or trace/response IDs, separation of prompts, coordinator synthesis and persisted output. Calling several roles in one chat message is **not** evidence.
- A repository log is authored evidence of a run only if its contents are grounded in a real executed exchange; it does not run itself.
- Hidden model chain-of-thought is never logged, reconstructed or presented as a direct transcript. Public role artifacts are deliberately generated, reviewable explanations.

## Decision quality

Prefer a substantive disagreement over superficial agreement. If factual evidence is absent, say what source/experiment is needed. Exclude irrelevant agents. Make at least one perspective revise when critique actually warrants it; never manufacture conversion. Do not overwhelm the author's own ideas.
