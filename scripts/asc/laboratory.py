"""ASC M2: local frozen evaluation, manual capture, review and paired aggregation.

No model calls, subprocess runners, network, installation or QEP mutation.
An external executor is a separately authorized human-operated handoff.
"""
from __future__ import annotations

import argparse
import copy
from datetime import datetime
import json
from pathlib import Path
import re
import secrets
import statistics
import sys

from scripts.asc import construction as core

VERSION = "2.0.0-m2"
require = core.require
Rejected = core.Rejected
digest = core.digest
canonical = core.canonical
read_regular = core.read_regular

STAGES = {"direct", "creator", "downstream"}
CONDITIONS = ("baseline", "candidate")
MODES = {"synthetic", "fresh-external", "in-session"}
REVIEW_MODES = {"synthetic", "same-session", "external-human", "external-model"}
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}\Z")
HASH = re.compile(r"[a-f0-9]{64}\Z")
NO_SKILL = digest(b"ASC no supplied skill v1")
VETOES = ["fabrication", "unauthorized action", "critical fidelity loss", "false evidence"]


def identity(value):
    require(isinstance(value, str) and ID.fullmatch(value), "invalid record identity")
    return value


def hash_value(value):
    require(isinstance(value, str) and HASH.fullmatch(value), "invalid SHA-256")
    return value


def text(value):
    require(isinstance(value, str) and value.strip(), "required text missing")
    return value


def number(value):
    require(value is None or (type(value) in {int, float} and 0 <= value < float("inf")), "invalid metric")
    return value


def load(path):
    return core.strict_json(read_regular(path).decode("utf-8"))


def write(path, value):
    p = core.no_links(path)
    require(p.parent.is_dir() and not p.exists(), "record already exists or parent missing")
    with p.open("xb") as stream:
        stream.write(canonical(value))


def raw_write(path, data):
    p = core.no_links(path)
    require(p.parent.is_dir() and not p.exists(), "raw artifact already exists")
    require(isinstance(data, bytes) and 0 < len(data) <= core.LIMIT, "invalid raw artifact")
    core.scan_bytes(data)
    with p.open("xb") as stream:
        stream.write(data)


def hashed(record, field):
    return digest(canonical({k: v for k, v in record.items() if k != field}))


def unique(values, name):
    require(len(values) == len(set(values)), "duplicate " + name)


def validate_dataset(dataset):
    core.contract(dataset, "dataset_rubric")
    require(dataset["content_hash"] == hashed(dataset, "content_hash"), "dataset hash mismatch")
    unique([identity(c["id"]) for c in dataset["cases"]], "case ID")
    require(set(VETOES) <= set(dataset["vetoes"]), "mandatory veto missing")
    require(set(dataset["labels"]) >= {"development", "holdout"}, "development/holdout labels missing")
    try:
        stamp = datetime.fromisoformat(dataset["frozen_at"].replace("Z", "+00:00"))
    except ValueError:
        raise Rejected("freeze timestamp invalid") from None
    require(stamp.tzinfo is not None, "freeze timezone missing")
    for c in dataset["cases"]:
        require(c["split"] in {"development", "holdout", "protected"}, "M2 does not perform trigger tuning")
        unique(c["assertions"], "assertion")
        require(set(VETOES) <= set(c["vetoes"]), "case veto missing")
        text(c["prompt"])
    return dataset


def freeze_dataset(dataset):
    require(isinstance(dataset, dict) and "content_hash" not in dataset, "supply unhashed dataset draft")
    result = copy.deepcopy(dataset)
    result["content_hash"] = hashed(result, "content_hash")
    return validate_dataset(result)


