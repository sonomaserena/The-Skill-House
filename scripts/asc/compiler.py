"""ASC M5: canonical, local structural compilation; no runtime authority."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

from scripts.asc import construction as c

VERSION = "2.0.0-m5"
CONFIG = {"description", "interface", "frontmatter", "dependencies", "notice_paths"}
PROFILES = {
    "generic": {"portable-instructions", "bundled-resources"},
    "codex": {"portable-instructions", "bundled-resources", "codex-interface"},
    "claude": {"portable-instructions", "bundled-resources"},
}
FIDELITY_FIELDS = (
    "intended_effect", "register", "protected_meaning", "canon",
    "deliberate_language", "structural_patterns", "permitted_transformations",
    "delegated_invention", "counterexamples", "uncertainties",
)
LIMITATIONS = [
    "Local structural compilation only; no native execution or activation observed.",
    "Declared feature support does not grant tools, permissions or access.",
    "Text and byte parity are not a behavioral equivalence claim.",
]


def require(ok, message):
    c.require(ok, message)


def unique(values, message):
    require(len(values) == len(set(values)), message)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def validate_v1(ir):
    c.contract(ir, "skill_ir")
    require(ir["schema_version"] == 1 and type(ir["schema_version"]) is int,
            "unsupported preliminary IR version")
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.-]+)?", ir["version"]),
            "invalid skill version")
    ids = [x["id"] for key in ("behaviors", "constraints", "capabilities") for x in ir[key]]
    unique(ids, "duplicate canonical ID")
    unique(ir["acceptance"], "duplicate acceptance ID")
    for item in ir["behaviors"] + ir["constraints"] + [ir["fidelity"]]:
        unique(item["acceptance_ids"], "duplicate acceptance reference")
        require(set(item["acceptance_ids"]) <= set(ir["acceptance"]), "dangling acceptance reference")
    for key in ("purpose", "intervention"):
        require(nonblank(ir[key]), "blank canonical field")
    for key in ("triggers", "exclusions", "inputs", "outputs"):
        require(all(nonblank(x) for x in ir[key]), "blank canonical list item")
    for item in ir["behaviors"] + ir["constraints"]:
        require(nonblank(item["rule"]), "blank authored rule")
    for item in ir["constraints"]:
        require(all(nonblank(item[key]) for key in ("scope", "reason", "authority")) and
                all(nonblank(x) for x in item["exceptions"]), "blank constraint scope or authority")
    for item in ir["capabilities"]:
        require(all(nonblank(item[key]) for key in ("dependency", "permission_class", "fallback")),
                "blank capability declaration")
    require(c.house.NAME_RE.fullmatch(ir["skill_name"]) and len(ir["skill_name"]) <= c.house.NAME_MAX,
            "invalid canonical skill name")
    for key in FIDELITY_FIELDS:
        value = ir["fidelity"][key]
        require(nonblank(value) if isinstance(value, str) else all(nonblank(x) for x in value),
                "blank fidelity field")
    paths = [str(c.safe_rel(r["path"])) for r in ir["resources"]]
    unique(paths, "duplicate resource")
    c.collision_check(paths)
    for r in ir["resources"]:
        source = r["source_ref"]
        require(nonblank(source["locator"]) and nonblank(source["revision"]), "blank resource source")
        require(source["evidence"] == "verified" and
                (source["sha256"] is not None or source["git_blob_sha"] is not None),
                "unresolved resource provenance")
        require(source["sha256"] is None or source["sha256"] == r["sha256"],
                "resource and source digest disagree")
    unique([t["name"] for t in ir["targets"]], "duplicate target")
    return ir


def validate_ir(envelope):
    require(isinstance(envelope, dict) and set(envelope) == {"schema_version", "kind", "contract", "packaging"},
            "unknown or missing compiler envelope field")
    require(type(envelope["schema_version"]) is int and envelope["schema_version"] == 2 and
            envelope["kind"] == "compiler_ir", "unsupported compiler envelope version")
    ir = validate_v1(envelope["contract"])
    cfg = envelope["packaging"]
    require(isinstance(cfg, dict) and set(cfg) == CONFIG, "explicit packaging configuration required")
    require(nonblank(cfg["description"]) and len(cfg["description"]) <= c.house.DESC_MAX and
            not any(x in cfg["description"] for x in "<>") and not c.STUB.search(cfg["description"]),
            "valid authored description required")
    require(cfg["interface"] is None or isinstance(cfg["interface"], dict), "invalid interface configuration")
    fm = cfg["frontmatter"]
    require(isinstance(fm, dict) and set(fm) <= c.FRONT_KEYS - {"name", "description", "allowed-tools"},
            "unsupported or authority-bearing frontmatter")
    if "compatibility" in fm:
        require(nonblank(fm["compatibility"]) and len(fm["compatibility"]) <= c.house.COMPAT_MAX,
                "invalid compatibility")
    if "license" in fm:
        require(nonblank(fm["license"]), "invalid frontmatter license")
    if "metadata" in fm:
        require(isinstance(fm["metadata"], dict) and
                all(isinstance(k, str) and isinstance(v, str) for k, v in fm["metadata"].items()),
                "invalid frontmatter metadata")
    deps = cfg["dependencies"]
    require(isinstance(deps, dict) and set(deps) == {"python", "executables"} and
            all(isinstance(v, dict) for v in deps.values()), "explicit dependency declarations required")
    if cfg["interface"] is not None:
        c.metadata({"name": ir["skill_name"], "target": "codex", "interface": cfg["interface"]})
    require(isinstance(cfg["notice_paths"], dict) and
            set(cfg["notice_paths"]) == {r["path"] for r in ir["resources"]},
            "notice mapping must cover exactly the canonical resources")
    require(all(isinstance(v, list) and all(nonblank(x) for x in v)
                for v in cfg["notice_paths"].values()), "invalid notice mapping")
    for values in cfg["notice_paths"].values():
        unique(values, "duplicate notice mapping")
    c.resource_map({"resources": resource_plan(envelope),
                    "license_notices": sorted({p for values in cfg["notice_paths"].values() for p in values})})
    for cap in ir["capabilities"]:
        if not cap["mandatory"]:
            require(nonblank(cap["fallback"]) and cap["fallback"].strip().casefold() not in
                    {"none", "n/a", "unknown", "not applicable"}, "optional capability needs a specific fallback")
    # Verify the full canonical record is serializable and scan for obvious secrets.
    c.scan_bytes(c.canonical(envelope))
    return envelope


def migrate(ir, packaging):
    """Lossless v1 upgrade: all new packaging fields must be explicitly supplied."""
    return validate_ir({"schema_version": 2, "kind": "compiler_ir",
                        "contract": ir, "packaging": packaging})


def split(envelope):
    validate_ir(envelope)
    return {"contract": envelope["contract"], "packaging": envelope["packaging"]}


def assess(envelope, target):
    validate_ir(envelope)
    ir, cfg = envelope["contract"], envelope["packaging"]
    losses, blocked = [], []
    declaration = next((x for x in ir["targets"] if x["name"] == target), None)
    if target not in PROFILES:
        blocked.append({"id": "target", "reason": "Unsupported local target"})
    if declaration is None:
        blocked.append({"id": "target", "reason": "Target absent from canonical declaration"})
    elif declaration["compatibility"] == "blocked":
        blocked.append({"id": "target", "reason": "Canonical declaration blocks target"})
    elif declaration["adapter_version"] != VERSION:
        blocked.append({"id": "adapter", "reason": "Canonical adapter version needs reconciliation"})
    if declaration:
        for loss in declaration["feature_loss"]:
            losses.append({"id": "declared", "reason": loss, "fallback": "See canonical target declaration."})
        if declaration["compatibility"] == "degraded" and not declaration["feature_loss"]:
            blocked.append({"id": "target", "reason": "Degraded declaration lacks loss details"})
    if target == "codex" and cfg["interface"] is None:
        blocked.append({"id": "codex-interface", "reason": "Authored Codex metadata missing"})
    if target != "codex" and cfg["interface"] is not None:
        losses.append({"id": "codex-interface", "reason": "OpenAI interface metadata omitted",
                       "fallback": "Use the portable authored description and instructions."})
    for cap in ir["capabilities"]:
        supported = (cap["dependency"] in PROFILES.get(target, set()) and
                     cap["permission_class"] == "none" and
                     (cap["dependency"] != "codex-interface" or cfg["interface"] is not None))
        if not supported:
            reason = "No verified format support for " + cap["dependency"] + " / " + cap["permission_class"]
            if cap["mandatory"]:
                blocked.append({"id": cap["id"], "reason": reason})
            else:
                losses.append({"id": cap["id"], "reason": reason, "fallback": cap["fallback"]})
    return {
        "schema_version": 1, "kind": "compiler_report", "adapter_version": VERSION,
        "target": target, "canonical_sha256": c.digest(c.canonical(envelope)),
        "artifact_id": ir["artifact_id"], "skill_name": ir["skill_name"],
        "version": ir["version"], "parent_release": ir["release_ref"],
        "status": "blocked" if blocked else "degraded" if losses else "supported",
        "mandatory_blocks": blocked, "feature_losses": losses,
        "native_verification": "unverified", "limitations": LIMITATIONS.copy(),
        "content_hash": None, "archive_sha256": None, "archive": None,
        "protected_block_hashes": [
            {"id": b["id"], "sha256": c.digest(b["rule"].encode("utf-8"))}
            for b in ir["behaviors"] if b["protected"]
        ],
        "resource_hashes": [{"path": r["path"], "sha256": r["sha256"]} for r in ir["resources"]],
    }


def render_body(ir, report):
    sections = [ir["purpose"]]
    for key, label in (("triggers", "Use when"), ("exclusions", "Do not use when"),
                       ("inputs", "Inputs"), ("outputs", "Outputs")):
        if ir[key]:
            sections.append("## " + label + "\n\n" + "\n".join("- " + x for x in ir[key]))
    # Authored Markdown is the canonical behavior, not a paraphrase.
    sections.extend(b["rule"] for b in ir["behaviors"])
    if ir["constraints"]:
        parts = []
        for x in ir["constraints"]:
            parts.append("### " + x["id"] + " (" + x["class"] + ")\n\n" +
                         "Scope: " + x["scope"] + "\n\n" + x["rule"] +
                         "\n\nReason: " + x["reason"] + "\n\nAuthority label: " + x["authority"] +
                         ("\n\nExceptions:\n" + "\n".join("- " + a for a in x["exceptions"])
                          if x["exceptions"] else ""))
        sections.append("## Constraints\n\n" + "\n\n".join(parts))
    fidelity = []
    for key in FIDELITY_FIELDS:
        value = ir["fidelity"][key]
        if value:
            fidelity.append("### " + key.replace("_", " ").capitalize() + "\n\n" +
                            (value if isinstance(value, str) else "\n".join("- " + x for x in value)))
    sections.append("## Fidelity\n\n" + "\n\n".join(fidelity))
    if ir["capabilities"]:
        lines = ["Declared capabilities do not grant permissions; check actual host authority."]
        for x in ir["capabilities"]:
            lines.append("- " + x["id"] + ": " + x["dependency"] + " (" +
                         x["permission_class"] + "; " + ("mandatory" if x["mandatory"] else "optional") +
                         "). Fallback: " + x["fallback"])
        sections.append("## Capability boundaries\n\n" + "\n".join(lines))
    if ir["resources"]:
        lines = []
        for r in ir["resources"]:
            # M1 validates all linked references and actual paths; do not invent external references.
            lines.append("- [" + r["path"] + "](" + r["path"] + "): " +
                         r["role"] + ". Load when: " + r["load_when"])
        sections.append("## Resources\n\n" + "\n".join(lines))
    # Target-specific availability stays in the external report; the canonical fallback is in the body.
    return "\n\n".join(sections)


def resource_plan(envelope):
    ir, cfg = envelope["contract"], envelope["packaging"]
    return [
        {"path": r["path"], "sha256": r["sha256"], "role": r["role"], "load_when": r["load_when"],
         "source": r["source_ref"]["locator"] + " @ " + r["source_ref"]["revision"],
         "license": r["license"], "notice_paths": cfg["notice_paths"][r["path"]]}
        for r in ir["resources"]
    ]


def request_for(envelope, target, report):
    ir, cfg = envelope["contract"], envelope["packaging"]
    require(report["status"] != "blocked", "blocked target has no build request")
    notices = sorted({p for values in cfg["notice_paths"].values() for p in values})
    request = {
        "intent": {"schema_version": 1, "kind": "intent_contract", "id": ir["artifact_id"],
                   "source_refs": ir["provenance"], "purpose": ir["purpose"],
                   "inputs": ir["inputs"], "outputs": ir["outputs"],
                   "scope": "compile canonical contract into local target package",
                   "intervention": "create", "protected": [b["id"] for b in ir["behaviors"] if b["protected"]],
                   "allowed_changes": ["target packaging only"], "assumptions": [],
                   "unresolved_essentials": [], "mode": ir["mode"],
                   "acceptance_ids": ir["acceptance"]},
        "name": ir["skill_name"], "version": ir["version"], "target": target,
        "description": cfg["description"], "body": render_body(ir, report),
        "resources": resource_plan(envelope), "dependencies": cfg["dependencies"],
        "license_notices": notices, "frontmatter": cfg["frontmatter"],
    }
    if target == "codex":
        request["interface"] = cfg["interface"]
    c.validate_request(request)
    return request


def source_files(envelope, resource_root, request):
    root = c.no_links(resource_root)
    require(root.is_dir(), "resource root missing")
    files = {"SKILL.md": c.skill_bytes(request)}
    for r in envelope["contract"]["resources"]:
        data = c.read_regular(root.joinpath(*c.safe_rel(r["path"]).parts))
        source = r["source_ref"]
        require(c.digest(data) == r["sha256"], "canonical resource digest mismatch")
        if source["git_blob_sha"] is not None:
            blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            require(blob == source["git_blob_sha"], "canonical resource blob mismatch")
        files[r["path"]] = data
    if request["target"] == "codex":
        files["agents/openai.yaml"] = c.metadata(request)
    c.validate_files(request, files)
    return files


def destination(output, *sources):
    # Generated artifacts stay outside the House checkout and source directories.
    return c.new_destination(output, c.ROOT, *sources)


def write_record(path, value):
    with path.open("xb") as handle:
        handle.write(c.canonical(value))


def read_record(path):
    return c.strict_json(c.read_regular(path).decode("utf-8"))


def compile_target(envelope, target, resource_root, output):
    report = assess(envelope, target)
    out = destination(output, resource_root)
    if report["status"] == "blocked":
        out.mkdir()
        try:
            write_record(out / "canonical.json", envelope)
            write_record(out / "compiler-report.json", report)
        except BaseException:
            shutil.rmtree(out)
            raise
        return report
    request = request_for(envelope, target, report)
    files = source_files(envelope, resource_root, request)
    out.mkdir()
    try:
        workspace = c.publish_workspace(out / "workspace", request, files)
        archive = request["name"] + c.TARGETS[target]
        packaged = c.package(request, workspace, out / archive)
        report.update(content_hash=packaged["content_hash"], archive_sha256=packaged["archive_sha256"],
                      archive=archive)
        write_record(out / "canonical.json", envelope)
        write_record(out / "compiler-report.json", report)
    except BaseException:
        shutil.rmtree(out)
        raise
    return report


def verify(envelope, target, resource_root, output):
    out = c.no_links(output)
    require(out.is_dir(), "compiler output missing")
    # The caller supplies the authoritative canonical record; target sidecar is not authority.
    require(c.read_regular(out / "canonical.json") == c.canonical(envelope),
            "canonical sidecar mismatch")
    report = assess(envelope, target)
    if report["status"] == "blocked":
        require({p.name for p in out.iterdir()} == {"canonical.json", "compiler-report.json"},
                "blocked target must not contain package")
    else:
        request = request_for(envelope, target, report)
        expected = source_files(envelope, resource_root, request)
        files, record = c.verify_workspace(request, out / "workspace")
        require(files == expected, "generated target differs from canonical bytes")
        archive = request["name"] + c.TARGETS[target]
        require({p.name for p in out.iterdir()} ==
                {"canonical.json", "compiler-report.json", "workspace", archive},
                "unexpected output members")
        digest = c.verify_archive(out / archive, request["name"], expected)
        # Membership parity alone does not establish deterministic archive bytes.
        # Rebuild in an isolated scratch directory and compare the complete archive digest.
        import tempfile
        with tempfile.TemporaryDirectory() as temp:
            expected_zip = c.package(request, out / "workspace", Path(temp) / archive)
        require(digest == expected_zip["archive_sha256"], "archive bytes differ from deterministic build")
        report.update(content_hash=record["content_hash"], archive_sha256=digest, archive=archive)
    require(c.read_regular(out / "compiler-report.json") == c.canonical(report),
            "compiler report mismatch")
    return report


def round_trip(envelope, target, resource_root, output):
    report = verify(envelope, target, resource_root, output)
    require(report["status"] != "blocked", "blocked target has no round trip")
    return read_record(Path(output) / "canonical.json")


def capabilities(target):
    require(target in PROFILES, "unsupported target")
    result = {"schema_version": 1, "kind": "adapter_capabilities", "target": target,
              "adapter_version": VERSION, "operations": ["probe", "build", "validate", "package"],
              "permission_scope": ["explicit local inputs", "new scratch output only"],
              "required_dependencies": ["Python", "PyYAML", "jsonschema"],
              "limitations": LIMITATIONS.copy(), "install_publish_separately_gated": True}
    c.contract(result, "adapter_capabilities")
    return result


def adapter_result(target, operation, report=None):
    if operation in {"execute_case", "observe_activation"}:
        status, observations, error = "unsupported", ["No authorized native runner in compiler."], "runtime_unavailable"
    elif report is not None:
        status = "blocked" if report["status"] == "blocked" else "success"
        observations = ["Compatibility: " + report["status"], "Canonical: " + report["canonical_sha256"]]
        error = "mandatory_feature_unavailable" if status == "blocked" else None
    else:
        require(operation == "probe", "operation success requires a verified compiler report")
        status, observations, error = "success", ["Local structural profile"], None
    result = {"schema_version": 1, "kind": "adapter_result", "target": target,
              "adapter_version": VERSION, "operation": operation, "status": status,
              "method": "canonical structural compilation", "artifact_refs": [],
              "observations": observations, "limitations": LIMITATIONS.copy(), "error_code": error}
    if report and report["archive"]:
        result["artifact_refs"].append({"path": report["archive"], "sha256": report["archive_sha256"]})
    c.contract(result, "adapter_result")
    return result


def export_package(envelope, target, resource_root, workspace, output):
    report = verify(envelope, target, resource_root, workspace)
    require(report["archive"], "blocked target cannot export package")
    out = destination(output, resource_root, workspace)
    require(out.suffix == c.TARGETS[target], "wrong archive suffix")
    data = c.no_links(Path(workspace) / report["archive"]).read_bytes()
    require(c.digest(data) == report["archive_sha256"], "archive changed before export")
    with out.open("xb") as handle:
        try:
            handle.write(data)
        except BaseException:
            handle.close()
            out.unlink()
            raise
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="operation", required=True)
    for op in ("probe", "execute_case", "observe_activation"):
        sub.add_parser(op).add_argument("target", choices=PROFILES)
    p = sub.add_parser("migrate")
    p.add_argument("ir", type=Path)
    p.add_argument("packaging", type=Path)
    p = sub.add_parser("split")
    p.add_argument("ir", type=Path)
    for op in ("build", "validate", "package"):
        p = sub.add_parser(op)
        p.add_argument("ir", type=Path)
        p.add_argument("target", choices=PROFILES)
        p.add_argument("resources", type=Path)
        p.add_argument("workspace", type=Path)
        if op == "package":
            p.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    try:
        op = args.operation
        if op == "probe":
            result = capabilities(args.target)
        elif op in {"execute_case", "observe_activation"}:
            result = adapter_result(args.target, op)
        elif op == "migrate":
            result = migrate(read_record(args.ir), read_record(args.packaging))
        elif op == "split":
            result = split(read_record(args.ir))
        else:
            ir = read_record(args.ir)
            if op == "build":
                report = compile_target(ir, args.target, args.resources, args.workspace)
            elif op == "validate":
                report = verify(ir, args.target, args.resources, args.workspace)
            else:
                report = export_package(ir, args.target, args.resources, args.workspace, args.output)
            result = {"report": report, "adapter": adapter_result(args.target, op, report)}
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
        status = result.get("adapter", result).get("status")
        return 2 if status in {"blocked", "unsupported"} else 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "failed", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
