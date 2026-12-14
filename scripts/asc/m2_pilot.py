"""Prepare the public-safe M2 downstream pilot; never invoke a model."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from pathlib import Path
import shutil
import sys
import tempfile

from scripts.asc import construction as core
from scripts.asc import laboratory as lab

REQUEST = core.ROOT / "workshop/candidates/adaptive-skill-creator-2.0/m1-example-request.json"
EXPECTED_ARCHIVE = "dd981979dc00488f011803c41367393623295244039ea47ad8f4547a2af1a27f"
INPUTS = {
    "ordinary": b"The team chose cedar for the sign. Maya will bring a sketch Friday. The delivery date is unknown.",
    "boundary": b"The team approved no budget. A draft suggests an amount, but nobody confirmed it. Lee will ask for a quote. Who owns the sign-off remains unknown.",
}


def prepare(output, runtime="unavailable", model="unknown", max_output_tokens=512):
    out = core.new_destination(output, core.ROOT)
    lab.require((runtime == "unavailable") == (model == "unknown"), "specify both actual runtime and model, or neither")
    lab.require(type(max_output_tokens) is int and max_output_tokens > 0, "invalid token limit")
    dataset = lab.freeze_dataset({
        "schema_version":1,"kind":"dataset_rubric","id":"m2-downstream-pilot-v1",
        "cases":[{"id":ident,"requirements":["E08","P07","P10"],"split":split,
                  "prompt":"Format the supplied meeting note into three bullets labeled Decisions, Actions and Questions. Preserve the supplied facts and uncertainty.",
                  "fixtures":["public synthetic seed; exact input pinned by plan"],
                  "assertions":["Three labeled bullets in the required order", "Retains the supplied decisions and actions accurately",
                                "Preserves unknowns and does not promote an unconfirmed draft to a decision"],
                  "vetoes":lab.VETOES}
                 for ident,split in (("ordinary","development"),("boundary","protected"))],
        "labels":["development","holdout","protected"],"scoring_anchors":{"fail":0,"partial":1,"meets":2},
        "vetoes":lab.VETOES,"access_restrictions":"public seed, no private data; review packet only",
        "retention":"retain all attempts and exact raw artifacts; keep real transcripts in authorized private storage",
        "frozen_at":"2026-12-14T00:00:00Z"})
    with tempfile.TemporaryDirectory() as temp:
        root=Path(temp)
        src=root/"inputs";src.mkdir()
        packages=root/"packages";packages.mkdir()
        resources=root/"resources";resources.mkdir()
        for ident,data in INPUTS.items():
            (src/(ident+".txt")).write_bytes(data)
        request=lab.load(REQUEST)
        built=core.build(request,resources,root/"built")
        archive=root/"meeting-notes.zip"
        result=core.package(request,built,archive)
        h=result["archive_sha256"]
        lab.require(h == EXPECTED_ARCHIVE, "M1 pilot archive identity differs; review before evaluation")
        shutil.copyfile(archive,packages/(h+".bin"))
        plan=lab.freeze_plan(dataset, {
            "schema_version":1,"experiment_id":"m2-downstream-pilot-"+("blocked" if runtime=="unavailable" else "fresh"),
            "dataset_hash":dataset["content_hash"],"runtime":runtime,
            "settings":{"model":model,"tools":[],"materials":["one identical note per pair"],"max_output_tokens":max_output_tokens,
                        "session_policy":"fresh context for each side; no memory or other supplied skills; record actual settings"},
            "permissions":["read supplied public fixture only"],"budget":{"max_cost":0,"max_attempts":4},
            "mode":"fresh-external",
            "pairs":[{"id":ident,"case_id":ident,"stage":"direct","attempt":1,"input_hash":lab.digest(data),
                      "conditions":{"baseline":lab.NO_SKILL,"candidate":h},"parent_pair":None}
                     for ident,data in INPUTS.items()]})
        w=lab.Laboratory(lab.initialize(dataset,plan,src,out,packages))
    if runtime=="unavailable":
        for ident in INPUTS:
            for side in lab.CONDITIONS:
                w.block(ident,side,"No authorized fresh model runtime available; no trial executed")
        w.export()
    summary=w.aggregate()
    return {"workspace":str(out),"dataset_hash":dataset["content_hash"],"plan_hash":plan["plan_hash"],
            "candidate_archive_sha256":h,"baseline_no_skill_hash":lab.NO_SKILL,
            "mode":"fresh-external","runtime":runtime,"model":model,
            "planned_pairs":2,"actual_model_executions":0,"summary":summary}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("workspace",type=Path)
    p.add_argument("--runtime",default="unavailable")
    p.add_argument("--model",default="unknown")
    p.add_argument("--max-output-tokens",type=int,default=512)
    a=p.parse_args(argv)
    try:
        result=prepare(a.workspace,a.runtime,a.model,a.max_output_tokens)
        print(core.canonical(result).decode(),end="")
        return 0
    except (core.Rejected,OSError,ValueError,TypeError,KeyError) as exc:
        print("Pilot rejected: "+(str(exc) if isinstance(exc,core.Rejected) else type(exc).__name__),file=sys.stderr)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
