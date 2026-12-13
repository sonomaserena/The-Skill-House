#!/usr/bin/env python3
"""Structural and overfitting checks for the naming-room description repair."""
import hashlib, json, re, sys
from pathlib import Path
import yaml

out_dir = Path(sys.argv[1]).resolve()
src = (out_dir / "evidence/source-SKILL.md").read_text(encoding="utf-8")
new = (out_dir / "SKILL.md").read_text(encoding="utf-8")
plan = (out_dir / "test-plan.md").read_text(encoding="utf-8")
cands = json.loads((out_dir / "evidence/descriptions.json").read_text(encoding="utf-8"))

def split(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    return yaml.safe_load(m.group(1)), m.group(2)

fm_src, body_src = split(src)
fm_new, body_new = split(new)
report = {
    "frontmatter_parses": True,
    "name_unchanged": fm_new["name"] == fm_src["name"] == "the-naming-room",
    "description_nonblank": bool(fm_new["description"].strip()),
    "description_is_candidate_a": fm_new["description"] == cands["candidate_a"],
    "baseline_matches_source": fm_src["description"] == cands["baseline"],
    "frontmatter_keys": sorted(fm_new),
    "body_byte_identical": body_new == body_src,
    "lengths": {k: len(v) for k, v in cands.items()},
    "all_under_1024": all(len(v) < 1024 for v in cands.values()),
    "source_sha256": hashlib.sha256(src.encode()).hexdigest(),
    "revised_sha256": hashlib.sha256(new.encode()).hexdigest(),
    "frozen_plan_sha256": hashlib.sha256(plan.encode()).hexdigest(),
}

# Distinctive tokens in frozen prompts: capitalized words after the first word,
# numerals/decades, and the hand-picked role nouns that are specific to one prompt.
prompts = re.findall(r"^\| ([TSF]\d\d) \| [PN] \|[^|]*\| (.+?) \|$", plan, re.M)
role_nouns = {"grandmother", "sharecropper", "preacher", "midwife", "freedman", "twin",
              "twins", "mill", "creek", "congregation", "roommate", "dorm", "boarding"}
distinct = set()
for _, p in prompts:
    # Sentence-initial words are not distinctive; skip the first word of each sentence.
    words, initial = [], set()
    for sent in re.split(r"(?<=[.?!])\s+", p):
        ws = re.findall(r"[A-Za-z0-9']+", sent)
        if ws:
            initial.add(len(words))
        words.extend(ws)
    for i, w in enumerate(words):
        if (i not in initial and w[0].isupper() and w not in {"I", "I'm"}) or re.search(r"\d", w):
            distinct.add(w.lower())
        if w.lower() in role_nouns:
            distinct.add(w.lower())
report["frozen_prompt_count"] = len(prompts)
report["distinctive_token_count"] = len(distinct)
overlap = {}
for k, v in cands.items():
    toks = {t.lower() for t in re.findall(r"[A-Za-z0-9']+", v)}
    overlap[k] = sorted(toks & distinct)
report["description_overlap_with_distinctive_prompt_tokens"] = overlap
report["candidates_free_of_prompt_specific_tokens"] = not overlap["candidate_a"] and not overlap["candidate_b"]

checks = ["name_unchanged", "description_nonblank", "description_is_candidate_a",
          "baseline_matches_source", "body_byte_identical", "all_under_1024",
          "candidates_free_of_prompt_specific_tokens"]
report["passed"] = all(report[c] for c in checks) and len(prompts) == 36
print(json.dumps(report, indent=2))
sys.exit(0 if report["passed"] else 1)
