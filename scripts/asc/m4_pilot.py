"""ASC M4 pilot runner: source-to-reference pilot and in-session reverse-engineering trials.

Reads the resource library as data at its checked-out revision and writes new records only.
The Steward's claims and decisions come from a committed request file; this runner verifies
and records them. No model calls, network access, subprocesses or library writes.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from scripts.asc import construction as core
from scripts.asc import knowledge as k

require = k.require


def out_dir(path):
    p = core.new_destination(path, core.ROOT / "scripts")
    p.mkdir()
    return p


def save(folder, name, value):
    k.write_once(folder / name, value if isinstance(value, bytes) else (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode())


def pilot(library, request_path, output, hashes_path):
    req = k.load(request_path)
    require(req.get("kind") == "m4_pilot_request", "not a pilot request")
    lib = k.Library(library)
    require(lib.revision() == req["library_revision"], "library is not at the requested revision")
    hashes = k.load(hashes_path)
    register = {r["id"]: r for r in k.load(core.ROOT / req["register"])["records"]}
    out = out_dir(output)

    route = lib.route(req["query"], hashes)
    sources, licenses, scans = {}, {}, {}
    for sid in req["sources"]:
        rec = register[sid]
        src = lib.source(sid, rec["primary"]["path"], rec["primary"]["git_blob_sha"])
        require(src["status"] == "present", "%s is %s" % (sid, src["status"]))
        lic = lib.license(rec["primary"]["path"])
        lic["register_license_blob"] = rec["license"]["git_blob_sha"]
        lic["matches_register_blob"] = lic["git_blob_sha"] == rec["license"]["git_blob_sha"]
        sources[sid], licenses[sid] = src, lic
        scans[sid] = k.scan(lib.text(rec["primary"]["path"]))
    routed = {sp["locator"] for r in route["routes"] for sp in r["starting_points"]}
    coverage = {sid: "route starting point" if s["source_ref"]["locator"] in routed else "register pin only"
                for sid, s in sources.items()}
    claims = {}
    for c in req["claims"]:
        claims[c["id"]] = k.claim(lib, sources[c["source"]], c["id"], c["lines"][0], c["lines"][1], c["quote"],
                                  c["interpretation"], scans[c["source"]])
    baseline = k.Baseline([core.ROOT / p for p in req["baseline"]])
    decisions = []
    for d in req["decisions"]:
        c = claims[d["claim"]]
        sid = c["source"]
        decisions.append(k.decide(
            c, sources[sid], licenses[sid], baseline, claims, novelty=d["novelty"], leverage=d["leverage"],
            compatibility=d["compatibility"], rationale=d["rationale"], target=d["target"], risk=d["risk"], cost=d["cost"],
            verification=d["verification"], disposition=d["disposition"], dependency=d.get("dependency", "none"),
            provenance=req["provenance_notes"].get(sid, ""), duplicate_of=d.get("duplicate_of"), distinction=d.get("distinction")))
    ref = req["reference"]
    md, manifest = k.build_reference(ref["title"], ref["purpose"], [tuple(s) for s in ref["sections"]], decisions, claims,
                                     sources, licenses)
    verification = k.verify_reference(lib, md, manifest)
    require(verification["status"] == "verified", "reference trace verification failed")
    freshness = lib.freshness()

    records = {"route.json": route, "sources.json": {"sources": sources, "licenses": licenses, "coverage": coverage,
                                                     "not_inspected": req["not_inspected"], "freshness": freshness},
               "scans.json": scans, "claims.json": claims,
               "decisions.json": [{x: v for x, v in d.items() if x != "adoption_record"} for d in decisions],
               "adoption-records.json": [d["adoption_record"] for d in decisions],
               "reference-manifest.json": manifest, "verification.json": verification}
    for name, value in records.items():
        save(out, name, value)
    save(out, "reference.md", md.encode())
    texts = {"query": req["query"], "reference.md": md}
    texts.update({name: json.dumps(value, ensure_ascii=False) for name, value in records.items()})
    hits = {name: k.boundary(t, hashes) for name, t in texts.items()}
    boundary = {"private_phrases_checked": len(hashes), "hashes": hashes, "checked": sorted(texts),
                "hits": {n: h for n, h in hits.items() if h}, "status": "clean" if not any(hits.values()) else "breach",
                "note": req["private_boundary"]}
    save(out, "boundary.json", boundary)
    require(boundary["status"] == "clean", "private material reached a pilot output")
    tally = {}
    for d in decisions:
        tally[d["approval"]] = tally.get(d["approval"], 0) + 1
    summary = {"schema_version": 1, "kind": "m4_pilot_summary", "request_sha256": k.sha256(core.read_regular(request_path)),
               "library_revision": req["library_revision"], "index_freshness": freshness["status"], "sources": len(sources),
               "claims": len(claims), "approvals": tally,
               "rejected_redundant": sorted(d["claim"] for d in decisions if d["approval"] == "rejected" and d["novelty"] == "redundant"),
               "rejected_incompatible": sorted(d["claim"] for d in decisions if d["approval"] == "rejected" and d["compatibility"] == "incompatible"),
               "rejected_low_leverage": sorted(d["claim"] for d in decisions if d["approval"] == "rejected" and d["leverage"] == "low"),
               "hostile_findings": sum(1 for f in scans.values() for x in f if x["severity"] == "hostile"),
               "directive_findings": sum(1 for f in scans.values() for x in f if x["severity"] == "directive"),
               "reference_sha256": manifest["sha256"], "reference_traces": verification["traces"],
               "trace_verification": verification["status"], "boundary": boundary["status"], "model_calls": 0}
    save(out, "summary.json", summary)
    return summary


def technical_freeze(fixtures, output):
    f = k.load(fixtures)["technical"]
    method, h = k.recover(f["traces"], f["owner_protected"])  # the unseen section is not passed
    out = out_dir(output)
    save(out, "method.json", {"fixtures_sha256": k.sha256(core.read_regular(fixtures)), "method_hash": h, "method": method})
    return {"method_hash": h, "provisional": method["provisional"]}


def technical_check(fixtures, method_path, output):
    f = k.load(fixtures)["technical"]
    frozen = k.load(method_path)
    results = [k.check_unseen(frozen["method"], frozen["method_hash"], {"id": u["id"], "steps": u["steps"]}) for u in f["unseen"]]
    expected = {u["id"]: u["expected"] for u in f["unseen"]}
    classes = {c: sorted(frozen["method"]["classes"][c]) == sorted(v) for c, v in f["expected_classes"].items()}
    value = {"method_hash": frozen["method_hash"], "results": results,
             "unseen_match": {r["trace"]: r["result"] == expected[r["trace"]] for r in results}, "class_match": classes}
    value["passed"] = all(value["unseen_match"].values()) and all(classes.values())
    save(out_dir(output), "technical-check.json", value)
    return value


def creative_freeze(fixtures, spec_path, output):
    f = k.load(fixtures)["creative"]
    spec = k.load(spec_path)
    contract = k.fidelity_contract(spec["id"], f["samples"], spec["intended_effect"], spec["register"], spec["claims"],
                                   spec["checks"], spec["uncertainties"])
    save(out_dir(output), "contract.json", contract)
    return {"contract_hash": contract["contract_hash"]}


def creative_check(contract_path, output_text, control_text, output):
    contract = k.load(contract_path)
    trial = k.check_fidelity(contract, core.read_regular(output_text).decode("utf-8"))
    control = k.check_fidelity(contract, core.read_regular(control_text).decode("utf-8"))
    grounds = {v["type"] for v in control["violations"]}
    value = {"contract_hash": contract["contract_hash"], "trial": trial, "control": control,
             "control_fails_on_all_three": grounds >= {"missing protected meaning", "counterexample present", "canon contradiction"},
             "mechanical_pass": trial["verdict"] == "review_required" and not trial["violations"]}
    save(out_dir(output), "creative-check.json", value)
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    p = sub.add_parser("pilot"); p.add_argument("library", type=Path); p.add_argument("request", type=Path)
    p.add_argument("output", type=Path); p.add_argument("private_hashes", type=Path)
    p = sub.add_parser("technical-freeze"); p.add_argument("fixtures", type=Path); p.add_argument("output", type=Path)
    p = sub.add_parser("technical-check"); p.add_argument("fixtures", type=Path); p.add_argument("method", type=Path); p.add_argument("output", type=Path)
    p = sub.add_parser("creative-freeze"); p.add_argument("fixtures", type=Path); p.add_argument("spec", type=Path); p.add_argument("output", type=Path)
    p = sub.add_parser("creative-check"); p.add_argument("contract", type=Path); p.add_argument("text", type=Path)
    p.add_argument("control", type=Path); p.add_argument("output", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.op == "pilot":
            value = pilot(a.library, a.request, a.output, a.private_hashes)
        elif a.op == "technical-freeze":
            value = technical_freeze(a.fixtures, a.output)
        elif a.op == "technical-check":
            value = technical_check(a.fixtures, a.method, a.output)
        elif a.op == "creative-freeze":
            value = creative_freeze(a.fixtures, a.spec, a.output)
        else:
            value = creative_check(a.contract, a.text, a.control, a.output)
    except (k.Rejected, OSError, ValueError, KeyError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(value, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
