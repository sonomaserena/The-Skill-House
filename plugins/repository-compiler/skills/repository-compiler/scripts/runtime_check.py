#!/usr/bin/env python3
"""Say whether the bundled Repository Compiler can run here, and on what.

    python3 runtime_check.py              # check this machine only
    python3 runtime_check.py PATH         # also check a repository, clone or .bundle

Prints a JSON report, then one plain line beginning READY or BLOCKED.
Exit 0 when the compiler can run (and PATH, if given, is usable), 1 when
something blocks it, 2 for a usage error. Reads only; never changes anything.
"""
from __future__ import annotations

import importlib
import importlib.metadata
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def git(*args: str, cwd: Path | None = None) -> str | None:
    try:
        out = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, text=True, timeout=60
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return out.stdout.strip() if out.returncode == 0 else None


def check_machine(report: dict, problems: list) -> None:
    v = sys.version_info
    report["python"] = f"{v.major}.{v.minor}.{v.micro}"
    if v < (3, 11):
        problems.append(f"Python {report['python']} is too old; the compiler needs 3.11 or later")

    path = shutil.which("git")
    report["git"] = git("--version") if path else None
    if not report["git"]:
        problems.append(
            "the git program is not available here, so the compiler cannot read a repository "
            "in this environment; use Codex, Claude Code, a computer with Git, or the GitHub "
            "Actions workflow instead"
        )

    for module, wanted in (("yaml", "6.0.3"), ("jsonschema", "4.26.0")):
        name = "PyYAML" if module == "yaml" else module
        try:
            importlib.import_module(module)
            try:
                report[module] = importlib.metadata.version(name)
            except importlib.metadata.PackageNotFoundError:
                report[module] = "present"
        except ImportError:
            report[module] = None
            problems.append(f"{name} is missing; install it with: python3 -m pip install {name}=={wanted}")

    report["engine"] = (HERE / "compiler" / "__main__.py").is_file()
    if not report["engine"]:
        problems.append("the bundled compiler folder is missing beside this script")


def check_repo(target: Path, report: dict, problems: list, notes: list) -> None:
    info: dict = {"path": str(target)}
    report["repository"] = info
    if not target.exists():
        problems.append(f"{target} does not exist")
        return
    if target.is_file():
        if target.suffix == ".bundle" or (git("bundle", "verify", str(target)) is not None):
            info["kind"] = "git bundle"
            problems.append(
                f"{target.name} is a Git bundle; unpack it first with: "
                f"git clone {target} {target.with_suffix('')}  then check that folder"
            )
        elif target.suffix == ".zip":
            info["kind"] = "zip"
            problems.append(
                "this is a ZIP file; unzip it and check the folder. A ZIP made with GitHub's "
                "'Download ZIP' button has no history and cannot be compiled; ask for a Git "
                "bundle (git bundle create NAME.bundle --all) instead"
            )
        else:
            problems.append(f"{target} is a file, not a repository")
        return
    if not report.get("git"):
        return

    bare = git("rev-parse", "--is-bare-repository", cwd=target)
    if bare is None:
        info["kind"] = "not a Git repository"
        problems.append(
            f"{target} is not a Git repository. If it came from an unzipped download, it has no "
            "history (the hidden .git folder is missing); ask for a Git bundle instead"
        )
        return
    info["kind"] = "bare repository" if bare == "true" else "working copy"

    if bare != "true":
        top = git("rev-parse", "--show-toplevel", cwd=target)
        info["root"] = top
        if top and Path(top).resolve() != target.resolve():
            problems.append(f"point the compiler at the repository root, {top}, not a subfolder")

    head = git("rev-parse", "--verify", "HEAD^{commit}", cwd=target)
    info["head"] = head
    if not head:
        problems.append("the repository has no commits yet; there is nothing to compile")
        return
    info["branch"] = git("rev-parse", "--abbrev-ref", "HEAD", cwd=target)

    shallow = git("rev-parse", "--is-shallow-repository", cwd=target)
    info["shallow"] = shallow == "true"
    if info["shallow"]:
        problems.append(
            "this is a shallow clone. Resource identities depend on full history; run "
            "git fetch --unshallow (or clone again without --depth) before compiling"
        )

    if bare != "true":
        status = git("status", "--porcelain", "--untracked-files=normal", cwd=target)
        pending = [line for line in (status or "").splitlines() if line.strip()]
        info["uncommitted_changes"] = len(pending)
        if pending:
            notes.append(
                f"{len(pending)} uncommitted change(s) will be ignored; the compiler reads only "
                f"commit {head[:12]}. Commit first if the library should include them"
            )

    marker_paths = git("ls-files", "*.repository-compiler.json", cwd=target) if bare != "true" else None
    if marker_paths:
        info["committed_libraries"] = marker_paths.splitlines()
        notes.append(
            "a compiled library is already committed in this repository; its files will be "
            "inventoried but excluded from discovery"
        )


def main(argv: list[str]) -> int:
    if len(argv) > 2 or (len(argv) == 2 and argv[1] in ("-h", "--help")):
        print(__doc__)
        return 2
    report: dict = {}
    problems: list = []
    notes: list = []
    check_machine(report, problems)
    if len(argv) == 2:
        check_repo(Path(argv[1]).expanduser(), report, problems, notes)
    report["problems"] = problems
    report["notes"] = notes
    report["run_with"] = (
        f'PYTHONPATH="{HERE}" python3 -m compiler COMMAND REPOSITORY -o OUTPUT_FOLDER'
    )
    print(json.dumps(report, indent=2))
    if problems:
        print("BLOCKED: " + problems[0])
        return 1
    print("READY: the compiler can run here" + (" on this repository" if len(argv) == 2 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
