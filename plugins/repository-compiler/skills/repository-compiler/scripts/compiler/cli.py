"""Compile into a dedicated directory. Treat an existing build as immutable unless verified."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from jsonschema import ValidationError

from .common_place import Profile
from .discovery import inspect
from .records import reconcile
from .render import encode, render
from .snapshot import Snapshot, require, source

MARK = ".repository-compiler.json"
CACHE_VERSION = 2


def digest(data):
    return hashlib.sha256(data).hexdigest()


def existing(dest):
    if not dest.exists():
        return {}
    require(dest.is_dir(), "Output must be a directory")
    paths = set()
    for file in dest.rglob("*"):
        require(not file.is_symlink(), "Refusing symlink in output")
        if file.is_dir():
            continue
        require(file.is_file(), "Unexpected non-file in output")
        paths.add(file.relative_to(dest).as_posix())
    require(MARK in paths, "Choose a new, dedicated output directory")
    mark = json.loads((dest / MARK).read_bytes())
    require(
        mark["generator"] == "repository-compiler"
        and paths == set(mark["files"]) | {MARK},
        "Output file set changed",
    )
    for name, h in mark["files"].items():
        require(
            digest((dest / name).read_bytes()) == h,
            "Edited output: " + name + ". Preserve it and rebuild in a new directory.",
        )
    return mark


def publish(dest, files, old):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "new"
        backup = Path(tmp) / "old"
        for name, data in files.items():
            target = stage / name
            target.parent.mkdir(exist_ok=True, parents=True)
            if old.get("files", {}).get(name) == digest(data):
                os.link(dest / name, target)
            else:
                target.write_bytes(data)
        existing(stage)
        if old:
            require(existing(dest) == old, "Concurrent output modification")
            dest.rename(backup)
        try:
            stage.rename(dest)
        except BaseException:
            if old:
                backup.rename(dest)
            raise


def run(args):
    require(not args.output.is_symlink(), "Refusing symlink destination")
    dest = args.output.resolve()
    with source(args.repo) as root:
        require(
            not dest.is_relative_to(root) and not root.is_relative_to(dest),
            "Output must be outside source repository",
        )
        snap = Snapshot(root, args.ref)
        old = existing(dest)
        if args.command == "check":
            require(old, "No compiled output")
        previous = {}
        if args.command == "update" and old.get("cache_version") == CACHE_VERSION:
            previous = {
                row["path"]: row
                for row in json.loads((dest / "inventory.json").read_bytes())["entries"]
            }
        edits = json.loads((dest / "enrichment.json").read_bytes()) if old else {}
        if args.enrichment:
            patch = json.loads(args.enrichment.read_bytes())
            require(
                isinstance(patch, dict),
                "Expected a mapping of IDs to enrichment records",
            )
            edits.update(patch)
        profile = Profile(snap)
        profile.drift = profile.audit(snap)
        stats = inspect(snap, previous)
        resources, review = reconcile(snap, profile, edits)
        files, counts = render(snap, profile, resources, review, edits)
        mark = dict(
            generator="repository-compiler",
            cache_version=CACHE_VERSION,
            source=snap.rev,
            files={k: digest(v) for k, v in files.items()},
        )
        files[MARK] = encode(mark)
        changes = sorted(
            k
            for k in set(mark["files"]) | set(old.get("files", {}))
            if mark["files"].get(k) != old.get("files", {}).get(k)
        )
        result = dict(
            commit=snap.rev, counts=counts, metadata=stats, changed_outputs=changes
        )
        if args.command == "check":
            require(
                old == mark and (dest / MARK).read_bytes() == files[MARK],
                "Drift: " + str(changes),
            )
        elif args.command != "scan" and old != mark:
            publish(dest, files, old)
        if args.command == "update" and previous:
            result["delta"] = {
                action: sorted(values)
                for action, values in {
                    "added": snap.rows.keys() - previous.keys(),
                    "removed": previous.keys() - snap.rows.keys(),
                    "modified": {
                        p
                        for p in previous.keys() & snap.rows.keys()
                        if any(
                            snap.rows[p][k] != previous[p][k] for k in ("mode", "oid")
                        )
                    },
                }.items()
            }
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command", choices=["compile", "build", "scan", "update", "check"]
    )
    parser.add_argument(
        "repo", help="Git repository root or https://github.com/owner/repo"
    )
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("-o", "--output", type=Path, required=True)
    parser.add_argument(
        "--enrichment", type=Path, help="Merge a JSON patch keyed by resource ID"
    )
    try:
        print(encode(run(parser.parse_args())).decode(), end="")
    except (
        OSError,
        ValueError,
        KeyError,
        subprocess.CalledProcessError,
        ValidationError,
    ) as exc:
        print(f"Compilation failed: {exc}", file=sys.stderr)
        return 1
    return 0
