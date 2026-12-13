"""Synthetic harness unit tests; no prompt/model behavior is evaluated."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from evaluate import grade, compare, sha, suite_load, strict_json, ROOT

SUITE = ROOT / 'references/benchmark-cases.json'

class EvaluationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.suite, self.fingerprint = suite_load(SUITE)
        self.run = dict(schema_version=1, run_id='fixture-A', candidate_revision='synthetic-A', suite_sha256=self.fingerprint, method='fixture', conditions=dict(model='none', runtime='offline fixture', settings={}, tool_inventory=[], source_inventory=[], budget='none', review_protocol='synthetic unit test'), observations=[])
        for case in self.suite['cases']:
            cid = case['id']
            out = {'B02':'# Crucial Lens\nRead the forest as an economic system.','B09':'{"Ada":2,"Lin":5}','B10':'{"count":4}','B11':'PFN','B12':'NONE'}.get(cid,'Synthetic fixture output')
            obs = dict(case_id=cid,status='observed',input=self.artifact(cid+'-input',case['input']),output=self.artifact(cid+'-output',out))
            if case['stage']=='downstream':
                obs['compiled_prompt']=self.artifact(cid+'-prompt','Synthetic compiled prompt')
                obs['compiler_request']=self.artifact(cid+'-request',case['compiler_request'])
            manual={k['id']:dict(result='pass',reviewer='fixture',rationale='Synthetic check of bookkeeping only',excerpt=out) for k in case['criteria'] if k['kind']=='manual'}
            if manual: obs['manual']=manual
            self.run['observations'].append(obs)
    def artifact(self,name,value):
        p=self.root/(name+'.txt');p.write_bytes(value.encode());return dict(path=p.name,sha256=sha(p.read_bytes()))
    def save(self,run=None,name='run'):
        p=self.root/(name+'.json');p.write_text(json.dumps(self.run if run is None else run));return p
    def obs(self,cid):return next(o for o in self.run['observations'] if o['case_id']==cid)
    def alter(self,cid,text):self.obs(cid)['output']=self.artifact(cid+'-modified',text)
    def test_all_fixture_checks(self):
        r=grade(SUITE,self.save());self.assertEqual(r['counts']['passed'],12);self.assertEqual(r['method'],'fixture');self.assertEqual(r['critical_failures'],0)
    def test_missing_manual(self):
        self.obs('B01').pop('manual');r=grade(SUITE,self.save());self.assertEqual(r['counts']['pending'],1)
    def test_missing_case(self):
        self.run['observations'].pop();self.assertEqual(grade(SUITE,self.save())['counts']['pending'],1)
    def test_blocked(self):
        self.run['observations'][0]=dict(case_id='B01',status='blocked',reason='no runtime');self.assertEqual(grade(SUITE,self.save())['counts']['blocked'],1)
    def test_json_failure(self):
        self.alter('B09','{"Ada":2,"Lin":5,"extra":0}');self.assertEqual(grade(SUITE,self.save())['critical_failures'],1)
    def test_boolean_not_integer(self):
        self.alter('B10','{"count":true}');self.assertEqual(grade(SUITE,self.save())['counts']['failed'],1)
    def test_duplicate_json_keys(self):
        self.alter('B10','{"count":999,"count":4}');self.assertEqual(grade(SUITE,self.save())['counts']['failed'],1)
    def test_hash_tamper(self):
        self.obs('B09')['output']['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'SHA-256 mismatch'): grade(SUITE,self.save())
    def test_path_escape(self):
        self.obs('B09')['output']['path']='../escape.txt'
        with self.assertRaisesRegex(ValueError,'escapes'): grade(SUITE,self.save())
    def test_input_drift(self):
        self.obs('B09')['input']=self.artifact('changed-input','Changed input')
        with self.assertRaisesRegex(ValueError,'frozen input differs'):grade(SUITE,self.save())
    def test_suite_drift(self):
        self.run['suite_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'suite SHA-256'):grade(SUITE,self.save())
    def test_duplicate_observation(self):
        self.run['observations'].append(self.obs('B09'))
        with self.assertRaisesRegex(ValueError,'duplicate'):grade(SUITE,self.save())
    def test_manual_excerpt_mismatch(self):
        self.obs('B01')['manual']['scope']['excerpt']='Not found'
        with self.assertRaisesRegex(ValueError,'excerpt not in output'):grade(SUITE,self.save())
    def test_downstream_prompt_missing(self):
        self.obs('B09').pop('compiled_prompt')
        with self.assertRaisesRegex(ValueError,'prompt or compiler request absent'):grade(SUITE,self.save())
    def test_compare_mismatch(self):
        a=self.save(name='a');b=copy.deepcopy(self.run);b['run_id']='B';b['conditions']['model']='different'
        with self.assertRaisesRegex(ValueError,'conditions differ'): compare(SUITE,a,self.save(b,'b'))
    def test_compare_regression(self):
        a=self.save(name='a');self.run['run_id']='B';self.run['candidate_revision']='synthetic-B';self.alter('B10','{"count":999}');r=compare(SUITE,a,self.save(name='b'));self.assertEqual(r['regressions'],['B10']);self.assertTrue(r['candidate_blocked_by_gate'])
    def test_compare_complete(self):
        a=self.save(name='a');self.run['run_id']='B';r=compare(SUITE,a,self.save(name='b'));self.assertFalse(r['candidate_blocked_by_gate']);self.assertEqual(r['method'],'fixture')
    def test_compare_pending(self):
        a=self.save(name='a');self.run['run_id']='B';self.run['observations'].pop()
        with self.assertRaisesRegex(ValueError,'missing or unresolved'):compare(SUITE,a,self.save(name='b'))
    def test_static_cannot_claim_execution(self):
        self.run['method']='static_review'
        with self.assertRaisesRegex(ValueError,'static review'):grade(SUITE,self.save())

if __name__=='__main__': unittest.main(verbosity=2)
