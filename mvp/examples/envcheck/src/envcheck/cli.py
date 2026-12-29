"""CLI implementation for envcheck (bounded to verified BRIEF.md contract)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

SENSITIVE_TOKENS = ("SECRET", "TOKEN", "KEY", "PASSWORD")


def is_sensitive_key(key: str) -> bool:
    upper = key.upper()
    return any(token in upper for token in SENSITIVE_TOKENS)


def is_empty_value(value: str) -> bool:
    return value.strip() == ""


def parse_env_text(text: str, role: str) -> tuple[dict[str, str], list[str]]:
    """Parse .env or .env.example text without ever echoing raw lines or values in errors."""
    entries: dict[str, str] = {}
    errors: list[str] = []

    for lineno, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or raw_line.lstrip().startswith("#"):
            continue

        if "=" not in raw_line:
            errors.append(f"{role} line {lineno}: malformed line (missing '=')")
            continue

        raw_key, raw_val = raw_line.split("=", 1)
        key = raw_key.strip()
        if not key:
            errors.append(f"{role} line {lineno}: malformed line (empty key)")
            continue

        val_trimmed = raw_val.strip()
        if val_trimmed.startswith(("'", '"')):
            quote = val_trimmed[0]
            if len(val_trimmed) >= 2 and val_trimmed.endswith(quote):
                value = val_trimmed[1:-1]
            else:
                errors.append(
                    f"{role} line {lineno}: malformed quoted value for key {key}"
                )
                continue
        else:
            value = val_trimmed

        # Provisional per ADJ-07 (duplicate-key handling remains an open human decision).
        entries[key] = value

    return entries, errors


def read_utf8_file(path: Path, role: str) -> tuple[str | None, str | None]:
    """Read a file strictly as UTF-8, never echoing raw bytes on error."""
    try:
        return path.read_text(encoding="utf-8"), None
    except UnicodeDecodeError:
        return None, f"{role} file '{path}': unreadable (invalid UTF-8)"
    except OSError as exc:
        reason = exc.strerror or str(exc)
        return None, f"{role} file '{path}': unreadable ({reason})"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="envcheck",
        description="Validate a .env file against a .env.example schema.",
    )
    parser.add_argument("env_file", help="Path to the .env file to validate.")
    parser.add_argument(
        "--schema",
        required=True,
        dest="schema_file",
        help="Path to the .env.example schema file.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Print a redacted JSON summary to stdout.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail validation if env_file defines any key not in schema_file.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    schema_text, schema_io_err = read_utf8_file(Path(args.schema_file), "schema")
    if schema_io_err is not None:
        print(schema_io_err, file=sys.stderr)
        return 2

    env_text, env_io_err = read_utf8_file(Path(args.env_file), "env")
    if env_io_err is not None:
        print(env_io_err, file=sys.stderr)
        return 2

    assert schema_text is not None and env_text is not None
    schema_entries, schema_errors = parse_env_text(schema_text, "schema")
    env_entries, env_errors = parse_env_text(env_text, "env")

    errors: list[str] = []
    errors.extend(schema_errors)
    errors.extend(env_errors)

    for key, schema_val in schema_entries.items():
        if not is_empty_value(schema_val):
            if key not in env_entries or is_empty_value(env_entries[key]):
                errors.append(f"missing required key: {key}")

    if args.strict:
        for key in env_entries:
            if key not in schema_entries:
                errors.append(f"unknown key: {key}")

    # Provisional per ADJ-08 for empty/exit-1 cases; always redacts sensitive keys.
    redacted_values = {
        key: ("[REDACTED]" if is_sensitive_key(key) else value)
        for key, value in env_entries.items()
    }

    ok = len(errors) == 0

    if args.as_json:
        payload = {"ok": ok, "errors": errors, "values": redacted_values}
        print(json.dumps(payload))
        return 0 if ok else 1

    if ok:
        print("OK")
        return 0

    for err in errors:
        print(err, file=sys.stderr)
    return 1
