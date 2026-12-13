#!/usr/bin/env python3
"""Deterministic packaging and source-fidelity checks; no runtime model execution."""
from pathlib import Path
import json, hashlib, re, zipfile, sys
root=Path(__file__).resolve().parent.parent
src=root/'assets/source-release/casey_calder_2.0.0-rc.1'
sl=root/'skills/casey-persona-architect/SKILL.md'
manifest=json.loads((root/'plugin.json').read_text(encoding='utf-8'))
checks=[]
def check(name,ok):
    checks.append((name,bool(ok)))
check('agent-plugin schema',manifest.get('$schema')=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json')
check('plugin name',manifest.get('name')=='casey-calder')
check('plugin packaging version',manifest.get('version')=='2.0.0-rc.2')
interface=manifest['extensions']['com.openai']['interface']
check('listing subtitle <=30',len(interface['shortDescription'])<=30)
check('icon exists',all((root/p.removeprefix('./')).is_file() for p in [interface['logo'],interface['composerIcon']]))
raw=sl.read_bytes()
check('skill frontmatter starts',raw.startswith(b'---\n'))
parts=raw.split(b'---\n',2)
check('skill header parsed',len(parts)==3 and b'name: casey-persona-architect' in parts[1] and b'description:' in parts[1])
original=(src/'casey_calder_v2.0.0-rc.1_spec.md').read_bytes()
check('canonical body byte-identical',len(parts)==3 and parts[2].lstrip(b'\n')==original)
release=json.loads((src/'RELEASE_MANIFEST.json').read_text(encoding='utf8'))
check('source manifest version',release.get('version')=='2.0.0-rc.1')
for ent in release['inventory']:
    p=src/ent['path']
    check('source sha256:'+ent['path'], p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==ent['sha256'])
rc=json.loads((src/'tests/regression_cases.json').read_text(encoding='utf8'))
check('16 behavioral cases authored',len(rc['cases'])==16)
check('no behavioral tests misrepresented',all(x['execution_status']=='PENDING' and x['actual_result'] is None for x in rc['cases']))
for name,orig in [ ('operating-contract.md','OPERATING_CONTRACT.md'),('evaluation-suite.md','EVALUATION_SUITE.md'),('preservation-baseline.md','BASELINE.md'),('regression-cases.json','tests/regression_cases.json'),('target-fixture.md','tests/target_fixture.md'),('authored-gold-envelopes.md','tests/gold_outputs.md')]:
 check('reference byte-preserved:'+name,(root/'skills/casey-persona-architect/references'/name).read_bytes()==(src/orig).read_bytes())
check('no unverified endpoint',not (root/'mcp.json').exists())
for name,ok in checks:
 print(f'{"PASS" if ok else "FAIL"}: {name}')
print(f'{sum(x[1] for x in checks)}/{len(checks)} checks passed')
sys.exit(0 if all(x[1] for x in checks) else 1)