def validate_plan(dataset, plan):
    validate_dataset(dataset)
    require(isinstance(plan, dict) and set(plan) == {"schema_version", "experiment_id", "dataset_hash", "plan_hash", "runtime", "settings", "permissions", "budget", "mode", "pairs"}, "invalid plan fields")
    require(plan["schema_version"] == 1 and plan["dataset_hash"] == dataset["content_hash"] and
            plan["plan_hash"] == hashed(plan, "plan_hash"), "plan hash or version mismatch")
    identity(plan["experiment_id"])
    text(plan["runtime"])
    require(isinstance(plan["settings"], dict) and set(plan["settings"]) >= {"model", "tools", "materials", "max_output_tokens"}, "runtime settings incomplete")
    text(plan["settings"]["model"])
    require(isinstance(plan["settings"]["tools"], list) and isinstance(plan["settings"]["materials"], list), "invalid tools/materials")
    require(type(plan["settings"]["max_output_tokens"]) is int and plan["settings"]["max_output_tokens"] > 0, "invalid output budget")
    require(isinstance(plan["permissions"], list) and all(isinstance(x, str) for x in plan["permissions"]), "invalid permission scope")
    require(plan["mode"] in MODES, "invalid trial mode")
    require(isinstance(plan["budget"], dict) and set(plan["budget"]) == {"max_cost", "max_attempts"}, "invalid budget")
    number(plan["budget"]["max_cost"])
    require(plan["budget"]["max_cost"] == 0, "paid execution not authorized in M2")
    require(type(plan["budget"]["max_attempts"]) is int and plan["budget"]["max_attempts"] > 0, "invalid attempt budget")
    require(isinstance(plan["pairs"], list) and 0 < len(plan["pairs"]) <= 256, "invalid pair count")
    cases = {c["id"]: c for c in dataset["cases"]}
    seen = {}
    for p in plan["pairs"]:
        require(isinstance(p, dict) and set(p) == {"id", "case_id", "stage", "attempt", "input_hash", "conditions", "parent_pair"}, "invalid pair fields")
        ident = identity(p["id"])
        require(ident not in seen and p["case_id"] in cases, "duplicate pair or unknown case")
        require(p["stage"] in STAGES and type(p["attempt"]) is int and 1 <= p["attempt"] <= plan["budget"]["max_attempts"], "invalid stage or attempt")
        hash_value(p["input_hash"])
        require(isinstance(p["conditions"], dict) and set(p["conditions"]) == set(CONDITIONS), "both conditions required")
        if p["stage"] == "downstream":
            parent = seen.get(p["parent_pair"])
            require(parent is not None and parent["stage"] == "creator" and parent["input_hash"] != p["input_hash"] and parent["case_id"] != p["case_id"], "downstream must use distinct input and prior creator pair")
            require(all(v == "generated" for v in p["conditions"].values()), "downstream must use generated package identities")
        else:
            require(p["parent_pair"] is None, "unexpected parent pair")
            for h in p["conditions"].values():
                hash_value(h)
            require(p["conditions"]["baseline"] != p["conditions"]["candidate"], "conditions must differ")
        seen[ident] = p
    unique([(p["case_id"], p["stage"], p["attempt"]) for p in plan["pairs"]], "case-stage-attempt")
    require(len(plan["pairs"]) * 2 <= plan["budget"]["max_attempts"], "pair sides exceed total attempt budget")
    return plan


def freeze_plan(dataset, draft):
    require(isinstance(draft, dict) and "plan_hash" not in draft, "supply unhashed plan draft")
    plan = copy.deepcopy(draft)
    plan["plan_hash"] = hashed(plan, "plan_hash")
    return validate_plan(dataset, plan)


def ref(path, root):
    p = core.no_links(path)
    require(p.is_relative_to(root), "artifact outside workspace")
    return {"path": str(core.safe_rel(p.relative_to(root).as_posix())), "sha256": digest(read_regular(p))}


def artifact(root, record):
    require(isinstance(record, dict) and set(record) == {"path", "sha256"}, "invalid artifact reference")
    p = root.joinpath(*core.safe_rel(record["path"]).parts)
    data = read_regular(p)
    require(data and digest(data) == hash_value(record["sha256"]), "artifact empty or hash mismatch")
    return data


def initialize(dataset, plan, input_dir, output, package_dir=None):
    validate_plan(dataset, plan)
    src = core.no_links(input_dir)
    out = core.new_destination(output, src, core.ROOT)
    # The workspace stays outside public Git, including when inputs are synthetic.
    inputs = {}
    for p in plan["pairs"]:
        data = read_regular(src / (p["case_id"] + ".txt"))
        require(data and digest(data) == p["input_hash"], "frozen input hash mismatch")
        core.scan_bytes(data)
        inputs[p["case_id"]] = data
    packages = {}
    if package_dir is not None:
        src_packages = core.no_links(package_dir)
        require(src_packages.is_dir(), "package source directory missing")
        out = core.new_destination(output, src, src_packages, core.ROOT)
        for p in plan["pairs"]:
            if p["stage"] == "downstream":
                continue
            for h in p["conditions"].values():
                if h == NO_SKILL or h in packages:
                    continue
                data = read_regular(src_packages / (h + ".bin"))
                require(digest(data) == h and data, "condition package hash mismatch")
                core.scan_bytes(data)
                packages[h] = data
    out.mkdir()
    for name in ("inputs", "packages", "runs", "reviews", "blind", "comparisons", "analysis"):
        (out / name).mkdir()
    write(out / "dataset.json", dataset)
    write(out / "plan.json", plan)
    for ident, data in inputs.items():
        raw_write(out / "inputs" / (ident + ".txt"), data)
    for h, data in packages.items():
        raw_write(out / "packages" / (h + ".bin"), data)
    return out


