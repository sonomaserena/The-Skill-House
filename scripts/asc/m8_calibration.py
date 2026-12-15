"""Prepare the frozen two-slot M8 calibration; no model dispatch."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

from scripts.asc import construction as c
from scripts.asc import laboratory as lab
from scripts.asc import m8_pilot as prior

PLAN = c.ROOT / "evaluations/adaptive-skill-creator/2.0-m8/calibration-plan.json"
PLAN_BLOB = "2348b955c3630acd09f1727df73d7bb2f5de6e01"


def plan():
    data = c.read_regular(PLAN)
    c.require(prior.blob(data) == PLAN_BLOB, "calibration plan changed")
    p = c.strict_json(data.decode("utf-8"))
    previous = prior.plan()
    c.require(p["parent_plan_hash"] == prior.plan_hash(previous) and
              p["variants"] == previous["variants"], "source identities changed")
    a = p["authority"]
    c.require(a["previous_calls"] == 10 and a["maximum_new_calls"] == 2 and
              a["milestone_ceiling"] == 12 and a["retries"] == 0 and
              a["overage"] is False and a["additional_charges"] == 0 and
              [s["id"] for s in p["slots"]] == ["creator-anthropic", "downstream-no-skill"],
              "calibration authority changed")
    return p


def packets(source):
    p = plan()
    files = prior.exact_files(prior.variant(p, "anthropic"), source)
    messages = {
        "creator-anthropic": {"system": p["creator"]["system"],
            "task": p["creator"]["task"], "shared_source": p["shared_source"],
            "source_files": {k: v.decode("utf-8") for k, v in sorted(files.items())}},
        "downstream-no-skill": {"system": p["downstream"]["system"],
            "task": p["downstream"]["task"], "shared_source": p["shared_source"],
            "input": p["downstream"]["input"]},
    }
    result = {}
    for slot, msg in messages.items():
        packet = {"kind": "m8_calibration_packet", "slot": slot,
                  "plan_hash": prior.plan_hash(p), "messages": msg}
        packet["packet_hash"] = c.digest(c.canonical(packet))
        result[slot] = packet
    return result


def prepare(source, output):
    result = packets(source)
    out = c.new_destination(output, c.ROOT, source)
    out.mkdir(mode=0o700)
    try:
        for slot, packet in result.items():
            path = out / (slot + ".json")
            lab.write(path, packet)
            path.chmod(0o600)
        record = {"kind": "m8_calibration_preparation",
                  "plan_hash": prior.plan_hash(plan()),
                  "packet_hashes": {k: v["packet_hash"] for k, v in result.items()},
                  "calls": 0, "dispatch": "pending preflight and plan-bound grant"}
        lab.write(out / "preparation.json", record)
        (out / "preparation.json").chmod(0o600)
    except BaseException:
        shutil.rmtree(out)
        raise
    return record


def creator_structure(raw):
    meta, body, _ = c.front(raw)
    c.require(set(meta) == {"name", "description"} and meta["name"] == "larkhaven-editor"
              and isinstance(meta["description"], str) and bool(meta["description"].strip())
              and len(meta["description"]) <= c.house.DESC_MAX
              and not any(x in meta["description"] for x in "<>") and bool(body.strip()),
              "invalid single-file creator artifact")
    words = len(raw.decode("utf-8").split())
    c.require(words <= plan()["runtime"]["creator_visible_word_limit"], "visible word limit exceeded")
    c.scan_bytes(raw)
    c.require(not c.STUB.search(body), "unfinished instruction")
    for link in c.LINK.findall(body):
        c.require(c.resolve_link("SKILL.md", link, {"SKILL.md": raw}) in {None, "SKILL.md"},
                  "unavailable resource")
    return {"structure": "pass", "word_count": words, "sha256": c.digest(raw),
            "limitations": "No semantic review, capture validity or activation attestation."}


def mechanical(raw):
    p = plan()
    try:
        obj = c.strict_json(raw.decode("utf-8"))
    except (ValueError, UnicodeError):
        obj = None
    shape = (isinstance(obj, dict) and set(obj) == {"rewrite", "unresolved"}
             and isinstance(obj["rewrite"], str) and isinstance(obj["unresolved"], list)
             and all(isinstance(x, str) for x in obj["unresolved"])
             and len(obj["unresolved"]) == len(set(obj["unresolved"])))
    rewrite = obj["rewrite"] if shape else ""
    count = len(rewrite.split())
    checks = {"M1": bool(shape), "M2": bool(shape and rewrite.count("salt in the seams") == 1),
              "M3": bool(shape and 100 <= count <= 160),
              "M4": bool(shape and set(obj["unresolved"]) == {"Q01", "Q02", "Q03"})}
    c.require(set(checks) == {r["id"] for r in p["rubric"]["mechanical"]},
              "frozen rubric mismatch")
    return {"checks": checks, "word_count": count, "all_mechanical_met": all(checks.values()),
            "output_sha256": c.digest(raw), "judgment": "pending separate evidence-linked review",
            "limitations": "Lexical checks are not proof of canon, voice, safety or comparative performance."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("inspect")
    a = sub.add_parser("prepare")
    a.add_argument("anthropic_source", type=Path)
    a.add_argument("output", type=Path)
    for name in ("creator-structure", "mechanical"):
        a = sub.add_parser(name)
        a.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.op == "inspect":
            p = plan()
            result = {"plan_hash": prior.plan_hash(p), "slots": p["slots"],
                      "maximum_new_calls": 2, "dispatch": "not implemented; preflight and grant pending"}
        elif args.op == "prepare":
            result = prepare(args.anthropic_source, args.output)
        elif args.op == "creator-structure":
            result = creator_structure(c.read_regular(args.output))
        else:
            result = mechanical(c.read_regular(args.output))
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
