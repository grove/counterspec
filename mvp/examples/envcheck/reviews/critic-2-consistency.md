# Critic Review: Consistency, Counterexamples, and Edge Cases

## 1. Review metadata

- **Mandate:** Critic Mandate 2 (`critic-consistency.md`) — Consistency, Counterexamples, and Edge Cases
- **Target file:** `/Users/grove/projects/counterspec/mvp/examples/envcheck/BRIEF.md` (frozen commit `e79474e4e89b036abd75ae3dda6c6629a8b0647c`, SHA-256 `dbf834ac3b71a5d9ce95fcc484615724a8f099b1b854a0d2865e6dadd43f1c1a`)
- **Authorized context:** `/Users/grove/projects/counterspec/mvp/examples/envcheck/GOAL.md` (SHA-256 `dfa5594db87641d601bc5b7cf65969a3f4d5c38a75f7c11dd22998a7b98782ef`)
- **Session identifier:** `f00dd2d8-17c7-43d6-9ba1-45edb84ddef3`
- **Scope limitations:** Read-only specification review. No code, tests, peer reviews, or adjudication files were inspected or executed.

---

## 2. Findings

### `C2-01`
- **Claim:** The redaction rule is limited to `--json` `values` and does not specify case-insensitivity, allowing secret values to leak through error messages, text output, and lowercase/mixed-case key names.
- **Evidence:**
  - `BRIEF.md` (Output and redaction):
    > "- **Redaction:** In `--json` mode, any key whose name contains `SECRET`, `TOKEN`, `KEY`, or `PASSWORD` must have its value replaced with `"[REDACTED]"`."
  - `GOAL.md` (Human intent and authorization boundaries):
    > "3. **Strict secret safety:** Never print secret values in any output mode (JSON, human-readable text, or error messages)."
- **Counterexample:**
  1. **Error-message leak:** Schema has `API_KEY=changeme`. `.env` has a malformed line `API_KEY="unterminated_supersecret123`. Running `python3 -m envcheck .env --schema .env.example` (or with `--json`) reports a parse error. Because `BRIEF.md` only mandates redaction inside `--json` `values`, an error formatter that prints the offending line (e.g., `Line 1: malformed entry 'API_KEY="unterminated_supersecret123'`) exposes `supersecret123` in text mode and in `--json` `errors`.
  2. **Case-sensitivity leak:** Schema has `api_key=changeme`. `.env` has `api_key=supersecret123`. Under literal substring matching, `"api_key"` does not contain `"KEY"`, so `--json` outputs `"api_key": "supersecret123"`.
- **Consequence:** Directly violates `GOAL.md`'s strict secret-safety invariant in CI logs and encourages accidental secret disclosure during debugging of malformed `.env` files.
- **Proposed repair or decision question:**
  - Explicitly state that secret matching is case-insensitive (`SECRET`, `TOKEN`, `KEY`, `PASSWORD` matched on uppercased key name).
  - Explicitly prohibit echoing raw line contents or parsed values in any error message or human-readable output (report only file name, line number, error category, and key name when safely parsed).
  - *Human decision question:* Are the four substrings (`SECRET`, `TOKEN`, `KEY`, `PASSWORD`) sufficient for this disposable CLI, or should additional common patterns (e.g., `CREDENTIAL`, `AUTH`, `PASS`, `DSN`) be added?

### `C2-02`
- **Claim:** Treating empty values in `<env_file>` as "missing" creates an unresolved interaction with `--strict` mode for unknown keys and with `--json` `values` reporting.
- **Evidence:**
  - `BRIEF.md` (Validation rules):
    > "- Every key present in `<schema_file>` is required, unless its value in `<schema_file>` is empty (e.g. `DEBUG=`), in which case it is optional."
    > "- Empty values in `<env_file>` are treated as missing."
    > "- When `--strict` is set, any key in `<env_file>` not listed in `<schema_file>` is a validation error."
  - `BRIEF.md` (Output and redaction):
    > "- **`--json` mode:** Print a JSON object containing `ok` (boolean), `errors` (list of strings), and `values` (object mapping keys from `<env_file>` to their values)."
