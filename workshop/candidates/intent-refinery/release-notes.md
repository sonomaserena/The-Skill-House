# Intent Refinery 2.0.0: release notes

**Complete, 2026-12-14.** The founder approved Intent Refinery 2.0.0 and closed the project ([D-027](../../../docs/decisions.md#d-027-intent-refinery-is-complete-without-qualification)). It replaces Master Constraint Generator 0.2.1, which stays held unchanged as the rollback copy.

## What it is

Intent Refinery decides which instructions in a prompt actually change what a model does, and how strongly each should govern: Must, Default or Open. It tightens prompts that drift, loosens ones that come back stiff, audits what a prompt really asks for or why an output went wrong, and turns a sample the person loved into the constraints that would produce more like it. A prompt that already works is left alone.

There are five commands, each with its own contract:

- `/constrain` calibrates a prompt fully.
- `/constrain-light` makes the smallest repair, or none.
- `/constrain-audit` diagnoses without rewriting, including an output that went wrong.
- `/constrain-from-example` turns a valued sample into constraints.
- `/loosen` proposes where to give the model room back, and never relaxes an explicit requirement without the person's go-ahead.

## What changed since 0.2.1

- The name, from Master Constraint Generator.
- Must, Default and Open strengths, with authority, scope, activation, priority, dependencies and consequence kept as separate attributes.
- Two new commands, `/constrain-from-example` and `/loosen`, and a bad-output path for `/constrain-audit`.
- Conflict handling and change propagation that show the person what moved.
- Portable handoffs to Prompt Foundry Nexus and Constraint Architect, offered rather than relayed.
- 19 references consolidated into 4. They fell from 369,466 to 237,383 bytes, 36% smaller, with the founder's gold corpus kept whole. A per-command loading map means each command reads 10–20% of the package.

The full record of what came from where is in [the migration map](migration-map.md).

## The two packages

Both are built from the committed files by [`scripts/build_release_zip.py`](../../../scripts/build_release_zip.py), which gives the same ZIP and the same hash every time.

| Package | Built with | Layout | Files | Unpacked | Zipped | SHA-256 |
| --- | --- | --- | --- | --- | --- | --- |
| `intent-refinery-2.0.0-claude-skill.zip` | `python3 scripts/build_release_zip.py skill skills/intent-refinery OUT.zip` | An `intent-refinery/` folder holding `SKILL.md` and `references/` | 5 | 259,838 bytes | 88,745 bytes | `aa2dc666e31bc2092b0f371f53e04925f0642ea7dc0d5313a0e10ae4aecd36fa` |
| `intent-refinery-2.0.0-chatgpt-plugin.zip` | `python3 scripts/build_release_zip.py plugin plugins/intent-refinery OUT.zip` | The plugin root: `plugin.json`, `.codex-plugin/plugin.json`, `assets/`, `skills/intent-refinery/` | 9 | 919,379 bytes | 746,963 bytes | `356b1541388ae2df5e6d2dc0be9443e47cdfce7a1212a743a96d849115242f26` |

The ChatGPT edition carries the same method, byte for byte, plus its two manifests, `agents/openai.yaml` and the icon. A test keeps the two copies in step.

## Installing

Neither host has been tried from the house, so these steps follow each host's documented package shape and haven't been checked by an install.

**Claude.** Upload `intent-refinery-2.0.0-claude-skill.zip` wherever your Claude plan accepts custom skills. For Claude Code, unzip it so the folder sits at `~/.claude/skills/intent-refinery/`.

**ChatGPT.** The plugin ZIP follows the same manifest convention as your working plugins, such as Constraint Architect and Prompt Foundry Nexus. Install it the way you installed those.

**On either host**, turn Master Constraint Generator off before turning Intent Refinery on. Both answer to `/constrain`, `/constrain-light` and `/constrain-audit`, and two skills competing for one command is a reliable way to get the wrong one.

## Rolling back

Master Constraint Generator 0.2.1 is held unchanged at `plugins/master-constraint-generator`, pinned at archive SHA-256 `2bbb9fd2…7274`. Its existing ChatGPT deployment, the classic GPT skill `gpt-375f389ba86dd14592314e422ed86293`, is untouched by this release. To roll back on a host, turn Intent Refinery off and Master Constraint Generator back on. Nothing in 2.0 changes 0.2.1's files, so there's nothing to restore.

## Known limits

- **Not behaviour-tested.** The founder waived qualification. M5's five cases and per-case checks are frozen in [the release qualification plan](../../../evaluations/intent-refinery/release-qualification/plan.md), but no comparison ran. Whether a model follows the loading map, picks the right command on a real request, or does better than 0.2.1 has not been observed.
- **Host acceptance is unchecked.** No upload has been tried. The `agent-plugins.org` manifest schema couldn't be reached, so the manifests were checked against the founder's working ones.
- **The references are above the ~123 KB objective**, which the founder made an objective rather than a requirement (D37).

## Defaults taken on the open questions

These were open at M4. The founder closed the project without changing them, so the defaults ship. Any of them can change in a later version.

- The icon is 0.2.1's artwork, kept byte for byte.
- The manifests name the author without an email address.
- The ChatGPT starter prompts are `/constrain`, `/loosen` and `/constrain-from-example`. Every command works when typed.

A Mux row for Intent Refinery is still pending, because it's a Notion write that needs the founder's OK.

## After installing

Record each install in the inventory's `deployments` for `intent-refinery` or `intent-refinery-chatgpt`, with the host and date. The status can move from `approved` to `released` once an install, a use and a rollback have been checked on a named host.
