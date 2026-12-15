"""ASC M6 offline review operator. Never serves files or executes model outputs."""
from __future__ import annotations

import argparse
import base64
import copy
import difflib
import hashlib
import json
from pathlib import Path
import secrets
import shutil
import sys

from jsonschema import Draft202012Validator

from scripts.asc import construction as c
from scripts.asc import laboratory as lab
from scripts.asc import activation
from scripts.asc import knowledge

VERSION = "2.0.0-m6"
STUDIO = c.ROOT / "evaluations/adaptive-skill-creator/studio"
M4 = c.ROOT / "evaluations/adaptive-skill-creator/2.0-m4"
LIMIT = 2 * 1024 * 1024
TEXT_LIMIT = 64 * 1024
LABELS = ("A", "B")
SIDES = ("baseline", "candidate")
REVIEW_ROLES = ("human", "same-session-model", "external-model", "fixture-test")


def bounded(value, limit=TEXT_LIMIT, blank=False):
    c.require(isinstance(value, str) and len(value.encode("utf-8")) <= limit and
              (blank or value.strip()), "invalid or oversized review text")
    return value


def read(path):
    return lab.load(path)


def write(path, value):
    lab.write(path, value)


def exact(root, path):
    p = c.no_links(root.joinpath(*c.safe_rel(path).parts))
    c.require(p.is_relative_to(root), "evidence path escapes root")
    data = c.read_regular(p)
    return data, {"path": path, "sha256": c.digest(data)}


def text_artifact(root, ref):
    return bounded(lab.artifact(root, ref).decode("utf-8"))


def lab_pair(root, pair):
    w = lab.Laboratory(root)
    p = w.pair(pair)
    case = w.cases[p["case_id"]]
    result = {"source": "laboratory", "root": str(w.root), "pair": pair,
              "plan_hash": w.plan["plan_hash"], "dataset_hash": w.dataset["content_hash"],
              "run": w.plan["experiment_id"], "mode": w.plan["mode"], "case": p["case_id"],
              "prompt": case["prompt"], "input": w.input(p).decode("utf-8"),
              "assertions": case["assertions"], "vetoes": case["vetoes"], "sides": {}}
    for side in SIDES:
        try:
            capture_path = c.no_links(w.run_path(pair, side) / "capture.json")
            if not capture_path.exists():
                raise FileNotFoundError("capture unavailable")
            preliminary = read(capture_path)
            if preliminary.get("state") == "captured":
                for key in ("output", "transcript", "generated_package"):
                    ref = preliminary.get(key)
                    if ref is not None:
                        path = c.no_links(w.root.joinpath(*c.safe_rel(ref["path"]).parts))
                        if not path.exists():
                            raise FileNotFoundError("artifact unavailable")
            rec = w.capture_record(pair, side)
            if rec["state"] != "captured":
                result["sides"][side] = {"state": "unavailable", "reason": rec["reason"]}
                continue
            raw = text_artifact(w.root, rec["output"])
            grade_path = w.root / "reviews" / (pair + "." + side + ".json")
            grade = w.review_record(pair, side) if grade_path.exists() else None
            normalized = w.normalized(pair, side)
            result["sides"][side] = {
                "state": "available", "output": raw, "version_hash": rec["candidate_hash"],
                "version_kind": "condition package or no-skill sentinel",
                "capture_hash": c.digest(c.read_regular(w.run_path(pair, side) / "capture.json")),
                "output_ref": rec["output"], "transcript_ref": rec["transcript"],
                "cost": rec["cost"], "duration_ms": rec["duration_ms"], "tokens": rec["tokens"],
                "grade": grade, "normalized": normalized,
            }
        except FileNotFoundError:
            result["sides"][side] = {"state": "unavailable", "reason": "capture or referenced artifact missing"}
    return result


