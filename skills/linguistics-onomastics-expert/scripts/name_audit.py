"""Audit candidate names against WRITTEN hard constraints only.
Usage: python3 -I name_audit.py rules.json
rules.json: {"rules": [{"type": "prefix|suffix|contains|excludes|allowed_characters|min_length|max_length",
                        "value": "El" or 5, "priority": "hard|soft", "ignore_case": false}],
             "candidates": ["Elora", "Eliana"]}
Exit 0 = every hard rule passes; 1 = a hard rule fails; 2 = a hard rule could not be checked (or bad input).
Length counts characters after NFC normalization, not syllables or sounds.
"""
import json, sys, unicodedata

TEXT = {"prefix", "suffix", "contains", "excludes", "allowed_characters"}
NUM = {"min_length", "max_length"}

def check(name, rule):
    kind, value = rule.get("type"), rule.get("value")
    if kind in NUM and isinstance(value, int) and not isinstance(value, bool):
        n = len(name)
        return n >= value if kind == "min_length" else n <= value
    if kind in TEXT and isinstance(value, str) and value:
        v = unicodedata.normalize("NFC", value)
        a, b = (name.casefold(), v.casefold()) if rule.get("ignore_case") else (name, v)
        return {"prefix": a.startswith(b), "suffix": a.endswith(b), "contains": b in a,
                "excludes": b not in a, "allowed_characters": all(c in b for c in a)}[kind]
    return None  # syllables, sounds, origin, taste, malformed rules: not checkable here

def audit(data):
    rules, cands = data.get("rules"), data.get("candidates")
    if not isinstance(rules, list) or not isinstance(cands, list) or not cands:
        raise ValueError("need a 'rules' list and a non-empty 'candidates' list")
    bad = unknown = False
    report = []
    for c in cands:
        name = c.get("name") if isinstance(c, dict) else c
        if not isinstance(name, str) or not name:
            raise ValueError("each candidate must be a non-empty string")
        name = unicodedata.normalize("NFC", name)
        rows = []
        for r in rules:
            if not isinstance(r, dict) or r.get("priority", "hard") != "hard":
                continue
            ok = check(name, r)
            rows.append({"type": r.get("type"), "value": r.get("value"),
                         "result": "not_checkable" if ok is None else "pass" if ok else "fail"})
            unknown |= ok is None
            bad |= ok is False
        report.append({"name": name, "checks": rows,
                       "verdict": "fail" if any(x["result"] == "fail" for x in rows)
                       else "incomplete" if any(x["result"] == "not_checkable" for x in rows) else "pass"})
    overall = "fail" if bad else "incomplete" if unknown else "pass"
    return {"scope": "written-form rules only; pronunciation, syllables, origin, culture and taste need separate analysis",
            "overall": overall, "candidates": report}, (1 if bad else 2 if unknown else 0)

if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            result, code = audit(json.load(f))
        print(json.dumps(result, ensure_ascii=False, indent=1))
        sys.exit(code)
    except Exception as e:
        print(f"INPUT_ERROR: {e}", file=sys.stderr)
        sys.exit(2)
