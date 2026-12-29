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

- Read both files as UTF-8 text.
- Ignore blank lines and lines starting with `#`.
- Each entry is `KEY=VALUE`.
- Values may be wrapped in single quotes (`'...'`) or double quotes (`"..."`), which should be stripped when reading the value.
- Keys must be non-empty.

## Validation rules

- Every key present in `<schema_file>` is required, unless its value in `<schema_file>` is empty (e.g. `DEBUG=`), in which case it is optional.
- Empty values in `<env_file>` are treated as missing.
- When `--strict` is set, any key in `<env_file>` not listed in `<schema_file>` is a validation error.
- Malformed lines in `<env_file>` or `<schema_file>` should be reported as errors.

## Output and redaction

- **Default (text) mode:** Print `OK` if valid, or list the errors if invalid.
- **`--json` mode:** Print a JSON object containing `ok` (boolean), `errors` (list of strings), and `values` (object mapping keys from `<env_file>` to their values).
- **Redaction:** In `--json` mode, any key whose name contains `SECRET`, `TOKEN`, `KEY`, or `PASSWORD` must have its value replaced with `"[REDACTED]"`.

## Exit codes

- `0`: Validation succeeded.
- `1`: Validation failed (missing keys, unknown keys in `--strict` mode, or parse errors).
- `2`: Invalid CLI arguments or unreadable/missing input files.

## Acceptance examples

1. **Valid file:** Schema has `APP_NAME=demo` and `DEBUG=`. `.env` has `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` prints `OK` and exits `0`.
2. **Missing required key:** Schema has `APP_NAME=demo` and `API_KEY=changeme`. `.env` has only `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` reports `API_KEY` as missing and exits `1`.
3. **JSON redaction:** Schema has `APP_NAME=demo` and `API_KEY=changeme`. `.env` has `APP_NAME=billing` and `API_KEY=supersecret123`. Running `python3 -m envcheck .env --schema .env.example --json` exits `0` and prints JSON with `"APP_NAME": "billing"` and `"API_KEY": "[REDACTED]"`.
