"""Output rendering — Principle #2 + #9.

- `--output json` (default when stdout is not a TTY) for agents
- `--output table` for humans
- `--fields` mask to limit response size
- `count` aggregate is computed for list outputs (Principle #9)
- Optional `help` field at end of output for contextual disclosure (AXI)
"""
from __future__ import annotations
import json
import sys
from enum import Enum
from typing import Any, Optional

from rich.console import Console
from rich.table import Table


class OutputFormat(str, Enum):
    table = "table"
    json = "json"


def resolve_format(requested: OutputFormat) -> OutputFormat:
    """Auto-switch to JSON when stdout is not a TTY (agents pipe everywhere)."""
    if not sys.stdout.isatty() and requested == OutputFormat.table:
        return OutputFormat.json
    return requested


def _apply_field_mask(data: Any, fields: Optional[str]) -> Any:
    if not fields:
        return data
    keep = [f.strip() for f in fields.split(",") if f.strip()]
    if isinstance(data, dict):
        return {k: v for k, v in data.items() if k in keep}
    if isinstance(data, list):
        return [
            ({k: v for k, v in item.items() if k in keep} if isinstance(item, dict) else item)
            for item in data
        ]
    return data


def emit(
    output: OutputFormat,
    data: Any,
    fields: Optional[str] = None,
    next_step: Optional[str] = None,
) -> None:
    fmt = resolve_format(output)

    if isinstance(data, list):
        total = len(data)
        masked = _apply_field_mask(data, fields)
        envelope: dict = {"count": total, "items": masked}
        if next_step:
            envelope["help"] = next_step
        payload = envelope
    else:
        payload = _apply_field_mask(data, fields)
        if next_step and isinstance(payload, dict):
            payload = {**payload, "help": next_step}

    if fmt == OutputFormat.json:
        print(json.dumps(payload, default=str))
    else:
        _render_table(payload)


def _render_table(payload: Any) -> None:
    console = Console()
    if isinstance(payload, dict) and "items" in payload and isinstance(payload["items"], list):
        items = payload["items"]
        if not items:
            console.print("[dim]no items[/dim]")
            if "help" in payload:
                console.print(f"[dim]→ {payload['help']}[/dim]")
            return
        first = items[0]
        if isinstance(first, dict):
            table = Table(show_header=True, header_style="bold")
            for col in first.keys():
                table.add_column(col)
            for row in items:
                table.add_row(*[str(row.get(c, "")) for c in first.keys()])
            console.print(table)
            console.print(f"[dim]count: {payload.get('count', len(items))}[/dim]")
            if "help" in payload:
                console.print(f"[dim]→ {payload['help']}[/dim]")
            return
    if isinstance(payload, dict):
        for k, v in payload.items():
            console.print(f"[bold]{k}[/bold]: {v}")
        return
    console.print(payload)
