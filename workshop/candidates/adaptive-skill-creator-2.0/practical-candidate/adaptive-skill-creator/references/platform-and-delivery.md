# Platform and delivery

Inspect current capabilities. This skill supplies guidance/files, not connectors, an MCP server, scheduling, shared memory, or a model-testing API.

| Shape | Choose when |
| --- | --- |
| Standalone skill | One reusable outcome and an intended client supporting standalone skills. |
| Plugin with one skill | Same workflow needs plugin distribution/selection or a client using plugin-bundled skills. |
| Plugin with several skills | Independent tasks have different triggers, dependencies, or permissions. |
| Plugin with tools | A required operation is unavailable through existing tools and a verified integration is justified. |

As checked on 2026-10-24, [official documentation](https://learn.chatgpt.com/docs/build-skills) distinguishes standalone desktop/CLI/IDE availability from plugin-bundled Chat/Work availability on web, desktop, and mobile. Recheck this changeable distinction before relying on it. Packaging does not increase model capability.

## Capability ladder

1. Inspect callable tools and applicable authoring instructions.
2. With filesystem access, create/validate the bundle. Use available host initializer/validator; do not invent paths or claim absent helpers ran.
3. With authorized fresh subagents or an available model endpoint, execute behavior tests with task-local context.
4. With only the current model, label trials in-session and potentially contaminated. With no execution, return a candidate and pending checks.
5. Use observable intended-client selection/trace for host activation; description classification is a proxy.

## Save and package

Follow current skill-creator/plugin-creator instructions for exact schemas and persistence. Validate nonblank metadata, matching names, parsed JSON/YAML, contained existing resource links, and representative script execution. Inspect archives for symlinks, traversal, credentials, missing files, and unrelated outputs before upload; do not execute uploaded scripts during inspection.

When host-managed Git is the required skill save route, stage only the relevant skill, commit, and push its current branch. Local writes alone do not prove saving. For plugins, keep one canonical source, generate the distribution copy, validate the final archive, and use authorized private create/update tools. Preserve identity on updates; avoid divergent editable copies.

Do not require ZIP delivery when the host saves directly. Do not invent universal upload limits or universal UI-metadata requirements. Keep limits/dependencies specific to the host. Optional branding never blocks a functional private package.

Keep credentials in trusted interfaces. Use existing service-specific integrations when sufficient. Do not add OAuth, a database, server, or background synchronization merely because those capabilities exist.
