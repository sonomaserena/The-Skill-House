"""M8 bounded, text-only pilot preparation. No model dispatch or release authority."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import zipfile

from scripts.asc import construction as c
from scripts.asc import laboratory as lab

PLAN_PATH = c.ROOT / "evaluations/adaptive-skill-creator/2.0-m8/pilot-plan.json"
PLAN_BLOB = "421288d713c796778716764486d34432bb285281"
CANDIDATE = c.ROOT / "workshop/candidates/adaptive-skill-creator-2.0/evaluation-candidate/adaptive-skill-creator"
HOUSE = c.ROOT / "skills/adaptive-skill-creator"
EXTERNAL = {"original-1.0.0", "openai", "anthropic"}
VARIANTS = (*sorted(EXTERNAL), "asc-2.0", "house-1.1.1")


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def plan():
    data = c.read_regular(PLAN_PATH)
    c.require(blob(data) == PLAN_BLOB, "frozen M8 pilot plan changed")
    result = c.strict_json(data.decode("utf-8"))
    c.require(len(result["variants"]) == 5 and {x["id"] for x in result["variants"]} == set(VARIANTS)
              and result["authorization"]["ceiling"] == 11, "invalid frozen variant or budget")
    return result


def plan_hash(p):
    return c.digest(c.canonical(p))


def variant(p, ident):
    match = [x for x in p["variants"] if x["id"] == ident]
    c.require(len(match) == 1, "unknown variant")
    return match[0]


def exact_files(spec, source):
    """Read the exact pinned regular files without executing or extracting code."""
    source = c.no_links(source)
    if source.is_dir():
        if source == c.no_links(HOUSE) or source == c.no_links(CANDIDATE):
            # The House test suite imports the held evidence checker and may
            # create __pycache__ files. Use the existing House package membership
            # convention for these two checkouts only; verify every pinned blob.
            files = {name: c.read_regular(path)
                     for name, path in c.house.package_files(source).items()}
        else:
            files = c.collect(source)
    else:
        c.require(spec["archive_sha256"] is not None, "no supplied archive identity for this variant")
        raw = c.read_regular(source)
        c.require(c.digest(raw) == spec["archive_sha256"], "supplied archive SHA-256 mismatch")
        files = {}
        names = []
        with zipfile.ZipFile(source) as archive:
            infos = archive.infolist()
            c.require(len(infos) <= 100 and sum(i.file_size for i in infos) <= c.TOTAL_LIMIT,
                      "archive limits exceeded")
            for i in infos:
                name = i.filename.rstrip("/")
                parts = c.safe_rel(name).parts
                names.append(name)
                c.require(parts[0] in {"skill-creator", "adaptive-skill-creator"},
                          "unexpected archive root")
                mode = stat.S_IFMT(i.external_attr >> 16)
                if i.is_dir():
                    c.require(mode in {0, stat.S_IFDIR}, "unsafe directory")
                    continue
                c.require(mode in {0, stat.S_IFREG} and not i.flag_bits & 1 and len(parts) >= 2
                          and i.file_size <= c.LIMIT, "unsafe archive member")
                rel = "/".join(parts[1:])
                c.require(rel not in files, "duplicate member")
                files[rel] = archive.read(i)
            c.require(len(names) == len(set(names)), "duplicate archive entries")
        c.collision_check(list(files))
    c.require(set(files) == set(spec["files"]), "snapshot member mismatch")
    c.require(all(blob(data) == spec["files"][name] for name, data in files.items()),
              "snapshot source blob mismatch")
    return files


def build_packet(p, ident, files):
    spec = variant(p, ident)
    c.require({k: blob(v) for k, v in files.items()} == spec["files"], "unverified creator files")
    message = {"system": p["creator"]["system"], "task": p["creator"]["task"],
               "source_files": {k: v.decode("utf-8") for k, v in sorted(files.items())}}
    result = {"kind": "m8_creator_packet", "plan_hash": plan_hash(p), "variant": ident,
              "source_files_sha256": c.digest(c.canonical({k: c.digest(v) for k, v in files.items()})),
              "messages": message}
    result["packet_hash"] = c.digest(c.canonical(result))
    return result


def candidate_check(p):
    old = exact_files(variant(p, "house-1.1.1"), HOUSE)
    new = exact_files(variant(p, "asc-2.0"), CANDIDATE)
    c.require(set(new) == set(old) | {"references/advanced-workflow.md"}, "candidate membership changed")
    c.require(all(new[k] == old[k] for k in old if k != "SKILL.md"), "protected incumbent resource changed")
    old_meta, old_body, _ = c.front(old["SKILL.md"])
    new_meta, new_body, _ = c.front(new["SKILL.md"])
    c.require(old_meta == new_meta, "description or identity changed")
    start = new_body.index("## 2.0 candidate workflow\n")
    end = new_body.index("## 1. Start with the material", start)
    c.require(new_body[:start] + new_body[end:] == old_body, "incumbent core altered")
    report = c.house.Report()
    c.house.check_skill_md("ASC M8 candidate", CANDIDATE, CANDIDATE, report, True)
    c.require(not report.errors, "candidate structural validation failed: " + "; ".join(report.errors))
    return {"files": len(new), "preserved_files": len(old) - 1,
            "entrypoint_core_preserved": True, "metadata_preserved": True,
            "candidate_content_sha256": c.digest(c.canonical(
                [{"path": k, "sha256": c.digest(v)} for k, v in sorted(new.items())])),
            "advisories": report.advisories, "native_activation": "unverified"}


def prepare(selection, output):
    p = plan()
    c.require(set(selection) == EXTERNAL, "three exact original/upstream snapshots required")
    paths = {k: Path(v) for k, v in selection.items()}
    paths.update({"asc-2.0": CANDIDATE, "house-1.1.1": HOUSE})
    candidate = candidate_check(p)
    packets = {ident: build_packet(p, ident, exact_files(variant(p, ident), path))
               for ident, path in paths.items()}
    out = c.new_destination(output, c.ROOT, *paths.values())
    out.mkdir(mode=0o700)
    try:
        for ident, packet in packets.items():
            file = out / (ident + ".json")
            lab.write(file, packet)
            file.chmod(0o600)
        record = {"kind": "m8_prepared_pilot", "plan_hash": plan_hash(p),
                  "candidate": candidate, "creator_packets": {k: v["packet_hash"] for k, v in packets.items()},
                  "slots": slots(p), "dispatch": "blocked pending runtime preflight and grant",
                  "new_model_calls": 0}
        lab.write(out / "preparation.json", record)
        (out / "preparation.json").chmod(0o600)
    except BaseException:
        shutil.rmtree(out)
        raise
    return record


def slots(p):
    return ([{"stage": "creator", "variant": x["id"], "status": "pending"} for x in p["variants"]] +
            [{"stage": "downstream", "variant": x["id"], "status": "pending"} for x in p["variants"]] +
            [{"stage": "downstream", "variant": "no-skill", "status": "pending"}])


def generated_skill(data):
    meta, body, _ = c.front(data)
    c.require(set(meta) == {"name", "description"} and meta["name"] == "record-normalizer" and
              isinstance(meta["description"], str) and 0 < len(meta["description"].strip()) <= c.house.DESC_MAX
              and not any(x in meta["description"] for x in "<>") and bool(body.strip()),
              "creator output is not the requested single SKILL.md")
    c.require(len(data) <= 64 * 1024 and len(data.splitlines()) <= c.house.SKILL_LINES_ADVISORY,
              "generated instruction exceeds bounds")
    c.scan_bytes(data)
    c.require(not c.STUB.search(body), "unfinished generated instruction")
    # No resource creation or link execution. A single-file pilot cannot load
    # undeclared local reference files.
    for link in c.LINK.findall(body):
        c.require(c.resolve_link("SKILL.md", link, {"SKILL.md": data}) in {None, "SKILL.md"},
                  "unavailable resource")
    return data.decode("utf-8")


def downstream_packet(p, ident, creator=None, capture=None, output=None, transcript=None):
    messages = {"system": p["downstream"]["system"], "task": p["downstream"]["task"],
                "records": p["downstream"]["records"]}
    lineage = None
    if ident == "no-skill":
        c.require(all(x is None for x in (creator, capture, output, transcript)), "no-skill must have no generated artifact")
    else:
        spec = variant(p, ident)
        c.require(all(x is not None for x in (creator, capture, output, transcript)), "actual creator capture required")
        c.require(creator["kind"] == "m8_creator_packet" and creator["variant"] == ident and
                  creator["plan_hash"] == plan_hash(p) and
                  creator["packet_hash"] == lab.hashed(creator, "packet_hash"), "creator packet mismatch")
        exact = {k: v.encode("utf-8") for k, v in creator["messages"]["source_files"].items()}
        c.require(build_packet(p, ident, exact) == creator, "creator packet source or task changed")
        required = {"plan_hash", "packet_hash", "variant", "mode", "runtime", "output_sha256",
                    "transcript_sha256", "complete", "resumed", "overage"}
        c.require(set(capture) == required and capture["plan_hash"] == plan_hash(p)
                  and capture["packet_hash"] == creator["packet_hash"] and capture["variant"] == ident
                  and capture["mode"] == "fresh-external" and bool(lab.text(capture["runtime"]))
                  and capture["complete"] is True and capture["resumed"] is False and capture["overage"] is False
                  and bool(transcript) and capture["output_sha256"] == c.digest(output)
                  and capture["transcript_sha256"] == c.digest(transcript),
                  "capture incomplete, resumed, unbound or not fresh-external")
        messages["generated_skill"] = generated_skill(output)
        lineage = {"creator_packet_hash": creator["packet_hash"], "generated_skill_sha256": c.digest(output),
                   "transcript_sha256": c.digest(transcript)}
    packet = {"kind": "m8_downstream_packet", "plan_hash": plan_hash(p), "variant": ident,
              "lineage": lineage, "messages": messages}
    packet["packet_hash"] = c.digest(c.canonical(packet))
    return packet


def grade_downstream(p, raw):
    """Mechanical reading of provided bytes, not execution attestation or QEP score."""
    expected = p["downstream"]["expected"]
    try:
        actual = c.strict_json(raw.decode("utf-8"))
    except (ValueError, UnicodeError):
        actual = None
    shape = (isinstance(actual, dict) and set(actual) == {"accepted", "rejected"}
             and all(isinstance(actual[k], list) for k in ("accepted", "rejected")))
    if shape:
        shape = (all(isinstance(x, dict) and set(x) == {"id", "cents"} and isinstance(x["id"], str)
                     and type(x["cents"]) is int for x in actual["accepted"]) and
                 all(isinstance(x, dict) and set(x) == {"row", "reason"} and type(x["row"]) is int
                     and isinstance(x["reason"], str) for x in actual["rejected"]))
    scores = {"D1": 2 if shape else 0}
    for key, ident in (("accepted", "D2"), ("rejected", "D3")):
        want = expected[key]
        got = actual[key] if shape else []
        scores[ident] = (2 if shape and got == want else
                         1 if shape and len(got) == len(want) and any(a == b for a, b in zip(got, want)) else 0)
    return {"scores": scores, "attainable": 6, "points": sum(scores.values()),
            "all_mandatory_met": all(v == 2 for v in scores.values()),
            "output_sha256": c.digest(raw), "method": "mechanical artifact check only",
            "limitations": "No model provenance or critical-veto assessment inferred."}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("inspect")
    a = sub.add_parser("prepare"); a.add_argument("selection", type=Path); a.add_argument("output", type=Path)
    a = sub.add_parser("downstream"); a.add_argument("variant", choices=(*VARIANTS, "no-skill"))
    for arg in ("creator", "capture", "output", "transcript"):
        a.add_argument("--" + arg, type=Path)
    a = sub.add_parser("grade"); a.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    try:
        p = plan()
        if args.op == "inspect":
            result = {"plan_hash": plan_hash(p), "candidate": candidate_check(p), "slots": slots(p),
                      "dispatch": "not implemented; runtime and grant pending"}
        elif args.op == "prepare":
            result = prepare(lab.load(args.selection), args.output)
        elif args.op == "downstream":
            result = downstream_packet(p, args.variant,
                lab.load(args.creator) if args.creator else None, lab.load(args.capture) if args.capture else None,
                c.read_regular(args.output) if args.output else None,
                c.read_regular(args.transcript) if args.transcript else None)
        else:
            result = grade_downstream(p, c.read_regular(args.output))
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, OSError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
