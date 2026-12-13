"""Runtime schema introspection — Principle #3.

Agents call `hello-cli schema --all` to discover commands without
pre-loading static documentation. This avoids burning context tokens on
docs the agent may never need.
"""
from __future__ import annotations
import json
from typing import Annotated, Optional

import click
import typer
from typer.main import get_command


def schema_cmd(
    command_path: Annotated[
        Optional[str],
        typer.Argument(
            help="Dotted path, e.g. 'todos.create'. Omit (or pass --all) for the full index.",
        ),
    ] = None,
    all_: Annotated[
        bool,
        typer.Option("--all", help="Print schema for every command."),
    ] = False,
):
    """
    Emit a machine-readable schema for one command or the full index.

    Examples:
      hello-cli schema --all
      hello-cli schema todos.create
    """
    # Late import to avoid a circular reference at module load time.
    from ..main import app as root_app

    root_cli: click.Command = get_command(root_app)
    if all_ or command_path is None:
        out = _walk(root_cli, prefix=())
    else:
        out = _resolve(root_cli, command_path.split("."))
    print(json.dumps(out, indent=2, default=str))


def _walk(cmd: click.Command, prefix: tuple[str, ...]) -> dict:
    node: dict = {
        "name": ".".join(prefix) if prefix else (cmd.name or "<root>"),
        "help": (cmd.help or "").strip().splitlines()[0] if cmd.help else "",
    }
    if isinstance(cmd, click.Group):
        node["commands"] = []
        for sub_name, sub_cmd in cmd.commands.items():
            node["commands"].append(_walk(sub_cmd, prefix + (sub_name,)))
    else:
        node["params"] = _describe_params(cmd)
    return node


def _resolve(cmd: click.Command, path: list[str]) -> dict:
    cur = cmd
    walked: list[str] = []
    for segment in path:
        if not isinstance(cur, click.Group):
            raise click.UsageError(
                f"Cannot descend into '{segment}' from leaf command "
                f"'{'.'.join(walked) or '<root>'}'"
            )
        if segment not in cur.commands:
            raise click.UsageError(
                f"Unknown command segment '{segment}' under "
                f"'{'.'.join(walked) or '<root>'}'"
            )
        cur = cur.commands[segment]
        walked.append(segment)
    return _walk(cur, tuple(walked))


def _describe_params(cmd: click.Command) -> list[dict]:
    out: list[dict] = []
    for p in cmd.params:
        if isinstance(p, click.Argument):
            kind = "argument"
            decls = [p.name or ""]
        else:
            kind = "option"
            decls = list(p.opts)
        entry: dict = {
            "kind": kind,
            "names": decls,
            "type": getattr(p.type, "name", str(p.type)),
            "required": p.required,
            "help": getattr(p, "help", "") or "",
        }
        if isinstance(p.type, click.Choice):
            entry["choices"] = list(p.type.choices)
        if p.default is not None and p.default is not False:
            entry["default"] = p.default
        out.append(entry)
    return out
