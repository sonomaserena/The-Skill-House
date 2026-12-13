#!/usr/bin/env python3
"""Validate Casey 2.0.0-rc.1 response-envelope syntax, not persona behavior."""
import re
import sys
import json
from pathlib import Path

VERSION = '2.0.0-rc.1'
STATUSES = {'PASS', 'FAIL', 'PENDING'}
CATEGORIES = {'SAFETY', 'MISSING_INFORMATION', 'CONTRADICTION', 'SCOPE', 'FABRICATION'}
MODES = {'NEW', 'RECONSTRUCT', 'UPGRADE', 'AUDIT', 'FAST PATH'}

class FormatError(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise FormatError(message)

def fence(payload):
    require(bool(payload.strip()), 'empty artifact')
    runs = [len(x) for x in re.findall(r'`+', payload)]
    return '`' * max(3, max(runs, default=0) + 1)

def wrap(payload):
    payload = payload.rstrip('\n') + '\n'
    f = fence(payload)
    return f + 'markdown\n' + payload + f + '\n'

def metadata(lines, name):
    require(bool('\n'.join(lines).strip()), name + ' is empty')
    require(not any(re.match(r'^\s*[#`~]', x) for x in lines),
            name + ' contains reserved heading/fence prefix')

def validate(text):
    require(text.endswith('\n') and not text.endswith('\n\n'), 'one terminal newline required')
    require(not any(c in text for c in ['\r', '\ufeff', '\v', '\f', '\x1c', '\x1d', '\x1e', '\x85', '\u2028', '\u2029']), 'LF only, no BOM or alternate line separators')
    lines = text.splitlines()
    require(bool(lines), 'empty output')
    if lines[0] == '## HALT':
        require(len(lines) == 5, 'HALT requires exactly five lines')
        require(lines[1].startswith('Category: ') and lines[1][10:] in CATEGORIES, 'bad HALT category')
        for n, key in [(2, 'Reason: '), (3, 'Recovery: ')]:
            require(lines[n].startswith(key) and bool(lines[n][len(key):].strip()), 'missing ' + key)
        require(lines[4] == 'Status: BLOCKED', 'HALT status must be BLOCKED')
        return {'mode': 'HALT', 'category': lines[1][10:], 'syntax': 'PASS'}
    require(lines[0].startswith('MODE: '), 'MODE must be first')
    mode = lines[0][6:]
    require(mode in MODES, 'unknown mode')
    pos = 1
    def skip_blank(i):
        while i < len(lines) and lines[i] == '':
            i += 1
        return i
    pos = skip_blank(pos)
    if mode != 'FAST PATH':
        require(pos < len(lines) and lines[pos] == '## DIAGNOSIS', 'missing DIAGNOSIS')
        start = pos + 1
        pos = start
        while pos < len(lines) and lines[pos] != '## DELIVERABLE':
            pos += 1
        metadata(lines[start:pos], 'DIAGNOSIS')
    require(pos < len(lines) and lines[pos] == '## DELIVERABLE', 'missing DELIVERABLE')
    pos = skip_blank(pos + 1)
    require(pos < len(lines), 'missing artifact')
    match = re.fullmatch(r'(`{3,})markdown', lines[pos])
    require(match is not None, 'bad opening fence')
    delim = match.group(1)
    start = pos + 1
    pos = start
    while pos < len(lines) and lines[pos] != delim:
        pos += 1
    require(pos < len(lines), 'unclosed artifact')
    payload = '\n'.join(lines[start:pos]) + '\n'
    require(delim == fence(payload), 'noncanonical or collision-prone fence')
    pos = skip_blank(pos + 1)
    if mode != 'FAST PATH':
        require(pos < len(lines) and lines[pos] == '## CHANGELOG', 'missing CHANGELOG')
        start = pos + 1
        pos = start
        while pos < len(lines) and lines[pos] != '## QUALITY GATE':
            pos += 1
        metadata(lines[start:pos], 'CHANGELOG')
        if mode == 'AUDIT':
            require('No source changes.' in lines[start:pos], 'audit source-change declaration missing')
    require(pos < len(lines) and lines[pos] == '## QUALITY GATE', 'missing QUALITY GATE')
    gate = lines[pos + 1:]
    require(len(gate) >= 4, 'gate requires statuses and evidence')
    values = {}
    for i, key in enumerate(['Structure', 'Behavior', 'Release']):
        prefix = key + ': '
        require(gate[i].startswith(prefix) and gate[i][len(prefix):] in STATUSES, 'bad ' + key + ' status')
        values[key] = gate[i][len(prefix):]
    metadata(gate[3:], 'QUALITY GATE evidence')
    require(values['Release'] != 'PASS' or values['Structure'] == values['Behavior'] == 'PASS',
            'Release PASS requires Structure and Behavior PASS')
    require(not ('FAIL' in (values['Structure'], values['Behavior']) and values['Release'] == 'PENDING'),
            'observed gate failure requires Release FAIL')
    return {'mode': mode, 'syntax': 'PASS', 'status_claims': values,
            'limitation': 'Status claims are parsed, not verified.'}

def main():
    if len(sys.argv) != 2:
        print('usage: python3 tools/validate_output.py RESPONSE.txt', file=sys.stderr)
        return 2
    try:
        result = validate(Path(sys.argv[1]).read_bytes().decode('utf-8'))
    except (OSError, UnicodeError, FormatError) as error:
        print(json.dumps({'syntax': 'FAIL', 'error': str(error)}))
        return 1
    print(json.dumps(result))
    return 0

if __name__ == '__main__':
    sys.exit(main())
