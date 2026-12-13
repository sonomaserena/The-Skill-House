"""Structured errors per assets/example-hello-cli/SKILL.md.

All errors emit JSON to stderr and exit with a semantic code. Agents read
stderr to diagnose, then act based on `error`, `suggestion`, and `exit_code`.
"""
from __future__ import annotations
import json
import sys
from enum import IntEnum
from typing import Optional

import typer


class ExitCode(IntEnum):
    SUCCESS = 0
    TRANSIENT = 1
    AUTH = 2
    VALIDATION = 3
    RATE_LIMIT = 4
    TIMEOUT = 124


def emit_error(
    error: str,
    message: str,
    suggestion: str,
    exit_code: ExitCode = ExitCode.VALIDATION,
    retryable: bool = False,
    retry_after_seconds: Optional[int] = None,
    context: Optional[dict] = None,
) -> "typer.Exit":  # never returns, raises
    payload: dict = {
        "error": error,
        "message": message,
        "suggestion": suggestion,
        "exit_code": int(exit_code),
        "retryable": retryable,
    }
    if retry_after_seconds is not None:
        payload["retry_after_seconds"] = retry_after_seconds
    if context is not None:
        payload["context"] = context
    print(json.dumps(payload), file=sys.stderr)
    raise typer.Exit(code=int(exit_code))
