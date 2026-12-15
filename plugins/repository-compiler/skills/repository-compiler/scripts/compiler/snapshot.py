"""Read only committed objects. No checkout, filters, submodule traversal or execution."""

import re
import subprocess as sp
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory


def require(ok, message):
    if not ok:
        raise ValueError(message)


@contextmanager
def source(repo):
    if re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/?", repo):
        with TemporaryDirectory() as d:
            sp.run(["git", "clone", "--bare", "--quiet", "--", repo, d], check=True)
            yield Path(d)
    else:
        p = Path(repo).resolve(strict=True)
        require(p.is_dir(), "Expected repository directory or GitHub HTTPS URL")
        yield p


class Snapshot:
    def __init__(self, root, ref):
        self.root = root
        self.cmd = [
            "git",
            "--no-replace-objects",
            "-c",
            "core.hooksPath=/dev/null",
            "-c",
            "core.fsmonitor=false",
            "-C",
            str(root),
        ]
        require(
            not self.git("rev-parse", "--show-prefix").strip(),
            "Use the repository root",
        )
        self.rev = (
            self.git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}")
            .decode()
            .strip()
        )
        self.tree = self.git("rev-parse", self.rev + "^{tree}").decode().strip()
        self.rows = {}
        self.dirs = {}
        raw = self.git("ls-tree", "--full-tree", "-rtzl", self.rev)
        for item in raw.split(b"\0")[:-1]:
            header, name = item.split(b"\t", 1)
            mode, kind, oid, size = header.decode().split()
            path = name.decode("utf8", "surrogateescape")
            if kind == "tree":
                self.dirs[path] = oid
            else:
                self.rows[path] = dict(
                    path=path,
                    mode=mode,
                    type=kind,
                    oid=oid,
                    bytes=None if size == "-" else int(size),
                )
        self.generated = set()
        for p in self.rows:
            if p.split("/")[-1] == ".repository-compiler.json":
                parent = p[: -len(".repository-compiler.json")]
                # A marker alone cannot suppress unrelated files.
                import json

                if (self.rows[p]["bytes"] or 0) > 8_000_000:
                    continue
                try:
                    mark = json.loads(self.git("cat-file", "blob", self.rows[p]["oid"]))
                    if mark.get("generator") == "repository-compiler" and isinstance(
                        mark["files"], dict
                    ):
                        self.generated.add(p)
                        self.generated.update(
                            parent + k for k in mark["files"] if parent + k in self.rows
                        )
                except (KeyError, AttributeError, ValueError):
                    pass

    def git(self, *args):
        return sp.check_output([*self.cmd, *args])

    def origins(self):
        # Replay first-parent changes for stable IDs across Git-recognised resource moves.
        fields = self.git(
            "log",
            "--first-parent",
            "--format=",
            "--name-status",
            "-z",
            "--diff-filter=RAD",
            "-M50%",
            "-l500",
            self.rev,
        ).split(b"\0")
        events = []
        it = iter(fields)
        for status in it:
            if not status:
                continue
            path = next(it).decode("utf8", "surrogateescape")
            target = (
                next(it).decode("utf8", "surrogateescape")
                if status.startswith(b"R")
                else None
            )
            events.append((path, target))
        origins = {}
        for p, q in reversed(events):
            original = origins.pop(p, p)
            if q:
                origins[q] = original
        return origins

    def blobs(self, oids):
        with sp.Popen(
            [*self.cmd, "cat-file", "--batch"], stdin=sp.PIPE, stdout=sp.PIPE
        ) as proc:
            try:
                for oid in sorted(oids):
                    proc.stdin.write(oid.encode() + b"\n")
                    proc.stdin.flush()
                    head = proc.stdout.readline().split()
                    require(
                        len(head) == 3 and head[1] == b"blob", f"Missing object {oid}"
                    )
                    data = proc.stdout.read(int(head[2]))
                    require(proc.stdout.read(1) == b"\n", f"Incomplete object {oid}")
                    yield oid, data
            finally:
                proc.stdin.close()
                proc.stdout.close()
        require(proc.returncode == 0, "Git object read failed")