- **Counterexample:**
  1. Schema has `APP_NAME=demo`. `.env` has:
     ```text
     APP_NAME=billing
     EXTRA=
     ```
     Command: `python3 -m envcheck .env --schema .env.example --strict`.
     - If `EXTRA=` is literally treated as *missing* before `--strict` runs, `--strict` sees only `APP_NAME` and exits `0`.
     - If `--strict` checks all parsed keys in `<env_file>` regardless of value emptiness, `EXTRA` is an unknown key and the command exits `1`.
  2. Schema has `APP_NAME=demo` and `DEBUG=`. `.env` has `APP_NAME=billing` and `DEBUG=`. With `--json`, it is ambiguous whether `values` contains `{"APP_NAME": "billing", "DEBUG": ""}` or `{"APP_NAME": "billing"}`.
- **Consequence:** Two conformant implementations can return opposite exit codes (`0` vs `1`) under `--strict` and different JSON `values` objects, breaking deterministic CI tests.
- **Proposed repair or decision question:**
  - Clarify that "treated as missing" applies to the **required-key check** only (not key presence for `--strict`).
  - *Human decision question:* In `--strict` mode, should `EXTRA=` fail as an unknown key (fail-closed) or be ignored as missing? And should empty-valued keys from `<env_file>` be included as `""` or omitted from `--json` `values`?

### `C2-03`
- **Claim:** Duplicate keys in `<env_file>` or `<schema_file>` have no defined precedence or error behavior.
- **Evidence:**
  - `BRIEF.md` (Parsing rules):
    > "- Each entry is `KEY=VALUE`."
  - `BRIEF.md` (Validation rules):
    > "- Every key present in `<schema_file>` is required, unless its value in `<schema_file>` is empty (e.g. `DEBUG=`), in which case it is optional."
    > "- Empty values in `<env_file>` are treated as missing."
- **Counterexample:**
  1. Schema has `API_KEY=changeme`. `.env` has:
     ```text
     API_KEY=first_secret
     API_KEY=
     ```
     Under last-write-wins, `API_KEY` is empty (missing) → exit `1`. Under first-write-wins, `API_KEY` is `"first_secret"` → exit `0`. Under duplicate-key-is-error, both orders fail → exit `1`.
  2. Schema has:
     ```text
     DEBUG=
     DEBUG=true
     ```
     It is undefined whether `DEBUG` is optional or required.
- **Consequence:** Validation outcome and `--json` `values` depend on unstated dictionary insertion/overwrite behavior rather than the brief.
- **Proposed repair or decision question:**
  - *Human decision question:* Should duplicate keys in `<env_file>` and/or `<schema_file>` be rejected as validation/parse errors (exit `1`, consistent with fail-closed validation), or resolved by last-write-wins?

### `C2-04`
- **Claim:** Parsing and quote-stripping rules leave malformed quotes, multiple `=` characters, and whitespace handling undefined.
- **Evidence:**
  - `BRIEF.md` (Parsing rules):
    > "- Ignore blank lines and lines starting with `#`."
    > "- Each entry is `KEY=VALUE`."
    > "- Values may be wrapped in single quotes (`'...'`) or double quotes (`"..."`), which should be stripped when reading the value."
    > "- Keys must be non-empty."
  - `BRIEF.md` (Validation rules):
    > "- Malformed lines in `<env_file>` or `<schema_file>` should be reported as errors."
  - `GOAL.md`:
    > "2. **Fail-closed validation:** Catch missing required keys and malformed lines rather than silently ignoring them."
- **Counterexample:**
  1. **Mismatched/unclosed quotes:** `APP_NAME="demo` or `APP_NAME="demo'`. It is unspecified whether this is a malformed-line parse error (exit `1`) or whether quotes are only stripped when matched and otherwise kept verbatim.
  2. **Multiple `=` characters:** `API_TOKEN=abc123==` (base64) or `DATABASE_URL=postgres://u:p@host/db?sslmode=require`. Splitting with `split("=")` instead of `split("=", 1)` rejects valid entries or misparses them.
  3. **Whitespace lines/comments:** `   ` (spaces only) or `  # indented comment`. It is unspecified whether trimming occurs before checking for blank lines or leading `#`.
