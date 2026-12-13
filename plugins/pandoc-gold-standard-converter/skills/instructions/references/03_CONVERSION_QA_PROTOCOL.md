# Pandoc Conversion QA Protocol

## Purpose

This protocol separates semantic quality assurance from mechanical validation.

A document passes only when it clears every applicable gate.

---

# Gate 0 — Source integrity

Before conversion, establish the source as the authority for content.

Check:

- source length and section count at a rough level;
- headings or heading-like labels;
- lists;
- tables;
- links;
- images;
- citations;
- notes;
- code;
- quoted material;
- metadata actually present.

Acceptance rule: no downstream step may invent missing content to make the document appear structurally complete.

---

# Gate 1 — Semantic fidelity

Compare the converted Markdown to the source.

Verify:

1. no substantive content was dropped;
2. no substantive content was duplicated;
3. source order is preserved unless an unambiguous structural repair required movement;
4. quotations remain quotations;
5. code remains literal;
6. lists still represent the same relationships;
7. tables preserve row/column meaning;
8. links preserve destinations;
9. citation keys remain unchanged;
10. numbers, dates, names, filenames, IDs, and formulas remain unchanged unless the task explicitly included editing.

A failure here overrides every later success. A syntactically perfect document that changes the source is a failed conversion.

---

# Gate 2 — Authoring-standard compliance

Check the document against `01_PANDOC_AUTHORING_STANDARD.md`.

Required:

- ATX heading policy;
- coherent hierarchy;
- canonical list markers;
- blank-line discipline;
- no layout-by-spaces/tabs;
- valid code fences;
- conservative attributes;
- no fabricated metadata;
- no fabricated citation keys;
- no unjustified raw HTML/LaTeX;
- no unnecessary Divs;
- no unsupported DOCX custom styles.

---

# Gate 3 — Pandoc parse test

Pandoc must be able to parse the Markdown with the intended extension set.

Representative command:

```bash
pandoc input.md \
  --from=markdown+yaml_metadata_block+fenced_divs+bracketed_spans+definition_lists+footnotes+pipe_tables+table_captions+implicit_figures+link_attributes+header_attributes+fenced_code_attributes+citations \
  --to=json \
  --fail-if-warnings \
  -o document.ast.json
```

Acceptance rule: exit status 0 and no Pandoc warnings.

---

# Gate 4 — AST quality gate

Run the supplied Lua filter:

```bash
pandoc input.md \
  --from=markdown+yaml_metadata_block+fenced_divs+bracketed_spans+definition_lists+footnotes+pipe_tables+table_captions+implicit_figures+link_attributes+header_attributes+fenced_code_attributes+citations \
  --lua-filter=06_PANDOC_QUALITY_GATE.lua \
  --to=json \
  -o document.ast.json
```

The filter treats clear structural defects as errors and suspicious-but-possibly-valid constructs as warnings.

Current error class:

- heading hierarchy jumps by more than one level;
- empty heading content;
- empty link destination;
- empty image destination.

Current review-warning class:

- paragraph consisting only of strong emphasis, because it may be a fake heading;
- raw inline or block content, because it may weaken portability.

Warnings require human/model review but do not automatically prove the document is wrong.

---

# Gate 5 — Canonical normalization

Have Pandoc read and rewrite the document as Pandoc Markdown.

```bash
pandoc input.md \
  --defaults=04_PANDOC_MARKDOWN_DEFAULTS.yaml \
  -o normalized.md
```

Then parse `normalized.md` again through Gates 3 and 4.

Purpose: verify that the canonical source survives Pandoc's own reader/writer path.

Do not interpret harmless textual differences in Pandoc's serialization as content loss. The semantic structure is the authority.

---

# Gate 6 — AST stability check

Compare the AST of the pre-normalized and normalized Pandoc Markdown.

The supplied validation script performs an exact JSON comparison after removing the top-level Pandoc API version field.

If the AST differs, inspect before accepting the result. A difference can be harmless, but it signals that Pandoc's Markdown writer/readback changed represented structure.

---

# Gate 7 — DOCX smoke test

Generate DOCX because DOCX is a primary target.

```bash
pandoc normalized.md \
  --defaults=05_PANDOC_DOCX_DEFAULTS.yaml \
  -o smoke_test.docx
```

With a reference DOCX:

```bash
pandoc normalized.md \
  --defaults=05_PANDOC_DOCX_DEFAULTS.yaml \
  --reference-doc=reference.docx \
  -o smoke_test.docx
```

Verify, when applicable:

- heading levels;
- list nesting and numbering;
- tables;
- block quotations;
- code blocks;
- hyperlinks;
- footnotes;
- citations;
- figures and captions;
- custom styles;
- section and page behavior controlled by the reference DOCX.

Acceptance rule: DOCX generation completes without Pandoc warnings or errors and the structures needed by the document render correctly.

---

# Gate 8 — Final canonical-source declaration

After all gates pass:

1. rename or promote `normalized.md` as the canonical source;
2. archive the original generic Markdown separately if needed;
3. generate future deliverables from the canonical `.md`;
4. do not use a later DOCX export as the new canonical source unless the workflow intentionally changes.

---

# Severity model

## Error

A defect that should block acceptance:

- parse failure;
- content loss;
- duplicated substantive content;
- broken link/image target;
- malformed structural hierarchy;
- fabricated citation or metadata;
- DOCX conversion failure.

## Warning

A condition requiring review:

- possible fake heading;
- raw format-specific content;
- unusual list nesting;
- output-specific style dependency;
- ambiguous source structure.

## Advisory

A maintainability improvement that does not affect correctness:

- unnecessary explicit identifiers;
- avoidable complexity;
- inconsistent but valid equivalent syntax before canonicalization.

---

# Final acceptance checklist

A document is gold-standard only when the answer to every applicable question is yes:

- Did all source information survive?
- Is the structure semantically accurate?
- Is the Markdown canonical and readable?
- Did Pandoc parse it?
- Did the AST quality gate pass?
- Did normalization preserve the represented structure?
- Did the DOCX smoke test succeed?
- Were all warnings reviewed?
- Is the normalized Markdown now safe to treat as the canonical source?
