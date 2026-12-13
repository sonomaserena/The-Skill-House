"""Non-interactive authentication — Principle #6.

Token is resolved via, in order:
  1. HELLO_API_TOKEN environment variable
  2. ~/.config/hello-cli/credentials.json (key: "token")

Never prompts on stdin, never opens a browser. Agents would otherwise
hang or fabricate input.
"""
from __future__ import annotations
import json
import os
from pathlib import Path

from .errors import emit_error, ExitCode


def get_token() -> str:
    token = os.environ.get("HELLO_API_TOKEN")
    if token:
        return token

    cred_file = Path.home() / ".config" / "hello-cli" / "credentials.json"
    if cred_file.exists():
        try:
            data = json.loads(cred_file.read_text())
            if "token" in data:
                return data["token"]
        except json.JSONDecodeError:
            emit_error(
                error="auth_credentials_corrupt",
                message=f"Could not parse {cred_file}",
                suggestion="Delete the file and set HELLO_API_TOKEN env var instead",
                exit_code=ExitCode.AUTH,
            )

    emit_error(
        error="auth_missing",
        message="No API token found",
        suggestion=(
            "Set HELLO_API_TOKEN env var, or place credentials at "
            "~/.config/hello-cli/credentials.json with key 'token'"
        ),
        exit_code=ExitCode.AUTH,
    )
    raise RuntimeError("unreachable")  # for type checker
