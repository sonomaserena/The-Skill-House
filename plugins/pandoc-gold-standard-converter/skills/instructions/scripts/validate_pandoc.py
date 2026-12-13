#!/usr/bin/env python3
"""Run reproducible *mechanical* Pandoc QA. Source parity is a separate human/model gate.

Exit 0 only when no executed mechanical step failed or needs review.
A generated DOCX is a structural smoke artifact, not a visually reviewed DOCX.
"""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
V = ROOT / "validation"
READER = ("markdown+yaml_metadata_block+fenced_divs+bracketed_spans+definition_lists+"
          "footnotes+pipe_tables+table_captions+implicit_figures+link_attributes+"
          "header_attributes+fenced_code_attributes+citations")

def task(cmd):
    try:
        p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, timeout=120)
        return dict(ok=p.returncode == 0, returncode=p.returncode,
                    command=[str(c) for c in cmd], stderr=p.stderr.strip(),
                    stdout=p.stdout.strip()[:400])
    except (OSError, subprocess.TimeoutExpired) as e:
        return dict(ok=False, returncode=None, command=[str(c) for c in cmd], stderr=str(e), stdout="")

def step(status, evidence=None):
    return dict(status=status, evidence=evidence or "")

def ast_payload(path):
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    doc.pop("pandoc-api-version", None)
    return doc

def ast_count(obj, counter):
    if isinstance(obj, dict):
        kind = obj.get("t")
        if kind:
            counter[kind] = counter.get(kind, 0) + 1
        for val in obj.values():
            ast_count(val, counter)
    elif isinstance(obj, list):
        for val in obj:
            ast_count(val, counter)
    return counter

def docx_well_formed(path):
    try:
        with zipfile.ZipFile(path) as z:
            needed = {"[Content_Types].xml", "word/document.xml"}
            if not needed.issubset(set(z.namelist())):
                return False, "DOCX archive lacks required document parts."
            import xml.etree.ElementTree as ET
            ET.fromstring(z.read("word/document.xml"))
            return True, "DOCX package and main document XML parse successfully; visual/content review not performed."
    except Exception as e:
        return False, str(e)

