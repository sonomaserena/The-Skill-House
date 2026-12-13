#!/usr/bin/env python3
"""Lists words a SKILL.md description shares with each routing prompt.
A memorized description would share a prompt's specific words (places, eras, roles, proper names).
This is a lexical bookkeeping check, not a routing test."""
import json, re, sys
from pathlib import Path

STOP = set("""a an and are as at be before by can do does for from had has have her his how i i'm in is it its me my
need needs of on or our some that the their them there they this to was we what when whatever which who whose why will
with would you your than then even also give find any into let us them""".split())

def desc(path):
    m = re.search(r'^description: (".*")$', Path(path).read_text(encoding="utf-8"), re.M)
    return json.loads(m.group(1))

def words(text):
    return {w for w in re.findall(r"[a-záéíóúñ0-9']+", text.lower()) if w not in STOP and len(w) > 2}

d = words(desc(sys.argv[1]))
distinctive_hits = 0
for case_file in sys.argv[2:]:
    data = json.loads(Path(case_file).read_text(encoding="utf-8"))
    print(f"== {Path(case_file).name} ({data['set']})")
    for c in data["cases"]:
        p = c["prompt"]
        shared = sorted(words(p) & d)
        # distinctive = capitalized mid-sentence words or anything with a digit
        # run 2 fix: treat consecutive capitalized words as one phrase ("New Orleans"), matched as a phrase
        caps = {m.lower() for m in re.findall(r"(?<!^)(?<![.?!] )\b[A-Z][a-zé]+(?: [A-Z][a-zé]+)*", p)}
        digits = {w for w in words(p) if any(ch.isdigit() for ch in w)}
        dtext = " " + " ".join(re.findall(r"[a-záéíóúñ0-9']+", desc(sys.argv[1]).lower())) + " "
        hit = sorted(t for t in caps | digits if f" {t} " in dtext)
        distinctive_hits += len(hit)
        print(f"{c['id']}: shared={shared} distinctive_shared={hit}")
print(f"TOTAL distinctive words shared with prompts: {distinctive_hits}")
sys.exit(0 if distinctive_hits == 0 else 1)
