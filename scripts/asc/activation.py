"""ASC M3: description-only routing proxy with isolated tuning, selection and final sets.

Freezes neighbor-aware routing datasets with an explicit none option, prepares
selector packets, records imported decisions write-once, computes confusion
metrics with undefined zero denominators, and enforces partition spending.
No model calls, subprocess runners, network, installation or QEP mutation.
Selector results are routing-proxy evidence only, never native host activation.
"""
from __future__ import annotations

import argparse
import copy
from datetime import datetime
import json
from pathlib import Path
import re
import sys

from scripts.asc import construction as core

VERSION = "2.0.0-m3"
require = core.require
Rejected = core.Rejected
digest = core.digest
canonical = core.canonical
SPLITS = ("tuning", "selection", "final")
LABELS = ("activate", "exclude")
NONE = "none"
INVALID = "invalid"
MODES = {"synthetic", "fresh-external"}
DESC_MAX = 1024
RELIABLE_MIN = 10
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}\Z")
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,63}\Z")
SELECTION_RULE = "most correct selection outcomes; tie to incumbent, then shorter description, then candidate id"
INSTRUCTION = ("Route the request to at most one skill. Reply with exactly one option name from the list and nothing else. "
               "Reply none if no skill fits.")


def identity(value):
    require(isinstance(value, str) and ID.fullmatch(value), "invalid record identity")
    return value


def text(value):
    require(isinstance(value, str) and value.strip(), "required text missing")
    return value


def normalize(value):
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def description(value):
    text(value)
    require(len(value) <= DESC_MAX, "description exceeds 1024 characters")
    require("<" not in value and ">" not in value, "angle brackets not allowed in description")
    return value


def hashed(record, field):
    return digest(canonical({k: v for k, v in record.items() if k != field}))


def load(path):
    return core.strict_json(core.read_regular(path).decode("utf-8"))


def write_once(path, value):
    p = core.no_links(path)
    require(p.parent.is_dir() and not p.exists(), "record already exists; preserve the original")
    with p.open("xb") as stream:
        stream.write(value if isinstance(value, bytes) else canonical(value))


# ---------------------------------------------------------------- dataset