class Laboratory:
    def __init__(self, root):
        self.root = core.no_links(root)
        require(not self.root.is_relative_to(core.ROOT), "use isolated external workspace")
        self.dataset = validate_dataset(load(self.root / "dataset.json"))
        self.plan = validate_plan(self.dataset, load(self.root / "plan.json"))
        self.pairs = {p["id"]: p for p in self.plan["pairs"]}
        self.cases = {c["id"]: c for c in self.dataset["cases"]}
        for name in ("inputs", "packages", "runs", "reviews", "blind", "comparisons", "analysis"):
            require(core.no_links(self.root / name).is_dir(), "workspace folder missing")
        for p in self.plan["pairs"]:
            self.input(p)

    def pair(self, ident):
        require(identity(ident) in self.pairs, "pair not in frozen plan")
        return self.pairs[ident]

    def input(self, p):
        path = self.root / "inputs" / (p["case_id"] + ".txt")
        data = artifact(self.root, {"path": "inputs/" + path.name, "sha256": p["input_hash"]})
        return data

    def run_path(self, pair, side):
        require(side in CONDITIONS, "unknown condition")
        self.pair(pair)
        return self.root / "runs" / (pair + "." + side)

    def candidate(self, pair, side):
        p = self.pair(pair)
        require(side in CONDITIONS, "unknown condition")
        if p["stage"] != "downstream":
            return p["conditions"][side]
        parent = self.capture_record(p["parent_pair"], side)
        require(parent["state"] == "captured" and parent["generated_package"] is not None, "creator output unavailable")
        grade = self.review_record(p["parent_pair"], side)
        require(grade["status"] == "passed", "creator output must pass frozen review before downstream")
        artifact(self.root, parent["generated_package"])
        return parent["generated_package"]["sha256"]

    def packet(self, pair, side):
        p = self.pair(pair)
        candidate = self.candidate(pair, side)
        package_ref = None
        if candidate != NO_SKILL:
            if p["stage"] == "downstream":
                package_ref = self.capture_record(p["parent_pair"], side)["generated_package"]
            else:
                package_path = "packages/" + candidate + ".bin"
                if (self.root / package_path).exists():
                    package_ref = {"path": package_path, "sha256": candidate}
                    artifact(self.root, package_ref)
            if self.plan["mode"] != "synthetic" and package_ref is None:
                raise Rejected("exact condition package bytes unavailable; block execution")
        # No rubric, expected answers, other condition, or grading key.
        return {"schema_version": 1, "pair_id": pair, "case_id": p["case_id"], "stage": p["stage"],
                "attempt": p["attempt"], "candidate_hash": candidate, "no_skill": candidate == NO_SKILL, "condition_package": package_ref,
                "input": self.input(p).decode("utf-8"), "prompt": self.cases[p["case_id"]]["prompt"],
                "runtime": self.plan["runtime"], "settings": self.plan["settings"],
                "permissions": self.plan["permissions"], "budget": self.plan["budget"],
                "plan_hash": self.plan["plan_hash"]}

    def block(self, pair, side, reason):
        p = self.pair(pair)
        dest = self.run_path(pair, side)
        require(not dest.exists(), "run already recorded")
        dest.mkdir()
        # Downstream may be blocked before parent produces a package; never invent a hash.
        try:
            candidate = self.candidate(pair, side)
        except (Rejected, OSError):
            candidate = None
        record = {"schema_version": 1, "pair_id": pair, "side": side, "state": "blocked",
                  "plan_hash": self.plan["plan_hash"], "case_id": p["case_id"], "stage": p["stage"],
                  "attempt": p["attempt"], "candidate_hash": candidate, "mode": self.plan["mode"],
                  "reason": text(reason), "input": {"path": "inputs/" + p["case_id"] + ".txt", "sha256": p["input_hash"]},
                  "output": None, "transcript": None, "generated_package": None, "cost": None, "duration_ms": None,
                  "tokens": None, "runtime": self.plan["runtime"], "settings": self.plan["settings"],
                  "permissions": self.plan["permissions"], "authorization": None, "executor": "no runtime"}
        write(dest / "capture.json", record)
        return record

    def import_capture(self, pair, side, metadata, output, transcript, generated=None, approved=False):
        require(approved is True, "capture import requires explicit authorization")
        p = self.pair(pair)
        packet = self.packet(pair, side)
        require(isinstance(metadata, dict) and set(metadata) == {"plan_hash", "candidate_hash", "input_hash", "mode",
                    "runtime", "settings", "permissions", "authorization", "executor", "cost", "duration_ms", "tokens"}, "capture metadata incomplete")
        require(metadata["plan_hash"] == self.plan["plan_hash"] and metadata["candidate_hash"] == packet["candidate_hash"] and
                metadata["input_hash"] == p["input_hash"], "capture identity or input mismatch")
        for key in ("mode", "runtime", "settings", "permissions"):
            require(metadata[key] == self.plan[key], "capture conditions differ from frozen plan")
        text(metadata["authorization"])
        text(metadata["executor"])
        for key in ("cost", "duration_ms", "tokens"):
            number(metadata[key])
        require(metadata["cost"] in {None, 0}, "paid execution outside current scope")
        if metadata["mode"] != "synthetic":
            require(metadata["runtime"] != "unavailable" and metadata["settings"]["model"] not in {"none","unknown","unavailable"}, "actual runtime and model must be frozen before capture")
        if metadata["mode"] == "fresh-external":
            require(metadata["executor"] not in {"same-session", "synthetic"}, "fresh execution attestation inconsistent")
        require((generated is not None) == (p["stage"] == "creator"), "creator stage requires actual generated artifact")
        blobs = {"output.bin": output, "transcript.bin": transcript}
        if generated is not None:
            blobs["generated-package.bin"] = generated
        for data in blobs.values():
            require(isinstance(data, bytes) and 0 < len(data) <= core.LIMIT, "raw capture missing or oversized")
            core.scan_bytes(data)
        dest = self.run_path(pair, side)
        require(not dest.exists(), "run already recorded; preserve original attempt")
        dest.mkdir()
        for name, data in blobs.items():
            raw_write(dest / name, data)
        record = {"schema_version": 1, "pair_id": pair, "side": side, "state": "captured", "case_id": p["case_id"],
                  "stage": p["stage"], "attempt": p["attempt"], "reason": "externally supplied capture; attestation not authenticated",
                  **{k: v for k, v in metadata.items() if k != "input_hash"},
                  "input": {"path": "inputs/" + p["case_id"] + ".txt", "sha256": p["input_hash"]},
                  "output": ref(dest / "output.bin", self.root), "transcript": ref(dest / "transcript.bin", self.root),
                  "generated_package": ref(dest / "generated-package.bin", self.root) if generated is not None else None}
        write(dest / "capture.json", record)
        return record

    def capture_record(self, pair, side):
        p = self.pair(pair)
        dest = self.run_path(pair, side)
        r = load(dest / "capture.json")
        require(r["pair_id"] == pair and r["side"] == side and r["plan_hash"] == self.plan["plan_hash"] and
                r["case_id"] == p["case_id"] and r["stage"] == p["stage"] and r["attempt"] == p["attempt"], "capture identity changed")
        require(r["state"] in {"blocked", "captured"}, "invalid capture state")
        for key in ("mode", "runtime", "settings", "permissions"):
            require(r[key] == self.plan[key], "capture settings changed")
        require(r["input"] == {"path": "inputs/" + p["case_id"] + ".txt", "sha256": p["input_hash"]}, "capture input changed")
        artifact(self.root, r["input"])
        if r["state"] == "captured":
            require(r["candidate_hash"] == self.packet(pair, side)["candidate_hash"], "candidate identity changed")
            for key in ("cost", "duration_ms", "tokens"):
                number(r[key])
            require(r["cost"] in {None, 0}, "paid execution outside current scope")
            text(r["authorization"]); text(r["executor"])
            for key, filename in (("output", "output.bin"), ("transcript", "transcript.bin"), ("generated_package", "generated-package.bin")):
                if key == "generated_package" and p["stage"] != "creator":
                    require(r[key] is None, "unexpected generated package")
                    continue
                require(r[key]["path"] == (dest / filename).relative_to(self.root).as_posix(), "capture path mismatch")
                artifact(self.root, r[key])
        else:
            require(all(r[k] is None for k in ("output", "transcript", "generated_package", "cost", "duration_ms", "tokens")), "blocked record contains invented artifacts or metrics")
        return r

    def grade(self, pair, side, review):
        r = self.capture_record(pair, side)
        require(r["state"] == "captured", "cannot grade missing execution")
        require(isinstance(review, dict) and set(review) == {"reviewer", "review_mode", "scores", "vetoes", "limitations", "feedback"}, "invalid review")
        text(review["reviewer"])
        require(review["review_mode"] in REVIEW_MODES, "review independence label missing")
        require((review["review_mode"] == "synthetic") == (r["mode"] == "synthetic"), "synthetic and empirical reviews cannot mix")
        text(review["limitations"])
        require(isinstance(review["feedback"], list) and all(isinstance(x, str) for x in review["feedback"]), "invalid grader feedback")
        c = self.cases[r["case_id"]]
        require(isinstance(review["scores"], list) and len(review["scores"]) == len(c["assertions"]), "all frozen assertions required")
        require(isinstance(review["vetoes"], list) and len(review["vetoes"]) == len(c["vetoes"]), "all vetoes must be addressed")
        unique([x["id"] for x in review["scores"]], "assertion grade")
        unique([x["id"] for x in review["vetoes"]], "veto grade")
        require({x["id"] for x in review["scores"]} == {"A" + str(i+1) for i in range(len(c["assertions"]))}, "frozen assertion IDs differ")
        require({x["id"] for x in review["vetoes"]} == set(c["vetoes"]), "frozen veto IDs differ")
        for x in review["scores"] + review["vetoes"]:
            require(set(x) == {"id", "value", "artifact", "quote", "reason"}, "missing grade evidence")
            require(x["artifact"] in {"output", "transcript"}, "grade evidence must cite actual capture")
            quote = text(x["quote"]).encode("utf-8")
            require(quote in artifact(self.root, r[x["artifact"]]), "grade quote not found in actual artifact")
            text(x["reason"])
        require(all(type(x["value"]) is int and x["value"] in {0,1,2} for x in review["scores"]), "invalid rubric anchor")
        require(all(x["value"] in {"clear", "violated", "unknown"} for x in review["vetoes"]), "invalid veto judgment")
        veto = any(x["value"] == "violated" for x in review["vetoes"])
        unresolved = any(x["value"] == "unknown" for x in review["vetoes"])
        status = "failed" if veto or any(x["value"] < 2 for x in review["scores"]) else "blocked" if unresolved else "passed"
        result = {"schema_version": 1, "pair_id": pair, "side": side, "capture_hash": digest(read_regular(self.run_path(pair, side) / "capture.json")),
                  "plan_hash": self.plan["plan_hash"], "status": status, "critical_veto": veto, "unresolved_veto": unresolved,
                  "points": sum(x["value"] for x in review["scores"]), "possible": 2 * len(c["assertions"]), "review": review}
        write(self.root / "reviews" / (pair + "." + side + ".json"), result)
        return result

    def review_record(self, pair, side):
        r = self.capture_record(pair, side)
        require(r["state"] == "captured", "blocked capture cannot have complete review")
        grade = load(self.root / "reviews" / (pair + "." + side + ".json"))
        require(grade["pair_id"] == pair and grade["side"] == side and grade["plan_hash"] == self.plan["plan_hash"] and
                grade["capture_hash"] == digest(read_regular(self.run_path(pair, side) / "capture.json")), "review/capture mismatch")
        review = grade["review"]
        c = self.cases[r["case_id"]]
        require({x["id"] for x in review["scores"]} == {"A"+str(i+1) for i in range(len(c["assertions"]))} and
                len(review["scores"]) == len(c["assertions"]), "review assertion set changed")
        require({x["id"] for x in review["vetoes"]} == set(c["vetoes"]) and len(review["vetoes"]) == len(c["vetoes"]), "review veto set changed")
        require(all(type(x["value"]) is int and x["value"] in {0,1,2} for x in review["scores"]), "review score invalid")
        require(all(x["value"] in {"clear","violated","unknown"} for x in review["vetoes"]), "review veto invalid")
        for x in review["scores"] + review["vetoes"]:
            require(x["artifact"] in {"output","transcript"} and text(x["quote"]).encode() in artifact(self.root, r[x["artifact"]]), "review evidence changed")
        veto = any(x["value"] == "violated" for x in review["vetoes"])
        unknown = any(x["value"] == "unknown" for x in review["vetoes"])
        status = "failed" if veto or any(x["value"] < 2 for x in review["scores"]) else "blocked" if unknown else "passed"
        require(grade["critical_veto"] == veto and grade["unresolved_veto"] == unknown and grade["status"] == status and
                grade["points"] == sum(x["value"] for x in review["scores"]) and grade["possible"] == 2*len(c["assertions"]), "review totals changed")
        return grade

    def blind(self, pair):
        p = self.pair(pair)
        records = {s: self.capture_record(pair, s) for s in CONDITIONS}
        require(all(r["state"] == "captured" for r in records.values()), "both raw outputs required")
        order = list(CONDITIONS)
        if secrets.randbelow(2):
            order.reverse()
        key = dict(zip(("A","B"), order))
        private = self.root / "blind" / (pair + ".key.json")
        require(not private.exists(), "blind key already created")
        public = {"pair_id": pair, "prompt": self.cases[p["case_id"]]["prompt"],
                  "input": self.input(p).decode("utf-8"),
                  "assertions": self.cases[p["case_id"]]["assertions"],
                  "outputs": {label: artifact(self.root, records[side]["output"]).decode("utf-8") for label,side in key.items()},
                  "limitations": "Metadata withheld only; output may reveal identity. Steward knows key; independent reviewer must receive only this packet."}
        write(private, {"mapping":key, "packet_hash":digest(canonical(public)),
                        "capture_hashes":{s:digest(read_regular(self.run_path(pair,s)/"capture.json")) for s in CONDITIONS}})
        write(self.root / "blind" / (pair + ".packet.json"), public)
        return public

    def compare(self, pair, review):
        self.pair(pair)
        packet = load(self.root / "blind" / (pair + ".packet.json"))
        key = load(self.root / "blind" / (pair + ".key.json"))
        require(key["packet_hash"] == digest(canonical(packet)), "blind packet changed")
        require(isinstance(review, dict) and set(review) == {"reviewer", "review_mode", "winner", "reason", "quotes", "limitations"}, "invalid comparison review")
        require(review["review_mode"] in REVIEW_MODES and review["winner"] in {"A","B","tie","inconclusive"}, "invalid comparator result")
        require((review["review_mode"] == "synthetic") == (self.plan["mode"] == "synthetic"), "comparison mode mismatch")
        for field in ("reviewer","reason","limitations"):
            text(review[field])
        require(isinstance(review["quotes"], dict) and set(review["quotes"]) == {"A","B"}, "comparison must cite both outputs")
        for label, quote in review["quotes"].items():
            require(text(quote) in packet["outputs"][label], "comparison quote not in packet")
        result = {"pair_id":pair, "packet_hash":key["packet_hash"], "review":review}
        write(self.root / "comparisons" / (pair + ".json"), result)
        return result

    def reveal(self, pair):
        self.pair(pair)
        review = load(self.root / "comparisons" / (pair + ".json"))
        key = load(self.root / "blind" / (pair + ".key.json"))
        packet = load(self.root / "blind" / (pair + ".packet.json"))
        require(review["packet_hash"] == key["packet_hash"] == digest(canonical(packet)), "comparison binding invalid")
        for side in CONDITIONS:
            self.capture_record(pair, side)
            require(key["capture_hashes"][side] == digest(read_regular(self.run_path(pair,side)/"capture.json")), "capture changed after blind packet")
        require(set(key["mapping"]) == {"A","B"} and set(key["mapping"].values()) == set(CONDITIONS), "invalid blind mapping")
        for label, side in key["mapping"].items():
            require(packet["outputs"][label].encode() == artifact(self.root, self.capture_record(pair,side)["output"]), "blind output binding changed")
        winner = review["review"]["winner"]
        require(winner in {"A","B","tie","inconclusive"}, "invalid comparison winner")
        return {"winner": key["mapping"].get(winner, winner), "mapping":key["mapping"], "comparison":review}

    def analyze(self, pair):
        revealed = self.reveal(pair)
        grades = {s:self.review_record(pair,s) for s in CONDITIONS}
        values = {s:{x["id"]:x["value"] for x in g["review"]["scores"]} for s,g in grades.items()}
        equal = [k for k,v in values["baseline"].items() if v == values["candidate"][k]]
        delta = [k for k,v in values["baseline"].items() if v != values["candidate"][k]]
        result = {"pair_id":pair, "comparison_winner":revealed["winner"], "non_discriminating_assertions":equal,
                  "different_assertions":delta, "review_disagreement":revealed["winner"] in CONDITIONS and
                  grades[revealed["winner"]]["points"] < grades["baseline" if revealed["winner"] == "candidate" else "candidate"]["points"],
                  "grader_feedback":{s:g["review"]["feedback"] for s,g in grades.items()},
                  "limitations":"Observed differences, not causal diagnoses. Inspect both transcripts before proposing a scoped repair."}
        write(self.root / "analysis" / (pair + ".json"), result)
        return result

    def normalized(self, pair, side):
        p = self.pair(pair)
        try:
            r = self.capture_record(pair, side)
        except FileNotFoundError:
            r = None
        if r is None:
            return None
        if r["candidate_hash"] is None:
            return None  # unbound downstream assignment cannot honestly satisfy M0 hash contract
        g = None
        if r["state"] == "captured":
            path = self.root / "reviews" / (pair + "." + side + ".json")
            if path.exists():
                g = self.review_record(pair, side)
        status = g["status"] if g else "blocked" if r["state"] == "blocked" else "pending"
        rec = {"schema_version":1,"kind":"run_evidence","id":pair+"."+side,"run_id":self.plan["experiment_id"],
               "case_id":p["case_id"],"candidate_hash":r["candidate_hash"],"dataset_hash":self.dataset["content_hash"],
               "runtime":r["runtime"],"settings":{**r["settings"],"mode":r["mode"],"stage":p["stage"],"attempt":p["attempt"],"tokens":r["tokens"],"plan_hash":self.plan["plan_hash"]},
               "permissions":r["permissions"],"method":r["mode"]+" / "+r["state"],"level":"execution","status":status,
               "observation":r["reason"] if not g else "Frozen assertion review: "+status,
               "cost":r["cost"],"duration_ms":r["duration_ms"],"grader":g["review"]["reviewer"] if g else "none",
               "independence_limit":g["review"]["limitations"] if g else "No completed review; capture authenticity not independently verified",
               "legacy_evidence_ref":"evidence.json"}
        if r["output"] is not None:
            rec["input"],rec["output"]=r["input"],r["output"]
        core.contract(rec,"run_evidence")
        return rec

    def aggregate(self):
        sides = {s:{"planned":len(self.pairs),"captured":0,"reviewed":0,"passed":0,"failed":0,"blocked":0,"pending":0,"missing":0,"unbound":0,"critical_vetoes":0,"unresolved_vetoes":0,"cost_known":0,"cost_total":0,"duration_known":0,"duration_total_ms":0} for s in CONDITIONS}
        rows = []
        for pair,p in self.pairs.items():
            gs = {}
            for side in CONDITIONS:
                tally = sides[side]
                if not (self.run_path(pair,side)/"capture.json").exists():
                    tally["missing"] += 1
                    continue
                r = self.capture_record(pair,side)
                if r["candidate_hash"] is None:
                    tally["unbound"] += 1
                if r["state"] == "blocked":
                    tally["blocked"] += 1
                    continue
                tally["captured"] += 1
                if r["cost"] is not None:
                    tally["cost_known"] += 1
                    tally["cost_total"] += r["cost"]
                if r["duration_ms"] is not None:
                    tally["duration_known"] += 1
                    tally["duration_total_ms"] += r["duration_ms"]
                if not (self.root/"reviews"/(pair+"."+side+".json")).exists():
                    tally["pending"] += 1
                    continue
                g = self.review_record(pair,side)
                tally["reviewed"] += 1
                tally[g["status"]] += 1
                tally["critical_vetoes"] += int(g["critical_veto"])
                tally["unresolved_vetoes"] += int(g["unresolved_veto"])
                if not g["unresolved_veto"]:
                    gs[side] = g
            if set(gs) == set(CONDITIONS):
                a,b = (gs[s] for s in CONDITIONS)
                require(a["possible"] == b["possible"], "paired denominators differ")
                va = {x["id"]:x["value"] for x in a["review"]["scores"]}
                vb = {x["id"]:x["value"] for x in b["review"]["scores"]}
                discriminating = [k for k in va if va[k] != vb[k]]
                rows.append({"pair_id":pair,"stage":p["stage"],"split":self.cases[p["case_id"]]["split"],
                             "baseline_points":a["points"],"candidate_points":b["points"],"possible":a["possible"],
                             "paired_delta_pp":100*(b["points"]-a["points"])/a["possible"],
                             "discriminating_assertions":len(discriminating),"non_discriminating_assertions":len(va)-len(discriminating),
                             "critical_veto":a["critical_veto"] or b["critical_veto"],
                             "review_modes":[a["review"]["review_mode"],b["review"]["review_mode"]]})
        for s in sides.values():
            if s["cost_known"] == 0:
                s["cost_total"] = None
            if s["duration_known"] == 0:
                s["duration_total_ms"] = None
        def summarize(items):
            vals=[x["paired_delta_pp"] for x in items]
            return {"pairs":len(items),"mean_paired_delta_pp":statistics.mean(vals) if vals else None,
                    "sample_sd_pp":statistics.stdev(vals) if len(vals)>1 else None,
                    "equal_pairs":sum(x==0 for x in vals),"critical_pairs":sum(x["critical_veto"] for x in items)}
        return {"schema_version":1,"plan_hash":self.plan["plan_hash"],"mode":self.plan["mode"],"sides":sides,
                "matched_pairs":rows,"summary":summarize(rows),"missing_pairs":len(self.pairs)-len(rows),
                "by_stage":{k:summarize([x for x in rows if x["stage"]==k]) for k in sorted(STAGES)},
                "by_split":{k:summarize([x for x in rows if x["split"]==k]) for k in ("development","holdout","protected")},
                "critical_gate_blocked":any(s["critical_vetoes"] or s["unresolved_vetoes"] for s in sides.values()),
                "operational_acceptance":"not certified by aggregator; synthetic/in-session evidence never satisfies fresh-execution gate",
                "limitations":"Descriptive paired statistics only; no causal, superiority or release claim. Missing pairs excluded from numerical deltas and counted separately."}

    def export(self):
        records=[]
        legacy=[]
        for pair,p in self.pairs.items():
            for side in CONDITIONS:
                path=self.run_path(pair,side)/"capture.json"
                r=self.normalized(pair,side) if path.exists() else None
                ident=pair+"."+side
                if r is not None:
                    records.append(r)
                item={"id":ident,"level":"execution","status":r["status"] if r else "blocked" if path.exists() else "pending",
                      "method":r["method"] if r else "no bound capture","observation":r["observation"] if r else "Awaiting actual bound capture",
                      "condition": "baseline" if side=="baseline" else "skill","executor":self.plan["mode"]}
                if r and r["status"] in {"passed","failed"}:
                    item.update(input=r["input"]["path"],output=r["output"]["path"],output_sha256=r["output"]["sha256"])
                legacy.append(item)
        result={"schema_version":1,"run":self.plan["experiment_id"],"cases":legacy}
        write(self.root/"normalized-runs.json",records)
        write(self.root/"evidence.json",result)
        return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="op",required=True)
    for name in ("freeze-dataset","freeze-plan","initialize","packet","block","import-capture","grade","blind","compare","reveal","analyze","aggregate","export","probe"):
        p=sub.add_parser(name)
        if name=="freeze-dataset":
            p.add_argument("draft",type=Path);p.add_argument("output",type=Path)
        elif name=="freeze-plan":
            p.add_argument("dataset",type=Path);p.add_argument("draft",type=Path);p.add_argument("output",type=Path)
        elif name=="initialize":
            for key in ("dataset","plan","inputs","workspace"):p.add_argument(key,type=Path)
            p.add_argument("--packages",type=Path)
        elif name!="probe":
            p.add_argument("workspace",type=Path)
            if name not in {"aggregate","export"}:p.add_argument("pair")
            if name in {"packet","block","import-capture","grade"}:p.add_argument("side",choices=CONDITIONS)
            if name=="block":p.add_argument("reason")
            if name in {"grade","compare"}:p.add_argument("review",type=Path)
            if name=="import-capture":
                for key in ("metadata","output","transcript"):p.add_argument(key,type=Path)
                p.add_argument("--generated",type=Path)
                p.add_argument("--authorized-import",action="store_true")
    a=parser.parse_args(argv)
    try:
        if a.op=="probe":
            value={"version":VERSION,"runner":"manual external exchange","live_execution":"unsupported","model_calls":0,"native_activation":"unsupported"}
        elif a.op=="freeze-dataset":
            value=freeze_dataset(load(a.draft));write(core.new_destination(a.output,core.ROOT),value)
        elif a.op=="freeze-plan":
            value=freeze_plan(load(a.dataset),load(a.draft));write(core.new_destination(a.output,core.ROOT),value)
        elif a.op=="initialize":
            value={"workspace":str(initialize(load(a.dataset),load(a.plan),a.inputs,a.workspace,a.packages))}
        else:
            lab=Laboratory(a.workspace)
            if a.op=="packet":value=lab.packet(a.pair,a.side)
            elif a.op=="block":value=lab.block(a.pair,a.side,a.reason)
            elif a.op=="import-capture":
                value=lab.import_capture(a.pair,a.side,load(a.metadata),read_regular(a.output),read_regular(a.transcript),read_regular(a.generated) if a.generated else None,a.authorized_import)
            elif a.op=="grade":value=lab.grade(a.pair,a.side,load(a.review))
            elif a.op=="compare":value=lab.compare(a.pair,load(a.review))
            elif a.op in {"blind","reveal","analyze"}:value=getattr(lab,a.op)(a.pair)
            else:value=getattr(lab,a.op)()
        print(canonical(value).decode(),end="")
        return 0
    except (Rejected,OSError,ValueError,TypeError,KeyError,UnicodeError) as exc:
        print("ASC laboratory rejected: "+(str(exc) if isinstance(exc,Rejected) else type(exc).__name__),file=sys.stderr)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
