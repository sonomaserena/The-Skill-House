#!/usr/bin/env python3
"""Run the frozen script-level cases against outputs/cast-list/scripts/cast_list.py.
Writes one result file per case to tests/results/ holding exit code, stderr,
actual output and the verdict for each frozen check."""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "cast-list" / "scripts" / "cast_list.py"
C, E, R = HERE / "cases", HERE / "expected", HERE / "results"

CASES = [
    ("exec-01", "exec-01-sample.csv", [], 0, "exec-01-sample.md", [], 0),
    ("exec-02", "exec-02-boundary.csv", ["--title", "Cast of the Sauls Country"], 0, "exec-02-boundary.md",
     ["ignored extra column(s): notes", "line 5: birth_year 'c. 1890' is not a whole year",
      "line 6: birth_year is blank", "line 9: town is blank", "'Apex', 'apex'"], 5),
    ("exec-03", "exec-03-missing-column.csv", [], 1, None, ["missing required column(s): birth_year"], None),
    ("exec-04", "exec-04-header-only.csv", [], 0, "exec-04-header-only.md", ["no character rows found"], 1),
]

def main():
    R.mkdir(exist_ok=True)
    failures = 0
    for cid, src, extra, want_exit, expected, needles, n_warn in CASES:
        out = R / f"{cid}.out.md"
        out.unlink(missing_ok=True)
        p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(C / src), "-o", str(out), *extra],
                           capture_output=True, text=True)
        checks = [("exit code == %d" % want_exit, p.returncode == want_exit)]
        actual = out.read_text(encoding="utf-8") if out.exists() else None
        if expected:
            checks.append(("output == expected/" + expected, actual == (E / expected).read_text(encoding="utf-8")))
        else:
            checks.append(("no output file written", actual is None))
        for n in needles:
            checks.append(("stderr contains %r" % n, n in p.stderr))
        if n_warn is not None:
            got = sum(1 for l in p.stderr.splitlines() if l.startswith("warning:"))
            checks.append(("warning count == %d (got %d)" % (n_warn, got), got == n_warn))
        ok = all(v for _, v in checks)
        failures += not ok
        report = [f"case: {cid}", f"input: tests/cases/{src}", f"args: {extra}",
                  f"exit: {p.returncode}", f"verdict: {'PASS' if ok else 'FAIL'}", "checks:"]
        report += [f"  [{'x' if v else ' '}] {name}" for name, v in checks]
        report += ["stderr:", p.stderr.rstrip() or "(empty)", "output:", actual if actual is not None else "(no file)"]
        (R / f"{cid}.result.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
        print(cid, "PASS" if ok else "FAIL")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
