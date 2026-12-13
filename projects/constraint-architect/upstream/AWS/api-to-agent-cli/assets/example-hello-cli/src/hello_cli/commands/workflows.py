"""Workflow-merged commands — the soul of the example (Principle #1).

`complete-and-archive` is a single CLI command that internally fans out to
three operations: mark-complete, archive, notify. An agent that wants to
"finish a todo" calls this once instead of orchestrating three steps.
"""
from __future__ import annotations
from typing import Annotated, Optional

import typer

from .. import store
from ..core.auth import get_token
from ..core.errors import emit_error, ExitCode
from ..core.output import OutputFormat, emit
from ..core.validate import validate_id


def complete_and_archive(
    todo_id: Annotated[
        str,
        typer.Option("--todo-id", help="Todo ID, e.g. TD-001 (semantic, not UUID)."),
    ],
    dry_run: Annotated[
        bool,
        typer.Option("--dry-run", help="Show what would change without executing."),
    ] = False,
    fields: Annotated[Optional[str], typer.Option("--fields")] = None,
    output: Annotated[
        OutputFormat,
        typer.Option("--output", "-o", help="Output format. Auto-JSON when piped."),
    ] = OutputFormat.table,
):
    """
    Mark a todo complete, archive it, and notify the owner — in one call.

    Replaces what would otherwise be 3 separate API calls.

    Examples:
      hello-cli complete-and-archive --todo-id TD-001 --dry-run
      hello-cli complete-and-archive --todo-id TD-001
    """
    get_token()
    validate_id(todo_id, prefix="TD-")

    # Step 1: validate exists
    todo = store.get_todo(todo_id)
    if not todo:
        emit_error(
            error="todo_not_found",
            message=f"Todo '{todo_id}' does not exist",
            suggestion="Use 'hello-cli todos list' to see valid todo IDs",
            exit_code=ExitCode.VALIDATION,
            context={"requested_id": todo_id},
        )

    # Step 2: validate state
    if todo.status == "archived":
        emit_error(
            error="todo_already_archived",
            message=f"Todo '{todo_id}' is already archived",
            suggestion="To re-open it, use a future 'hello-cli todos reopen' command",
            exit_code=ExitCode.VALIDATION,
            context={"current_status": todo.status},
        )

    # Step 3: dry-run path
    if dry_run:
        emit(
            output,
            {
                "would_apply": {
                    "todo_id": todo_id,
                    "current_status": todo.status,
                    "steps": [
                        {"step": "mark_done", "to_status": "done"},
                        {"step": "archive", "to_status": "archived"},
                        {"step": "notify_owner", "channel": "email"},
                    ],
                    "final_status": "archived",
                },
                "dry_run": True,
            },
            fields=fields,
        )
        return

    # Step 4: real fan-out
    store.update_todo_status(todo_id, "done")
    store.update_todo_status(todo_id, "archived")
    notified = store.send_completion_notification(todo_id)

    emit(
        output,
        {
            "todo_id": todo_id,
            "final_status": "archived",
            "owner_notified": notified,
            "steps_executed": ["mark_done", "archive", "notify_owner"],
        },
        fields=fields,
    )
