#!/usr/bin/env python3
"""Create-safe GFM conversion and diagnostics.

Version 1.1.0. No network requests or external writes. Requires only stdlib
for Markdown passthrough/plaintext conversion and static validation; requires
Pandoc for rich-document conversion and PyMuPDF (fitz) for PDF text extraction.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import tempfile
from collections import Counter
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

VERSION = '1.1.0'
PANDOC_FORMATS = {'.docx': 'docx', '.html': 'html', '.htm': 'html', '.odt': 'odt', '.rtf': 'rtf'}
SUPPORTED_FORMATS = sorted(set(PANDOC_FORMATS) | {'.md', '.markdown', '.txt', '.pdf'})
BAD_HTML_TAGS = ('title', 'textarea', 'style', 'xmp', 'iframe', 'noembed',
                 'noframes', 'script', 'plaintext')


class GFMError(Exception):
    """Actionable user-facing error."""


def normalized_new_text(text: str) -> str:
    return text.replace('\r\n', '\n').replace('\r', '\n').rstrip('\n') + '\n'


def plain_to_gfm(text: str) -> str:
    """Preserve literal unstructured text without inventing headings or emphasis.

    Lines are escaped; paragraphs keep their original soft line boundaries.
    This intentionally does not claim to infer document hierarchy.
    """
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    escaped = []
    for line in text.split('\n'):
        if not line.strip():
            escaped.append('')
            continue
        # HTML entities avoid accidental raw HTML without relying on a renderer.
        line = html.escape(line, quote=False)
        line = re.sub(r'([\\`*_{}\[\]|])', r'\\\1', line)
        # Avoid accidental blockquotes, headings, bullets, ordered lists, rules.
        line = re.sub(r'^(\s{0,3})(?=(?:#{1,6}[ \t]|>[ \t]?|[-+*][ \t]|[0-9]{1,9}[.)][ \t]|(?:-{3,}|\*{3,}|_{3,})\s*$))', r'\1\\', line)
        # Escaping "*" and "_" above also protects accidental thematic breaks.
        escaped.append(line.rstrip(' '))
    return normalized_new_text('\n'.join(escaped))


def docx_features(path: Path) -> dict[str, bool]:
    """Cheap read-only flag detector. Does not pretend to parse Word faithfully."""
    flags = dict.fromkeys(['tracked_changes', 'tables', 'merged_cells',
                           'images', 'footnotes', 'comments', 'textboxes'], False)
    try:
        with zipfile.ZipFile(path) as archive:
            parts = {p for p in archive.namelist() if p.startswith('word/')}
            doc = archive.read('word/document.xml') if 'word/document.xml' in parts else b''
            flags['tracked_changes'] = bool(re.search(rb'<w:(?:ins|del)\b', doc))
            flags['tables'] = b'<w:tbl>' in doc or b'<w:tbl ' in doc
            flags['merged_cells'] = bool(re.search(rb'<w:(?:gridSpan|vMerge)\b', doc))
            flags['images'] = any(p.startswith('word/media/') for p in parts)
            flags['footnotes'] = 'word/footnotes.xml' in parts
            flags['comments'] = 'word/comments.xml' in parts
            flags['textboxes'] = b'<w:txbxContent' in doc or b'<wps:txbx' in doc
    except (OSError, zipfile.BadZipFile, KeyError) as exc:
        raise GFMError(f'Cannot inspect DOCX: {exc}') from exc
    return flags


def pandoc_convert(source: Path, out: Path, *, change_choice: str | None) -> tuple[str, list[str], list[str], dict[str, Any]]:
    binary = shutil.which('pandoc')
    if not binary:
        raise GFMError('Pandoc is required for this file type but was not found on PATH. Install Pandoc or use a verified converter.')
    fmt = PANDOC_FORMATS[source.suffix.lower()]
    warnings: list[str] = []
    losses: list[str] = []
    meta: dict[str, Any] = {'engine': 'pandoc', 'reader': fmt, 'writer': 'gfm'}
    assets = out.with_name(out.stem + '_media')
    if source.suffix.lower() == '.docx':
        flags = docx_features(source)
        meta['source_features'] = flags
        if flags['tracked_changes'] and change_choice is None:
            raise GFMError('DOCX contains tracked changes. Choose --tracked-changes accept, reject, or all explicitly.')
        if flags['tracked_changes']:
            warnings.append(f'DOCX tracked changes handled using explicit mode: {change_choice}. Review the result.')
        if flags['merged_cells']:
            losses.append('DOCX contains merged or spanning table cells; GFM tables cannot represent row/column spanning natively.')
        if flags['textboxes']:
            losses.append('DOCX contains text boxes; reading order/content may be lost in GFM.')
        if flags['comments']:
            losses.append('DOCX review comments may not survive GFM conversion.')
        if flags['footnotes']:
            warnings.append('DOCX contains footnotes; review citations and references in GFM output.')
        if flags['images']:
            warnings.append('Images detected; include any generated media directory when sharing the Markdown.')
    if source.suffix.lower() in {'.html', '.htm'}:
        warnings.append('HTML CSS, scripts, interactions and complex layout do not survive as GFM presentation.')
        warnings.append('Review relative image paths after changing the document location; linked remote assets are not bundled.')
    if source.suffix.lower() in {'.odt', '.rtf'}:
        warnings.append('Review tables, styles and floating/embedded objects; the GFM target has fewer layout capabilities.')

    cmd = [binary, str(source), '--from=' + fmt, '--to=gfm', '--wrap=none', '--markdown-headings=atx']
    if source.suffix.lower() == '.docx':
        cmd += ['--track-changes=' + (change_choice or 'accept')]
    needs_media = source.suffix.lower() in {'.docx', '.odt', '.rtf'}
    # Keep assets relative to the destination .md (and thus portable).
    if needs_media:
        if assets.exists():
            raise GFMError(f'Asset directory already exists, refusing to overwrite: {assets}')
        cmd += ['--extract-media=' + assets.name]
    try:
        run = subprocess.run(cmd, cwd=str(out.parent), capture_output=True, text=True,
                             encoding='utf-8', errors='replace', check=False, timeout=120)
    except subprocess.TimeoutExpired as exc:
        if needs_media and assets.exists():
            shutil.rmtree(assets)
        raise GFMError('Pandoc timed out after 120 seconds; source was not modified.') from exc
    if run.returncode != 0:
        if needs_media and assets.exists():
            # Do not leave an incomplete asset folder from a failed invocation.
            shutil.rmtree(assets)
        raise GFMError(f'Pandoc exited {run.returncode}: {run.stderr.strip() or "no diagnostic"}')
    if run.stderr.strip():
        warnings.append('Pandoc diagnostic: ' + run.stderr.strip()[:1500])
    if not run.stdout.strip():
        raise GFMError('Pandoc produced no text; refusing an empty conversion result.')
    meta['assets_dir'] = assets.name if assets.exists() else None
    return normalized_new_text(run.stdout), warnings, losses, meta


def pdf_convert(source: Path) -> tuple[str, list[str], list[str], dict[str, Any]]:
    try:
        import fitz  # type: ignore
    except ImportError as exc:
        raise GFMError('PyMuPDF (fitz) is required for PDF extraction. Install it or supply verified extracted text.') from exc
    warnings = [
        'PDF conversion is TEXT EXTRACTION, not layout-faithful GFM reconstruction. All headings, tables, lists, links, images and reading order need review.',
        'No OCR is performed; pages without an extractable text layer may lose content.'
    ]
    losses = ['Original font styles, page geometry, images and complex table structures are not encoded in the extracted Markdown.']
    pages: list[str] = []
    page_total = 0
    empty_pages: list[int] = []
    try:
        with fitz.open(str(source)) as doc:
            if doc.needs_pass:
                raise GFMError('Password-protected PDF: supply an accessible decrypted copy with permission.')
            page_total = len(doc)
            for index, page in enumerate(doc, 1):
                # Blocks avoid claiming typography or guessed heading levels.
                blocks = page.get_text('blocks', sort=True)
                block_texts: list[str] = []
                for block in blocks:
                    if len(block) < 7 or block[6] != 0:
                        continue
                    content = str(block[4]).strip()
                    if not content:
                        continue
                    # Preserve literal words; avoid accidental Markdown syntax.
                    block_texts.append(plain_to_gfm(content).strip())
                if block_texts:
                    pages.append(f'<!-- Extracted source page {index} -->\n\n' + '\n\n'.join(block_texts))
                else:
                    empty_pages.append(index)
    except GFMError:
        raise
    except Exception as exc:
        raise GFMError(f'Cannot read or extract PDF: {exc}') from exc
    if not pages:
        raise GFMError('PDF has no extractable text. A scanned/image-only document requires OCR and manual review; no .md file was created.')
    if empty_pages:
        first = ', '.join(str(p) for p in empty_pages[:12])
        warnings.append(f'No extracted text on {len(empty_pages)} of {page_total} page(s): {first}' + ('...' if len(empty_pages)>12 else ''))
    meta = {'engine': 'pymupdf-text', 'source_pages': page_total,
            'pages_with_text': len(pages), 'empty_pages': empty_pages,
            'layout_fidelity': 'lossy'}
    return normalized_new_text('\n\n---\n\n'.join(pages)), warnings, losses, meta


def mask_fenced_content(text: str) -> tuple[list[str], dict[str, int]]:
    """Return non-code lines and approximate fence counts for static diagnostics."""
    visible: list[str] = []
    stats = {'fenced_blocks': 0, 'mermaid_blocks': 0, 'math_fences': 0}
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines():
        opener = re.match(r'^ {0,3}(`{3,}|~{3,})([^\n]*)$', line)
        if fence_char is None and opener:
            fence_char = opener.group(1)[0]
            fence_len = len(opener.group(1))
            stats['fenced_blocks'] += 1
            language = opener.group(2).strip().split(' ')[0].lower()
            if language == 'mermaid':
                stats['mermaid_blocks'] += 1
            if language == 'math':
                stats['math_fences'] += 1
            visible.append('')
            continue
        if fence_char is not None:
            if re.match(r'^ {0,3}' + re.escape(fence_char) + r'{' + str(fence_len) + r',}[ \t]*$', line):
                fence_char = None
            visible.append('')
            continue
        visible.append(line)
    if fence_char is not None:
        stats['unclosed_fences'] = 1
    return visible, stats


def table_cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        k = len(s) - 2
        escapes = 0
        while k >= 0 and s[k] == '\\':
            escapes += 1
            k -= 1
        if escapes % 2 == 0:
            s = s[:-1]
    # A pipe is escaped only by an ODD number of immediately preceding backslashes.
    # E.g., \| is literal, while \\| separates two columns.
    result: list[str] = []
    start = 0
    for index, char in enumerate(s):
        if char != '|':
            continue
        preceding = 0
        position = index - 1
        while position >= 0 and s[position] == '\\':
            preceding += 1
            position -= 1
        if preceding % 2 == 0:
            result.append(s[start:index].strip())
            start = index + 1
    result.append(s[start:].strip())
    return result


def validate_text(markdown: str, base_dir: Path | None = None) -> dict[str, Any]:
    visible, fence_stats = mask_fenced_content(markdown)
    errors: list[str] = []
    warnings: list[str] = []
    headings = 0
    task_lists = 0
    tables = 0
    alerts = 0
    unsafe_tags = 0
    image_links = []
    for idx, line in enumerate(visible):
        if re.match(r'^ {0,3}#{1,6}\s+', line):
            headings += 1
        if re.match(r'^\s*(?:[-+*]|\d+[.)])\s+\[[ xX]\]\s', line):
            task_lists += 1
        if re.match(r'^ {0,3}>\s*\[!(?:NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]', line):
            alerts += 1
        for tag in BAD_HTML_TAGS:
            if re.search(r'<\s*/?\s*' + tag + r'\b', line, re.I):
                unsafe_tags += 1
        if idx > 0 and '|' in line and '|' in visible[idx-1]:
            cells = table_cells(line)
            if cells and all(re.fullmatch(r':?-{1,}:?', cell) for cell in cells):
                header = table_cells(visible[idx-1])
                if len(header) != len(cells):
                    errors.append(f'Line {idx + 1}: table header has {len(header)} cells, delimiter has {len(cells)}.')
                else:
                    tables += 1
                if any(cell.count('-') < 3 for cell in cells):
                    warnings.append(f'Line {idx + 1}: table delimiter has fewer than three dashes (noncanonical style).')
                # GFM pads missing body cells and discards extras. Surface both
                # as review warnings, not parsing errors, per the formal spec.
                width = len(cells)
                row_index = idx + 1
                while row_index < len(visible):
                    body = visible[row_index]
                    if not body.strip() or '|' not in body:
                        break
                    body_width = len(table_cells(body))
                    if body_width != width:
                        warnings.append(f'Line {row_index + 1}: table body has {body_width} cells, expected {width}; GFM may pad or discard cells.')
                    row_index += 1
    if fence_stats.get('unclosed_fences'):
        errors.append('Unclosed fenced code block detected.')
    if unsafe_tags:
        warnings.append(f'{unsafe_tags} disallowed raw-HTML tag occurrence(s) detected outside fenced code; GitHub filtering and HTML sanitization still matter.')
    # This is only a helpful local check, not a complete GFM link parser.
    for m in re.finditer(r'!\[[^\]\n]*\]\(([^\n)]*)\)', markdown):
        link = m.group(1).strip().split(' ', 1)[0].strip('<>')
        if link and not re.match(r'^(?:[a-z][a-z0-9+.-]*:|//|/|#)', link, re.I):
            image_links.append(link)
    missing = []
    if base_dir is not None:
        from urllib.parse import unquote
        for link in image_links:
            target = (base_dir / unquote(link)).resolve()
            # Do not follow or open paths outside the destination directory.
            try:
                target.relative_to(base_dir.resolve())
            except ValueError:
                warnings.append(f'Image path escapes the document directory: {link}')
                continue
            if not target.is_file():
                missing.append(link)
    if missing:
        warnings.append(f'{len(missing)} unresolved local image reference(s): ' + ', '.join(missing[:8]))
    parser_status = 'not_run'
    binary = shutil.which('pandoc')
    if binary:
        result = subprocess.run([binary, '--from=gfm', '--to=json'], input=markdown,
                                capture_output=True, text=True, encoding='utf-8', errors='replace')
        if result.returncode != 0:
            errors.append('Pandoc gfm reader could not parse input: ' + result.stderr[:500])
            parser_status = 'failed'
        else:
            parser_status = 'parsed_by_pandoc_gfm_not_formal_conformance'
            if result.stderr.strip():
                warnings.append('Pandoc parser diagnostic: ' + result.stderr.strip()[:500])
    else:
        warnings.append('Pandoc unavailable: only static diagnostics performed; no parser check.')
    if markdown and not markdown.endswith('\n'):
        warnings.append('No final newline (canonical style recommendation).')
    return {
        'schema_version': 1,
        'tool_version': VERSION,
        'status': 'issues_found' if errors else 'review_warnings' if warnings else 'diagnostics_passed',
        'parser_status': parser_status,
        'conformance_certified': False,
        'errors': errors,
        'warnings': warnings,
        'stats': {'headings': headings, 'tables': tables, 'task_list_items': task_lists,
                  'github_alerts': alerts, 'local_image_refs': len(image_links), **fence_stats},
    }


def pandoc_structure(source: Path, fmt: str, *, change_choice: str | None = None) -> dict[str, int] | None:
    """Read-only AST inventory, serving as loss detection rather than proof."""
    binary = shutil.which('pandoc')
    if not binary:
        return None
    cmd = [binary, str(source), '--from=' + fmt, '--to=json']
    if fmt == 'docx':
        cmd.append('--track-changes=' + (change_choice or 'accept'))
    try:
        result = subprocess.run(cmd, capture_output=True, text=True,
                                encoding='utf-8', errors='replace', timeout=90)
        if result.returncode != 0:
            return None
        ast = json.loads(result.stdout)
    except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError):
        return None
    tracked: Counter[str] = Counter()
    categories = {'Header': 'headings', 'Table': 'tables', 'Link': 'links',
                  'Image': 'images', 'CodeBlock': 'code_blocks',
                  'Note': 'footnotes', 'BulletList': 'bullet_lists',
                  'OrderedList': 'ordered_lists', 'Math': 'math'}
    def visit(value: Any) -> None:
        if isinstance(value, dict):
            kind = value.get('t')
            if kind in categories:
                tracked[categories[kind]] += 1
            for child in value.values():
                visit(child)
        elif isinstance(value, list):
            for child in value:
                visit(child)
    visit(ast.get('blocks', []))
    return {label: tracked[label] for label in categories.values()}


def compare_structure(source: Path, out: Path, *, change_choice: str | None) -> tuple[dict[str, Any], list[str]]:
    fmt = PANDOC_FORMATS[source.suffix.lower()]
    before = pandoc_structure(source, fmt, change_choice=change_choice)
    after = pandoc_structure(out, 'gfm')
    result: dict[str, Any] = {'status': 'unavailable', 'source': before, 'output': after}
    warnings: list[str] = []
    if before is None or after is None:
        warnings.append('Structured Pandoc AST comparison unavailable; perform manual source-to-output review.')
        return result, warnings
    decreases = {k: {'source': value, 'output': after[k]}
                 for k, value in before.items() if after[k] < value}
    result.update({'status': 'potential_loss_detected' if decreases else 'counts_maintained_or_increased',
                   'decreases': decreases,
                   'note': 'AST counts are only a loss screen; they cannot establish semantic equivalence.'})
    for label, nums in decreases.items():
        warnings.append(f'Structural QA: {label} decreased {nums["source"]} -> {nums["output"]}; review corresponding source elements.')
    return result, warnings


def write_bundle(path: Path, output: Path, report: Path, media: Path | None,
                 *, overwrite: bool) -> None:
    """Portable ZIP with valid paths relative to Markdown, excluding the source."""
    if path.exists() and not overwrite:
        raise GFMError(f'Bundle exists: {path}. Use --overwrite to replace it.')
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.gfm-bundle-', suffix='.zip', delete=False) as f:
        temp = Path(f.name)
    try:
        with zipfile.ZipFile(temp, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            z.write(output, arcname=output.name)
            z.write(report, arcname=report.name)
            if media is not None and media.exists():
                for child in sorted(media.rglob('*')):
                    if child.is_file() and not child.is_symlink():
                        z.write(child, arcname=child.relative_to(output.parent).as_posix())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def inspect_command(args: argparse.Namespace) -> int:
    source = Path(args.input).expanduser().resolve()
    if not source.is_file():
        raise GFMError(f'File not found: {source}')
    suffix = source.suffix.lower()
    if suffix not in SUPPORTED_FORMATS:
        raise GFMError(f'Unsupported format: {suffix}')
    report: dict[str, Any] = {
        'tool_version': VERSION, 'input': str(source), 'source_type': suffix,
        'source_bytes': source.stat().st_size,
        'dependencies': {'pandoc': bool(shutil.which('pandoc')),
                         'pymupdf': False},
        'ready_for_conversion': True,
        'source_features': {},
        'limitations': []
    }
    if suffix == '.docx':
        report['source_features'] = docx_features(source)
    if suffix in PANDOC_FORMATS and not shutil.which('pandoc'):
        report['ready_for_conversion'] = False
        report['limitations'].append('Pandoc is required for rich-document conversion.')
    if suffix == '.pdf':
        try:
            import fitz
            report['dependencies']['pymupdf'] = True
            with fitz.open(str(source)) as pdf:
                if pdf.needs_pass:
                    report['ready_for_conversion'] = False
                    report['limitations'].append('Password-protected PDF needs an accessible copy.')
                else:
                    text_pages = sum(bool(page.get_text('text').strip()) for page in pdf)
                    report['source_features'] = {'pages': len(pdf), 'pages_with_text': text_pages,
                                                 'pages_needing_ocr_or_review': len(pdf) - text_pages}
                    if not text_pages:
                        report['ready_for_conversion'] = False
                        report['limitations'].append('No extractable PDF text; OCR would be required.')
        except ImportError:
            report['ready_for_conversion'] = False
            report['limitations'].append('PyMuPDF required for PDF text extraction.')
        except Exception as exc:
            raise GFMError(f'Cannot inspect PDF: {exc}') from exc
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report['ready_for_conversion'] else 1


def atomic_bytes(path: Path, data: bytes, allow_overwrite: bool) -> None:
    if path.exists() and not allow_overwrite:
        raise GFMError(f'Output already exists: {path}. Pass --overwrite to replace it.')
    # Exact output, no secret temp file inside user's input directory.
    import tempfile
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix='.gfm-', suffix='.tmp', delete=False) as fh:
        temp_path = Path(fh.name)
        try:
            fh.write(data)
        except BaseException:
            temp_path.unlink(missing_ok=True)
            raise
    try:
        temp_path.replace(path)
    except BaseException:
        temp_path.unlink(missing_ok=True)
        raise


def write_json(path: Path, payload: dict[str, Any], overwrite: bool) -> None:
    atomic_bytes(path, (json.dumps(payload, indent=2, ensure_ascii=False) + '\n').encode('utf-8'), overwrite)


def convert_command(args: argparse.Namespace) -> int:
    source = Path(args.input).expanduser().resolve()
    out = Path(args.output).expanduser().resolve()
    if not source.is_file():
        raise GFMError(f'Input file not found: {source}')
    if source == out:
        raise GFMError('Input and output must be different files; the original source is read-only.')
    if out.suffix.lower() != '.md':
        raise GFMError('Output filename must end in .md')
    if source.suffix.lower() not in SUPPORTED_FORMATS:
        raise GFMError(f'Unsupported source type {source.suffix!r}; supported: {", ".join(SUPPORTED_FORMATS)}')
    report_path = Path(args.report).expanduser().resolve() if args.report else out.with_suffix('.conversion-report.json')
    if report_path in {source, out}:
        raise GFMError('Report path must be separate from input and output.')
    bundle_path = out.with_suffix('.gfm-bundle.zip') if args.bundle else None
    if bundle_path is not None:
        if bundle_path in {source, out, report_path}:
            raise GFMError('Bundle path overlaps an input or output.')
        if bundle_path.exists() and not args.overwrite:
            raise GFMError(f'Bundle already exists: {bundle_path}. Use --overwrite.')
    if out.exists() and not args.overwrite:
        raise GFMError(f'Output already exists: {out}. Pass --overwrite to replace it.')
    if report_path.exists() and not args.overwrite:
        raise GFMError(f'Report already exists: {report_path}. Pass --overwrite to replace it.')
    out.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    suffix = source.suffix.lower()
    warnings: list[str] = []
    losses: list[str] = []
    meta: dict[str, Any]
    if suffix in {'.md', '.markdown'}:
        content = source.read_bytes()  # critical: byte-preserving passthrough
        try:
            content.decode('utf-8-sig')
        except UnicodeDecodeError as exc:
            raise GFMError('Existing Markdown is not UTF-8. Please transcode it deliberately before copying.') from exc
        meta = {'engine': 'exact-copy', 'unchanged_source_bytes': True}
    elif suffix == '.txt':
        try:
            content = plain_to_gfm(source.read_text(encoding='utf-8-sig')).encode('utf-8')
        except UnicodeDecodeError as exc:
            raise GFMError('TXT must be UTF-8 or UTF-8-BOM. Transcode the source deliberately before retrying.') from exc
        warnings = ['Plain text does not encode headings or list relationships. No hierarchy was inferred.']
        meta = {'engine': 'literal-plaintext-escaping'}
    elif suffix == '.pdf':
        md, warnings, losses, meta = pdf_convert(source)
        content = md.encode('utf-8')
    else:
        md, warnings, losses, meta = pandoc_convert(source, out, change_choice=args.tracked_changes)
        content = md.encode('utf-8')
    atomic_bytes(out, content, args.overwrite)
    structural_qa: dict[str, Any] | None = None
    if suffix in PANDOC_FORMATS:
        structural_qa, qa_warnings = compare_structure(source, out, change_choice=args.tracked_changes)
        warnings.extend(qa_warnings)
    check = validate_text(content.decode('utf-8', errors='replace'), out.parent)
    report = {
        'schema_version': 1,
        'tool_version': VERSION,
        'source_file': str(source),
        'output_file': str(out),
        'source_type': suffix,
        'source_bytes': source.stat().st_size,
        'output_bytes': len(content),
        'conversion': meta,
        'structural_qa': structural_qa,
        'warnings': warnings,
        'losses_or_limits': losses,
        'validation': check,
        'user_review_required': bool(warnings or losses or check['errors'] or check['warnings']),
    }
    write_json(report_path, report, args.overwrite)
    if bundle_path is not None:
        media = out.with_name(out.stem + '_media') if meta.get('assets_dir') else None
        write_bundle(bundle_path, out, report_path, media, overwrite=args.overwrite)
    print(f'Created: {out}')
    print(f'Report:  {report_path}')
    if bundle_path is not None:
        print(f'Bundle:  {bundle_path}')
    if warnings or losses or check['errors']:
        print(f'Review required: {len(warnings)} conversion warning(s), {len(losses)} fidelity limit(s), {len(check["errors"])} validation error(s).')
    return 0 if not check['errors'] else 1


def validate_command(args: argparse.Namespace) -> int:
    path = Path(args.input).expanduser().resolve()
    if not path.is_file():
        raise GFMError(f'File not found: {path}')
    if path.suffix.lower() not in ('.md', '.markdown'):
        raise GFMError('validate expects a .md or .markdown file')
    try:
        content = path.read_text(encoding='utf-8-sig')
    except UnicodeDecodeError as exc:
        raise GFMError('Markdown file is not UTF-8.') from exc
    result = validate_text(content, path.parent)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.report:
        report = Path(args.report).expanduser().resolve()
        if report == path:
            raise GFMError('Report must not replace source file.')
        write_json(report, result, args.overwrite)
    return 0 if not result['errors'] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description='Convert documents to GFM .md and run bounded diagnostics.')
    parser.add_argument('--version', action='version', version=VERSION)
    cmd = parser.add_subparsers(dest='command', required=True)
    convert = cmd.add_parser('convert', help='Convert supported input to an actual .md and fidelity report.')
    convert.add_argument('input', help='Existing source document')
    convert.add_argument('-o', '--output', required=True, help='Destination .md')
    convert.add_argument('--report', help='Custom JSON report path (default: <stem>.conversion-report.json)')
    convert.add_argument('--overwrite', action='store_true', help='Allow replacing the output/report (never input)')
    convert.add_argument('--tracked-changes', choices=['accept', 'reject', 'all'], help='Required when DOCX contains tracked changes')
    convert.add_argument('--bundle', action='store_true', help='Create a portable ZIP of Markdown, JSON report, and extracted media')
    inspect = cmd.add_parser('inspect', help='Read-only file feasibility and source feature scan')
    inspect.add_argument('input', help='Existing source document')
    check = cmd.add_parser('validate', help='Run bounded diagnostics; not full formal GFM conformance')
    check.add_argument('input', help='Existing .md file')
    check.add_argument('--report', help='Optional destination JSON report')
    check.add_argument('--overwrite', action='store_true', help='Allow replacing a previous report')
    args = parser.parse_args()
    try:
        if args.command == 'convert':
            return convert_command(args)
        if args.command == 'inspect':
            return inspect_command(args)
        return validate_command(args)
    except (GFMError, OSError) as exc:
        print(f'GFM tool error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