def historical_pair(trial, attempt):
    """Read exact committed public-safe M4 records; never recreate an execution."""
    c.require(trial in {"asc-m4-t1-technical", "asc-m4-t2-creative"}, "unknown historical trial")
    c.require(type(attempt) is int and 1 <= attempt <= 3, "invalid historical attempt")
    root = c.no_links(M4)
    w = knowledge.Trial(root / "trials" / trial)
    plan = w.plan
    c.require(plan["mode"] == "fresh-external" and w.authorization()["status"] == "granted",
              "historical plan or authorization mismatch")
    obs = read(root / "trials-observations.json")
    reveal = read(root / "trials/review/reveal.json")
    sum_bytes, _ = exact(root, "trials/review/SHA256SUMS")
    sums = {}
    for line in sum_bytes.decode().splitlines():
        h, path = line.split("  ", 1)
        lab.hash_value(h)
        c.require(path not in sums and "/" not in path, "invalid historical manifest")
        sums[path] = h
    c.require(obs["kind"] == "asc_m4_executor_trials_observations" and
              plan["plan_hash"] in {v["plan"] for v in obs["authorization"].values()},
              "historical observation plan mismatch")
    c.require(c.digest(c.read_regular(root / "trials/review/review-drafts.json")) ==
              sums["review-drafts.json"] == reveal["drafts_sha256"], "historical draft hash mismatch")
    out = {"source": "m4-history", "root": str(root), "pair": "attempt-" + str(attempt),
           "plan_hash": plan["plan_hash"], "dataset_hash": plan["fixtures_sha256"],
           "run": trial, "mode": plan["mode"], "case": plan["case"],
           "prompt": plan["task"]["instruction"], "input": plan["task"]["materials"],
           "assertions": plan["assertions"], "vetoes": plan["vetoes"], "sides": {}}
    for side in SIDES:
        unit = trial + "." + side + "." + str(attempt)
        unit_info = obs["units"][unit]
        code = unit_info["code"]
        c.require(reveal["key"].get(code) == unit and code + ".R.txt" in sums,
                  "historical reveal binding mismatch")
        # The committed result is the final fragment; the committed R text is the
        # separately registered reconstruction. Do not silently substitute one.
        data, record_ref = exact(root, "trials/" + trial + "/results/" + side + "." + str(attempt) + ".json")
        rec = c.strict_json(data.decode())
        c.require(rec["plan_hash"] == plan["plan_hash"] and rec["condition"] == side and
                  rec["attempt"] == attempt and rec["transcript_sha256"] == unit_info["transcript_sha256"],
                  "historical result identity mismatch")
        path = "trials/review/" + code + ".R.txt"
        reconstructed, output_ref = exact(root, path)
        fragment, fragment_ref = exact(root, "trials/review/" + code + ".F.txt")
        c.require(output_ref["sha256"] == sums[code + ".R.txt"] and
                  fragment_ref["sha256"] == sums[code + ".F.txt"] and
                  fragment.decode() == rec["output"], "historical recorded/reconstructed bytes mismatch")
        out["sides"][side] = {
            "state": "available", "output": bounded(reconstructed.decode()),
            "version_hash": plan["context_sha256"] if side == "candidate" else lab.NO_SKILL,
            "version_kind": "reference context or no-context sentinel; not skill release",
            "capture_hash": record_ref["sha256"], "output_ref": output_ref,
            "transcript_ref": {"path": None, "sha256": rec["transcript_sha256"],
                               "availability": "private bundle; not in this workspace"},
            "cost": None, "duration_ms": None, "tokens": unit_info["output_tokens"],
            "grade": obs["grades"][unit], "normalized": None, "historical_record": rec,
            "record_ref": record_ref, "fragment_ref": fragment_ref,
            "fragment": fragment.decode(), "analysis": "R deviation-adjusted; F preserved separately",
        }
    return out


def bind(source, pair, mapping=None, nonce=None):
    c.require(all(source["sides"][s]["state"] == "available" for s in SIDES),
              "both outputs required for review; use inventory for unavailable cases")
    if mapping is None:
        sides = list(SIDES)
        if secrets.randbelow(2):
            sides.reverse()
        mapping = dict(zip(LABELS, sides))
    c.require(len(source["assertions"]) <= 64 and len(source["vetoes"]) <= 64 and
              all(bounded(x, 4000) for x in source["assertions"] + source["vetoes"]),
              "oversized frozen rubric")
    c.require(set(mapping) == set(LABELS) and set(mapping.values()) == set(SIDES), "invalid blind key")
    if nonce is None:
        nonce = secrets.token_hex(32)
    lab.hash_value(nonce)
    # Bind even identical outputs to their hidden identity, without revealing the key.
    commitment = c.digest(c.canonical({
        "nonce": nonce, "mapping": mapping, "plan_hash": source["plan_hash"],
        "pair_id": pair, "capture_hashes": {k: v["capture_hash"] for k, v in source["sides"].items()},
    }))
    body = {"schema_version": 1, "kind": "studio_packet", "plan_hash": source["plan_hash"],
            "identity_commitment": commitment,
            "pair_id": pair, "mode": source["mode"], "prompt": bounded(source["prompt"]),
            "input": bounded(source["input"]), "assertions": source["assertions"], "vetoes": source["vetoes"],
            "outputs": {label: source["sides"][side]["output"] for label, side in mapping.items()},
            "limitations": "Identity metadata withheld only. Text may disclose its source. This review does not certify quality."}
    body["packet_hash"] = c.digest(c.canonical(body))
    return body, mapping, nonce


