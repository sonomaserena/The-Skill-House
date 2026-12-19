# Routing map

What to reach for in each mode. Paths are relative to the repository root. A path you can't open in this host is a handoff item, not something to describe from memory.

## Discovery

- **Role:** Librarian, with the Steward as Research Scientist.
- **Start from:** `registry/inventory.json`, A Common Place's Skills Book, `workshop/research-register.json`.
- **Method:** the Skill Research & Development skill at `skills/skill-research-development/SKILL.md`, at the lightest depth that answers the question.
- **Deliver:** a recommendation with what it rests on, or a gap worth a candidate proposal (`workshop/templates/candidate-proposal.md`).

## Investigation

- **Role:** Anatomist.
- **Method:** the Capability Mining Protocol in `workshop/README.md`, with the reverse-engineering candidate at `workshop/candidates/reverse-engineering/SKILL.md` for mechanism recovery. Read source code, never run it during discovery.
- **Start from:** existing dossiers in `workshop/dossiers/` and the M1 resource register at `docs/blueprint/M1-resource-register.json`.
- **Deliver:** a dossier from `workshop/templates/capability-dossier.md`, separating exact reconstruction, functional reconstruction, adaptation and speculation.

## Creation

- **Role:** Architect.
- **Method:** the Adaptive Skill Creator, reached as `docs/blueprint/M2-integration-contract.md` describes. Use the canonical core from the Adaptive repository when you can read it. Otherwise use the held copy at `skills/adaptive-skill-creator/SKILL.md` and say it is the older version. For a new capability or uncertain repair, start with the research workflow in `workshop/research/README.md`.
- **Packaging rule:** one folder per skill, one `SKILL.md`, folder name equals `name`. See AGENTS.md.
- **Deliver:** a candidate in `skills/` or `workshop/candidates/`, an inventory entry with status `candidate`, pinned with `scripts/pin.py`, and a CHANGELOG line saying why.

## Synthesis

- **Roles:** Anatomist to map what each source does well, then Architect.
- **Method:** the Adaptive Skill Creator under the same contract, preserving each source's essential behavior and the author's voice. Record what was dropped and why.
- **Deliver:** one candidate plus a short map from each source mechanism to where it now lives.

## Evolution

- **Roles:** Evaluator to reproduce the failure, Architect to repair, Evaluator to retest.
- **Method:** reproduce first, change the smallest thing, check a neighboring behavior that must survive. A held skill needs a CHANGELOG reason, updated notes and a re-pin. A fix to how skills get made belongs in the Adaptive repository, not the held copy.
- **Deliver:** the repair, the reproduction and the retest, with failures kept.

## Evaluation

- **Role:** Evaluator.
- **Method:** freeze the plan before running it (`evaluations/templates/`). Use answer keys over judges. Check that the baseline actually struggles (L-006). Label execution as in-session, fresh-subagent, independent-runtime or human.
- **Budget:** any executor or reviewer beyond this session needs the founder's OK for that batch (D-022).
- **Deliver:** an evidence record that passes `skills/adaptive-skill-creator/scripts/check_evidence.py`, plus a plain-language result.

## Portfolio review

- **Roles:** Librarian for the facts, Anatomist for overlap.
- **Start from:** `registry/inventory.json` statuses and notes, and the capability register at `docs/blueprint/03-capability-register.md`.
- **Deliver:** overlaps, distinct strengths and consolidation recommendations. Retirement is the founder's decision.

## Distribution

- **Role:** Architect, with the Evaluator for the load check.
- **Method:** `scripts/build_release_zip.py` builds a reproducible install-shaped ZIP. QEP's lifecycle in `qualification/` governs release eligibility. Live intake is suspended.
- **Line:** releases and installs are the founder's. Status reaches `released` only after an install, a use and a rollback are checked on a named host.
- **Deliver:** the ZIP's hash, install and rollback steps, and what hasn't been verified.
