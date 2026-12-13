#!/usr/bin/env python3
"""Check evaluation-record integrity, never model quality or authenticity."""
import hashlib
import json
from pathlib import Path
import sys

LEVELS = {"structure", "execution", "routing_proxy", "host_activation"}
STATUSES = {"passed", "failed", "pending", "blocked"}
SPLITS = ("tuning", "selection", "final")

def nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def evidence_file(base, value):
    if not nonblank(value) or Path(value).is_absolute():
        raise ValueError("evidence paths must be nonblank relative paths")
    path = (base / value).resolve()
    if not path.is_relative_to(base) or not path.is_file():
        raise ValueError("evidence file missing or outside record directory")
    if path.stat().st_size == 0:
        raise ValueError("evidence file is empty")
    return path

def count(value):
    return type(value) is int and value >= 0

def check_rate(ident, case):
    if "runs" not in case and "hits" not in case:
        return None
    runs, hits = case.get("runs"), case.get("hits")
    if not count(runs) or runs == 0 or not count(hits) or hits > runs:
        raise ValueError(f"{ident}: runs must be a positive integer and hits an integer from 0 to runs")
    return runs, hits

def validate(record, base):
    if not isinstance(record, dict) or type(record.get("schema_version")) is not int or record["schema_version"] != 1:
        raise ValueError("schema_version must be integer 1")
    if not nonblank(record.get("run")):
        raise ValueError("run must be nonblank")
    cases = record.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases must be a nonempty list")
    seen = set()
    counts = {status: 0 for status in sorted(STATUSES)}
    splits = {}
    final_seen = False
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("case must be an object")
        ident = case.get("id")
        if not nonblank(ident) or ident in seen:
            raise ValueError("case id must be unique and nonblank")
        seen.add(ident)
        if not isinstance(case.get("level"), str) or case["level"] not in LEVELS:
            raise ValueError(f"{ident}: invalid level")
        if not isinstance(case.get("status"), str) or case["status"] not in STATUSES:
            raise ValueError(f"{ident}: invalid status")
        if not all(nonblank(case.get(key)) for key in ("method", "observation")):
            raise ValueError(f"{ident}: method and observation required")
        if case["status"] in {"passed", "failed"}:
            evidence_file(base, case.get("input"))
            output = evidence_file(base, case.get("output"))
            if case.get("output_sha256") != hashlib.sha256(output.read_bytes()).hexdigest():
                raise ValueError(f"{ident}: output hash mismatch")
        rate = check_rate(ident, case)
        split = case.get("split")
        if split is not None:
            if split not in SPLITS:
                raise ValueError(f"{ident}: split must be tuning, selection or final")
            if split == "final":
                final_seen = True
            elif final_seen:
                raise ValueError(f"{ident}: {split} case listed after a final case; run the final set once, last")
            tally = splits.setdefault(split, {"cases": 0, "runs": 0, "hits": 0})
            tally["cases"] += 1
            if rate:
                tally["runs"] += rate[0]
                tally["hits"] += rate[1]
        counts[case["status"]] += 1
    return counts, splits

def main():
    if len(sys.argv) != 2:
        print("Usage: check_evidence.py RECORD.json", file=sys.stderr)
        return 1
    path = Path(sys.argv[1]).resolve()
    try:
        counts, splits = validate(json.loads(path.read_text(encoding="utf-8")), path.parent)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"record_valid": False, "error": str(exc)}))
        return 1
    result = {"record_valid": True, "counts": counts}
    if splits:
        result["splits"] = {name: splits[name] for name in SPLITS if name in splits}
    result["scope"] = "Record integrity only; judgments require review."
    print(json.dumps(result))
    return 0 if counts["passed"] == sum(counts.values()) else 2

if __name__ == "__main__":
    sys.exit(main())