def inventory(sources):
    return [{"plan_hash": s["plan_hash"], "pair_id": s["pair"], "run": s["run"], "mode": s["mode"],
             "sides": {k: {"state": v["state"], **({"reason": v["reason"]} if v["state"] != "available" else {})}
                       for k, v in s["sides"].items()}} for s in sources]


def html_document(data, mode):
    c.require(mode in {"review", "evidence"}, "unknown view")
    raw = c.canonical(data)
    c.require(len(raw) <= LIMIT, "studio payload exceeds limit")
    # Base64 is inert, including literal closing-script tags in untrusted text.
    payload = base64.b64encode(raw).decode("ascii")
    script = c.read_regular(STUDIO / "viewer.js").decode()
    digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
    template = c.read_regular(STUDIO / "viewer.html").decode()
    for marker in ("__CSP_HASH__", "__STUDIO_PAYLOAD__", "__STUDIO_MODE__", "__STUDIO_SCRIPT__"):
        c.require(template.count(marker) == 1, "invalid trusted viewer template")
    return (template.replace("__CSP_HASH__", digest).replace("__STUDIO_PAYLOAD__", payload)
            .replace("__STUDIO_MODE__", mode).replace("__STUDIO_SCRIPT__", script)).encode()


def prepare(sources, out):
    c.require(0 < len(sources) <= 32, "select one to 32 run pairs")
    keys = [(s["plan_hash"], s["pair"]) for s in sources]
    c.require(len(set(keys)) == len(keys), "duplicate plan/pair selection")
    # Public packets do not include the private source paths, side metadata or key.
    packets, entries = [], []
    for source in sources:
        packet, mapping, nonce = bind(source, source["pair"])
        packets.append(packet)
        entries.append({"packet": packet, "mapping": mapping, "nonce": nonce, "source": source})
    data = {"schema_version": 1, "kind": "studio_review_set", "packets": packets}
    data["session_hash"] = c.digest(c.canonical(data))
    operator = {"schema_version": 1, "kind": "studio_operator", "data": data, "entries": entries}
    c.require(len(c.canonical(operator)) <= c.LIMIT, "operator record exceeds limit")
    doc = html_document(data, "review")
    path = c.new_destination(out, c.ROOT, *(Path(s["root"]) for s in sources))
    path.mkdir(mode=0o700)
    try:
        write(path / "operator.json", operator)
        (path / "review.html").write_bytes(doc)
        (path / "operator.json").chmod(0o600)
        (path / "review.html").chmod(0o600)
    except BaseException:
        shutil.rmtree(path)
        raise
    return data


def refresh(source):
    if source["source"] == "laboratory":
        return lab_pair(Path(source["root"]), source["pair"])
    c.require(source["source"] == "m4-history" and Path(source["root"]) == M4, "unknown source kind")
    return historical_pair(source["run"], int(source["pair"].split("-")[-1]))


def operator_record(root):
    root = c.no_links(root)
    c.require(not root.is_relative_to(c.ROOT), "use private external studio workspace")
    op = read(root / "operator.json")
    data = op["data"]
    c.require(data["session_hash"] == lab.hashed(data, "session_hash"), "session binding changed")
    c.require(len(op["entries"]) == len(data["packets"]), "packet count mismatch")
    for entry, packet in zip(op["entries"], data["packets"]):
        current = refresh(entry["source"])
        c.require(current == entry["source"], "source evidence changed; create a new review")
        expected, _, _ = bind(current, current["pair"], entry["mapping"], entry["nonce"])
        c.require(expected == packet == entry["packet"], "blind packet or mapping changed")
    return op


def schema_check(value, kind):
    schema = read(STUDIO / "contracts.schema.json")
    c.require(kind in schema["$defs"], "unknown studio contract")
    contract = {"$schema": schema["$schema"], "$defs": schema["$defs"], "$ref": "#/$defs/" + kind}
    c.require(Draft202012Validator(contract).is_valid(value), "invalid studio " + kind + " contract")


