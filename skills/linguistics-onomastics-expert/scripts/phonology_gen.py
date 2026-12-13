"""Generate name candidates from a DECLARED written inventory and syllable shapes, with a recorded seed.
Real randomness replaces the model's habit of reaching for the most familiar names.
Usage: python3 -I phonology_gen.py spec.json
spec.json:
{"consonants": ["l", "r", "n", "m", "th", "s", "v"]   # spelling units; or {"l": 3, "th": 1} to weight them
 "vowels": ["a", "e", "i", "o", "ae"],
 "templates": ["CV", "CVC", "V"],                      # C/V slots per syllable; a run of Cs is an onset or coda
 "clusters": ["br", "st"],                             # optional: allowed multi-consonant onsets/codas (CC slots)
 "codas": ["n", "l", "s"],                             # optional: consonants allowed at syllable end (default: all)
 "final_codas": ["n", "th"],                           # optional: consonants allowed at the very end of a name
 "syllables": [2, 3],                                  # min and max syllables
 "banned": ["thth", "aea"],                            # optional: letter sequences never allowed (case-insensitive)
 "exclude": ["Elara"],                                 # optional: names already in use, never returned
 "count": 30, "seed": 41}                              # seed optional; the one used is always reported
Exit 0 = generated; 2 = bad spec or nothing could be generated.
Units are WRITTEN forms. Syllable breaks in the output show how a name was built, not how it is pronounced.
"""
import json, random, re, sys, unicodedata


def units(x, field):
    if isinstance(x, dict):
        items = [(k, float(v)) for k, v in x.items() if isinstance(k, str) and k and float(v) > 0]
    elif isinstance(x, list):
        items = [(k, 1.0) for k in x if isinstance(k, str) and k]
    else:
        items = []
    if not items:
        raise ValueError(f"'{field}' must be a non-empty list or a weight map")
    return [k for k, _ in items], [w for _, w in items]


def draw(rng, pool):
    return rng.choices(pool[0], weights=pool[1])[0]


def build_slot(rng, run, where, spec):
    if run == 1:
        if where == "coda" and spec["codas"]:
            return draw(rng, spec["codas"])
        return draw(rng, spec["consonants"])
    if spec["clusters"]:
        return draw(rng, spec["clusters"])
    return "".join(draw(rng, spec["consonants"]) for _ in range(run))


def syllable(rng, template, spec, is_last):
    m = re.fullmatch(r"(C*)(V)(C*)", template)
    if not m:
        raise ValueError(f"template {template!r} must look like C*VC* (for example CV, CVC, V, CCVC)")
    onset = build_slot(rng, len(m.group(1)), "onset", spec) if m.group(1) else ""
    coda = ""
    if m.group(3):
        if is_last and spec["final_codas"] and len(m.group(3)) == 1:
            coda = draw(rng, spec["final_codas"])
        else:
            coda = build_slot(rng, len(m.group(3)), "coda", spec)
    return onset + draw(rng, spec["vowels"]) + coda


def generate(raw):
    spec = {"consonants": units(raw.get("consonants"), "consonants"),
            "vowels": units(raw.get("vowels"), "vowels"),
            "codas": units(raw["codas"], "codas") if raw.get("codas") else None,
            "final_codas": units(raw["final_codas"], "final_codas") if raw.get("final_codas") else None,
            "clusters": units(raw["clusters"], "clusters") if raw.get("clusters") else None}
    templates = raw.get("templates") or ["CV", "CVC"]
    lo, hi = (raw.get("syllables") or [2, 3])[:2] if isinstance(raw.get("syllables"), list) else (2, 3)
    if not (isinstance(lo, int) and isinstance(hi, int) and 1 <= lo <= hi <= 8):
        raise ValueError("'syllables' must be [min, max] with 1 <= min <= max <= 8")
    count = int(raw.get("count", 20))
    seed = raw.get("seed")
    if seed is None:
        seed = random.SystemRandom().randrange(1, 10**9)
    rng = random.Random(seed)
    banned = [unicodedata.normalize("NFC", b).casefold() for b in raw.get("banned") or [] if isinstance(b, str) and b]
    seen = {unicodedata.normalize("NFC", e).casefold() for e in raw.get("exclude") or [] if isinstance(e, str)}
    out, rejected, tries = [], 0, 0
    while len(out) < count and tries < count * 200:
        tries += 1
        n = rng.randint(lo, hi)
        parts = [syllable(rng, rng.choice(templates), spec, i == n - 1) for i in range(n)]
        word = unicodedata.normalize("NFC", "".join(parts))
        key = word.casefold()
        if key in seen or any(b in key for b in banned):
            rejected += 1
            continue
        seen.add(key)
        out.append({"name": word[:1].upper() + word[1:], "built_as": "·".join(parts)})
    if not out:
        raise ValueError("no candidate survived the bans and exclusions; loosen the spec")
    short = (f"Only {len(out)} distinct names exist or survived: the declared space is small or the bans are tight. "
             "Widen the inventory, templates or syllable range rather than lowering the bar." if len(out) < count else None)
    return {"seed": seed, "requested": count, "returned": len(out), "rejected_by_bans_or_duplicates": rejected,
            "shortfall": short,
            "status": "test strings: proposals only, not canon, until she accepts them",
            "scope": "obeys the declared written inventory, templates and bans only. Not checked: pronunciation, "
                     "stress, meaning in any real language, resemblance to existing names. Run name_audit.py and "
                     "cast_check.py next, then curate by ear.",
            "candidates": out}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(generate(json.load(f)), ensure_ascii=False, indent=1))
        sys.exit(0)
    except Exception as e:
        print(f"INPUT_ERROR: {e}", file=sys.stderr)
        sys.exit(2)
