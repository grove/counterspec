# Brief: `envcheck` CLI

## Overview

`envcheck` is a small Python 3 CLI (standard library only) that validates a `.env` file against a `.env.example` schema file and optionally outputs a redacted JSON report.

## CLI interface

```text
python3 -m envcheck <env_file> --schema <schema_file> [--json] [--strict]
```

- `<env_file>`: Path to the `.env` file to validate.
- `--schema <schema_file>`: Required path to the `.env.example` schema file.
- `--json`: Print a JSON summary to stdout instead of human-readable text.
- `--strict`: Fail validation if `<env_file>` defines any key not present in `<schema_file>`.

## Parsing rules

- Read both files as UTF-8 text. Invalid UTF-8 bytes (`UnicodeDecodeError`) are treated as unreadable input files (exit `2`, error on `stderr` without echoing raw bytes).
- Ignore blank lines (empty after trimming whitespace) and comment lines starting with `#` after optional leading whitespace.
- Split each entry on the first `=` into `KEY` and `VALUE` (values may contain `=`).
- Trim leading and trailing whitespace around `KEY`; keys must be non-empty.
- Trim leading and trailing whitespace around the raw `VALUE` first. If the trimmed value starts with `'` or `"`, it must be at least 2 characters long and end with the matching quote (with outer quotes stripped); otherwise report a malformed-line error (exit `1`).
- Keep values literal (no escape-sequence unescaping and no inline `#` comment stripping).

## Validation rules

- Every key present in `<schema_file>` is required, unless its value in `<schema_file>` is empty (e.g. `DEBUG=`), in which case it is optional.
- Emptiness is evaluated **after** stripping matching outer quotes; whitespace-only values count as empty.
- Empty values in `<env_file>` are treated as missing for required-key validation only.
- When `--strict` is set, any parsed key in `<env_file>` not listed in `<schema_file>` is a validation error (exit `1`), including keys with empty values (e.g. `EXTRA=`).
- Malformed lines in `<env_file>` or `<schema_file>` are reported as errors (exit `1`).

## Output and redaction

- **Default (text) mode:**
  - Exit `0`: print `OK` to `stdout` (`stderr` empty).
  - Exit `1`: print error lines to `stderr` (`stdout` empty).
- **`--json` mode:**
  - Exit `0` or `1`: print a JSON object to `stdout` (`stderr` empty) containing `ok` (boolean), `errors` (list of strings), and `values` (object mapping keys from `<env_file>` to their values), including when `<env_file>` or `<schema_file>` has parse errors.
- **Exit `2` (both modes):** Print a plain error message to `stderr` (`stdout` empty) regardless of `--json`.
- **Redaction and secret safety:**
  - In `--json` `values`, any key whose name contains `SECRET`, `TOKEN`, `KEY`, or `PASSWORD` (case-insensitive) must have its value replaced with `"[REDACTED]"`.
  - In **all** output modes (text mode and `--json` `errors`), error messages must never echo raw line contents or parsed values (report only file role/path, line number, key name when safely parsed, and error reason).

## Exit codes

- `0`: Validation succeeded.
- `1`: Validation failed (missing keys, unknown keys in `--strict` mode, or parse errors).
- `2`: Invalid CLI arguments or unreadable/missing/non-UTF-8 input files.

## Acceptance examples

1. **Valid file:** Schema has `APP_NAME=demo` and `DEBUG=`. `.env` has `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` prints `OK` to `stdout` (`stderr` empty) and exits `0`.
2. **Missing required key:** Schema has `APP_NAME=demo` and `API_KEY=changeme`. `.env` has only `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` reports `API_KEY` as missing on `stderr` (`stdout` empty) and exits `1`.
3. **JSON redaction:** Schema has `APP_NAME=demo`, `API_KEY=changeme`, and `db_password=changeme`. `.env` has `APP_NAME=billing`, `API_KEY=supersecret123`, and `db_password=s3cr3t`. Running `python3 -m envcheck .env --schema .env.example --json` exits `0` and prints JSON to `stdout` with `"APP_NAME": "billing"`, `"API_KEY": "[REDACTED]"`, and `"db_password": "[REDACTED]"`.
4. **Unknown keys and `--strict`:** Schema has `APP_NAME=demo`. `.env` has `APP_NAME=billing` and `EXTRA=1` (or `EXTRA=`). Without `--strict`, exits `0`; with `--strict`, reports `EXTRA` as unknown and exits `1`.
5. **Empty required value:** Schema has `API_KEY=changeme`. `.env` has `API_KEY=` or `API_KEY=""`. Running `envcheck` treats `API_KEY` as missing and exits `1`.
6. **Quoted value and `=` in value:** Schema has `DATABASE_URL=example`. `.env` has `DATABASE_URL="postgres://u:p@h/db?sslmode=require"`. Running with `--json` exits `0` and outputs `"DATABASE_URL": "postgres://u:p@h/db?sslmode=require"`.
7. **Malformed line without secret leak:** Schema has `API_KEY=changeme`. `.env` has `API_KEY="unterminated_supersecret123`. Running in text mode (`stderr`) or `--json` (`stdout`) exits `1`, reports the line number/parse error, and does **not** print `supersecret123`.
8. **Missing file or missing `--schema`:** Running with a nonexistent `<env_file>`, non-UTF-8 file, or without `--schema` exits `2` and prints a plain error message to `stderr` (`stdout` empty), even when `--json` is passed.

## Open / unresolved human intent questions

Per `adjudication/ADJUDICATION.md`, the following items require human intent and are **not** decided by agent consensus:

- **`ADJ-07` (duplicate keys):** Whether duplicate keys in `<env_file>` or `<schema_file>` should be rejected (exit `1`) or resolved as last-write-wins.
- **`ADJ-08` (`--json` `values` on empty and failure cases):** Desired `values` representation for optional empty keys (`DEBUG=`), empty sensitive keys (`API_KEY=`), and exit-`1` failure runs (partial redacted entries vs `{}`).
- **Non-blocking deferrals:** `ADJ-09` (redaction keyword list beyond `SECRET`, `TOKEN`, `KEY`, `PASSWORD`) and `ADJ-10` (exact error wording/ordering).
