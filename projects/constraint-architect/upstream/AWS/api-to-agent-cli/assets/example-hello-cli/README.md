# hello-cli — Reference Example

A complete, runnable example CLI demonstrating all 10 agent-friendly principles. Use this as a structural template for Phase 3 in the [api-to-agent-cli skill](../../SKILL.md).

This is not a real product — it simulates a tiny "todo list" service so you can see how each principle lands in actual code without external dependencies.

## What it demonstrates

| # | Principle | Where to look |
|---|-----------|---------------|
| 1 | Workflow merging (not 1:1 wrap) | `complete-and-archive` command bundles 3 endpoints |
| 2 | Structured `--output json` | `core/output.py`, all commands |
| 3 | Schema introspection | `commands/schema.py` |
| 4 | Input hardening | `core/validate.py` |
| 5 | `--dry-run` for mutations | `commands/todos.py::archive`, `complete-and-archive` |
| 6 | Non-interactive auth | `core/auth.py` |
| 7 | Semantic errors + exit codes | `core/errors.py` |
| 8 | Ship SKILL.md alongside | `SKILL.md` in this folder |
| 9 | Token discipline (fields, limit, aggregates) | `commands/todos.py::list_todos` |
| 10 | `--json` raw payload passthrough | `commands/todos.py::create` |

## Run it

```bash
cd assets/example-hello-cli
pip install typer rich
python -m hello_cli --help

# Demo: create + list + complete-and-archive
HELLO_API_TOKEN=demo python -m hello_cli todos create --title "ship the skill" --priority high --output json
HELLO_API_TOKEN=demo python -m hello_cli todos list --output json --fields "id,title,status"
HELLO_API_TOKEN=demo python -m hello_cli complete-and-archive --todo-id TD-001 --dry-run --output json
HELLO_API_TOKEN=demo python -m hello_cli schema --all
```

## Structure

```
example-hello-cli/
├── README.md                    # this file
├── SKILL.md                     # ← Phase 4 product: agent guide ships with the CLI
├── pyproject.toml
└── src/hello_cli/
    ├── __init__.py
    ├── __main__.py              # python -m hello_cli
    ├── main.py                  # typer.Typer() root
    ├── store.py                 # in-memory "backend" (real CLI would call REST)
    ├── core/
    │   ├── __init__.py
    │   ├── output.py            # JSON / table / TOON-ish, field masks, TTY detect
    │   ├── errors.py            # structured errors + exit codes
    │   ├── validate.py          # input hardening
    │   └── auth.py              # non-interactive auth
    └── commands/
        ├── __init__.py
        ├── todos.py             # list / create / archive (mutation w/ --dry-run)
        ├── workflows.py         # complete-and-archive (workflow-merged)
        └── schema.py            # `hello-cli schema [cmd]` introspection
```

## Notable design choices

- **`pretty_exceptions_enable=False`** — Typer's rich tracebacks are unparseable for agents. Always set this.
- **Errors go to stderr; success to stdout** — never mix streams. Agents parse stdout as the result.
- **Auto-JSON when stdout is not a TTY** — agents don't need to remember `--output json`.
- **The `complete-and-archive` workflow command** is the soul of this example. It demonstrates Principle #1: agents should not call 3 endpoints in sequence to mark-complete + archive + notify; they should call one command that does all 3.