def validate_dataset(d):
    keys = {"schema_version", "kind", "id", "target", "competitors", "none_option", "queries", "runs_per_query",
            "hit_threshold", "seed", "max_variants", "source", "frozen_at", "content_hash"}
    require(isinstance(d, dict) and set(d) == keys, "invalid routing dataset fields")
    require(d["schema_version"] == 1 and d["kind"] == "routing_dataset", "routing dataset version or kind mismatch")
    require(d["content_hash"] == hashed(d, "content_hash"), "routing dataset hash mismatch")
    identity(d["id"]); text(d["source"]); text(d["seed"])
    require(isinstance(d["target"], str) and NAME.fullmatch(d["target"]) and d["target"] != NONE, "invalid target name")
    require(d["none_option"] is True, "explicit none option required")
    comps = d["competitors"]
    require(isinstance(comps, list) and comps, "at least one competing description required")
    names = [d["target"], NONE]
    for c in comps:
        require(isinstance(c, dict) and set(c) == {"name", "description"}, "invalid competitor")
        require(isinstance(c["name"], str) and NAME.fullmatch(c["name"]), "invalid competitor name")
        description(c["description"])
        names.append(c["name"])
    require(len(names) == len(set(names)), "option names must be unique and differ from target and none")
    require(type(d["runs_per_query"]) is int and 1 <= d["runs_per_query"] <= 10, "invalid runs per query")
    require(type(d["hit_threshold"]) is int and 1 <= d["hit_threshold"] <= d["runs_per_query"], "invalid hit threshold")
    require(type(d["max_variants"]) is int and 0 <= d["max_variants"] <= 5, "bounded tuning allows at most five variants")
    qs = d["queries"]
    require(isinstance(qs, list) and qs, "queries required")
    seen, prompts = set(), set()
    for q in qs:
        require(isinstance(q, dict) and set(q) == {"id", "split", "prompt", "label"}, "invalid query fields")
        identity(q["id"])
        require(q["id"] not in seen, "duplicate query ID")
        seen.add(q["id"])
        require(q["split"] in SPLITS and q["label"] in LABELS, "invalid split or label")
        n = normalize(text(q["prompt"]))
        require(n and n not in prompts, "duplicate or overlapping prompt across splits")
        prompts.add(n)
    for s in SPLITS:
        labels = {q["label"] for q in qs if q["split"] == s}
        require(labels == set(LABELS), "each split needs activate and exclude queries")
    try:
        stamp = datetime.fromisoformat(d["frozen_at"].replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        raise Rejected("freeze timestamp invalid") from None
    require(stamp.tzinfo is not None, "freeze timezone missing")
    return d


def freeze_dataset(draft):
    require(isinstance(draft, dict) and "content_hash" not in draft, "supply unhashed dataset draft")
    d = copy.deepcopy(draft)
    d["content_hash"] = hashed(d, "content_hash")
    return validate_dataset(d)


def leaks(dataset, value):
    """Frozen query prompts that a description repeats; listing cases in a description is overfitting."""
    n = " " + normalize(value) + " "
    return sorted(q["id"] for q in dataset["queries"] if " " + normalize(q["prompt"]) + " " in n)


def render(packet):
    """The exact selector message: instruction, options in packet order, then the request."""
    require(isinstance(packet, dict) and packet.get("instruction") == INSTRUCTION, "not a selector packet")
    lines = [o["name"] + ": " + o["description"] for o in packet["options"]]
    require(all("\n" not in x for x in lines) and "\n" not in packet["request"], "packet fields must be single lines")
    return INSTRUCTION + "\n\n" + "\n".join(lines) + "\n\nRequest: " + packet["request"]


# ---------------------------------------------------------------- plan

def validate_plan(dataset, plan):
    validate_dataset(dataset)
    keys = {"schema_version", "kind", "experiment_id", "dataset_hash", "runtime", "settings", "mode", "authorization",
            "incumbent", "selection_rule", "plan_hash"}
    require(isinstance(plan, dict) and set(plan) == keys, "invalid routing plan fields")
    require(plan["schema_version"] == 1 and plan["kind"] == "routing_plan", "routing plan version or kind mismatch")
    require(plan["dataset_hash"] == dataset["content_hash"] and plan["plan_hash"] == hashed(plan, "plan_hash"), "plan hash or dataset mismatch")
    identity(plan["experiment_id"]); text(plan["runtime"])
    require(isinstance(plan["settings"], dict) and "model" in plan["settings"], "runtime settings incomplete")
    require(plan["mode"] in MODES, "invalid routing mode")
    a = plan["authorization"]
    require(isinstance(a, dict) and set(a) == {"status", "reference", "max_executions", "max_cost"}, "authorization record incomplete")
    require(a["status"] in {"pending", "granted"}, "invalid authorization status")
    require((a["status"] == "granted") == isinstance(a["reference"], str) and (a["reference"] is None or a["reference"].strip()),
            "granted authorization needs a reference; pending has none")
    require(type(a["max_executions"]) is int and a["max_executions"] >= 0 and a["max_cost"] == 0, "invalid execution ceiling or paid execution")
    inc = plan["incumbent"]
    require(isinstance(inc, dict) and set(inc) == {"id", "description"} and inc["id"] == "incumbent", "invalid incumbent")
    description(inc["description"])
    require(not leaks(dataset, inc["description"]), "incumbent description repeats frozen queries")
    require(plan["selection_rule"] == SELECTION_RULE, "selection rule differs from the frozen rule")
    return plan


def freeze_plan(dataset, draft):
    require(isinstance(draft, dict) and "plan_hash" not in draft, "supply unhashed plan draft")
    p = copy.deepcopy(draft)
    p["selection_rule"] = SELECTION_RULE
    p["plan_hash"] = hashed(p, "plan_hash")
    return validate_plan(dataset, p)


def initialize(dataset, plan, output):
    validate_plan(dataset, plan)
    out = core.new_destination(output, core.ROOT)
    out.mkdir()
    for name in ("candidates", "decisions", "transcripts"):
        (out / name).mkdir()
    write_once(out / "dataset.json", dataset)
    write_once(out / "plan.json", plan)
    write_once(out / "candidates" / "incumbent.json", {"id": "incumbent", "description": plan["incumbent"]["description"],
                                                       "description_sha256": digest(plan["incumbent"]["description"].encode())})
    return out


# ---------------------------------------------------------------- workspace

class Routing:
    def __init__(self, root):
        self.root = core.no_links(root)
        require(not self.root.is_relative_to(core.ROOT), "use isolated external workspace")
        self.dataset = validate_dataset(load(self.root / "dataset.json"))
        self.plan = validate_plan(self.dataset, load(self.root / "plan.json"))
        self.queries = {q["id"]: q for q in self.dataset["queries"]}
        self.runs = self.dataset["runs_per_query"]

    # candidates ------------------------------------------------------
    def candidates(self):
        result = {}
        for p in sorted((self.root / "candidates").glob("*.json")):
            c = load(p)
            require(c["description_sha256"] == digest(c["description"].encode()) and p.stem == c["id"], "candidate record changed")
            result[c["id"]] = c["description"]
        require(result.get("incumbent") == self.plan["incumbent"]["description"], "incumbent changed")
        return result

    def decisions(self, split=None):
        out = []
        for p in sorted((self.root / "decisions").glob("*.json")):
            r = load(p)
            require(p.name == "%s.%s.%s.%d.json" % (r["split"], r["candidate"], r["query"], r["run"]), "decision record renamed")
            require(r["plan_hash"] == self.plan["plan_hash"], "decision from another plan")
            if split is None or r["split"] == split:
                out.append(r)
        return out

    def selection(self):
        p = self.root / "selection.json"
        return load(p) if p.exists() else None

    def add_candidate(self, cid, value):
        identity(cid)
        require(cid != "incumbent", "incumbent is fixed by the plan")
        require(self.selection() is None and not self.decisions("selection") and not self.decisions("final"),
                "candidates are frozen once selection begins")
        current = self.candidates()
        require(len(current) - 1 < self.dataset["max_variants"], "variant budget exhausted")
        description(value)
        require(value not in current.values(), "duplicate candidate description")
        found = leaks(self.dataset, value)
        require(not found, "candidate repeats frozen query prompts: " + ", ".join(found))
        rec = {"id": cid, "description": value, "description_sha256": digest(value.encode())}
        write_once(self.root / "candidates" / (cid + ".json"), rec)
        return rec

    # packets ---------------------------------------------------------
    def _gate(self, split, cid):
        require(split in SPLITS, "unknown split")
        require(cid in self.candidates(), "unknown candidate")
        sel = self.selection()
        if split == "tuning":
            require(sel is None and not self.decisions("final"), "tuning closed after selection")
        elif split == "selection":
            require(sel is None, "selection set already spent")
        else:
            require(sel is not None, "final set waits for selection")
            require(cid == sel["selected"], "final set runs only for the selected candidate")

    def packet(self, split, cid, qid, run):
        self._gate(split, cid)
        return self._packet(split, cid, qid, run)

    def _packet(self, split, cid, qid, run):
        q = self.queries.get(qid)
        require(q is not None and q["split"] == split, "query not in split")
        require(type(run) is int and 1 <= run <= self.runs, "run outside frozen repeats")
        options = [{"name": self.dataset["target"], "description": self.candidates()[cid]}]
        options += [dict(c) for c in self.dataset["competitors"]]
        options.append({"name": NONE, "description": "No listed skill fits the request."})
        seed = self.dataset["seed"]
        options.sort(key=lambda o: digest(("%s|%s|%s|%d|%s" % (seed, cid, qid, run, o["name"])).encode()))
        # No labels, split names, bodies, expected answers or other results.
        return {"schema_version": 1, "instruction": INSTRUCTION, "options": options, "request": q["prompt"],
                "packet_id": digest(canonical([cid, qid, run, self.plan["plan_hash"]]))[:16]}

    def parse(self, reply):
        names = {self.dataset["target"], NONE, *(c["name"] for c in self.dataset["competitors"])}
        value = reply.strip().strip("`*\"'. ").lower() if isinstance(reply, str) else ""
        return value if value in names else INVALID

    # authorization ---------------------------------------------------
    def grant(self, reference, max_executions, granted_by, statement):
        """Record a founder authorization against the unchanged frozen plan, once.

        The plan keeps its hash and its pending field; the grant is a separate write-once
        record bound to that hash and capped at the frozen ceiling.
        """
        require(self.plan["mode"] != "synthetic", "synthetic plans need no execution authorization")
        a = self.plan["authorization"]
        require(a["status"] == "pending", "plan already carries its authorization")
        for v in (reference, granted_by, statement):
            text(v)
        require(type(max_executions) is int and 0 < max_executions <= a["max_executions"], "grant exceeds the frozen execution ceiling")
        rec = {"schema_version": 1, "kind": "routing_authorization", "plan_hash": self.plan["plan_hash"], "reference": reference,
               "max_executions": max_executions, "max_cost": 0, "granted_by": granted_by, "statement": statement}
        write_once(self.root / "authorization.json", rec)
        return rec

    def authorization(self):
        a = self.plan["authorization"]
        p = self.root / "authorization.json"
        if a["status"] == "granted" or not p.exists():
            return a
        g = load(p)
        require(set(g) == {"schema_version", "kind", "plan_hash", "reference", "max_executions", "max_cost", "granted_by", "statement"}
                and g["kind"] == "routing_authorization" and g["max_cost"] == 0
                and type(g["max_executions"]) is int and 0 < g["max_executions"] <= a["max_executions"], "invalid authorization record")
        require(g["plan_hash"] == self.plan["plan_hash"], "authorization bound to another plan")
        return {"status": "granted", "reference": g["reference"], "max_executions": g["max_executions"], "max_cost": 0}

    # recording -------------------------------------------------------
    def record(self, split, cid, qid, run, reply, transcript, executor, authorization=None):
        packet = self.packet(split, cid, qid, run)
        text(executor)
        require(isinstance(reply, str) and isinstance(transcript, bytes) and transcript, "raw reply and transcript required")
        core.scan_bytes(reply.encode()); core.scan_bytes(transcript)
        a = self.authorization()
        if self.plan["mode"] != "synthetic":
            require(a["status"] == "granted", "execution authorization pending; separate founder authorization required")
            require(authorization == a["reference"], "authorization reference does not match the plan")
            require(len(self.decisions()) < a["max_executions"], "authorized execution ceiling reached")
        name = "%s.%s.%s.%d" % (split, cid, qid, run)
        tpath = self.root / "transcripts" / (name + ".bin")
        write_once(tpath, transcript)
        rec = {"schema_version": 1, "plan_hash": self.plan["plan_hash"], "split": split, "candidate": cid, "query": qid,
               "run": run, "packet_id": packet["packet_id"], "reply": reply, "choice": self.parse(reply),
               "mode": self.plan["mode"], "executor": executor, "transcript_sha256": digest(transcript)}
        write_once(self.root / "decisions" / (name + ".json"), rec)
        return rec

    # metrics ---------------------------------------------------------
    def metrics(self, split, cid):
        target = self.dataset["target"]
        options = [target, *(c["name"] for c in self.dataset["competitors"]), NONE, INVALID]
        runs = {}
        for r in self.decisions(split):
            if r["candidate"] == cid:
                runs.setdefault(r["query"], []).append(r["choice"])
        rows, tally = [], {"tp": 0, "fp": 0, "tn": 0, "fn": 0, "undetermined": 0}
        matrix = {label: {o: 0 for o in options} for label in LABELS}
        t = self.dataset["hit_threshold"]
        for q in (x for x in self.dataset["queries"] if x["split"] == split):
            choices = runs.get(q["id"], [])
            hits = choices.count(target)
            unknown = choices.count(INVALID) + (self.runs - len(choices))
            for c in choices:
                matrix[q["label"]][c] += 1
            if hits >= t:
                activated = True
            elif hits + unknown < t:
                activated = False
            else:
                activated = None
            if activated is None:
                tally["undetermined"] += 1
                outcome = "undetermined"
            else:
                key = ("tp" if activated else "fn") if q["label"] == "activate" else ("fp" if activated else "tn")
                tally[key] += 1
                outcome = key
            rows.append({"query": q["id"], "label": q["label"], "runs_recorded": len(choices), "hits": hits,
                         "invalid": choices.count(INVALID), "choices": {o: choices.count(o) for o in options if choices.count(o)},
                         "outcome": outcome})
        tp, fp, tn, fn = tally["tp"], tally["fp"], tally["tn"], tally["fn"]
        ratio = lambda a, b: a / b if b else None
        return {"split": split, "candidate": cid, **tally, "correct": tp + tn,
                "precision": ratio(tp, tp + fp), "recall": ratio(tp, tp + fn), "accuracy": ratio(tp + tn, tp + tn + fp + fn),
                "complete": all(r["runs_recorded"] == self.runs for r in rows), "queries": rows, "neighbor_confusion": matrix,
                "evidence_level": "routing_proxy", "native_activation": "not observed"}

    def repair_view(self):
        """What the description repairer may see: tuning results only."""
        return {"split": "tuning", "candidates": {c: self.metrics("tuning", c) for c in self.candidates()},
                "withheld": ["selection", "final"]}

    def select(self):
        require(self.selection() is None, "selection already committed")
        cands = self.candidates()
        scores = {}
        for c, value in cands.items():
            m = self.metrics("selection", c)
            require(m["complete"], "every candidate needs complete selection runs before choosing")
            scores[c] = {"correct": m["correct"], "undetermined": m["undetermined"], "length": len(value)}
        best = sorted(cands, key=lambda c: (-scores[c]["correct"], c != "incumbent", scores[c]["length"], c))[0]
        rec = {"schema_version": 1, "plan_hash": self.plan["plan_hash"], "selected": best, "rule": SELECTION_RULE,
               "scores": scores, "selection_set": "spent"}
        write_once(self.root / "selection.json", rec)
        return rec

    def report(self):
        sel = self.selection()
        cands = self.candidates()
        out = {"schema_version": 1, "plan_hash": self.plan["plan_hash"], "dataset_hash": self.dataset["content_hash"],
               "mode": self.plan["mode"], "authorization": self.authorization()["status"],
               "executions_recorded": len(self.decisions()), "candidates": sorted(cands),
               "tuning": {c: self.metrics("tuning", c) for c in cands},
               "selection": {c: self.metrics("selection", c) for c in cands} if sel else "not yet spent",
               "selected": sel["selected"] if sel else None,
               "final": self.metrics("final", sel["selected"]) if sel else "waits for selection",
               "reliability": "tuned pilot, not reliable routing" if len(self.queries) < RELIABLE_MIN or
                              sum(q["split"] == "final" for q in self.queries.values()) < RELIABLE_MIN
                              else "sized for a held-out claim",
               "limitations": "Description-only proxy. Native host selection and downstream execution are separate evidence."}
        return out

    def export(self):
        """Legacy v1 evidence in run order: tuning, selection, then final once."""
        sel = self.selection()
        ev = self.root / "evidence"
        ev.mkdir()
        (ev / "inputs").mkdir(); (ev / "outputs").mkdir()
        cases = []
        order = [("tuning", c) for c in self.candidates()] + [("selection", c) for c in self.candidates()]
        if sel:
            order.append(("final", sel["selected"]))
        for split, cid in order:
            m = self.metrics(split, cid)
            for row in m["queries"]:
                ident = "%s.%s.%s" % (split, cid, row["query"])
                case = {"id": ident, "level": "routing_proxy", "split": split, "method": "description-only selector, %s" % self.plan["mode"],
                        "observation": "Selected in %d of %d recorded runs; threshold %d of %d; outcome %s." %
                                       (row["hits"], row["runs_recorded"], self.dataset["hit_threshold"], self.runs, row["outcome"])}
                if row["outcome"] == "undetermined" or row["runs_recorded"] == 0:
                    case["status"] = "pending"
                else:
                    packets = [self._packet(split, cid, row["query"], r) for r in range(1, self.runs + 1)]
                    replies = [d["reply"] for d in self.decisions(split) if d["candidate"] == cid and d["query"] == row["query"]]
                    inp, outp = ev / "inputs" / (ident + ".json"), ev / "outputs" / (ident + ".json")
                    write_once(inp, packets)
                    write_once(outp, replies)
                    case.update(status="passed" if row["outcome"] in {"tp", "tn"} else "failed", runs=row["runs_recorded"],
                                hits=row["hits"], input="inputs/" + inp.name, output="outputs/" + outp.name,
                                output_sha256=digest(core.read_regular(outp)))
                cases.append(case)
        cases.append({"id": "host-activation", "level": "host_activation", "status": "pending",
                      "method": "not tested in M3", "observation": "No native host selection trace; proxy results do not establish activation."})
        record = {"schema_version": 1, "run": self.plan["experiment_id"], "cases": cases}
        write_once(ev / "evidence.json", record)
        return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    for name in ("probe", "freeze-dataset", "freeze-plan", "initialize", "add-candidate", "packet", "record",
                 "repair-view", "select", "report", "export"):
        p = sub.add_parser(name)
        if name == "freeze-dataset":
            p.add_argument("draft", type=Path); p.add_argument("output", type=Path)
        elif name == "freeze-plan":
            p.add_argument("dataset", type=Path); p.add_argument("draft", type=Path); p.add_argument("output", type=Path)
        elif name == "initialize":
            for key in ("dataset", "plan", "workspace"):
                p.add_argument(key, type=Path)
        elif name != "probe":
            p.add_argument("workspace", type=Path)
            if name == "add-candidate":
                p.add_argument("candidate"); p.add_argument("description_file", type=Path)
            if name in {"packet", "record"}:
                p.add_argument("split", choices=SPLITS); p.add_argument("candidate"); p.add_argument("query"); p.add_argument("run", type=int)
            if name == "record":
                p.add_argument("reply_file", type=Path); p.add_argument("transcript", type=Path); p.add_argument("executor")
                p.add_argument("--authorization")
    a = parser.parse_args(argv)
    try:
        if a.op == "probe":
            value = {"version": VERSION, "runner": "manual external exchange", "live_execution": "unsupported",
                     "model_calls": 0, "native_activation": "unsupported", "evidence_level": "routing_proxy"}
        elif a.op == "freeze-dataset":
            value = freeze_dataset(load(a.draft)); write_once(core.new_destination(a.output, core.ROOT), value)
        elif a.op == "freeze-plan":
            value = freeze_plan(load(a.dataset), load(a.draft)); write_once(core.new_destination(a.output, core.ROOT), value)
        elif a.op == "initialize":
            value = {"workspace": str(initialize(load(a.dataset), load(a.plan), a.workspace))}
        else:
            w = Routing(a.workspace)
            if a.op == "add-candidate":
                value = w.add_candidate(a.candidate, core.read_regular(a.description_file).decode("utf-8").strip())
            elif a.op == "packet":
                value = w.packet(a.split, a.candidate, a.query, a.run)
            elif a.op == "record":
                value = w.record(a.split, a.candidate, a.query, a.run, core.read_regular(a.reply_file).decode("utf-8"),
                                 core.read_regular(a.transcript), a.executor, a.authorization)
            elif a.op == "repair-view":
                value = w.repair_view()
            else:
                value = getattr(w, a.op)()
        print(canonical(value).decode(), end="")
        return 0
    except (Rejected, OSError, ValueError, TypeError, KeyError, UnicodeError) as exc:
        print("ASC activation rejected: " + (str(exc) if isinstance(exc, Rejected) else type(exc).__name__), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
