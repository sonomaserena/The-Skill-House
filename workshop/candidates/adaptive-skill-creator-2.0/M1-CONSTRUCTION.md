# ASC M1 — Unified construction engine

The deterministic local engine lives in [construction.py](../../../scripts/asc/construction.py). It receives a completed authored request and approved M0 intent contract. It does not infer creative intent, generate semantic prose, perform the underlying user task or execute bundled scripts. ASC 1.0.0 and 1.1.1 remain authoritative protected baselines; this engine is development infrastructure for 2.0, not an installed upgrade.

## Run locally

From the House repository root, with its existing Python 3.12, PyYAML and jsonschema dependencies installed, use an existing scratch directory outside the held packages and source folder. Each build uses a new output directory. The [example request](m1-example-request.json) is public synthetic material. Create an empty resource-source directory for this minimal example.

```bash
python -m scripts.asc.construction probe generic
python -m scripts.asc.construction build REQUEST.json RESOURCE_DIR NEW_WORKSPACE
python -m scripts.asc.construction validate REQUEST.json NEW_WORKSPACE
python -m scripts.asc.construction package REQUEST.json NEW_WORKSPACE OUTPUT.zip
```

The workspace contains the named skill directory and a separate schema-valid candidate manifest. Its sorted relative paths and SHA-256 hashes define the content hash; target and contract/generator versions remain separate manifest fields. The package contains only the reviewed skill directory, not the evidence or manifest. The packager snapshots verified bytes and calls the existing House reproducible ZIP writer; exact archive member names, types, sizes and contents are checked before exclusive output creation. CLI success records follow the M0 adapter result shape; probe returns adapter capabilities. Failure exits nonzero with a bounded diagnostic; model execution and native activation return unsupported.

## Request contract

- Required: intent (M0 intent contract), name, version, target, description, body, resources, dependencies, license_notices. Optional: interface, frontmatter, parent_release. Use only create or description-only scoped repair; unresolved essentials block construction. Identity must be lowercase hyphenated and match the skill folder; no silent normalization.
- Body and description are supplied complete; the builder adds YAML framing and normalizes surrounding body newlines only. Optional frontmatter must be approved and within supported fields; tool permission declarations are blocked. The engine does not author or impose style.
- Each resource has path, sha256, role, load_when, source, license and notice_paths. Paths are relative to the explicit resource directory; only references, scripts, assets and root license/notice files are supported. References need a direct entrypoint link. Each external resource must declare a corresponding license/notice file present in the request; owner must verify rights and source claims before use. No automatic downloading or resource expansion.
- Dependencies explicitly name Python imports mapped to installed distribution and exact version, and executables mapped to purpose; missing or unverified dependencies block. Bundled Python scripts are parsed, not executed. Standard library imports are recognized; relative imports, dynamic import patterns and non-Python scripts are unsupported in M1. Script runtime and side effects are not certified by parsing.
- For description-only repair, supply the existing skill directory as source, set intent intervention to scoped_repair and allowed_changes to the single description field, provide exact parent content hash, unchanged body and resources, and an explicit candidate version. Only the scalar value is replaced, retaining the rest of the original frontmatter/body and all other files. Unsupported legacy metadata blocks rather than being silently removed; this is not the M3 optimizer.

## Target structure

| Profile | Format | Metadata |
| --- | --- | --- |
| generic | ZIP with one named skill folder | Core Agent Skills |
| codex | ZIP with one named skill folder | Core plus agents/openai.yaml |
| claude | .skill ZIP with one named skill folder | Core Agent Skills |

Codex interface keys are display_name, short_description (25–64 characters), optional icon_small/icon_large, brand_color and default_prompt with exact skill invocation. Icon paths must point to included assets. Other interface and permission metadata is unsupported. ChatGPT plugin packaging, installation, actual native compatibility, and full Skill IR compilation remain unverified or deferred to M5. No claim that any target accepts a generated package until tested in that host.

## Safety and limitations

Strict YAML rejects aliases, duplicate keys and invalid mappings. The engine rejects known credential patterns and common credential placeholders, unfinished instructions, unsupported link syntax, traversal, unsafe relative paths, file/directory and case collisions, symlink/hardlink sources, out-of-scope archive members, active SVG patterns and nested archives/executable binaries. It refuses an existing destination, writes within source/workspace or protected House custody, and never executes source code. Size caps bound processing. Missing references or dependencies fail closed. The credential checks are heuristic, not proof that all secrets are absent; opaque assets need manual inspection. Path checks assume an isolated workspace without concurrent hostile filesystem changes; this is not an adversarial sandbox. A declared approval or source string is not authenticated by this tool. It never confers permission, validates model behavior, or grants QEP qualification.

See the [M1 verification plan](../../../evaluations/adaptive-skill-creator/2.0-m1/plan.md) and [source review](provenance/M1-SOURCE-REVIEW.md).
