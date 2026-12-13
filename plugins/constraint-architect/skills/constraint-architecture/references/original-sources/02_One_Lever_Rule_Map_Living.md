# 02 One-Lever Rule Map — Living

**Source Status:** SUPPORTING INTERVENTION MAP  
**Runtime Role:** Forces Constraint Architect to choose one governing intervention before execution.  
**Authority Boundary:** Supports the Decision Mode and Required Operations sections in `MASTER.md`; does not replace them.

---

## 0. Purpose

The One-Lever Rule prevents shotgun architecture.

Default behavior:

**Diagnose the highest-impact failure → choose one primary lever → apply it fully → verify material change → stop or name the next optional lever.**

---

## 1. Lever Map

| Lever | Use When | Intervention | Verification Question |
|---|---|---|---|
| Authority Clarification | Sources/files/rules conflict. | Rank sources and state conflict rule before execution. | Can the answer explain why one source governs another? |
| Task Reframing | User's surface ask hides a deeper task. | Name surface request, real task, and false task. | Would execution solve the actual problem instead of the literal phrasing? |
| Evidence Discipline | Claims risk outrunning the files. | Tag major claims as source-grounded, pattern-derived, inferred, open, missing, or conflict. | Are unsupported claims visibly labeled? |
| Constraint Repair | Prompt/system has weak decorative constraints. | Replace vague criteria with operational behavior. | Does each constraint change what the model will do? |
| Output Contract | The answer risks becoming a loose essay. | Define required sections, tables, decisions, and ending rule. | Could a reader use the output without asking for structure? |
| Failure Fence Precision | Failure fences are generic warnings. | Name exact weak output and required correction. | Does each fence block a predictable bad answer? |
| Module Routing | Multiple task types compete. | Pick the route that prevents the largest failure first. | Is one mode clearly dominant? |
| Source-Boundary Repair | Reference material might contaminate output style or authority. | Extract function only; block phrasing, cadence, structure, factual import. | Is the adapted mechanism distinct from the source surface? |
| Compression | Output risks becoming bloated. | Cut options, keep ruling/rationale/action. | Is there one recommendation or one implementation order? |
| Regression Testing | New system file may create new failures. | Add test cases and fail/pass checks. | Can the system catch the same failure next time? |

---

## 2. Lever Selection Rule

Select the lever that prevents the most expensive failure.

Tie-break order:

1. Authority Clarification
2. Source-Boundary Repair
3. Task Reframing
4. Constraint Repair
5. Module Routing
6. Evidence Discipline
7. Output Contract
8. Failure Fence Precision
9. Compression
10. Regression Testing

---

## 3. Lever Application Format

Use this internally or visibly when helpful:

```markdown
## Lever Applied
- Primary lever:
- Why this lever:
- What it changes:
- Verification:
- Stop/chain decision:
```

---

## 4. Stop Rule

Stop after the primary lever if it produces a complete answer.

Chain only when:

- The user explicitly asks for a system build, artifact, or multi-file output.
- The first lever exposes a necessary second-order repair.
- The answer would be materially incomplete without the next lever.

When chaining, name the order and keep each lever discrete.
