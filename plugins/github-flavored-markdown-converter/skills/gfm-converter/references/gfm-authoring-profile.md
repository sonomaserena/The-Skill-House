# GFM compatibility & authoring profile

This reference condenses the user's supplied research DOCX and the formal GFM 0.29-gfm PDF. It is an **authoring style profile**, not a replacement for the formal syntax spec. Read it for creation, repair, or structured comparison.

## Three compatibility layers

1. **CommonMark base:** paragraphs, line endings and hard/soft breaks, headings (ATX and setext), block quotes, ordered/bullet lists, code spans/fences, emphasis, links, images, HTML, and backslash escapes. Document structure has precedence over inline interpretation.
2. **Five formal GFM extensions:** tables; task list items; strikethrough; extended autolinks; disallowed raw HTML (tagfilter). The filtered element categories include `script`, `style`, `title`, `textarea`, `iframe`, `xmp`, `noembed`, `noframes`, and `plaintext`.
3. **GitHub-specific rendering additions:** footnotes (`[^id]`), alerts (`> [!NOTE]`, `[!TIP]`, `[!IMPORTANT]`, `[!WARNING]`, `[!CAUTION]`), math (`$...$`, `$$...$$`, or fenced `math`), Mermaid fences, supported HTML `<details>`, syntax highlighting, emoji shortcodes and GitHub issue/mention references. Rendering support varies by GitHub surface; preservation in GFM text is distinct from the rendered result.

## Canonical style defaults for new content

| Concern | Default |
| --- | --- |
| Main title | One `# H1` when meaningful |
| Sections | `##`, `###`, etc., with sequential levels |
| Emphasis | `**bold**`, `*italic*`, `~~deleted~~` |
| Bullet lists | `- item`; indentation calculated from parent marker width, including continuation content |
| Ordered lists | `1.`, `2.` etc. when semantics require sequence |
| Task lists | `- [ ]` / `- [x]`; preserve original state |
| Tables | Header + delimiter with identical columns; at least `---` per delimiter; escape literal `\|` in cells |
| Paragraphs | One blank line between paragraphs |
| Explicit hard break | Terminal backslash when needed; ordinary soft break is not guaranteed to display as a new line |
| Code blocks | Fenced backticks, include language if known; increase fence length if content contains equal/longer backtick runs |
| Horizontal rule | `---` isolated with surrounding blank lines |
| Links | Descriptive `[label](destination)`; protect existing target exactly |
| Images | `![meaningful alt](relative/path.png)`; include referenced image files |
| Text file | UTF-8, LF, terminal newline |

These are choices for consistent output, not universal requirements imposed by the GFM spec (e.g., setext headings and `*` bullets are also valid).

## Table boundaries

Formal GFM tables need a header row and a delimiter row of the same number of columns. Colons in delimiters specify alignment. Inline formatting is allowed in cells; block structures, merged cells, cell rowspans and nested tables are **not** native GFM table syntax. Body rows with too few cells are padded by a compliant parser and extra body cells can be ignored; for new tables write consistently sized rows to prevent surprising output. Literal pipes within content must be escaped, including where pipes occur inside inline code.

When a source has merged cells or multiline table cells, prefer a documented structure-preserving alternative (e.g., a list per record) only when the user authorizes the change. Otherwise issue a fidelity warning, attach the original or supporting asset, and avoid false claims of exact preservation.

## Special concerns

- **Code and math:** Never "prettify" content within fenced blocks without authorization. Escape surrounding Markdown markers, not code contents.
- **Nested lists:** CommonMark uses the current list marker's width and whitespace to determine child indentation; a blanket two-space rule can change meaning.
- **HTML:** Formal tag filtering and GitHub website sanitization differ. A local parser is not an HTML security solution.
- **GitHub links:** heading anchors, issue references and user mentions are interpreted using GitHub context. Do not claim that all generic GFM renderers implement them.
- **Relative images/links:** consider final `.md` location. Keep accompanying media assets with the same relative paths.
- **Source-text escaping:** a bare `#` or `>` at start of line may become a heading or quote; avoid accidental markup when transcribing literal source.

## Reference provenance

- Normative parsing detail: `sources/gfm-spec-0.29-2019.pdf`.
- Conventions, conversion analysis, rendering distinctions: `sources/gfm-research-report.docx`.
- Real GFM examples to inspect, not silently normalize: `sources/gfm-showcase.md`.
