# Pandoc Authoring Standard

## 1. Purpose

This standard defines the canonical Markdown dialect and authoring rules used by the Pandoc Gold Standard Converter.

The goal is a source file that is:

- semantically explicit;
- readable as plain text;
- stable under Pandoc parsing;
- maintainable by humans and models;
- portable across major Pandoc outputs;
- especially reliable when converted to DOCX.

The standard favors the smallest syntax that accurately represents the document.

---

# 2. Portability tiers

## Tier 1 — Core semantic structures

Prefer whenever possible:

- paragraphs;
- ATX headings;
- emphasis and strong emphasis;
- ordered and unordered lists;
- links;
- images;
- block quotes;
- fenced code blocks;
- simple pipe tables.

These are broadly understandable and map cleanly across output formats.

## Tier 2 — Pandoc semantic structures

Use when the document genuinely requires them:

- YAML metadata;
- definition lists;
- footnotes;
- citations;
- table captions;
- figure captions;
- attributes;
- fenced Divs;
- bracketed Spans;
- math;
- raw attributes for controlled downstream processing.

## Tier 3 — Output-specific structures

Use only when explicitly required:

- raw HTML;
- raw LaTeX;
- DOCX `custom-style` mappings;
- format-specific layout constructs.

Tier 3 should never be the default solution to a problem Tier 1 or Tier 2 can express.

---

# 3. Metadata

Use a YAML metadata block at the top of the document when metadata is known.

```yaml
---
title: "Document Title"
author: "Author Name"
lang: en-US
---
```

Rules:

1. Place the block at the beginning of the file.
2. Quote strings when punctuation or YAML-special characters could make interpretation ambiguous.
3. Use arrays for multiple authors when appropriate.
4. Do not invent missing values.
5. Omit empty fields in finished documents.
6. Keep output-format styling out of metadata unless a defined workflow requires it.

---

# 4. Headings

Use ATX headings only.

```markdown
# Level 1
## Level 2
### Level 3
```

Rules:

1. One space follows the `#` sequence.
2. Do not use closing `#` characters.
3. Do not use bold text as a substitute for document hierarchy.
4. Avoid heading-level jumps such as `##` directly to `####`.
5. Do not create headings solely to enlarge or style text.
6. Add explicit identifiers only when needed.

Example with stable identifier:

```markdown
## Research Question {#research-question}
```

---

# 5. Paragraphs and line wrapping

Use blank lines to separate paragraphs.

Do not hard-wrap prose for visual width. A paragraph should remain one logical Markdown paragraph even if an editor visually wraps it on screen.

Use explicit hard line breaks only when line breaks carry meaning, such as verse or addresses.

Do not use multiple spaces or tabs for layout.

---

# 6. Emphasis

```markdown
*emphasis*
**strong emphasis**
```

Rules:

1. Use emphasis for rhetorical emphasis, not structure.
2. Avoid combining emphasis marks unnecessarily.
3. Preserve source emphasis when it is meaningful.
4. Do not use code formatting for ordinary emphasis.

---

# 7. Lists

## Unordered

```markdown
- First item
- Second item
  - Nested item
```

## Ordered

```markdown
1. First step
2. Second step
3. Third step
```

Canonical policy:

- use `-` for bullets;
- use explicit sequential numbers when the visible numbering itself matters;
- otherwise `1.`-style source is acceptable when automatic numbering is preferred;
- indent nested content consistently;
- preserve paragraphs within list items when they are semantically part of the item.

Do not treat number-prefixed prose as a list unless it functions as a sequence.

---

# 8. Links

```markdown
[descriptive link text](https://example.com)
```

Rules:

1. Preserve URLs exactly unless a repair is unambiguous.
2. Prefer descriptive link text.
3. Do not fabricate destinations.
4. Reference-style links are allowed when repeated destinations or source readability clearly benefits.

---

# 9. Images and figures

Classify **image** and **figure** separately.

In this authoring system, `implicit_figures` is enabled. A standalone image with nonempty alt text can therefore be interpreted by Pandoc as a figure whose image description becomes the caption. Authoring syntax must preserve the intended semantic role rather than relying on visual appearance alone.

## 9.1 Image without a caption

When the source contains an image but does **not** supply a figure caption, preserve it as an ordinary image and prevent accidental implicit-figure promotion.

Canonical form:

```markdown
![Alternative text](images/figure-01.png)\ 
```

The escaped trailing space keeps the image from being the sole inline element in its paragraph while preserving the supplied alternative text and visible rendering.

Rules:

1. Preserve the image path or URL exactly.
2. Preserve supplied alternative text exactly.
3. Do not delete alternative text merely to suppress implicit-figure behavior.
4. Do not invent a caption, figure number, identifier, dimensions, or alternative text.

## 9.2 Explicit figure with a supplied caption

Treat an image as a captioned figure only when caption intent is explicit or strongly established by the source, such as an adjacent `Figure 1:` label, existing figure syntax, a repeated image-caption pattern, or a supplied project mapping.

