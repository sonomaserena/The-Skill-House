"""Deterministic structural discovery and bounded, non-executing metadata reads."""

import json
import re
import tomllib
from pathlib import PurePosixPath as Path

import yaml

GROUPS = {
    "code": "py pyx pyi js ts jsx tsx c cc cpp cxx h hpp cs sh bash zsh java go rs rb lua pl ex dart gd gdshader glsl wgsl mjs cjs css scss php swift inl cmake bat ps1 sql kt vue svelte r ipynb zig mts hh mm sv vert frag inc def dockerfile bazel",
    "document": "md markdown rst txt html htm pdf doc docx odt epub tex pptx adoc mdx org rtf bib",
    "data": "csv tsv xls xlsx json jsonl ndjson xml sqlite parquet db geojson npy bin dat raw exit ttl dict",
    "asset": "png jpg jpeg gif tiff tif webp bmp ico svg exr ktx ktx2 hdr wav flac mp3 ogg mp4 webm mov gltf glb fbx obj stl ptex mmg scn tscn tres res godot ttf otf woff woff2 basis astc ppm pam uasset dds qoi icns material pspimage",
    "configuration": "toml yaml yml cfg conf ini properties lock uid import env gradle gitignore gitattributes editorconfig gitmodules npmignore npmrc clang-format vcxproj filters gitrepo git-blame-ignore-revs manifest typed gdignore dockerignore prettierrc sln desktop service",
    "binary": "wasm so dll dylib lib pyd",
    "template": "j2 tmpl in example",
    "archive": "zip tar gz tgz bz2 xz 7z rar whl jar zst gem",
}
EXT = {ext: kind for kind, exts in GROUPS.items() for ext in exts.split()}
PACKAGES = {
    "package.json",
    "pyproject.toml",
    "cargo.toml",
    "go.mod",
    "plugin.json",
    "gemfile",
    "composer.json",
    "pom.xml",
    "setup.py",
    "project.godot",
    "pubspec.yaml",
}
FIXTURES = {
    "fixtures",
    "fixture",
    "tests",
    "test",
    "golden",
    "testdata",
    "__tests__",
    "examples",
    "samples",
    "templates",
}
MAX = 512 * 1024


def classify(row):
    p = Path(row["path"])
    name = p.name.lower()
    if row["mode"] == "160000":
        return "submodule"
    if row["mode"] == "120000":
        return "symlink"
    if name == "skill.md":
        return "skill"
    if name in PACKAGES:
        return "package"
    if name.split(".")[0] == "readme":
        return "guide"
    if name.startswith(("license", "licence", "notice", "copying", "copyright")):
        return "rights"
    if name in ("dockerfile", "makefile", "rakefile"):
        return "code"
    if "provenance" in name or name == "acquisition.tsv":
        return "provenance"
    return EXT.get(name.split(".")[-1], "unknown")


def metadata(data, kind, name):
    if kind == "symlink":
        return {"target": data.decode(errors="replace")}
    if data.startswith(b"version https://git-lfs.github.com/spec/v1"):
        m = re.search(rb"oid sha256:([a-f0-9]{64})\r?\nsize (\d+)", data)
        return (
            dict(lfs_sha256=m[1].decode(), lfs_bytes=int(m[2]))
            if m
            else {"issue": "invalid LFS pointer"}
        )
    if kind == "code" and name.endswith(".py"):
        doc = re.match(rb'(?:(?:#.*)?\s*\n)*[ru]?"{3}([^"]{1,4000})"{3}', data[:8192])
        if doc:
            return {"excerpt": " ".join(doc[1].decode(errors="replace").split())[:320]}
    if kind not in {"guide", "skill", "package", "document"}:
        return {}
    if kind == "document" and not name.endswith(
        (".md", ".mdx", ".rst", ".txt", ".markdown", ".adoc")
    ):
        return {}
    try:
        text = data.decode("utf-8-sig").replace("\r\n", "\n")
        obj = {}
        if name in {"package.json", "plugin.json", "composer.json"}:
            obj = json.loads(text)
        elif name in {"pyproject.toml", "cargo.toml"}:
            obj = tomllib.loads(text)
            obj = obj.get("project", obj.get("package", {}))
        elif name == "go.mod":
            obj = {"name": text.splitlines()[0].removeprefix("module ")}
        elif text.startswith("---\n") and name.endswith((".md", ".mdx")):
            parts = re.split(r"^---[ \t]*$", text[4:], maxsplit=1, flags=re.MULTILINE)
            if len(parts) != 2 or len(parts[0]) > 32768:
                return {"issue": "unclosed or oversized frontmatter"}
            obj = yaml.safe_load(parts[0]) or {}
            text = parts[1]
        elif kind == "skill":
            return {"issue": "missing skill frontmatter"}
        if not isinstance(obj, dict):
            return {"issue": "metadata is not a mapping"}
        out = {
            k: " ".join(v.split())[:600]
            for k, v in obj.items()
            if k
            in (
                "name",
                "title",
                "description",
                "version",
                "license",
                "author",
                "homepage",
            )
            and isinstance(v, str)
        }
        if kind != "package":
            heading = re.search(r"^#\s+(.{1,180})$", text[:10000], re.MULTILINE)
            if heading:
                out.setdefault("title", heading[1].strip())
            if name == "readme.md":
                links = sorted(
                    set(
                        re.findall(
                            r"\]\((https://github.com/[\w.-]+/[\w.-]+)/?\)", text
                        )
                    )
                )
                if links:
                    out["references"] = links
            if kind in {"guide", "document"}:
                # Keep a short source excerpt separate from a reviewed description.
                line = next(
                    (
                        " ".join(l.split())
                        for l in re.split(r"\n\s*\n", text[:6000])
                        if re.match(r"^\w[^<>]{35,}", l)
                        and not re.search(r"^\w+[=:]\S", l)
                    ),
                    None,
                )
                if line:
                    out["excerpt"] = (
                        line if len(line) <= 320 else line[:317].rsplit(" ", 1)[0] + "…"
                    )
        if kind == "skill" and not (out.get("name") and out.get("description")):
            out["issue"] = "incomplete skill frontmatter"
        return out
    except (ValueError, IndexError, yaml.YAMLError, RecursionError, OverflowError):
        return {"issue": "unreadable metadata"}


def inspect(snap, previous):
    pending = {}
    first = {}
    reused = 0
    for p, row in snap.rows.items():
        if p in snap.generated:
            row["kind"] = "generated"
            continue
        kind = row["kind"] = classify(row)
        if row["type"] != "blob":
            continue
        oid = row["oid"]
        if oid in first:
            row["duplicate_of"] = first[oid]
        else:
            first[oid] = p
        if row["bytes"] > MAX:
            if kind in {"guide", "skill", "package"}:
                row["metadata"] = {"issue": "metadata size limit"}
            continue
        if (
            kind not in ("symlink", "guide", "skill", "package", "document")
            and not p.endswith(".py")
            and row["bytes"] > 1024
        ):
            continue
        old = previous.get(p, {})
        if (
            old.get("oid") == oid
            and old.get("mode") == row["mode"]
            and old.get("kind") == kind
        ):
            if "metadata" in old:
                row["metadata"] = old["metadata"]
            reused += 1
        else:
            pending.setdefault(oid, []).append(row)
    for oid, data in snap.blobs(pending):
        for row in pending[oid]:
            meta = metadata(data, row["kind"], Path(row["path"]).name.lower())
            if meta:
                row["metadata"] = meta
    return dict(reused_metadata_checks=reused, objects_read_for_metadata=len(pending))
