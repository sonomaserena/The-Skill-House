"""Flag names in a cast that readers may confuse, judged on WRITTEN form (plus sound, only where pronunciations are given).
Usage: python3 -I cast_check.py cast.json
cast.json: {"cast": ["Lore Lucchesi", {"name": "Fiver Fontaine", "use_name": "Fiver", "family": "Fontaine",
                     "pronunciation": "ˈfaɪvɚ"}],
            "candidates": ["Lyle Ashgrove"]}            # optional: check new names against the cast and each other
Each entry is a string or an object with "name" and optional "use_name" (what the prose mostly calls them; default:
first word), "family" (people sharing a family label are expected to share a surname), and "pronunciation"
(IPA or a respelling; only used to compare first sounds).
Exit 0 = ran (findings are observations, not failures); 2 = bad input.
"""
import json, sys, unicodedata
from collections import defaultdict


def fold(s):
    """Casefold and strip diacritics: on the page, Renée and Renee are near-twins."""
    s = unicodedata.normalize("NFD", unicodedata.normalize("NFC", s).casefold())
    return "".join(c for c in s if not unicodedata.combining(c) and c.isalpha())


def distance(a, b):
    """Optimal string alignment distance (edits, with adjacent swaps counted as one)."""
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        d[i][0] = i
    for j in range(len(b) + 1):
        d[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = a[i - 1] != b[j - 1]
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + cost)
            if i > 1 and j > 1 and a[i - 1] == b[j - 2] and a[i - 2] == b[j - 1]:
                d[i][j] = min(d[i][j], d[i - 2][j - 2] + 1)
    return d[-1][-1]


def first_sound(p):
    p = (p or "").strip().strip("/[]").lstrip("ˈˌ'. ")
    return p[:1] or None


def entry(raw, origin):
    if isinstance(raw, str):
        raw = {"name": raw}
    if not isinstance(raw, dict) or not isinstance(raw.get("name"), str) or not raw["name"].strip():
        raise ValueError(f"each {origin} entry needs a non-empty name")
    words = raw["name"].split()
    return {"name": raw["name"].strip(), "origin": origin,
            "use": raw.get("use_name") or words[0],
            "surname": words[-1] if len(words) > 1 else None,
            "family": raw.get("family"), "pron": raw.get("pronunciation")}


def compare(a, b):
    notes = []
    ua, ub = fold(a["use"]), fold(b["use"])
    if ua and ua == ub:
        notes.append(f"same use-name on the page ({a['use']} / {b['use']})")
    elif ua and ub:
        if ua[0] == ub[0]:
            notes.append(f"same first letter in use-names ({a['use'][0]}-)"
                         + (", and the same first two letters" if ua[:2] == ub[:2] else ""))
        if len(ua) > 2 and len(ub) > 2 and ua[-2:] == ub[-2:]:
            notes.append(f"use-names end alike (-{ua[-2:]})")
        dist = distance(ua, ub)
        if dist <= (1 if min(len(ua), len(ub)) <= 4 else 2):
            notes.append(f"use-names are {dist} edit(s) apart on the page")
        if ua != ub and (ua in ub or ub in ua):
            notes.append("one use-name sits inside the other")
    sa, sb = fold(a["surname"] or ""), fold(b["surname"] or "")
    if sa and sb:
        same_family = a["family"] and a["family"] == b["family"]
        if sa == sb and not same_family:
            notes.append(f"shared surname {a['surname']} with no shared family label")
        elif sa != sb and distance(sa, sb) <= (1 if min(len(sa), len(sb)) <= 4 else 2):
            notes.append(f"surnames are near-spellings ({a['surname']} / {b['surname']})")
    fa, fb = first_sound(a["pron"]), first_sound(b["pron"])
    if fa and fb and fa == fb:
        notes.append(f"same first sound in the given pronunciations ({fa})")
    return notes


def run(data):
    if isinstance(data, list):
        data = {"cast": data}
    cast = [entry(x, "cast") for x in data.get("cast") or []]
    cands = [entry(x, "candidate") for x in data.get("candidates") or []]
    if len(cast) + len(cands) < 2:
        raise ValueError("need at least two names across 'cast' and 'candidates'")
    pairs = []
    pool = cast + cands
    for i, a in enumerate(pool):
        for b in pool[i + 1:]:
            if not cands or a["origin"] == "candidate" or b["origin"] == "candidate":
                notes = compare(a, b)
                if notes:
                    pairs.append({"names": [a["name"], b["name"]], "observations": notes})
    by_letter, by_end = defaultdict(list), defaultdict(list)
    for e in pool:
        u = fold(e["use"])
        if u:
            by_letter[u[0]].append(e["use"])
            if len(u) > 2:
                by_end[u[-2:]].append(e["use"])
    crowd = ([f"{len(v)} use-names start with {k.upper()}: {', '.join(v)}" for k, v in sorted(by_letter.items()) if len(v) >= 3]
             + [f"{len(v)} use-names end in -{k}: {', '.join(v)}" for k, v in sorted(by_end.items()) if len(v) >= 3])
    unpronounced = [e["name"] for e in pool if not e["pron"]]
    return {"scope": "written-form resemblance; sound is compared only by first sound, and only where pronunciations were given. "
                     "Syllable count and stress need a pronunciation and are not checked here.",
            "names_checked": len(pool), "pairs_flagged": pairs, "crowding": crowd,
            "no_pronunciation_given": unpronounced}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), ensure_ascii=False, indent=1))
        sys.exit(0)
    except Exception as e:
        print(f"INPUT_ERROR: {e}", file=sys.stderr)
        sys.exit(2)
