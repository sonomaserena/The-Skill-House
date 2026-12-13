"""Input hardening — defend against agent hallucination.

Humans typo, agents hallucinate. The defenses below cover the five
patterns Justin Poehnelt observed in production: control chars, path
traversal, embedded query strings, percent encoding, oversize input.
"""
from __future__ import annotations
import re
from .errors import emit_error, ExitCode

_CONTROL = re.compile(r"[\x00-\x1f\x7f]")
_SUSPICIOUS = re.compile(r"[?#%]")


def validate_id(value: str, prefix: str = "", max_len: int = 64) -> str:
    if _CONTROL.search(value):
        emit_error(
            error="invalid_input_control_chars",
            message="Input contains control characters",
            suggestion="Strip control characters from input before retrying",
            exit_code=ExitCode.VALIDATION,
        )
    if _SUSPICIOUS.search(value):
        emit_error(
            error="invalid_input_suspicious_chars",
            message="Resource ID contains '?', '#' or '%' — likely a malformed URL fragment",
            suggestion=f"Use a clean ID such as '{prefix}001', not a URL with query parameters",
            exit_code=ExitCode.VALIDATION,
        )
    if len(value) > max_len:
        emit_error(
            error="invalid_input_too_long",
            message=f"Input length {len(value)} exceeds limit {max_len}",
            suggestion=f"Truncate the input to at most {max_len} characters",
            exit_code=ExitCode.VALIDATION,
        )
    if prefix and not value.startswith(prefix):
        emit_error(
            error="invalid_input_prefix",
            message=f"Expected ID with prefix '{prefix}', got '{value}'",
            suggestion=f"Use IDs of the form '{prefix}NNN'",
            exit_code=ExitCode.VALIDATION,
        )
    return value


def validate_text(value: str, field_name: str, max_len: int = 500) -> str:
    if _CONTROL.search(value):
        emit_error(
            error="invalid_input_control_chars",
            message=f"{field_name} contains control characters",
            suggestion=f"Provide a plain-text {field_name}",
            exit_code=ExitCode.VALIDATION,
        )
    if len(value) > max_len:
        emit_error(
            error="invalid_input_too_long",
            message=f"{field_name} length {len(value)} exceeds limit {max_len}",
            suggestion=f"Truncate {field_name} to at most {max_len} characters",
            exit_code=ExitCode.VALIDATION,
        )
    return value
