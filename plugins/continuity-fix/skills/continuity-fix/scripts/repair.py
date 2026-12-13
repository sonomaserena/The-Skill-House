"""Stage verified UTF-8 continuity repairs as a new tree of corrected copies."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import tempfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def corrected(source, job):
    before, after = job["before_sha256"], job["after_sha256"]
    if before == after or not all(re.fullmatch(r"[0-9a-f]{64}", h) for h in (before, after)):
        raise ValueError("expected distinct SHA-256 digests")
    if digest(source) == after:
        return source
    if digest(source) != before:
        raise ValueError("input changed since review")
    body = source.decode("utf-8")
    spans = []
    for edit in job["edits"]:
        old, new = edit["old"], edit["new"]
        start = body.find(old)
        if not old or start < 0 or body.find(old, start + 1) >= 0 or old == new:
            raise ValueError("edit requires unique, nonempty original context")
        spans.append((start, start + len(old), new))
    boundary = len(body)
    for start, end, replacement in sorted(spans, reverse=True):
        if end > boundary:
            raise ValueError("overlapping edits")
        body = body[:start] + replacement + body[end:]
        boundary = start
    result = body.encode("utf-8")
    if digest(result) != after:
        raise ValueError("result differs from reviewed target")
    return result


def run(args):
    root = args.source.resolve(strict=True)
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    if not isinstance(plan, list) or not plan:
        raise ValueError("plan must contain file jobs")
    results = {}
    changed = 0
    for job in plan:
        path = Path(job["path"])
        if path.is_absolute() or not path.parts or any(p in ("..", ".git") for p in path.parts):
            raise ValueError("invalid project-relative path")
        if path in results:
            raise ValueError("duplicate target")
        source = root / path
        if source.resolve(strict=True) != source or not source.is_file():
            raise ValueError("expected a regular file without symlinks")
        original = source.read_bytes()
        try:
            result = corrected(original, job)
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from error
        results[path] = result
        if result != original:
            changed += 1
            lines = difflib.unified_diff(original.decode().splitlines(), result.decode().splitlines(),
                                         f"a/{path}", f"b/{path}", lineterm="")
            print("\n".join(lines))
    print(f"{changed} of {len(results)} reviewed files require edits.")
    if not args.output or not changed:
        return
    output = args.output.absolute()
    if output.exists() or output.is_symlink():
        raise ValueError("choose an unused output directory")
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        staged = Path(temp) / "corrected"
        for path, data in results.items():
            target = staged / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            if target.read_bytes() != data:
                raise ValueError(f"{path}: read-back failed")
        staged.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, help="publish copies to a fresh directory")
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Repair stopped: {exc}\n")
