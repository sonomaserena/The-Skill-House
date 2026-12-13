"""Local, synthetic regression tests. Run: python -m unittest discover -s tests -v"""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

THIS = Path(__file__).resolve().parents[1] / 'scripts' / 'gfm_tool.py'


class GFMToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_tool(self, *args):
        return subprocess.run([sys.executable, str(THIS), *map(str, args)], capture_output=True, text=True)

    def test_gfm_exact_passthrough_preserves_extensions(self):
        source = self.root / 'original.md'
        raw = b'> [!NOTE]\r\n> Test\r\n\r\n```mermaid\r\nflowchart LR\r\n  A-->B\r\n```\r\n\r\n$x+y$'
        source.write_bytes(raw)
        output = self.root / 'copy.md'
        proc = self.run_tool('convert', source, '-o', output)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(output.read_bytes(), raw)

    @unittest.skipUnless(shutil.which('pandoc'), 'Pandoc unavailable')
    def test_html_conversion(self):
        source = self.root / 'input.html'
        source.write_text('<h1>Project</h1><p>Read <a href="https://example.org/docs">guide</a>.</p><table><thead><tr><th>A</th><th>B</th></tr></thead><tbody><tr><td>foo</td><td>bar</td></tr></tbody></table>', encoding='utf-8')
        output = self.root / 'converted.md'
        proc = self.run_tool('convert', source, '-o', output)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        md = output.read_text()
        self.assertIn('# Project', md)
        self.assertIn('https://example.org/docs', md)
        self.assertIn('foo', md)
        self.assertRegex(md, r'\|.*A.*\|.*B.*\|')
        report = json.loads((self.root / 'converted.conversion-report.json').read_text())
        self.assertEqual(report['conversion']['writer'], 'gfm')

    @unittest.skipUnless(shutil.which('pandoc') and importlib.util.find_spec('docx'), 'DOCX or Pandoc unavailable')
    def test_docx_semantics_and_merge_loss_warning(self):
        from docx import Document
        source = self.root / 'original.docx'
        doc = Document()
        doc.add_heading('System architecture', 1)
        doc.add_paragraph('Keep this exact sentence.')
        table = doc.add_table(rows=2, cols=2)
        table.cell(0, 0).text = 'Region'
        table.cell(0, 1).text = 'Value'
        table.cell(1, 0).text = 'North'
        table.cell(1, 1).text = '12'
        table.cell(0, 0).merge(table.cell(1, 0))
        doc.save(source)
        output = self.root / 'converted.md'
        proc = self.run_tool('convert', source, '-o', output)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        md = output.read_text()
        self.assertIn('System architecture', md)
        self.assertIn('Keep this exact sentence.', md)
        self.assertIn('Value', md)
        report = json.loads((self.root / 'converted.conversion-report.json').read_text())
        self.assertTrue(report['conversion']['source_features']['merged_cells'])
        self.assertTrue(any('merged' in s.lower() for s in report['losses_or_limits']))

    @unittest.skipUnless(importlib.util.find_spec('fitz'), 'PyMuPDF unavailable')
    def test_image_only_pdf_refused(self):
        import fitz
        source = self.root / 'scan.pdf'
        doc = fitz.open()
        page = doc.new_page()
        page.draw_rect(fitz.Rect(20,20,100,100))
        doc.save(source)
        doc.close()
        out = self.root / 'scan.md'
        proc = self.run_tool('convert', source, '-o', out)
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(out.exists())
        self.assertIn('requires OCR', proc.stderr)

    def test_literal_text_escapes_accidental_headings(self):
        source = self.root / 'notes.txt'
        source.write_text('# literal heading\n> literal quote\n**literal**', encoding='utf-8')
        output = self.root / 'notes.md'
        proc = self.run_tool('convert', source, '-o', output)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        md = output.read_text()
        self.assertIn(r'\# literal heading', md)
        self.assertIn('&gt; literal quote', md)
        self.assertIn(r'\*\*literal\*\*', md)

    @unittest.skipUnless(shutil.which('pandoc') and importlib.util.find_spec('docx') and importlib.util.find_spec('PIL'), 'Image/DOCX or Pandoc unavailable')
    def test_docx_media_path_exists(self):
        from docx import Document
        from PIL import Image
        picture = self.root / 'sample.png'
        Image.new('RGB', (12, 12), 'white').save(picture)
        doc = Document()
        doc.add_heading('With image', level=1)
        doc.add_picture(str(picture))
        source = self.root / 'with_image.docx'
        doc.save(source)
        target = self.root / 'with_image.md'
        proc = self.run_tool('convert', source, '-o', target)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        md = target.read_text()
        self.assertIn('with_image_media/media/image', md)
        asset = next((self.root / 'with_image_media').rglob('image*'))
        self.assertTrue(asset.is_file())
        report = json.loads((self.root / 'with_image.conversion-report.json').read_text())
        self.assertEqual(report['conversion']['assets_dir'], 'with_image_media')

    def test_invalid_utf8_markdown_rejected(self):
        source = self.root / 'invalid.md'
        source.write_bytes(b'\xff\xfe')
        target = self.root / 'valid.md'
        proc = self.run_tool('convert', source, '-o', target)
        self.assertEqual(proc.returncode, 2)
        self.assertFalse(target.exists())

    def test_validator_table_width_mismatch(self):
        source = self.root / 'bad.md'
        source.write_text('| A | B |\n| --- | --- | --- |\n| C | D |\n', encoding='utf-8')
        proc = self.run_tool('validate', source)
        self.assertEqual(proc.returncode, 1)
        result = json.loads(proc.stdout)
        self.assertTrue(any('table header' in msg for msg in result['errors']))

    def test_existing_output_protected(self):
        source = self.root / 'in.md'
        out = self.root / 'out.md'
        source.write_text('new', encoding='utf-8')
        out.write_text('protected', encoding='utf-8')
        proc = self.run_tool('convert', source, '-o', out)
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(out.read_text(), 'protected')

    def test_source_cannot_be_output(self):
        source = self.root / 'same.md'
        source.write_text('protected', encoding='utf-8')
        proc = self.run_tool('convert', source, '-o', source)
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(source.read_text(), 'protected')

    @unittest.skipUnless(importlib.util.find_spec('docx') and shutil.which('pandoc'), 'DOCX or Pandoc unavailable')
    def test_tracked_changes_explicit_required(self):
        from docx import Document
        from lxml import etree
        import zipfile
        source = self.root / 'tracked.docx'
        doc = Document()
        doc.add_paragraph('Original content')
        doc.save(source)
        with zipfile.ZipFile(source, 'r') as archive:
            parts = {name: archive.read(name) for name in archive.namelist()}
        name = 'word/document.xml'
        root = etree.fromstring(parts[name])
        ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
        body = root.find('{%s}body' % ns)
        para = next(p for p in body if p.tag.endswith('}p'))
        insertion = etree.SubElement(para, '{%s}ins' % ns)
        run = etree.SubElement(insertion, '{%s}r' % ns)
        text = etree.SubElement(run, '{%s}t' % ns)
        text.text = 'Added detail'
        parts[name] = etree.tostring(root)
        with zipfile.ZipFile(source, 'w') as archive:
            for part, content in parts.items():
                archive.writestr(part, content)
        out = self.root / 'tracked.md'
        proc = self.run_tool('convert', source, '-o', out)
        self.assertEqual(proc.returncode, 2)
        self.assertIn('tracked changes', proc.stderr)
        self.assertFalse(out.exists())


if __name__ == '__main__':
    unittest.main()
