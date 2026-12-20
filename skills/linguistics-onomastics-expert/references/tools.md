# Tools and databases

How to run the four scripts in `scripts/` and the PHOIBLE and WALS lookups, and how to report what they return. Read this file before running any of them, and before reporting a PHOIBLE or WALS result fetched from the web.

**PHOIBLE and WALS lookups.** Use these when she asks about a specific language's sound inventory, syllable structure, or stress typology. When a shell with GitHub access is available, run `python3 -I <skill-dir>/scripts/ling_lookup.py phoible "Yoruba"` or `python3 -I <skill-dir>/scripts/ling_lookup.py wals fin`, where `<skill-dir>` is the skill's folder, the one holding SKILL.md. It accepts a language name, an ISO 639-3 code, or a Glottocode, and exact matches take priority. Each run reads the public CLDF tables fresh, which takes a few seconds.

How to report the results:

- Name the PHOIBLE inventory ID and its source (UPSID, SAPHON, and so on) every time. A language often has several inventories that disagree, so present them separately and never merge them. Yoruba, for example, returns three inventories with 29, 31, and 32 segments.
- Cite the WALS chapter URL and its source keys.
- A missing WALS value is a gap, not a "no."
- Neither database tells you which clusters are legal, where a particular name is stressed, where a name comes from, or whether it's authentic.
- If retrieval fails, say so plainly and never fill in data.
- Cite PHOIBLE as Moran & McCloy (eds.) 2019, *PHOIBLE 2.0*. Cite WALS as Dryer & Haspelmath (eds.) 2013, *WALS Online* (CC BY 4.0), and add the specific chapter's authors when citing one.

**Checking generated names against written rules.** Write the rules and candidates as JSON to a scratch folder and run `python3 -I <skill-dir>/scripts/name_audit.py rules.json`.

- Exit codes: 0 means every hard rule passes, 1 means one fails, and 2 means a hard rule couldn't be checked.
- Supported rule types: `prefix`, `suffix`, `contains`, `excludes`, `allowed_characters` (a string of permitted characters), `min_length`, and `max_length`.
- Matching is case-sensitive unless a rule sets `"ignore_case": true`. Use that for rules like "no x anywhere."
- Rules marked `"priority": "soft"` are skipped.
- A syllable or sound rule comes back as `not_checkable`. That is honest, and it never counts as a pass.
- Withhold any candidate that fails. Mention the withheld names only when that helps her.

```json
{"rules": [{"type": "prefix", "value": "El"}, {"type": "excludes", "value": "x", "ignore_case": true},
           {"type": "min_length", "value": 5}, {"type": "max_length", "value": 5}],
 "candidates": ["Elvra", "Elari", "Elumo"]}
```

**Checking a cast for names readers will confuse.** List the cast as JSON and run `python3 -I <skill-dir>/scripts/cast_check.py cast.json`.

- Entries can be plain strings ("Lore Lucchesi"), or objects with `name`, `use_name` (what the prose mostly calls them), `family` (people expected to share a surname) and `pronunciation`.
- Add a `candidates` list to check new names against the cast and each other, without re-flagging pairs already in the cast.
- It reports shared first letters, matching endings, near-spellings, one name inside another, shared surnames with no family link, and any letter or ending used by three or more names.
- These are observations, not failures. Siblings may be meant to echo, and that's for her to say. The exit code is 0 whenever it runs.
- It compares sound only by first sound, and only where pronunciations were given. Syllable count and stress need a pronunciation, so judge them by analysis and say so.

```json
{"cast": ["Lore Lucchesi", {"name": "Fiver Fontaine", "use_name": "Fiver", "family": "Fontaine"}],
 "candidates": ["Lyle Ashgrove"]}
```

**Generating raw forms from a declared sound system.** Write her declared inventory as JSON and run `python3 -I <skill-dir>/scripts/phonology_gen.py spec.json`.

- Required fields: `consonants` and `vowels`. Each is a list of written units such as "th" and "ae", or a weight map like `{"l": 3, "th": 1}`.
- Optional fields: `templates` (CV, CVC, V, CCVC and so on), `clusters` (allowed multi-consonant onsets and codas), `codas`, `final_codas`, `syllables` (a min and max), `banned` (letter sequences never allowed), `exclude` (names already in use), `count` and `seed`.
- The seed is always reported. Keep it with the canon record so the same pool can be regenerated.
- Output is labeled as test strings. Hand it to `name_audit.py` and `cast_check.py`, then curate by ear. A shortfall note means the declared space is too small. Widen it rather than lowering the bar.
- Only use it once she has declared an inventory, or asked for a proposed one. A proposed inventory is a proposal until she accepts it.

```json
{"consonants": {"l": 3, "r": 2, "n": 3, "m": 2, "th": 1, "s": 2, "v": 1},
 "vowels": ["a", "e", "i", "o", "ae"], "templates": ["CV", "CVC", "V"],
 "final_codas": ["n", "th"], "syllables": [2, 3], "banned": ["aeae", "thth"], "count": 30, "seed": 41}
```

When no shell is available, do the audit and collision checks by careful analysis, and say that the scripts weren't run.

When no shell is available for the PHOIBLE and WALS lookups, the phoible.org and wals.info pages can be read with web fetch. Apply the same reporting rules.
