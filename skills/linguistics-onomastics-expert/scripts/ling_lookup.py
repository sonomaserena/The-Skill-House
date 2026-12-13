"""PHOIBLE inventories + WALS syllable/stress features, read from CLDF on GitHub.
Usage: python3 -I ling_lookup.py phoible|wals "<language name, ISO 639-3, or Glottocode>" [limit]
"""
import csv, io, json, sys, urllib.request
from collections import defaultdict
from datetime import datetime, timezone

RAW = "https://raw.githubusercontent.com/cldf-datasets/{repo}/master/cldf/{name}"

def table(repo, name):
    with urllib.request.urlopen(RAW.format(repo=repo, name=name), timeout=90) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode("utf-8"))))

def exact(row, q):
    return q in {row.get(k, "").casefold() for k in ("Name", "ISO639P3code", "Glottocode")}

def pick(rows, q):
    """Exact name/ISO/Glottocode matches win; substring name matches only as fallback."""
    q = q.casefold().strip()
    if not q:
        return {}
    hits = [r for r in rows if exact(r, q)] or [r for r in rows if q in r.get("Name", "").casefold()]
    return {r["ID"]: r for r in hits}

def keys(s):
    return [k for k in (s or "").split(";") if k]

def phoible(q, limit):
    langs = pick(table("phoible", "languages.csv"), q)
    if not langs:
        return {"query": q, "inventories": [], "note": "No PHOIBLE language matched. This is a coverage gap, not evidence about the language."}
    invs = {r["ID"]: r for r in table("phoible", "inventories.csv")}
    params = {r["ID"]: r for r in table("phoible", "parameters.csv")}
    grouped = defaultdict(list)
    for v in table("phoible", "values.csv"):
        if v["Language_ID"] in langs:
            p = params.get(v["Parameter_ID"], {})
            grouped[(v["Language_ID"], v["Inventory_ID"])].append({
                "segment": p.get("Name", v["Parameter_ID"]),
                "class": p.get("SegmentClass", ""),
                "allophones": v.get("Allophones") or None,
                "marginal": (v.get("Marginal") or "").lower() in {"true", "1"}})
    out = []
    for (lid, iid), segs in sorted(grouped.items()):
        inv, lang = invs.get(iid, {}), langs[lid]
        out.append({"language": lang["Name"], "glottocode": lang.get("Glottocode"),
                    "iso639_3": lang.get("ISO639P3code"), "inventory_id": iid,
                    "inventory_source": inv.get("Inventory_source_ID"),
                    "bibliography_keys": keys(inv.get("Source")), "url": inv.get("URL"),
                    "segment_count": len(segs), "segments": segs})
    return {"query": q, "inventory_count": len(out), "truncated": len(out) > limit,
            "inventories": out[:limit],
            "limitation": "Each inventory is one source's description of one doculect. Membership does not establish which clusters are legal, where stress falls, or how any name is pronounced."}

def wals(q, limit):
    langs = pick(table("wals", "languages.csv"), q)
    if not langs:
        return {"query": q, "results": [], "note": "No WALS language matched. This is a coverage gap, not evidence about the language."}
    codes = {r["ID"]: r for r in table("wals", "codes.csv")}
    want = {"12A": "Syllable Structure", "14A": "Fixed Stress Locations",
            "15A": "Weight-Sensitive Stress", "16A": "Weight Factors in Weight-Sensitive Stress Systems"}
    found = defaultdict(dict)
    for v in table("wals", "values.csv"):
        if v["Language_ID"] in langs and v["Parameter_ID"] in want:
            found[v["Language_ID"]][v["Parameter_ID"]] = {
                "feature": want[v["Parameter_ID"]],
                "value": codes.get(v.get("Code_ID", ""), {}).get("Name", v.get("Value")),
                "source_keys": keys(v.get("Source")),
                "chapter_url": "https://wals.info/chapter/" + v["Parameter_ID"][:-1]}
    out = [{"language": langs[l]["Name"], "glottocode": langs[l].get("Glottocode"),
            "iso639_3": langs[l].get("ISO639P3code"), "family": langs[l].get("Family"),
            "features": found.get(l, {}),
            "missing_features": [k for k in want if k not in found.get(l, {})]}
           for l in sorted(langs)]
    return {"query": q, "language_count": len(out), "truncated": len(out) > limit,
            "results": out[:limit],
            "limitation": "WALS reports sampled typological values, not a full grammar. A missing value is a gap, not a negative. No feature assigns stress to an individual name."}

if __name__ == "__main__":
    which, q = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    try:
        res = (phoible if which == "phoible" else wals)(q, limit)
    except Exception as e:
        res = {"query": q, "error": f"{type(e).__name__}: {e}",
               "note": "Retrieval failed. Report this as unavailable evidence. Never fill in data."}
    res["provenance"] = {"repository": f"https://github.com/cldf-datasets/{which}", "git_ref": "master",
                         "retrieved_at_utc": datetime.now(timezone.utc).isoformat()}
    print(json.dumps(res, ensure_ascii=False, indent=1))