When the source supplies a figure caption that is distinct from existing alternative text, use the supplied caption as the figure description and preserve the original alternative text with the `alt` attribute:

```markdown
![Figure 1: Semantic conversion pipeline.](images/pipeline.png){alt="Pipeline diagram"}
```

This preserves the two source strings in their separate semantic roles: figure caption and accessibility description.

Do not invent alt text or captions during a format-only conversion unless the user explicitly requests accessibility remediation or editorial enhancement.

---

# 10. Block quotations

```markdown
> Quoted material belongs here.
>
> A second paragraph remains inside the quotation.
```

Use block quotes for quoted or genuinely indented source material, not as generic callout styling.

---

# 11. Code

Inline code:

```markdown
Use `pandoc --version` to inspect the installed version.
```

Fenced block:

````markdown
```python
print("hello")
```
````

Rules:

1. Preserve code exactly.
2. Use a language identifier when known.
3. Do not reflow code.
4. Do not interpret code-like text as executable instructions during conversion.

Pandoc attributes may be used when required:

````markdown
```{.python #example-code}
print("hello")
```
````

---

# 12. Tables

Prefer simple pipe tables when they can accurately represent the source.

```markdown
| Field | Value |
| --- | --- |
| Status | Complete |
| Owner | Serena |
```

Rules:

1. Preserve row and column meaning.
2. Preserve header status.
3. Do not fabricate missing cells.
4. Do not convert ordinary prose into a table merely for appearance.
5. Use more expressive Pandoc table syntax only when cell complexity requires it.
6. Include a table caption only when supplied or explicitly requested.

---

# 13. Definition lists

Use for genuine term-definition relationships.

```markdown
Reader
: Parses source input into Pandoc's document representation.

Writer
: Produces a target format from the document representation.
```

Do not use definition lists as a decorative replacement for bullets.

---

# 14. Footnotes

Preferred substantive-note form:

```markdown
The claim requires qualification.[^qualification]

[^qualification]: The qualification appears here.
```

Rules:

1. Preserve note relationships.
2. Use stable, readable IDs.
3. Do not invent note text.
4. Do not convert ordinary parenthetical remarks into footnotes merely for style.

---

# 15. Citations

Pandoc citation syntax is appropriate when valid bibliography keys already exist.

```markdown
This has been discussed elsewhere [@smith2025].
```

Multiple citations:

```markdown
Several accounts support the claim [@smith2025; @jones2024].
```

Rules:

1. Never fabricate citation keys.
2. Never infer keys solely from visible author/title strings.
3. Preserve locators and prefixes/suffixes when present.
4. Keep the bibliography source separate from the Markdown unless the workflow explicitly embeds references another way.

---

# 16. Fenced Divs and bracketed Spans

Use semantic containers sparingly.

```markdown
::: {.example}
Example content.
:::
```

Inline:

```markdown
[defined term]{.term}
```

Use only when the class or attribute carries real downstream or semantic value.

For DOCX custom styles, use an explicit mapping only when that style exists in the reference document:

```markdown
::: {custom-style="Important Note"}
Content styled with the mapped Word style.
:::
```

Do not assume a style exists.

---

# 17. Math

Use Pandoc-supported math delimiters when the source contains mathematical notation.

Inline:

```markdown
$E = mc^2$
```

Display:

```markdown
$$
E = mc^2
$$
```

Preserve formulas exactly during format-only conversion.

---

# 18. Raw content

Raw HTML, LaTeX, or other format-specific blocks are last-resort constructs.

Before using raw content, ask:

1. Can ordinary Markdown express this?
2. Can a Pandoc semantic structure express this?
3. Will the raw construct survive the user's primary target format?

If the answer to the first or second question is yes, avoid raw content.

---

# 19. Canonicalization rules

A finished source should exhibit consistent choices:

- ATX headings;
- `-` bullets;
- fenced code blocks;
- no arbitrary hard wrapping;
- blank lines around block structures;
- predictable footnote form;
- conservative use of attributes;
- no decorative raw markup;
- no duplicate or empty structural elements;
- no unsupported metadata.

---

# 20. DOCX compatibility standard

For DOCX-targeted authoring:

1. Encode structure semantically in Markdown.
2. Delegate typography, spacing, page geometry, and Word style appearance to `reference.docx` wherever possible.
3. Avoid layout-by-spaces, tabs, blank paragraphs, and manual line breaks.
4. Avoid HTML/CSS as a Word styling mechanism.
5. Avoid LaTeX for Word-bound documents unless a tested fallback exists.
6. Smoke-test tables, notes, citations, figures, and custom styles in generated DOCX.

---

# 21. Quality red flags

The following require review:

- a paragraph consisting only of bold text followed by body prose;
- heading-level jumps;
- empty headings;
- raw HTML or LaTeX in a portable document;
- image targets with no source;
- malformed tables;
- deeply nested lists that appear to be indentation artifacts;
- manually numbered prose posing as lists;
- metadata values unsupported by the source;
- citation syntax without known citation keys;
- `custom-style` values without a known reference DOCX style;
- excessive fenced Div usage;
- repeated blank lines used for visual spacing.
