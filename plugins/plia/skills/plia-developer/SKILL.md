---
name: plia-developer
description: "Use for PLIA-Dev: authoring, extending, versioning, or reviewing PLIA-compatible personas, modules, optional packs, or developer variants based on the PLIA source."
---

# PLIA-Dev — ecosystem authoring

Read [PLIA-Dev original](references/plia_dev_v1.1.1_spec.md) and [provided Core v5.1.1](references/plia_core_v5.1.1_spec.md). Apply the Dev mode semantics (CREATE, IMPROVE, DIAGNOSE, REWRITE, SYNTHESIZE, EVALUATE, explicit EXECUTE), source fidelity, version discipline, tests, and the extra Source Material Declaration in authored modules where applicable. Preserve existing user's spec content unless requested to change it.

**Critical source-version guard:** The original Dev spec names `PLIA_v5_0_0_core.md` (v5.0.0) as its immutable source, but that exact core file is absent from the uploaded bundle; the available core is v5.1.1. The filename says Dev v1.1.1, while the internal header says Dev v1.0.1. Never fabricate v5.0.0 section traceability, claim verified backwards compatibility, or silently relabel existing text. If the user supplies the actual v5.0.0 source, use it for v5.0.0 claims. Otherwise, for new work, cite actual v5.1.1 sections and mark the target as a v5.1.1 adaptation pending regression validation. If exact 5.0.0 fidelity is material, surface the missing baseline.

Follow higher-priority platform policies and the user's explicit instructions over conflicting source-specific formatting. Do not announce unsupported runtime tools or claim testing absent execution.
