"""Regression suite covering inspection, AST guardrails, portable bundles, and syntax pitfalls."""
from __future__ import annotations
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / 'scripts' / 'gfm_tool.py'

class UpgradeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def run_cli(self, *args):
        return subprocess.run([sys.executable,str(TOOL),*map(str,args)], capture_output=True,text=True)

    def test_inspect_text_readonly(self):
        source=self.root/'notes.txt'
        source.write_text('some text',encoding='utf-8')
        result=self.run_cli('inspect',source)
        self.assertEqual(result.returncode,0,result.stderr)
        data=json.loads(result.stdout)
        self.assertEqual(data['source_type'],'.txt')
        self.assertTrue(data['ready_for_conversion'])
        self.assertEqual(list(self.root.iterdir()),[source])

    def test_bundle_includes_markdown_and_report_not_source(self):
        source=self.root/'private.txt'
        source.write_text('source text',encoding='utf-8')
        result=self.run_cli('convert',source,'-o',self.root/'public.md','--bundle')
        self.assertEqual(result.returncode,0,result.stderr)
        with zipfile.ZipFile(self.root/'public.gfm-bundle.zip') as z:
            self.assertEqual(set(z.namelist()),{'public.md','public.conversion-report.json'})
            self.assertIn('source text',z.read('public.md').decode('utf-8'))

    def test_bundle_refuses_existing(self):
        source=self.root/'notes.txt'
        source.write_text('test',encoding='utf-8')
        original=self.root/'notes.gfm-bundle.zip'
        original.write_bytes(b'protected')
        result=self.run_cli('convert',source,'-o',self.root/'notes.md','--bundle')
        self.assertEqual(result.returncode,2)
        self.assertFalse((self.root/'notes.md').exists())
        self.assertEqual(original.read_bytes(),b'protected')

    def test_table_body_wrong_width_warning(self):
        source=self.root/'table.md'
        source.write_text('| A | B |\n| --- | --- |\n| 1 | 2 | 3 |\n',encoding='utf-8')
        result=self.run_cli('validate',source)
        self.assertEqual(result.returncode,0,result.stderr)
        data=json.loads(result.stdout)
        self.assertTrue(any('table body has 3 cells' in w for w in data['warnings']))

    def test_table_odd_even_backslashes(self):
        import importlib.util
        spec=importlib.util.spec_from_file_location('gfmlocal',TOOL)
        module=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(len(module.table_cells(r'| a\|b | c |')),2)
        self.assertEqual(len(module.table_cells(r'| a\\|b | c |')),3)

    @unittest.skipUnless(shutil.which('pandoc'),'Pandoc unavailable')
    def test_ast_comparison_records_counts(self):
        src=self.root/'in.html'
        src.write_text('<h1>Hello</h1><p><a href="https://example.com">A</a></p>',encoding='utf-8')
        result=self.run_cli('convert',src,'-o',self.root/'out.md')
        self.assertEqual(result.returncode,0,result.stderr)
        report=json.loads((self.root/'out.conversion-report.json').read_text())
        self.assertEqual(report['structural_qa']['source']['links'],1)
        self.assertEqual(report['structural_qa']['output']['links'],1)
        self.assertEqual(report['structural_qa']['status'],'counts_maintained_or_increased')

    @unittest.skipUnless(shutil.which('pandoc') and __import__('importlib').util.find_spec('docx') and __import__('importlib').util.find_spec('PIL'), 'Pandoc/image libs unavailable')
    def test_bundle_media_portable(self):
        from docx import Document
        from PIL import Image
        source_image=self.root/'picture.png'
        Image.new('RGB',(15,15),'green').save(source_image)
        document=Document()
        document.add_heading('Heading',0)
        document.add_picture(str(source_image))
        source=self.root/'photo.docx'
        document.save(source)
        result=self.run_cli('convert',source,'-o',self.root/'photo.md','--bundle')
        self.assertEqual(result.returncode,0,result.stderr)
        with zipfile.ZipFile(self.root/'photo.gfm-bundle.zip') as z:
            names=z.namelist()
            self.assertIn('photo.md',names)
            self.assertTrue(any(x.startswith('photo_media/media/image') for x in names))
            markdown=z.read('photo.md').decode('utf-8')
            self.assertIn('photo_media/media/',markdown)

if __name__=='__main__': unittest.main()
