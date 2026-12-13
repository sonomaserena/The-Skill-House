"""hello-cli — reference example for the api-to-agent-cli skill.

Demonstrates all 10 principles in working code. See README.md for which
file demonstrates which principle.

Design note: every leaf command has its own --output flag. We deliberately
do *not* put --output on the root callback. Click/Typer require root-level
options to appear *before* the subcommand path, which is unergonomic for
agents — agents naturally type `cli foo bar --output json`. Keeping the
flag at the leaf matches that intuition.
"""
from __future__ import annotations

import typer

from .commands import todos, workflows, schema as schema_cmd

app = typer.Typer(
    name="hello-cli",
    help="A tiny todo-list CLI demonstrating agent-friendly design.",
    no_args_is_help=True,
    pretty_exceptions_enable=False,  # rich tracebacks are unparseable for agents
    add_completion=False,
)

# Subcommand groups
app.add_typer(todos.app, name="todos", help="Manage individual todos.")

# Workflow-merged commands at root level (Principle #1)
app.command(
    "complete-and-archive",
    help="Mark a todo complete, archive it, and notify the owner — in one call.",
)(workflows.complete_and_archive)

# Schema introspection at root (Principle #3)
app.command("schema", help="Print machine-readable schema for commands.")(schema_cmd.schema_cmd)


if __name__ == "__main__":
    app()
