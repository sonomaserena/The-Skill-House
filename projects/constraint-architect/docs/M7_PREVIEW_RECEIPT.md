# M7 — Private preview release receipt

Date: 2026-12-13. Founder explicitly approved M6 within its documented limitations and M7 private experimental packaging and side-by-side installation where supported. No public release, replacement without explicit approval, generic trial batches or main merge.

## Release identity and custody

- Candidate 1.1.0-alpha.3 tree `96f40b4afb37e6e29b18c3d1dd43ce900d09053e` unchanged. Preview packaging tree `70c71ff7fe51573af87a7dc83dff76e565388aa2`; baseline `2fba37c3225ff00899741ceb6c29384e112007fd`.
- Packaging commit `202fcbef02a438add5c463f9d71f17edcaf95323`. [House CI 49163079106](https://github.com/sonomaserena/The-Skill-House/actions/runs/49163079106) and [packaging CI 49163079172](https://github.com/sonomaserena/The-Skill-House/actions/runs/49163079172) passed.
- Private artifact [bundle 16696880643](https://github.com/sonomaserena/The-Skill-House/actions/runs/49163079172/artifacts/16696880643), SHA256 `2b3e0d0387b5a4c763f347b328c96a2f1775f53cf92d7186e3366691890bf527`, 30-day artifact retention. Exact package source, packaging script and archive manifest remain in Git on the project branch. Search for a separate release repository returned no matching accessible repo; use the existing private project release directory instead of creating a new repository.
- Preview ZIP: `Constraint_Architect_Preview_1.1.0-alpha.3.zip`, 83,310 bytes, 32 entries, SHA256 `e125bbbce5ae850ed7a0397f2a3c81104e2f718ac904916820f745bec86406db`.
- Rollback ZIP: `Constraint_Architect_1.0.0_Rollback.zip`, 62,861 bytes, 21 entries, SHA256 `e246c17de1d46580f87240bfad672360235c05ace41d1bb91975cab91e8fe374`. Local CRC and manifest SHA256 verification passed for both archives. Original uploaded ZIP and rollback ZIP contain identical member bytes; ZIP serialization differs.

## Private platform creation and readback

| Item | Original | Preview |
| --- | --- | --- |
| Name | constraint-architect | constraint-architect-preview |
| Version | 1.0.0 | 1.1.0-alpha.3 |
| Plugin ID | plugins_6adb043f54dc81918910f2e03fc076ba | plugins_6b1f0753d73c8191ad4582833a7e702f |
| Current release | pluginrel_6adb0440d424819191ca60733c89c7d0 | splugrel_6b1f0754aa788191b9b7d6de1d9181c9 |
| Scope | USER / PRIVATE | USER / PRIVATE |
| Platform action | Read only; same release before/after | Create returned status created |

[Open private preview](https://chatgpt.com/plugins/plugins_6b1f0753d73c8191ad4582833a7e702f).

Readback: host lists all 32 expected paths; sizes match except two JSON manifests normalized by host serialization. Both manifest objects match the uploaded manifest semantically, including preview identity/version; SKILL.md and agents/openai.yaml exact text matches. The remaining file inventory and sizes are verified, not a claim of a full server-side byte hash comparison. No public sharing, original update or uninstall.

## Activation, rollback and field evaluation

Private creation and side-by-side coexistence verified. Client installation/connection state and runtime activation are not observable here. User must open the preview link and add/connect it if prompted, explicitly select only Constraint Architect — Preview in a new conversation, then use the original `/architect` command. Do not select both versions simultaneously. The preview declares implicit invocation disabled; actual host adherence has not been tested. If the client cannot select versions separately, stop and retain the original. Rollback is selection of the unchanged original; no restoration mutation necessary. The rollback archive independently preserves the original member bytes.

Use normal project tasks and record concrete problems, with special attention to source conflict, partial completion, authorization, late repairs and redundant processing. No new independent-agent batches, measured superiority or full production qualification. M7 private preview packaging and platform creation complete; client activation and live field evaluation remain user-side. Unrestricted production replacement remains unapproved.
