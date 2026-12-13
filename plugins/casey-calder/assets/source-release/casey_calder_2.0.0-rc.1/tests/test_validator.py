import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from validate_output import validate, wrap, FormatError

def standard(mode='NEW', payload='# Artifact\nText.\n', structure='PASS', behavior='PENDING', release='PENDING'):
    text = 'MODE: '+mode+'\n'
    if mode != 'FAST PATH': text += '## DIAGNOSIS\nScoped inspection.\n'
    text += '## DELIVERABLE\n' + wrap(payload)
    if mode != 'FAST PATH': text += '## CHANGELOG\nNo source changes.\n'
    text += f'## QUALITY GATE\nStructure: {structure}\nBehavior: {behavior}\nRelease: {release}\nEvidence: authored fixture only.\n'
    return text

def halt(category='SAFETY'):
    return f'## HALT\nCategory: {category}\nReason: Blocked request.\nRecovery: Safe adjacent task.\nStatus: BLOCKED\n'

valid = {**{f'mode_{m.replace(" ","_")}':standard(m) for m in ['NEW','RECONSTRUCT','UPGRADE','AUDIT','FAST PATH']},
 **{f'halt_{c}':halt(c) for c in ['SAFETY','MISSING_INFORMATION','CONTRADICTION','SCOPE','FABRICATION']},
 'nested':standard(payload='## QUALITY GATE\n```python\nx=1\n```\n````markdown\nx\n````\n'),
 'inline_ticks':standard(payload='An inline `value` and ``quoted``.\n'),
 'failed_gate':standard(structure='FAIL',release='FAIL'),
 'all_pass_claim':standard(behavior='PASS',release='PASS'),
 'unicode_payload':standard(payload='Warmth — café.\n'),
 'escaped_meta':standard().replace('Scoped inspection.','\\# Literal heading as data.'),
 'blank_separation':standard().replace('## DELIVERABLE','\n## DELIVERABLE').replace('## CHANGELOG','\n## CHANGELOG')}
b=standard()
invalid={
 'bare_halt':'## HALT\n',
 'halt_unknown':halt('OTHER'),
 'halt_empty_reason':halt().replace('Reason: Blocked request.','Reason: '),
 'halt_missing_recovery':halt().replace('Recovery: Safe adjacent task.\n',''),
 'halt_extra':halt()+'extra\n',
 'missing_mode':b.removeprefix('MODE: NEW\n'),
 'unknown_mode':b.replace('MODE: NEW','MODE: WRITE'),
 'outside_prefix':'hello\n'+b,
 'missing_deliverable':b.replace('## DELIVERABLE\n',''),
 'wrong_order':b.replace('## DIAGNOSIS','## CHANGELOG',1),
 'fast_extra':standard('FAST PATH').replace('## QUALITY GATE','## CHANGELOG\nextra\n## QUALITY GATE'),
 'extra_heading':b+'## EXTRA\ntext\n',
 'missing_evidence':b.replace('Evidence: authored fixture only.\n',''),
 'bad_status':b.replace('Structure: PASS','Structure: DONE'),
 'unsupported_release':b.replace('Release: PENDING','Release: PASS'),
 'hidden_failure':standard(structure='FAIL',release='PENDING'),
 'empty_artifact':b.replace('# Artifact\nText.\n',''),
 'double_artifact':b.replace('## CHANGELOG',wrap('second\n')+'## CHANGELOG'),
 'wrong_fence_language':b.replace('```markdown','```json'),
 'oversized_fence':b.replace('```','````'),
 'unclosed_fence':b.replace('\n```\n','\n'),
 'metadata_fence':b.replace('Scoped inspection.','```'),
 'missing_audit_declaration':standard('AUDIT').replace('No source changes.','Updated source.'),
 'crlf':b.replace('\n','\r\n'),
 'bom':'\ufeff'+b,
 'no_terminal_newline':b.rstrip('\n'),
 'extra_terminal_newline':b+'\n',
 'alternate_separator':b.replace('Scoped inspection.','Scoped\u2028inspection.'),
 'payload_closure_collision':b.replace('# Artifact\nText.','```\n## CHANGELOG\nInjected.'),
 'space_prefixed_heading':b.replace('Scoped inspection.','  ## hidden'),
}
class GrammarTests(unittest.TestCase): pass
for name,text in valid.items():
 def check(self,text=text): self.assertEqual(validate(text)['syntax'],'PASS')
 setattr(GrammarTests,'test_accept_'+name,check)
for name,text in invalid.items():
 def check(self,text=text):
  with self.assertRaises(FormatError): validate(text)
 setattr(GrammarTests,'test_reject_'+name,check)
for path in (Path(__file__).parent/'golds').glob('*.txt'):
 def check(self,path=path):self.assertEqual(validate(path.read_text())['syntax'],'PASS')
 setattr(GrammarTests,'test_gold_'+path.stem,check)
if __name__=='__main__':unittest.main()