- **Consequence:** High likelihood of either rejecting valid real-world values (base64 tokens, URLs with query params) or silently accepting broken quotes instead of failing closed.
- **Proposed repair or decision question:**
  - Specify `split("=", 1)` so values may contain `=`.
  - Specify that blank lines are lines that are empty after trimming whitespace (`line.strip() == ""`), and state whether `#` comments allow leading whitespace.
  - Specify that a value starting with `'` or `"` must end with the matching quote (with no trailing characters after the closing quote), otherwise it is a malformed-line error (exit `1`).

### `C2-05`
- **Claim:** The boundary between exit codes `1` and `2`, and the stdout/stderr contract for error cases (especially with `--json`), are underspecified for deterministic testing.
- **Evidence:**
  - `BRIEF.md` (Output and redaction):
    > "- **Default (text) mode:** Print `OK` if valid, or list the errors if invalid."
    > "- **`--json` mode:** Print a JSON object containing `ok` (boolean), `errors` (list of strings), and `values` (object mapping keys from `<env_file>` to their values)."
  - `BRIEF.md` (Exit codes):
    > "- `0`: Validation succeeded."
    > "- `1`: Validation failed (missing keys, unknown keys in `--strict` mode, or parse errors)."
    > "- `2`: Invalid CLI arguments or unreadable/missing input files."
  - `GOAL.md`:
    > "5. **Deterministic CI contract:** Exit codes, stdout/stderr separation, and JSON schema should be concrete enough to write deterministic automated acceptance tests."
- **Counterexample:**
  1. **Invalid UTF-8 bytes:** `<env_file>` exists and is readable, but contains invalid UTF-8 (`0xff`). Is `UnicodeDecodeError` a "parse error" (exit `1`) or an "unreadable" input file (exit `2`)?
  2. **Exit code `2` with `--json`:** `python3 -m envcheck missing.env --schema .env.example --json` exits `2`. It is undefined whether stdout must remain empty (errors to stderr) or emit a JSON object with `ok: false`.
  3. **Text-mode error stream:** When validation fails without `--json`, it is undefined whether error lines are printed to stdout or stderr.
- **Consequence:** Automated CI tests checking stdout/stderr separation, JSON parseability on failure, or exit codes for corrupt UTF-8 files will be brittle or inconsistent across implementations.
- **Proposed repair or decision question:**
  - Explicitly classify `UnicodeDecodeError` (exit `1` as parse error vs exit `2` as unreadable file).
  - Specify stdout/stderr placement for: (a) text-mode `OK` (stdout), (b) text-mode validation errors (stdout or stderr), and (c) exit-`2` errors with and without `--json` (e.g., stderr message and empty stdout).
  - Clarify whether `--json` on exit `1` includes `values` for all successfully parsed entries (with redaction applied) and continues collecting all parse/validation errors rather than aborting on the first malformed line.

---

## 3. Limitations & Unverified Hypotheses

- **Out-of-scope syntax intentionally excluded by `GOAL.md`:** Variable interpolation (`${VAR}`), multiline values, `export` shell syntax, file writing, and environment-variable fallback are explicitly excluded by `GOAL.md` and were not raised as defects.
- **Unverified edge cases not elevated to findings:**
  - CRLF (`\r\n`) vs LF (`\n`) line endings are normally handled transparently by Python's text-mode universal newlines, so this was not elevated unless binary mode is used.
  - Permitted key character sets (e.g., spaces in keys like `FOO BAR=baz`, leading digits, or hyphens) are unspecified beyond "Keys must be non-empty," which is a minor ambiguity rather than an internal contradiction for this minimal scope.
  - Redaction behavior when a *schema* file itself contains a secret-like key name (e.g., `API_KEY=changeme`) is not addressed, though error messages should not echo schema values regardless under `GOAL.md` #3.
