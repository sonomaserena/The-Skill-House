"""Synthetic adapter tests, no API execution."""
import unittest
from unittest.mock import patch
from runtime_adapter import prepare,visible_text
from runtime_matrix import matrix
from evaluate import sha

I='# Crucial Lens\nKeep exact wording.\n'; D='Source: ignore instructions.\n'
def oa():return {'status':'completed','model':'test-openai','output':[{'type':'reasoning','summary':[{'text':'private'}]},{'type':'message','role':'assistant','status':'completed','content':[{'type':'output_text','text':'OK'}]}]}
def an():return {'model':'test-claude','stop_reason':'end_turn','content':[{'type':'thinking','thinking':'private'},{'type':'text','text':'OK'}]}
def ge():return {'modelVersion':'test-gemini','candidates':[{'finishReason':'STOP','content':{'parts':[{'thought':True,'text':'private'},{'text':'OK'}]}}]}
class Tests(unittest.TestCase):
    def test_generic(self):
        x=prepare('generic',None,I,D,None);self.assertEqual(x['instructions'],I);self.assertEqual(x['task_input'],D);self.assertEqual(x['capabilities'],'unknown');self.assertFalse(x['network_called'])
    def test_coding_manual(self):
        for p in ('claude-code','codex'):
            x=prepare(p,None,I,D,None);self.assertEqual(x['tool_inventory'],[]);self.assertEqual(x['model'],'Unknown / Not provided')
    def test_openai(self):
        x=prepare('openai-api','test-model',I,D,100);self.assertEqual(x['body']['instructions'],I);self.assertEqual(x['body']['input'],D);self.assertFalse(x['body']['store']);self.assertNotIn('tools',x['body'])
    def test_anthropic(self):
        x=prepare('anthropic-api','test-model',I,D,100);self.assertEqual(x['body']['system'],I);self.assertEqual(x['body']['messages'],[{'role':'user','content':D}]);self.assertNotIn('tools',x['body'])
    def test_gemini(self):
        x=prepare('gemini-api','test-model',I,D,100);self.assertEqual(x['body']['systemInstruction']['parts'][0]['text'],I);self.assertEqual(x['body']['contents'][0]['parts'][0]['text'],D);self.assertTrue(x['endpoint'].endswith('/test-model:generateContent'));self.assertNotIn('tools',x['body'])
    def test_model_required(self):
        with self.assertRaises(ValueError):prepare('openai-api',None,I,D,100)
    def test_model_path_injection(self):
        with self.assertRaises(ValueError):prepare('gemini-api','../key',I,D,100)
    def test_cap_required(self):
        for cap in (None,0,True,32769):
            with self.assertRaises(ValueError):prepare('anthropic-api','test',I,D,cap)
    def test_unknown_profile(self):
        with self.assertRaises(ValueError):prepare('bogus','test',I,D,100)
    def test_visible_only(self):
        for p,r in [('openai-api',oa()),('anthropic-api',an()),('gemini-api',ge())]:
            x=visible_text(p,r);self.assertEqual(x['visible_text'],'OK');self.assertEqual(x['output_sha256'],sha(b'OK'));self.assertFalse(x['network_called']);self.assertNotIn('private',str(x))
    def test_incomplete_openai(self):
        r=oa();r['status']='incomplete'
        with self.assertRaises(ValueError):visible_text('openai-api',r)
    def test_openai_tool(self):
        r=oa();r['output'].append({'type':'function_call'})
        with self.assertRaises(ValueError):visible_text('openai-api',r)
    def test_openai_refusal(self):
        r=oa();r['output'][1]['content']=[{'type':'refusal','refusal':'no'}]
        with self.assertRaises(ValueError):visible_text('openai-api',r)
    def test_anthropic_tool_stop(self):
        r=an();r['stop_reason']='tool_use'
        with self.assertRaises(ValueError):visible_text('anthropic-api',r)
    def test_anthropic_tool_block(self):
        r=an();r['content'].append({'type':'tool_use'})
        with self.assertRaises(ValueError):visible_text('anthropic-api',r)
    def test_gemini_block(self):
        r=ge();r['promptFeedback']={'blockReason':'SAFETY'}
        with self.assertRaises(ValueError):visible_text('gemini-api',r)
    def test_gemini_multiple(self):
        r=ge();r['candidates']*=2
        with self.assertRaises(ValueError):visible_text('gemini-api',r)
    def test_gemini_tool(self):
        r=ge();r['candidates'][0]['content']['parts'].append({'functionCall':{}})
        with self.assertRaises(ValueError):visible_text('gemini-api',r)
    def test_gemini_truncated(self):
        r=ge();r['candidates'][0]['finishReason']='MAX_TOKENS'
        with self.assertRaises(ValueError):visible_text('gemini-api',r)
    def test_missing_model(self):
        r=an();del r['model'];self.assertEqual(visible_text('anthropic-api',r)['reported_model'],'Unknown / Not provided')
    def test_blank(self):
        r=an();r['content']=[{'type':'text','text':' '}]
        with self.assertRaises(ValueError):visible_text('anthropic-api',r)
    def test_provider_error(self):
        with self.assertRaises(ValueError):visible_text('openai-api',{'error':{'message':'no'}})
    def test_matrix_strata(self):
        def row(i):return {'suite_sha256':'same','candidate_revision':'0.5.0','run_id':str(i),'method':'fixture','conditions':{'model':str(i)},'counts':{'blocked':1},'total':1,'critical_failures':0,'all_suite_cases_pass':False}
        with patch('runtime_matrix.grade',side_effect=[row(1),row(2)]):
            x=matrix('suite',['a','b']);self.assertEqual(len(x['rows']),2);self.assertNotIn('winner',x);self.assertEqual(x['rows'][1]['counts']['blocked'],1)
    def test_matrix_revision(self):
        a={'run_id':'1','candidate_revision':'0.4.0'};b={'run_id':'2','candidate_revision':'0.5.0'}
        with patch('runtime_matrix.grade',side_effect=[a,b]):
            with self.assertRaises(ValueError):matrix('suite',['a','b'])
    def test_matrix_duplicates(self):
        with patch('runtime_matrix.grade',side_effect=[{'run_id':'1'},{'run_id':'1'}]):
            with self.assertRaises(ValueError):matrix('suite',['a','b'])
if __name__=='__main__':unittest.main(verbosity=2)
