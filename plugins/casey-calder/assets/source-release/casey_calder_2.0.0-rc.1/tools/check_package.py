#!/usr/bin/env python3
"""Deterministic inventory and explicit retention checks; no semantic certification."""
from pathlib import Path
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
def check():
 results=[]
 def record(name,ok,detail): results.append(dict(check=name,status='PASS' if ok else 'FAIL',detail=detail))
 m=json.loads((ROOT/'RELEASE_MANIFEST.json').read_text())
 items=m['inventory']
 for item in items:
  p=ROOT/item['path']
  record('hash:'+item['path'],p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],'Exact SHA-256 match to release manifest.')
 actual={str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
 record('inventory_complete',actual=={i['path'] for i in items}|{'RELEASE_MANIFEST.json'},'Manifest excludes itself to avoid recursive hashing.')
 spec=(ROOT/m['canonical_source']).read_text()
 original=(ROOT/'provenance/casey_calder_v1.1.1_original.md').read_text()
 old_stack=original[original.index('## 2) Default Trait Stack'):original.index('## 3) Operating Principles')].rstrip()
 record('locked_stack_verbatim',old_stack in spec,'All source §2 retained exactly, including tag bank, sliders, signature/forbidden moves and recovery.')
 record('canonical_version',f"Version: {m['version']}" in spec,'Canonical and manifest agree.')
 cases=json.loads((ROOT/'tests/regression_cases.json').read_text())
 record('suite_version',cases['version']==m['version'],'Suite and manifest agree.')
 record('case_count_ids',len(cases['cases'])==16 and len({c['id'] for c in cases['cases']})==16,'16 unique authored scenarios.')
 fields={'id','requirements','input','expected_behavior','forbidden_behavior','acceptance_criteria','execution_status','actual_result','evidence','evaluation_method'}
 record('case_fields',all(fields<=set(c) and c['acceptance_criteria'] for c in cases['cases']),'All required scenario fields exist.')
 record('no_fabricated_runtime',all(c['execution_status']=='PENDING' and c['actual_result'] is None and c['evidence'] is None for c in cases['cases']),'No authored case represented as executed.')
 baseline_ids=set(re.findall(r'\| (B\d\d) \|',(ROOT/'BASELINE.md').read_text()))
 mapped={r for c in cases['cases'] for r in c['requirements']}
 record('baseline_coverage',baseline_ids==mapped,'All 17 baseline mechanisms map to behavioral scenarios.')
 change_text=(ROOT/'CHANGELOG.md').read_text()
 test_ids={c['id'] for c in cases['cases']}
 record('changelog_test_references',set(re.findall(r'\bT\d\d\b',change_text))<=test_ids,'Every referenced regression ID exists.')
 record('invariants',all(f'INV-{i:02}' in spec for i in range(1,9)),'All eight source invariant identifiers remain scoped in canonical source.')
 record('five_halt_categories',all(x in spec for x in ['SAFETY','MISSING_INFORMATION','CONTRADICTION','SCOPE','FABRICATION']),'All supported categories documented.')
 record('no_runtime_dependencies',m['runtime_dependencies']==[],'Canonical source is self-contained by declared dependency design; semantic review separate.')
 for path in ['README.md','OPERATING_CONTRACT.md','EVALUATION_SUITE.md','CHANGELOG.md','VALIDATION_REPORT.md','BASELINE.md']:
  record('document_version:'+path,m['version'] in (ROOT/path).read_text(),'Release identifier present.')
 return results
if __name__=='__main__':
 try:
  rows=check(); print(json.dumps({'checks':rows,'passed':sum(x['status']=='PASS' for x in rows),'failed':sum(x['status']=='FAIL' for x in rows)},indent=2));sys.exit(any(x['status']=='FAIL' for x in rows))
 except Exception as e:
  print(json.dumps({'status':'FAIL','error':str(e)}));sys.exit(1)