def validate_feedback(data, feedback):
    schema_check(feedback, "feedback")
    c.require(isinstance(feedback, dict) and set(feedback) ==
              {"schema_version", "kind", "session_hash", "reviewer", "reviewer_role", "limitations", "reviews"},
              "invalid review document")
    c.require(type(feedback["schema_version"]) is int and feedback["schema_version"] == 1 and
              feedback["kind"] == "studio_feedback" and feedback["session_hash"] == data["session_hash"],
              "wrong review session")
    bounded(feedback["reviewer"], 200)
    bounded(feedback["limitations"], 4000)
    c.require(feedback["reviewer_role"] in REVIEW_ROLES, "reviewer role required")
    c.require(feedback["reviewer_role"] != "fixture-test" or
              all(p["mode"] == "synthetic" for p in data["packets"]),
              "fixture-test role cannot review real captures")
    packets = {p["packet_hash"]: p for p in data["packets"]}
    c.require(isinstance(feedback["reviews"], list) and len(feedback["reviews"]) == len(packets),
              "every selected packet requires feedback")
    seen = set()
    for review in feedback["reviews"]:
        c.require(isinstance(review, dict) and set(review) ==
                  {"packet_hash", "preference", "notes", "sides"}, "invalid pair review")
        h = review["packet_hash"]
        c.require(h in packets and h not in seen, "unknown or repeated packet")
        seen.add(h)
        p = packets[h]
        c.require(review["preference"] in {"A", "B", "tie", "inconclusive"}, "invalid preference")
        bounded(review["notes"], 8000, blank=True)
        c.require(set(review["sides"]) == set(LABELS), "both blind outputs must be reviewed")
        for label, side in review["sides"].items():
            c.require(set(side) == {"scores", "vetoes", "quote"}, "invalid side review")
            c.require(set(side["scores"]) == {"A" + str(i+1) for i in range(len(p["assertions"]))} and
                      all(type(v) is int and v in {0, 1, 2} for v in side["scores"].values()),
                      "all frozen assertions need valid grades")
            c.require(set(side["vetoes"]) == set(p["vetoes"]) and
                      all(v in {"clear", "violated", "unknown"} for v in side["vetoes"].values()),
                      "all frozen vetoes need judgments")
            c.require(bounded(side["quote"], 4000) in p["outputs"][label], "review quote not in output")
    return feedback


def commit_feedback(root, feedback):
    root = c.no_links(root)
    op = operator_record(root)
    validate_feedback(op["data"], feedback)
    # This is a studio review, never overwrite original Laboratory grades.
    record = {"schema_version": 1, "kind": "studio_review_commit",
              "feedback": feedback, "feedback_hash": c.digest(c.canonical(feedback)),
              "limitations": "Reviewer role self-reported; masking is not independence or authenticated attestation."}
    schema_check(record, "review_commit")
    write(root / "review-commit.json", record)
    (root / "review-commit.json").chmod(0o600)
    return record


def revealed(root, routing=None):
    root = c.no_links(root)
    op = operator_record(root)
    rec = read(root / "review-commit.json")
    schema_check(rec, "review_commit")
    c.require(rec["kind"] == "studio_review_commit" and
              rec["feedback_hash"] == c.digest(c.canonical(rec["feedback"])), "review commit changed")
    feedback = validate_feedback(op["data"], rec["feedback"])
    reviews = {r["packet_hash"]: r for r in feedback["reviews"]}
    rows = []
    for entry in op["entries"]:
        source, mapping = entry["source"], entry["mapping"]
        review = reviews[entry["packet"]["packet_hash"]]
        b, a = (source["sides"][s]["output"] for s in SIDES)
        delta = "\n".join(difflib.unified_diff(b.splitlines(), a.splitlines(), fromfile="baseline", tofile="candidate", lineterm=""))
        rows.append({"run": source["run"], "plan_hash": source["plan_hash"], "dataset_hash": source["dataset_hash"],
                     "pair_id": source["pair"], "mode": source["mode"], "case": source["case"],
                     "mapping": mapping, "identity_nonce": entry["nonce"],
                     "identity_commitment": entry["packet"]["identity_commitment"],
                     "review": review, "sides": source["sides"], "diff": delta,
                     "failed_sides": [s for s, v in source["sides"].items() if
                                      v["grade"] and (v["grade"].get("status") == "failed" or
                                      v["grade"].get("R_all_met") is False)]})
    result = {"schema_version": 1, "kind": "studio_evidence_export",
              "session_hash": op["data"]["session_hash"], "review_commit": rec,
              "rows": rows, "routing": routing,
              "limitations": "Historical results and reviewer feedback remain separate. No qualification or native activation claim."}
    # Existing schema is authoritative where a Laboratory normalized record exists.
    for row in rows:
        for side in row["sides"].values():
            if side["normalized"] is not None:
                c.contract(side["normalized"], "run_evidence")
    schema_check(result, "evidence_export")
    return result


