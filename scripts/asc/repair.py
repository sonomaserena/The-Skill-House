"""ASC M3: root-cause repair records, scoped successor diffs, targeted retests and a two-cycle stop.

A repair case binds a failed result and its parent release by hash, records whether
the failure was reproduced, accepts at most two successor proposals that stay inside
the approved scope, requires a bound result for every affected and protected test,
and stops after two unsuccessful cycles with a narrowed claim. Records are write-once.
No model calls, subprocess runners, installation or QEP mutation.
"""
from __future__ import annotations

import argparse
import copy
import difflib
import io
import json
from pathlib import Path
import stat
import sys
import zipfile

from scripts.asc import construction as core

VERSION = "2.0.0-m3"
require = core.require
Rejected = core.Rejected
digest = core.digest
canonical = core.canonical
MAX_CYCLES = 2
RETEST_STATUSES = {"passed", "failed", "pending", "blocked"}
MODES = {"synthetic", "fresh-external"}
REPRODUCTION = {"reproduced", "not_reproduced", "not_attempted"}


def text(value):
    require(isinstance(value, str) and value.strip(), "required text missing")
    return value


def load(path):
    return core.strict_json(core.read_regular(path).decode("utf-8"))


def write_once(path, value):
    p = core.no_links(path)
    require(p.parent.is_dir() and not p.exists(), "record already exists; preserve the original")
    with p.open("xb") as stream:
        stream.write(value if isinstance(value, bytes) else canonical(value))


def archive_files(data):
    """Read a skill archive into {relative path: bytes} with the House safety rules."""
    require(isinstance(data, bytes) and 0 < len(data) <= core.TOTAL_LIMIT, "archive missing or too large")
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        raise Rejected("not a ZIP archive") from None
    with z:
        entries = z.infolist()
        core.collision_check([i.filename for i in entries])
        files = {}
        for i in entries:
            mode = i.external_attr >> 16
            require(not i.is_dir() and stat.S_IFMT(mode) in {0, stat.S_IFREG} and not i.flag_bits & 1, "unsafe archive entry")
            core.safe_rel(i.filename)
            require(i.file_size <= core.LIMIT, "archive member too large")
            files[i.filename] = z.read(i)
    require(files and len(files) <= core.MAX_FILES, "archive empty or too many members")
    return files


def skill_parts(data):
    meta, body, _ = core.front(data)
    return meta, body


def validate_scope(scope, protected_text):
    require(isinstance(scope, dict) and set(scope) == {"files", "skill_body", "skill_description"}, "invalid approved scope")
    require(isinstance(scope["files"], list) and all(isinstance(x, str) for x in scope["files"]), "invalid scoped files")
    require(type(scope["skill_body"]) is bool and type(scope["skill_description"]) is bool, "invalid scope flags")
    require(scope["files"] or scope["skill_body"] or scope["skill_description"], "approved scope is empty")
    for path in scope["files"]:
        core.safe_rel(path)
    require(isinstance(protected_text, list) and all(isinstance(x, str) and x for x in protected_text), "invalid protected text")
    return scope


def scoped_diff(parent, successor, scope, protected_text):
    """Return (unified diff bytes, changed paths) or reject a change outside scope."""
    validate_scope(scope, protected_text)
    changed = sorted(p for p in set(parent) | set(successor) if parent.get(p) != successor.get(p))
    require(changed, "successor is identical to parent; nothing to retest")
    for p in changed:
        if p in scope["files"]:
            continue
        require(p in parent and p in successor, "added or removed file outside approved scope: " + p)
        require(p.endswith("SKILL.md"), "file change outside approved scope: " + p)
        old_meta, old_body = skill_parts(parent[p])
        new_meta, new_body = skill_parts(successor[p])
        others = lambda m: {k: v for k, v in m.items() if k != "description"}
        require(others(old_meta) == others(new_meta), "protected frontmatter changed: " + p)
        require(old_meta.get("description") == new_meta.get("description") or scope["skill_description"],
                "description change outside approved scope: " + p)
        require(old_body == new_body or scope["skill_body"], "body change outside approved scope: " + p)
    for needle in protected_text:
        for p, data in parent.items():
            if needle.encode() in data:
                require(needle.encode() in successor.get(p, b""), "protected text removed from " + p + ": " + needle)
    lines = []
    for p in changed:
        old = parent.get(p, b"").decode("utf-8", errors="replace").splitlines(keepends=True)
        new = successor.get(p, b"").decode("utf-8", errors="replace").splitlines(keepends=True)
        lines.extend(difflib.unified_diff(old, new, fromfile="parent/" + p, tofile="successor/" + p))
    return "".join(lines).encode("utf-8"), changed


