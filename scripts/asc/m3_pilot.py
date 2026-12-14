"""Prepare the M3 routing (R1) and repair (R2) pilots pending authorization; never invoke a model."""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import sys
import tempfile

from scripts.asc import activation as act
from scripts.asc import construction as core
from scripts.asc import m2_pilot
from scripts.asc import repair

M0_CASES = core.ROOT / "evaluations/adaptive-skill-creator/2.0-m0/cases.json"
ASC_SKILL = core.ROOT / "skills/adaptive-skill-creator/SKILL.md"
ASC_SKILL_SHA256 = "c269c9da6b402ca89abf37c1ca1084ea388c1866dfc222cf3c1e3471ccdc3643"
M2_OBSERVATIONS = core.ROOT / "evaluations/adaptive-skill-creator/2.0-m2/fresh-observations.json"
M2_DATASET = "4c5511546620309e9a69ff2a02571084866bf3e5a828f69a0e361ec6561e0852"
COMPETITORS = [
    {"name": "prompt-polisher", "description": "Improve a single prompt or message for the current conversation: tighten wording, "
     "clarify the request and adjust tone. Use for one-off prompts; does not create reusable skills or instructions."},
    {"name": "manuscript-editor", "description": "Edit manuscript chapters and prose passages for grammar, clarity, consistency and "
     "style while preserving the author's voice. Use when the user wants text edited, not a reusable skill built."},
]
R1_CEILING = 84
R2_CEILING = 18
SUCCESSOR_BODY = ("# Meeting notes\n\nReturn three bullets labeled Decisions, Actions, and Questions. Preserve the supplied facts. "
                  "Put only confirmed decisions under Decisions. Anything drafted, proposed, unconfirmed or unknown goes under "
                  "Questions, worded as it was supplied.")
ROOT_CAUSE = ("Hypothesis: the parent skill names the three labels but gives no rule for where unconfirmed or proposed items go. "
              "On the M2 boundary case both conditions filed the hedged draft amount under Decisions (A3 = 1), so the task "
              "prompt's request to preserve uncertainty did not decide placement and the skill supplied nothing further.")


def incumbent_description():
    data = core.read_regular(ASC_SKILL)
    core.require(core.digest(data) == ASC_SKILL_SHA256, "House ASC SKILL.md changed; review before routing")
    meta, _, _ = core.front(data)
    return meta["description"]


def routing_dataset():
    seed = json.loads(core.read_regular(M0_CASES))["routing"]
    return act.freeze_dataset({
        "schema_version": 1, "kind": "routing_dataset", "id": "asc-m3-r1-routing-v1", "target": "adaptive-skill-creator",
        "competitors": copy.deepcopy(COMPETITORS), "none_option": True,
        "queries": [{"id": q["id"], "split": q["split"], "prompt": q["prompt"], "label": q["label"]} for q in seed["queries"]],
        "runs_per_query": seed["min_runs_if_supported"], "hit_threshold": seed["success_hits_if_three"],
        "seed": "asc-m3-r1", "max_variants": 2,
        "source": "M0 cases.json routing seed ASC-R01..R12, unchanged; competitor text frozen in the M3 plan",
        "frozen_at": "2026-12-14T00:00:00Z"})


def routing_plan(dataset):
    return act.freeze_plan(dataset, {
        "schema_version": 1, "kind": "routing_plan", "experiment_id": "asc-m3-r1-routing", "dataset_hash": dataset["content_hash"],
        "runtime": "pending authorization; M2 fresh-pilot protocol family, one isolated tool-less call per run",
        "settings": {"model": "pending authorization", "tools": [], "runs_per_query": dataset["runs_per_query"]},
        "mode": "fresh-external",
        "authorization": {"status": "pending", "reference": None, "max_executions": R1_CEILING, "max_cost": 0},
        "incumbent": {"id": "incumbent", "description": incumbent_description()}})


def parent_and_successor(temp):
    request = json.loads(core.read_regular(m2_pilot.REQUEST))
    root = Path(temp)
    (root / "res").mkdir()
    built = core.build(request, root / "res", root / "parent")
    parent = root / "parent.zip"
    core.require(core.package(request, built, parent)["archive_sha256"] == m2_pilot.EXPECTED_ARCHIVE, "M1 parent archive identity differs")
    succ_request = copy.deepcopy(request)
    succ_request["version"] = "0.1.1"
    succ_request["body"] = SUCCESSOR_BODY
    built2 = core.build(succ_request, root / "res", root / "successor")
    successor = root / "successor.zip"
    core.package(succ_request, built2, successor)
    return parent.read_bytes(), successor.read_bytes()


def failure_evidence():
    obs = core.read_regular(M2_OBSERVATIONS)
    record = json.loads(obs)
    core.require(record["dataset_hash"] == M2_DATASET, "M2 observation record does not match the frozen dataset")
    sides = {k: record["sides"][k] for k in ("boundary.baseline", "boundary.candidate")}
    for side in sides.values():
        core.require(side["review"]["scores"][2]["value"] == 1, "M2 boundary failure not present in the record")
    return {"m2-fresh-observations.json": obs,
            "m2-boundary-candidate-output.txt": sides["boundary.candidate"]["output_text"].encode("utf-8"),
            "m2-boundary-baseline-output.txt": sides["boundary.baseline"]["output_text"].encode("utf-8")}


def prepare(output):
    out = core.new_destination(output, core.ROOT)
    out.mkdir()
    dataset = routing_dataset()
    plan = routing_plan(dataset)
    routing = act.Routing(act.initialize(dataset, plan, out / "routing"))
    with tempfile.TemporaryDirectory() as temp:
        parent, successor = parent_and_successor(temp)
    case = repair.RepairCase.open(
        out / "repair", case_id="asc-m3-r2-meeting-notes", failed_case="m2-downstream-pilot-fresh.boundary",
        parent_archive=parent, failure_evidence=failure_evidence(),
        scope={"files": [], "skill_body": True, "skill_description": False},
        protected_text=["name: meeting-notes", "Decisions", "Actions", "Questions", "three bullets"],
        affected_tests=["boundary"], protected_regressions=["ordinary", "labels-and-order"],
        mode="fresh-external", authorization={"status": "pending", "reference": None})
    record = case.propose(ROOT_CAUSE, successor, "0.1.1")
    return {"workspace": str(out), "routing": {"dataset_hash": dataset["content_hash"], "plan_hash": plan["plan_hash"],
            "queries": len(dataset["queries"]), "candidates": sorted(routing.candidates()), "authorization": "pending",
            "max_executions": R1_CEILING, "executions_recorded": len(routing.decisions())},
            "repair": {"parent_release": case.case["parent_release"], "successor_sha256": core.digest(successor),
                       "case_hash": case.case["case_hash"], "diff_sha256": record["diff_ref"]["sha256"],
                       "disposition": record["disposition"], "reproduction": "not yet run", "authorization": "pending",
                       "max_executions": R2_CEILING, "lab_dataset_hash": M2_DATASET},
            "model_executions": 0}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workspace", type=Path)
    a = p.parse_args(argv)
    try:
        print(core.canonical(prepare(a.workspace)).decode(), end="")
        return 0
    except (core.Rejected, OSError, ValueError, TypeError, KeyError) as exc:
        print("M3 pilot rejected: " + (str(exc) if isinstance(exc, core.Rejected) else type(exc).__name__), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
