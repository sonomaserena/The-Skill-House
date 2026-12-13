"""todos sub-app — list / create / archive."""
from __future__ import annotations
import json
from enum import Enum
from typing import Annotated, Optional

import typer

from .. import store
from ..core.auth import get_token
from ..core.errors import emit_error, ExitCode
from ..core.output import OutputFormat, emit
from ..core.validate import validate_id, validate_text

app = typer.Typer(no_args_is_help=True)


class Status(str, Enum):
    open = "open"
    done = "done"
    archived = "archived"


class Priority(str, Enum):
    low = "low"
    normal = "normal"
    high = "high"


@app.command("list")
def list_todos(
    status: Annotated[
        Optional[Status],
        typer.Option("--status", help="Filter by status."),
    ] = None,
    limit: Annotated[
        int,
        typer.Option("--limit", help="Max items returned (Principle #9)."),
    ] = 20,
    fields: Annotated[
        Optional[str],
        typer.Option("--fields", help="Comma-separated fields to include."),
    ] = None,
    output: Annotated[
        OutputFormat,
        typer.Option("--output", "-o", help="Output format. Auto-JSON when piped."),
    ] = OutputFormat.table,
):
    """
    List todos.

    Examples:
      hello-cli todos list --status open --output json
      hello-cli todos list --fields "id,title,status" --limit 5
    """
    get_token()  # auth gate
    items = [t.to_dict() for t in store.list_todos(status=status.value if status else None)]
    items = items[:limit]

    next_step = None
    if not items:
        next_step = "Try 'hello-cli todos list --status open' or create one with 'hello-cli todos create'"
    elif any(t["status"] == "done" for t in items):
        next_step = "Archive completed items with 'hello-cli complete-and-archive --todo-id <id>'"

    emit(output, items, fields=fields, next_step=next_step)


@app.command("create")
def create(
    title: Annotated[
        Optional[str],
        typer.Option("--title", help="Todo title (use --json for full payload instead)."),
    ] = None,
    priority: Annotated[
        Priority,
        typer.Option("--priority", help="Priority level."),
    ] = Priority.normal,
    notes: Annotated[
        Optional[str],
        typer.Option("--notes", help="Free-form notes."),
    ] = None,
    json_payload: Annotated[
        Optional[str],
        typer.Option(
            "--json",
            help="Raw JSON payload (Principle #10). Mutually exclusive with --title/--priority/--notes.",
        ),
    ] = None,
    fields: Annotated[
        Optional[str],
        typer.Option("--fields", help="Fields to include in the response."),
    ] = None,
    output: Annotated[
        OutputFormat,
        typer.Option("--output", "-o", help="Output format. Auto-JSON when piped."),
    ] = OutputFormat.table,
):
    """
    Create a todo. Supports raw JSON passthrough (Principle #10).

    Examples:
      hello-cli todos create --title "ship it" --priority high
      hello-cli todos create --json '{"title": "ship it", "priority": "high", "notes": "by Friday"}'
    """
    get_token()

    # Principle #10: raw payload is first-class
    if json_payload:
        if title or notes:
            emit_error(
                error="invalid_input_conflicting_args",
                message="--json cannot be combined with --title/--notes",
                suggestion="Use --json alone, or use --title/--notes alone",
                exit_code=ExitCode.VALIDATION,
            )
        try:
            payload = json.loads(json_payload)
        except json.JSONDecodeError as e:
            emit_error(
                error="invalid_input_malformed_json",
                message=f"--json payload is not valid JSON: {e.msg}",
                suggestion="Validate JSON syntax; ensure strings are quoted and trailing commas removed",
                exit_code=ExitCode.VALIDATION,
            )
        title_val = payload.get("title")
        priority_val = payload.get("priority", "normal")
        notes_val = payload.get("notes", "")
    else:
        if not title:
            emit_error(
                error="invalid_input_missing_field",
                message="Either --title or --json is required",
                suggestion="Use --title 'your todo' or --json '{\"title\": \"...\"}'",
                exit_code=ExitCode.VALIDATION,
            )
        title_val = title
        priority_val = priority.value
        notes_val = notes or ""

    # Input hardening (Principle #4)
    title_val = validate_text(title_val, field_name="title", max_len=200)
    if notes_val:
        notes_val = validate_text(notes_val, field_name="notes", max_len=2000)
    if priority_val not in {"low", "normal", "high"}:
        emit_error(
            error="invalid_input_priority",
            message=f"Unknown priority '{priority_val}'",
            suggestion="Use one of: low, normal, high",
            exit_code=ExitCode.VALIDATION,
        )

    todo = store.create_todo(title=title_val, priority=priority_val, notes=notes_val)
    emit(
        output,
        todo.to_dict(),
        fields=fields,
        next_step=f"Mark complete with 'hello-cli complete-and-archive --todo-id {todo.id}'",
    )


@app.command("archive")
def archive(
    todo_id: Annotated[str, typer.Option("--todo-id", help="Todo ID, e.g. TD-001.")],
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Show what would change without executing (Principle #5)."),
    ] = False,
    fields: Annotated[Optional[str], typer.Option("--fields")] = None,
    output: Annotated[
        OutputFormat,
        typer.Option("--output", "-o", help="Output format. Auto-JSON when piped."),
    ] = OutputFormat.table,
):
    """
    Archive a single todo. Mutation — supports --dry-run.

    Examples:
      hello-cli todos archive --todo-id TD-001 --dry-run
      hello-cli todos archive --todo-id TD-001
    """
    get_token()
    validate_id(todo_id, prefix="TD-")

    todo = store.get_todo(todo_id)
    if not todo:
        emit_error(
            error="todo_not_found",
            message=f"Todo '{todo_id}' does not exist",
            suggestion="Use 'hello-cli todos list' to see valid todo IDs",
            exit_code=ExitCode.VALIDATION,
            context={"requested_id": todo_id},
        )

    if dry_run:
        emit(
            output,
            {
                "would_archive": {
                    "todo_id": todo_id,
                    "current_status": todo.status,
                    "next_status": "archived",
                },
                "dry_run": True,
            },
            fields=fields,
        )
        return

    store.update_todo_status(todo_id, "archived")
    emit(
        output,
        {"todo_id": todo_id, "status": "archived"},
        fields=fields,
    )