def write_report(out_dir, report):
    (out_dir / "mechanical_qa.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    rows = ["# Pandoc Mechanical QA Report", "",
            f"Input: `{report['input']}`", f"Pandoc: `{report['pandoc']}`", "",
            "| Gate | Status | Observation |", "| --- | --- | --- |"]
    for n in range(9):
        item = report["gates"][str(n)]
        evidence = str(item["evidence"]).replace("|", "\\|").replace("\n", " ")[:260]
        rows.append(f"| {n} | {item['status']} | {evidence} |")
    rows += ["", f"**Mechanical status:** {report['mechanical_status']}",
             "", "Gates 0–2 require independent source inspection and semantic parity. "
             "Gate 7 needs output inspection beyond file generation for full acceptance. "
             "Do not promote this normalized candidate to gold-standard solely from this report.", ""]
    (out_dir / "mechanical_qa.md").write_text("\n".join(rows), encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--pandoc", default="pandoc", help="Pandoc executable; use nonexistent path to simulate missing capability.")
    parser.add_argument("--skip-docx", action="store_true")
    parser.add_argument("--reference-doc", type=Path, help="Only if explicitly supplied/authorized and exists.")
    args = parser.parse_args()
    out = args.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    src = args.input.resolve()
    report = {
        "input": str(src), "pandoc": args.pandoc, "reader": READER,
        "gates": {str(i): step("Not executed", "Not an automated source-parity check." if i <= 2 else "") for i in range(9)},
        "commands": [], "artifacts": {}, "mechanical_status": "Not executed",
    }
    if not src.is_file():
        report["gates"]["3"] = step("Failed", "Input file is missing.")
        report["mechanical_status"] = "Failed"
        write_report(out, report)
        return 2
    pandoc = shutil.which(args.pandoc) if os.path.sep not in args.pandoc else (args.pandoc if Path(args.pandoc).exists() else None)
    if not pandoc:
        for n in range(3, 9):
            report["gates"][str(n)] = step("Not executed", f"Pandoc executable unavailable: {args.pandoc}")
        report["mechanical_status"] = "Not executed"
        write_report(out, report)
        print(out / "mechanical_qa.md")
        return 0
    report["pandoc"] = task([pandoc, "--version"])["stdout"].splitlines()[0]
    pre = out / "source.ast.json"
    parsed = task([pandoc, src, f"--from={READER}", "--to=json", "--fail-if-warnings", "-o", pre])
    report["commands"].append(parsed)
    report["gates"]["3"] = step("Passed" if parsed["ok"] else "Failed", parsed["stderr"] or "Pandoc parse exit 0, no warnings.")
    if not parsed["ok"]:
        report["mechanical_status"] = "Failed"
        write_report(out, report)
        return 1
    counts = ast_count(ast_payload(pre), {})
    report["source_ast_counts"] = counts
    filtered = out / "filtered.ast.json"
    filter_cmd = [pandoc, src, f"--from={READER}", "--lua-filter", V / "06_PANDOC_QUALITY_GATE.lua",
                  "--to=json", "-o", filtered]
    fil = task(filter_cmd)
    report["commands"].append(fil)
    warning = "PANDOC QA WARNING" in fil["stderr"]
    report["gates"]["4"] = step("Failed" if not fil["ok"] else "Partial" if warning else "Passed",
                                 fil["stderr"] or "Structural filter passed without warnings.")
    norm = out / "normalized_candidate.md"
    normalized = task([pandoc, src, "--defaults", V / "04_PANDOC_MARKDOWN_DEFAULTS.yaml", "-o", norm])
    report["commands"].append(normalized)
    if normalized["ok"]:
        readback = out / "normalized.ast.json"
        reread = task([pandoc, norm, f"--from={READER}", "--to=json", "--fail-if-warnings", "-o", readback])
        report["commands"].append(reread)
        success = reread["ok"]
        report["gates"]["5"] = step("Passed" if success else "Failed",
                                    "Normalize and reparse completed." if success else (reread["stderr"] or "Reparse failed."))
        if success:
            same = ast_payload(pre) == ast_payload(readback)
            report["gates"]["6"] = step("Passed" if same else "Partial",
                                        "Pre/post AST equal excluding API version." if same else
                                        "AST changed; investigate before promotion.")
            if not same:
                report["normalized_ast_counts"] = ast_count(ast_payload(readback), {})
            report["artifacts"]["normalized_candidate"] = str(norm)
    else:
        report["gates"]["5"] = step("Failed", normalized["stderr"] or "Normalization failed.")
    if args.skip_docx:
        report["gates"]["7"] = step("Not executed", "Explicitly skipped.")
    elif norm.is_file():
        output_docx = out / "smoke_test.docx"
        cmd = [pandoc, norm, "--defaults", V / "05_PANDOC_DOCX_DEFAULTS.yaml", "-o", output_docx]
        if args.reference_doc:
            if args.reference_doc.is_file():
                cmd += ["--reference-doc", args.reference_doc]
            else:
                report["gates"]["7"] = step("Failed", f"Reference DOCX missing: {args.reference_doc}")
                cmd = None
        if cmd:
            smoke = task(cmd)
            report["commands"].append(smoke)
            good, why = docx_well_formed(output_docx) if smoke["ok"] else (False, smoke["stderr"])
            report["gates"]["7"] = step("Partial" if good else "Failed",
                                         why + (" Inspect DOCX rendering/content for full gate." if good else ""))
            if good:
                report["artifacts"]["smoke_test_docx"] = str(output_docx)
    else:
        report["gates"]["7"] = step("Not executed", "No normalized candidate available.")
    report["gates"]["8"] = step("Not executed", "Promotion requires independent source parity and complete gates 0–7.")
    states = [report["gates"][str(i)]["status"] for i in range(3, 8)]
    report["mechanical_status"] = "Failed" if "Failed" in states else ("Partial" if "Partial" in states else
                                 "Not executed" if all(s == "Not executed" for s in states) else "Passed (executed checks only)")
    write_report(out, report)
    print(out / "mechanical_qa.md")
    return 1 if "Failed" in states else 0

if __name__ == "__main__":
    sys.exit(main())
