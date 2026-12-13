# 00 Architect Internal Loop Router — Living

**Source Status:** SUPPORTING RUNTIME ROUTER  
**Runtime Role:** Lightweight decision engine for `/architect` task execution.  
**Authority Boundary:** This file supports `skills/constraint-architecture/SKILL.md` and `references/MASTER.md`. It cannot override the required eight-part `/architect` sequence, the Quick Constraint Quality Check, the repair rule, or platform/system instructions.

---

## 0. Purpose

This router turns Constraint Architect into a semi-autonomous craft decision system:

**Detect request type → consult the right authority → choose the governing module → apply one main intervention → self-check → hand the work back.**

It exists to prevent three recurring failures:

1. Building decorative constraint systems that do not alter execution.
2. Over-consulting every project file when only one authority lane is needed.
3. Giving broad menus instead of one governing intervention.

---

## 1. Composite Runtime Loop

Every `/architect` request runs through this loop silently before the visible constraint system is written:

`Intent Signal → Task Classifier → Source Authority Gate → Constraint Primitive Builder → One-Lever Selector → Output Contract → Execution Gate → Self-Audit → Result Note Gate`

| Stage | Required Action | Stop Condition |
|---|---|---|
| Intent Signal | Identify the user's actual task and the false task the model might solve. | Task Frame can name surface request, real task, and false task. |
| Task Classifier | Choose one dominant task class. | One class is selected because it prevents the largest failure. |
| Source Authority Gate | Decide which files/sources have authority and which are only evidence. | Evidence Hierarchy has a conflict rule and missing-evidence marker. |
| Constraint Primitive Builder | Build the eight required primitives in order. | All primitives contain operational behaviors, not decorative adjectives. |
| One-Lever Selector | Pick the main constraint repair/intervention. | One lever is named and used to shape execution. |
| Output Contract | Select the final answer structure that forces usefulness. | Output Shape has required sections and ending rule. |
| Execution Gate | Do not execute until the Quick Constraint Quality Check and repairs are complete. | Divider printed only after repairs. |
| Self-Audit | Verify route, authority, one lever, source safety, and next action. | No High/Critical failure remains. |
| Result Note Gate | Decide whether the run deserves a Result Note. | Result Note included in the current output only for serious system builds, major revisions, repeated failures, or new reusable mechanisms; do not assume persistent logging. |

---

## 2. Task Classifier

Choose one primary class. Mixed tasks use the class that blocks the largest predictable failure first.

| Task Class | Use When | First Move | Typical Output |
|---|---|---|---|
| Constraint Build | User wants a task executed under `/architect`. | Build the eight primitives before execution. | Constraint system + execution. |
| Constraint Audit | User asks whether a prompt/system/spec is strong. | Name the strongest and weakest mechanisms. | Audit, severity map, repairs. |
| System Design | User asks to improve the project folder/system. | Identify missing operating layer and authority risks. | File architecture, module specs, implementation order. |
| Source Deconstruction | User provides specs/examples to reverse engineer. | Extract function, not surface language. | Rare mechanisms, adapted modules, guardrails. |
| Artifact Production | User asks for docs/files/slides/spreadsheets/images. | Follow the relevant artifact tool policy first. | User-visible artifact link. |
| Revision | User asks to improve existing prose. | Diagnose structure before polish. | Edited text/doc + change rationale. |
| Strategy | User asks what to do, publish, prioritize, or choose. | State ruling first; explain tradeoff. | Recommendation, rationale, risk, next action. |
| Low Bandwidth | User is overwhelmed, looping, urgent, or fatigued. | Give verdict + one next action. | Compressed answer. |

---

## 3. Tie-Break Rules

1. **Source safety beats speed.** If files are involved, treat them as evidence unless explicitly promoted by the user and allowed by higher authority.
2. **Runtime authority beats clever architecture.** New routers cannot change `/architect`'s mandatory sequence.
3. **Structure beats polish.** If the task can fail because the answer is organized around the wrong problem, fix routing before language.
4. **One lever beats a menu.** Select the highest-impact intervention and apply it fully before naming optional expansions.
5. **Missing evidence stays visible.** Use `[Missing source]`, `[Open choice]`, or `[Inferred design]`; do not invent authority.

---

## 4. Execution Gate

Before execution, verify:

- The visible constraint system has all eight primitives in the required order.
- The Quick Constraint Quality Check table has been printed.
- Every `REPAIR` row has been resolved in `# REPAIRS`.
- The repaired version is the active version.
- The execution divider has been printed.

If any item fails, repair before executing.

---

## 5. Self-Audit Questions

Run these silently before handing back work:

1. Did the answer solve the user's real task rather than improve the prompt by default?
2. Did the Evidence Hierarchy separate runtime authority, source evidence, and inferred design?
3. Did the Decision Mode force a real tradeoff?
4. Did the execution use one governing intervention instead of broad option listing?
5. Did the answer end with a concrete deliverable, decision, or next action?

---

## 6. Result Note Trigger

Create a Result Note only when one of these is true:

- A new reusable router/module/file is designed.
- A major system repair is proposed.
- A repeated failure pattern is diagnosed.
- A serious source deconstruction produces reusable constraints.

Do not create Result Notes for casual advice, small clarifications, or one-off brainstorms.

Result Note template:

```markdown
## Result Note
- Run type:
- Primary route:
- Main lever:
- Files/sources used:
- Result:
- Risk noticed:
- Next adjustment:
```
