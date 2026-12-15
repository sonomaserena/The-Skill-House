# M5 — source review and adoption boundaries

Read-only review at A Common Place revision a4fe0af652258558596dece77593f7d1940475d2. Source files were read as data, never executed. M1 construction and the existing House format constraints supply the actual packager and validator. No upstream implementation or captured third-party prose was copied.

| Source | Reviewed pinned path and blob | Use |
| --- | --- | --- |
| S04 Yao Skill IR method | extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y/references/skill-ir-method.md, 574c83e90de1b3689a378ce77630eedb52cba1de | Conceptual separation of portable meaning and target packaging; keep explicit author data, no invented adapters. |
| S04 license | extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y/LICENSE, 766e4f1459a29c3d249fe5e000c39e963d512f23 | MIT, Copyright (c) 2026 Yao Team. |
| S15 format reference | reverse-engineering/upstream/magnus919/agent-skills/agent-skills/SKILL.md, 6b3613ad3814e590815e5e10569a281ec0c0d0b6 | Portable format and conditional resource conventions; repository-specific eval rules not adopted. |
| S15 format snapshot | reverse-engineering/upstream/magnus919/agent-skills/agent-skills/references/specification.md, e48de3ca8bdc1f2beb89b5b0c949e0fbee47ac32 | Compare existing M1 frontmatter boundaries; captured external documentation is not relicensed by inference. No copied text. |
| S15 license | reverse-engineering/upstream/magnus919/agent-skills/LICENSE.md, 9745e19f4b20d77c134964ae1bf0af0ace5c4db7 | MIT, Copyright (c) 2026 Magnus Hedemark. Existing exact notice retained in M2 provenance. |

S04's full license was inspected. The source's other references, compilers, client integrations and unreviewed dependencies are not adopted. S15's client-specific discovery and native activation guidance are not proof of installation or execution; no external docs were fetched for a new host compatibility claim. No change to M0 pins or M4's proposed reference. The new compiler independently implements the approved ASC specification, consuming existing House modules rather than upstream code.