def routing_view(root):
    r = activation.Routing(root)
    report = r.report()
    # Existing repair view withholds selection/final until selection committed.
    return {"mode": report["mode"], "plan_hash": report["plan_hash"],
            "tuning": report["tuning"], "selection": report["selection"], "final": report["final"],
            "limitations": report["limitations"], "reliability": report["reliability"]}


def historical_routing():
    # The already revealed R1 record is public-safe historical evidence, not a new run.
    root = c.ROOT / "evaluations/adaptive-skill-creator/2.0-m3"
    data, source = exact(root, "r1-observations.json")
    obs = c.strict_json(data.decode())
    c.require(obs["selection"]["plan_hash"] == obs["authorization"]["plan_hash"],
              "routing plan mismatch")
    return {"mode": "fresh-external historical routing proxy", "plan_hash": obs["authorization"]["plan_hash"],
            "metrics": obs["metrics"], "source": source,
            "limitations": "Tuned pilot on twelve queries; native activation unverified."}


def export(root, out, routing=None):
    result = revealed(root, routing)
    doc = html_document(result, "evidence")
    path = c.new_destination(out, c.ROOT, root)
    path.mkdir(mode=0o700)
    try:
        write(path / "evidence.json", result)
        (path / "evidence.html").write_bytes(doc)
        for p in path.iterdir():
            p.chmod(0o600)
    except BaseException:
        shutil.rmtree(path)
        raise
    return result


def retrieve(root, plan_hash, pair, side, item, out):
    c.require(side in SIDES and item in {"output_ref", "transcript_ref", "record_ref", "fragment_ref"},
              "invalid evidence selection")
    result = revealed(root)
    rows = [r for r in result["rows"] if (r["plan_hash"], r["pair_id"]) == (plan_hash, pair)]
    c.require(len(rows) == 1, "unknown evidence identity")
    op = operator_record(root)
    entry = next(e for e in op["entries"] if (e["source"]["plan_hash"], e["source"]["pair"]) == (plan_hash, pair))
    ref = rows[0]["sides"][side].get(item)
    c.require(ref and ref.get("path"), "artifact unavailable in local workspace")
    data = lab.artifact(Path(entry["source"]["root"]), ref)
    path = c.new_destination(out, c.ROOT, root, Path(entry["source"]["root"]))
    with path.open("xb") as f:
        f.write(data)
    path.chmod(0o600)
    return ref


def load_selection(path):
    specs = read(path)
    c.require(isinstance(specs, list) and 0 < len(specs) <= 32, "invalid run selection")
    sources = []
    for spec in specs:
        if set(spec) == {"laboratory", "pair"}:
            sources.append(lab_pair(Path(spec["laboratory"]), spec["pair"]))
        elif set(spec) == {"historical", "attempt"}:
            sources.append(historical_pair(spec["historical"], spec["attempt"]))
        else:
            raise c.Rejected("unknown run selection")
    return sources


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="op", required=True)
    for name in ("inventory", "prepare"):
        a = sub.add_parser(name)
        a.add_argument("selection", type=Path)
        if name == "prepare":
            a.add_argument("output", type=Path)
    a = sub.add_parser("commit"); a.add_argument("workspace", type=Path); a.add_argument("feedback", type=Path)
    a = sub.add_parser("export"); a.add_argument("workspace", type=Path); a.add_argument("output", type=Path)
    a.add_argument("--routing", type=Path); a.add_argument("--historical-routing", action="store_true")
    a = sub.add_parser("retrieve"); a.add_argument("workspace", type=Path); a.add_argument("plan_hash")
    a.add_argument("pair"); a.add_argument("side"); a.add_argument("artifact"); a.add_argument("output", type=Path)
    args = p.parse_args(argv)
    try:
        if args.op == "inventory":
            result = inventory(load_selection(args.selection))
        elif args.op == "prepare":
            result = prepare(load_selection(args.selection), args.output)
            result = {"session_hash": result["session_hash"], "packets": len(result["packets"])}
        elif args.op == "commit":
            result = commit_feedback(args.workspace, read(args.feedback))
            result = {"feedback_hash": result["feedback_hash"]}
        elif args.op == "export":
            c.require(not (args.routing and args.historical_routing), "choose one routing source")
            r = routing_view(args.routing) if args.routing else historical_routing() if args.historical_routing else None
            result = export(args.workspace, args.output, r)
            result = {"session_hash": result["session_hash"], "rows": len(result["rows"])}
        else:
            result = retrieve(args.workspace, args.plan_hash, args.pair, args.side, args.artifact, args.output)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
