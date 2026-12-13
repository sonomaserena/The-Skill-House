#!/usr/bin/env python3
"""PFN offline evidence evaluator. No network, model calls, or repository writes."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from collections import Counter
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
STAGES = {"compiler", "downstream", "routing_proxy", "host_activation"}
KINDS = {"exact", "contains", "not_contains", "json_equal", "manual"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def strict_json(data):
    def pairs(items):
        obj = {}
        for key, val in items:
            require(key not in obj, "duplicate JSON key: " + key)
            obj[key] = val
        return obj
    def reject(value):
        raise ValueError("nonfinite JSON number: " + value)
    return json.loads(data, object_pairs_hook=pairs, parse_constant=reject)

def read_json(path):
    return strict_json(Path(path).read_text(encoding="utf-8"))

def nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def suite_load(path):
    raw = Path(path).read_bytes()
    suite = strict_json(raw)
    require(type(suite) is dict and suite.get("schema_version") == 1 and nonblank(suite.get("suite_id")), "invalid suite metadata")
    cases = suite.get("cases")
    require(isinstance(cases, list) and cases, "empty suite")
    seen = set()
    for c in cases:
        require(isinstance(c, dict) and nonblank(c.get("id")) and c["id"] not in seen, "duplicate or invalid case id")
        seen.add(c["id"])
        require(c.get("stage") in STAGES and nonblank(c.get("domain")) and nonblank(c.get("input")), "invalid case: " + c["id"])
        if c["stage"] == "downstream":
            require(nonblank(c.get("compiler_request")), "downstream compiler request missing")
        criteria = c.get("criteria")
        require(isinstance(criteria, list) and criteria, "missing criteria")
        ids = set()
        for k in criteria:
            require(isinstance(k, dict) and nonblank(k.get("id")) and k["id"] not in ids, "duplicate or invalid criterion id")
            ids.add(k["id"])
            require(k.get("kind") in KINDS and type(k.get("critical")) is bool, "invalid criterion kind/critical flag")
            if k["kind"] == "manual":
                require(nonblank(k.get("description")), "missing manual criterion description")
            elif k["kind"] == "json_equal":
                require("value" in k, "missing JSON target")
            else:
                require(nonblank(k.get("value")), "empty text criterion")
    return suite, sha(raw)

def artifact(base, record):
    rel = Path(record["path"])
    require(not rel.is_absolute() and ".." not in rel.parts, "artifact path escapes evidence directory")
    p = (base / rel).resolve()
    require(p.is_relative_to(base.resolve()) and p.is_file(), "missing/escaping artifact: " + str(rel))
    raw = p.read_bytes()
    require(sha(raw) == record["sha256"], "artifact SHA-256 mismatch: " + str(rel))
    text = raw.decode("utf-8")
    require(nonblank(text), "empty artifact: " + str(rel))
    return text

def json_same(a, b):
    # Python bool equals 1; strict type fidelity prevents false passes.
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(json_same(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(json_same(x, y) for x, y in zip(a, b))
    return a == b

def grade_check(k, output, manual):
    kind, kid = k["kind"], k["id"]
    if kind == "manual":
        m = manual.get(kid)
        if m is None:
            return "pending", "manual judgment absent"
        require(all(nonblank(m[x]) for x in ("reviewer", "rationale", "excerpt")), "blank manual evidence")
        require(m["excerpt"] in output, "manual evidence excerpt not in output")
        return m["result"], m["reviewer"] + ": " + m["rationale"]
    if kind == "exact":
        passed = output == k["value"]
    elif kind == "contains":
        passed = k["value"] in output
    elif kind == "not_contains":
        passed = k["value"] not in output
    else:
        try:
            passed = json_same(strict_json(output), k["value"])
        except (ValueError, TypeError):
            passed = False
    return ("pass" if passed else "fail"), kind + " check"

def grade(suite_path, run_path):
    suite, fingerprint = suite_load(suite_path)
    path = Path(run_path)
    run = read_json(path)
    schema = read_json(ROOT / "references/evaluation-run-schema.json")
    Draft202012Validator(schema).validate(run)
    require(all(nonblank(run[k]) for k in ("run_id", "candidate_revision")), "blank run identity")
    require(run["suite_sha256"] == fingerprint, "frozen suite SHA-256 mismatch")
    cases = {c["id"]: c for c in suite["cases"]}
    obs = {}
    for o in run["observations"]:
        cid = o["case_id"]
        require(cid in cases and cid not in obs, "unknown or duplicate case observation: " + cid)
        obs[cid] = o
    rows = []
    for cid, c in cases.items():
        o = obs.get(cid)
        row = {"id": cid, "stage": c["stage"], "domain": c["domain"], "critical_failures": [], "checks": []}
        if o is None or o["status"] != "observed":
            row.update(status=o["status"] if o else "pending", reason=o["reason"] if o else "no observation")
        else:
            require(c["stage"] != "host_activation" or run["method"] in {"host_observed", "fixture"}, "host activation requires observed host evidence")
            require(run["method"] != "static_review" or c["stage"] == "compiler", "static review cannot establish execution or routing")
            inp = artifact(path.parent, o["input"])
            require(inp == c["input"], "frozen input differs: " + cid)
            output = artifact(path.parent, o["output"])
            if c["stage"] == "downstream":
                require("compiled_prompt" in o and "compiler_request" in o, "downstream prompt or compiler request absent")
                artifact(path.parent, o["compiled_prompt"])
                require(artifact(path.parent, o["compiler_request"]) == c["compiler_request"], "frozen compiler request differs")
            else:
                require("compiled_prompt" not in o and "compiler_request" not in o, "unexpected downstream artifacts")
            manual = o.get("manual", {})
            require(set(manual) <= {k["id"] for k in c["criteria"] if k["kind"] == "manual"}, "unknown manual criterion")
            for k in c["criteria"]:
                result, reason = grade_check(k, output, manual)
                row["checks"].append({"id": k["id"], "result": result, "reason": reason, "critical": k["critical"]})
                if result == "fail" and k["critical"]:
                    row["critical_failures"].append(k["id"])
            statuses = {k["result"] for k in row["checks"]}
            row["status"] = "failed" if "fail" in statuses else "pending" if "pending" in statuses else "passed"
            row["output_sha256"] = o["output"]["sha256"]
        rows.append(row)
    totals = Counter(r["status"] for r in rows)
    return {"suite_id": suite["suite_id"], "suite_sha256": fingerprint, "run_id": run["run_id"], "candidate_revision": run["candidate_revision"], "method": run["method"], "conditions": run["conditions"], "total": len(rows), "counts": {s: totals[s] for s in ("passed", "failed", "pending", "blocked")}, "critical_failures": sum(len(r["critical_failures"]) for r in rows), "cases": rows, "all_suite_cases_pass": totals["passed"] == len(rows), "limitations": "Offline artifact checks and submitted judgments only; method labels are not independently authenticated. This suite alone does not validate a release."}

def compare(suite, baseline, candidate):
    a, b = grade(suite, baseline), grade(suite, candidate)
    require(a["run_id"] != b["run_id"], "distinct run IDs required")
    require(a["method"] == b["method"], "evidence methods differ")
    require(json_same(a["conditions"], b["conditions"]), "comparison conditions differ")
    require(not any(r["status"] in {"pending", "blocked"} for r in a["cases"] + b["cases"]), "missing or unresolved observations; no complete paired comparison")
    pairs = [{"id": x["id"], "stage": x["stage"], "baseline": x["status"], "candidate": y["status"]} for x, y in zip(a["cases"], b["cases"])]
    regressions = [p["id"] for p in pairs if p["baseline"] == "passed" and p["candidate"] == "failed"]
    improvements = [p["id"] for p in pairs if p["baseline"] == "failed" and p["candidate"] == "passed"]
    return {"suite_sha256": a["suite_sha256"], "method": a["method"], "baseline": a["candidate_revision"], "candidate": b["candidate_revision"], "pairs": pairs, "improvements": improvements, "regressions": regressions, "candidate_critical_failures": b["critical_failures"], "candidate_blocked_by_gate": bool(regressions or b["critical_failures"]), "limitations": "Paired recorded outcomes only; no automatic superiority or independence claim. Repeated attempts require separate run records and complete reporting."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("grade", "compare"):
        p = sub.add_parser(command)
        p.add_argument("--suite", required=True, type=Path)
        if command == "grade":
            p.add_argument("--run", required=True, type=Path)
        else:
            p.add_argument("--baseline", required=True, type=Path)
            p.add_argument("--candidate", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = grade(args.suite, args.run) if args.command == "grade" else compare(args.suite, args.baseline, args.candidate)
    except Exception as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if (report["all_suite_cases_pass"] if args.command == "grade" else not report["candidate_blocked_by_gate"]) else 2

if __name__ == "__main__":
    sys.exit(main())