class RepairCase:
    def __init__(self, root):
        self.root = core.no_links(root)
        require(not self.root.is_relative_to(core.ROOT), "use isolated external workspace")
        self.case = load(self.root / "case.json")
        require(self.case["case_hash"] == digest(canonical({k: v for k, v in self.case.items() if k != "case_hash"})), "repair case changed")
        self.parent = archive_files(core.read_regular(self.root / "parent.bin"))
        require(digest(core.read_regular(self.root / "parent.bin")) == self.case["parent_release"], "parent release changed")

    @staticmethod
    def open(output, *, case_id, failed_case, parent_archive, failure_evidence, scope, protected_text, affected_tests,
             protected_regressions, mode, authorization):
        for v in (case_id, failed_case):
            text(v)
        require(mode in MODES, "invalid mode")
        require(isinstance(failure_evidence, dict) and failure_evidence, "failed evidence required")
        require(isinstance(affected_tests, list) and affected_tests and isinstance(protected_regressions, list) and protected_regressions,
                "affected tests and protected regressions are both required")
        tests = affected_tests + protected_regressions
        require(len(tests) == len(set(tests)) and all(isinstance(t, str) and t for t in tests), "test IDs must be unique")
        require(isinstance(authorization, dict) and set(authorization) == {"status", "reference"} and
                authorization["status"] in {"pending", "granted"} and
                (authorization["status"] == "granted") == isinstance(authorization["reference"], str), "invalid authorization record")
        archive_files(parent_archive)
        validate_scope(scope, protected_text)
        out = core.new_destination(output, core.ROOT)
        out.mkdir()
        for name in ("evidence", "cycles", "results", "diffs", "successors"):
            (out / name).mkdir()
        write_once(out / "parent.bin", parent_archive)
        refs = []
        for name, data in sorted(failure_evidence.items()):
            core.safe_rel(name)
            require(isinstance(data, bytes) and data, "evidence bytes required")
            core.scan_bytes(data)
            write_once(out / "evidence" / name, data)
            refs.append({"path": "evidence/" + name, "sha256": digest(data)})
        case = {"schema_version": 1, "kind": "repair_case", "id": case_id, "failed_case": failed_case,
                "parent_release": digest(parent_archive), "evidence_refs": refs, "approved_scope": scope,
                "protected_text": protected_text, "affected_tests": affected_tests, "protected_regressions": protected_regressions,
                "mode": mode, "authorization": authorization, "max_cycles": MAX_CYCLES}
        case["case_hash"] = digest(canonical(case))
        write_once(out / "case.json", case)
        return RepairCase(out)

    # ---------------------------------------------------------- authorization
    def grant(self, reference, max_executions, granted_by, statement):
        """Record a founder authorization against the unchanged frozen case, once.

        The case keeps its frozen hash and its pending field; the grant is a separate
        write-once record bound to that hash, so the identity the founder approved is
        the identity that runs.
        """
        require(self.case["mode"] != "synthetic", "synthetic cases need no execution authorization")
        require(self.case["authorization"]["status"] == "pending", "case already carries its authorization")
        for v in (reference, granted_by, statement):
            text(v)
        require(type(max_executions) is int and max_executions > 0, "invalid execution ceiling")
        rec = {"schema_version": 1, "kind": "repair_authorization", "case_hash": self.case["case_hash"], "reference": reference,
               "max_executions": max_executions, "max_cost": 0, "granted_by": granted_by, "statement": statement}
        write_once(self.root / "authorization.json", rec)
        return rec

    def authorization(self):
        a = self.case["authorization"]
        p = self.root / "authorization.json"
        if a["status"] == "granted" or not p.exists():
            return a
        g = load(p)
        require(set(g) == {"schema_version", "kind", "case_hash", "reference", "max_executions", "max_cost", "granted_by", "statement"}
                and g["kind"] == "repair_authorization" and g["max_cost"] == 0, "invalid authorization record")
        require(g["case_hash"] == self.case["case_hash"], "authorization bound to another case")
        return {"status": "granted", "reference": g["reference"]}

    # ---------------------------------------------------------- helpers
    def _authorized(self, reference):
        if self.case["mode"] == "synthetic":
            return
        a = self.authorization()
        require(a["status"] == "granted", "execution authorization pending; separate founder authorization required")
        require(reference == a["reference"], "authorization reference does not match the case")

    def _store(self, folder, name, data):
        require(isinstance(data, bytes) and data, "evidence bytes required")
        core.scan_bytes(data)
        path = self.root / folder / name
        write_once(path, data)
        return {"path": folder + "/" + name, "sha256": digest(data)}

    def reproduction(self):
        p = self.root / "reproduction.json"
        return load(p) if p.exists() else None

    def cycles(self):
        out = []
        for n in range(1, MAX_CYCLES + 1):
            p = self.root / "cycles" / ("cycle-%d.json" % n)
            if p.exists():
                c = load(p)
                c["conclusion"] = load(self.root / "cycles" / ("cycle-%d.conclusion.json" % n)) if (self.root / "cycles" / ("cycle-%d.conclusion.json" % n)).exists() else None
                out.append(c)
        return out

    def stopped(self):
        p = self.root / "narrowed-claim.json"
        return load(p) if p.exists() else None

    # ---------------------------------------------------------- steps
    def reproduce(self, status, observation, evidence=None, authorization=None):
        require(self.reproduction() is None, "reproduction already recorded; preserve it")
        require(status in REPRODUCTION, "invalid reproduction status")
        text(observation)
        ref = None
        if status != "not_attempted":
            self._authorized(authorization)
            ref = self._store("evidence", "reproduction.bin", evidence)
        rec = {"schema_version": 1, "status": status, "observation": observation, "evidence": ref, "mode": self.case["mode"]}
        write_once(self.root / "reproduction.json", rec)
        return rec

    def propose(self, root_cause, successor_archive, successor_version):
        require(self.stopped() is None, "two unsuccessful repair cycles; stopped with a narrowed claim")
        cycles = self.cycles()
        require(all(c["conclusion"] is not None for c in cycles), "previous cycle awaits its retest")
        require(not any(c["conclusion"]["outcome"] == "resolved" for c in cycles), "repair already resolved")
        n = len(cycles) + 1
        require(n <= MAX_CYCLES, "two unsuccessful repair cycles; stop and narrow the claim")
        text(root_cause); text(successor_version)
        successor = archive_files(successor_archive)
        diff, changed = scoped_diff(self.parent, successor, self.case["approved_scope"], self.case["protected_text"])
        succ_ref = self._store("successors", "cycle-%d.bin" % n, successor_archive)
        diff_ref = self._store("diffs", "cycle-%d.diff" % n, diff)
        repro = self.reproduction()
        record = {"schema_version": 1, "kind": "repair_record", "id": "%s.cycle-%d" % (self.case["id"], n),
                  "failed_case": self.case["failed_case"], "root_cause": root_cause, "evidence_refs": self.case["evidence_refs"],
                  "diff_ref": diff_ref, "approved_scope": json.dumps(self.case["approved_scope"], sort_keys=True),
                  "parent_release": self.case["parent_release"], "successor_version": successor_version,
                  "affected_tests": self.case["affected_tests"], "protected_regressions": self.case["protected_regressions"],
                  "repair_cycle": n, "disposition": "retest_pending" if repro and repro["status"] == "reproduced" else "proposed"}
        core.contract(record, "repair_record")
        write_once(self.root / "cycles" / ("cycle-%d.json" % n),
                   {**record, "successor_sha256": succ_ref["sha256"], "successor_ref": succ_ref, "changed_paths": changed,
                    "root_cause_status": "hypothesis until the targeted retest resolves it"})
        return record

    def retest(self, cycle, results, authorization=None):
        cycles = self.cycles()
        require(1 <= cycle <= len(cycles), "unknown cycle")
        c = cycles[cycle - 1]
        require(c["conclusion"] is None, "cycle already concluded; preserve its results")
        self._authorized(authorization)
        expected = c["affected_tests"] + c["protected_regressions"]
        require(isinstance(results, list) and sorted(r.get("test") for r in results if isinstance(r, dict)) == sorted(expected),
                "every affected test and protected regression needs exactly one result; criteria cannot be dropped")
        for r in results:
            require(set(r) == {"test", "status", "successor_sha256", "evidence", "observation"}, "invalid retest result")
            require(r["status"] in RETEST_STATUSES, "invalid retest status")
            require(r["successor_sha256"] == c["successor_sha256"], "result not bound to this successor")
            text(r["observation"])
        stored = []
        for r in results:
            ref = self._store("results", "cycle-%d.%s.bin" % (cycle, r["test"]), r["evidence"])
            stored.append({"test": r["test"], "status": r["status"], "evidence": ref, "observation": r["observation"],
                           "protected": r["test"] in c["protected_regressions"]})
        statuses = [s["status"] for s in stored]
        repro = self.reproduction()
        if "failed" in statuses:
            outcome = "unsuccessful"
        elif any(x in {"pending", "blocked"} for x in statuses):
            outcome = "blocked"  # frozen plan A08: an incomplete retest blocks the cycle; it never resolves it
        elif not repro or repro["status"] != "reproduced":
            outcome = "blocked"  # an unreproduced failure cannot be shown fixed
        else:
            outcome = "resolved"
        record = {k: v for k, v in c.items() if k in {"schema_version", "kind", "id", "failed_case", "root_cause", "evidence_refs", "diff_ref",
                                                       "approved_scope", "parent_release", "successor_version", "affected_tests",
                                                       "protected_regressions", "repair_cycle"}}
        record["disposition"] = "resolved" if outcome == "resolved" else "blocked"
        core.contract(record, "repair_record")
        conclusion = {"schema_version": 1, "cycle": cycle, "outcome": outcome, "results": stored, "repair_record": record,
                      "protected_failures": [s["test"] for s in stored if s["protected"] and s["status"] == "failed"],
                      "reproduced": bool(repro and repro["status"] == "reproduced")}
        write_once(self.root / "cycles" / ("cycle-%d.conclusion.json" % cycle), conclusion)
        if outcome != "resolved" and cycle == MAX_CYCLES:
            self._stop()
        return conclusion

    def _stop(self):
        cycles = self.cycles()
        outcomes = [c["conclusion"]["outcome"] for c in cycles]
        status = ("stopped_after_two_unsuccessful_cycles" if all(o == "unsuccessful" for o in outcomes)
                  else "stopped_after_two_unresolved_cycles")
        rec = {"schema_version": 1, "status": status, "first_failure": self.case["evidence_refs"],
               "failed_case": self.case["failed_case"], "parent_release": self.case["parent_release"],
               "cycles": [{"cycle": c["repair_cycle"], "successor_sha256": c["successor_sha256"], "diff": c["diff_ref"],
                           "root_cause": c["root_cause"], "outcome": c["conclusion"]["outcome"]} for c in cycles],
               "narrowed_claim": "The failure in %s is not repaired within the approved scope; claims about that behavior are withdrawn "
                                 "or narrowed, and the parent release stays the reference. No third change without new authorization."
                                 % self.case["failed_case"],
               "criteria_changed": False}
        write_once(self.root / "narrowed-claim.json", rec)
        return rec

    def status(self):
        cycles = self.cycles()
        return {"case": self.case["id"], "parent_release": self.case["parent_release"], "reproduction": self.reproduction(),
                "cycles": [{"cycle": c["repair_cycle"], "disposition": c["disposition"], "successor_sha256": c["successor_sha256"],
                            "outcome": c["conclusion"]["outcome"] if c["conclusion"] else "retest pending"} for c in cycles],
                "stopped": self.stopped() is not None, "authorization": self.authorization()["status"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("probe")
    st = sub.add_parser("status"); st.add_argument("workspace", type=Path)
    a = parser.parse_args(argv)
    try:
        if a.op == "probe":
            value = {"version": VERSION, "max_cycles": MAX_CYCLES, "live_execution": "unsupported", "model_calls": 0}
        else:
            value = RepairCase(a.workspace).status()
        print(canonical(value).decode(), end="")
        return 0
    except (Rejected, OSError, ValueError, TypeError, KeyError, UnicodeError) as exc:
        print("ASC repair rejected: " + (str(exc) if isinstance(exc, Rejected) else type(exc).__name__), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
