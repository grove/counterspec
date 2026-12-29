# Critic Review: Implementability, Acceptance Criteria, and Tests

## Review Metadata

- **Mandate:** `Critic Mandate 3: Implementability, Acceptance Criteria, and Tests` ([critic-implementability.md](file:///Users/grove/projects/counterspec/mvp/roles/critic-implementability.md))
- **Target brief:** [BRIEF.md](file:///Users/grove/projects/counterspec/mvp/examples/envcheck/BRIEF.md) — frozen commit `e79474e4e89b036abd75ae3dda6c6629a8b0647c`, SHA-256 `dbf834ac3b71a5d9ce95fcc484615724a8f099b1b854a0d2865e6dadd43f1c1a`
- **Authorized context:** [GOAL.md](file:///Users/grove/projects/counterspec/mvp/examples/envcheck/GOAL.md) — SHA-256 `dfa5594db87641d601bc5b7cf65969a3f4d5c38a75f7c11dd22998a7b98782ef`
- **Session ID:** `3a3cbe12-7af7-4ed2-a958-04ab9f3138e9`
- **Scope limitations:** Read-only review of the three files listed above. No repository source code, tests, peer reviews, or prior adjudication files were read.

---

## Findings

### C3-01

- **Claim:** Stdout vs. stderr routing and error output format are unspecified for text-mode failures, `--json` parse/validation failures, and exit-`2` errors.
- **Evidence:**
  - `BRIEF.md` § *CLI interface*: "`--json`: Print a JSON summary to stdout instead of human-readable text."
  - `BRIEF.md` § *Output and redaction*: "**Default (text) mode:** Print `OK` if valid, or list the errors if invalid."
  - `BRIEF.md` § *Validation rules*: "Malformed lines in `<env_file>` or `<schema_file>` should be reported as errors."
  - `BRIEF.md` § *Exit codes*: "`1`: Validation failed (missing keys, unknown keys in `--strict` mode, or parse errors)." / "`2`: Invalid CLI arguments or unreadable/missing input files."
  - `GOAL.md` § *Human intent and authorization boundaries*: "Deterministic CI contract: Exit codes, stdout/stderr separation, and JSON schema should be concrete enough to write deterministic automated acceptance tests."
- **Test/implementation gap:** Only `--json` success output explicitly specifies `stdout`. Two conforming implementations can emit text-mode validation errors on `stdout` vs. `stderr`, emit plain text vs. JSON on `stdout` when `--json` hits a `<schema_file>` parse error (exit `1`), or emit JSON vs. plain text when `--json` hits an exit-`2` error. Automated tests asserting `stdout` / `stderr` and parsing JSON on non-zero exits cannot be written deterministically.
- **Consequence:** Incompatible CLI contracts for CI pipelines and flaky or brittle acceptance tests across implementations.
- **Proposed repair or decision question:** Explicitly define stream routing and format per exit code and mode—e.g.: (1) exit `0`: `OK` (text) or JSON object on `stdout`; (2) exit `1`: errors on `stderr` (text mode) or JSON object with `ok: false` on `stdout` (JSON mode), including parse errors in either file; (3) exit `2`: plain error message on `stderr` regardless of `--json`. Also clarify whether text-mode errors require a fixed format or only substring/key assertions (e.g., line number and key/reason).

### C3-02

- **Claim:** Core `.env` parsing rules leave high-frequency edge cases ambiguous (`=`, whitespace, quoting, duplicate keys, invalid UTF-8, and empty quoted values).
- **Evidence:**
  - `BRIEF.md` § *Parsing rules*:
    - "Read both files as UTF-8 text."
    - "Ignore blank lines and lines starting with `#`."
    - "Each entry is `KEY=VALUE`."
    - "Values may be wrapped in single quotes (`'...'`) or double quotes (`"..."`), which should be stripped when reading the value."
    - "Keys must be non-empty."
  - `BRIEF.md` § *Validation rules*:
    - "Empty values in `<env_file>` are treated as missing."
    - "Malformed lines in `<env_file>` or `<schema_file>` should be reported as errors."
- **Test/implementation gap:** Implementations will diverge on:
  1. **Values containing `=`** (e.g., `DATABASE_URL=postgres://...?a=b`): split on first `=` vs. treat as malformed.
  2. **Whitespace handling**: whitespace-only lines, leading whitespace before `#`, spaces around `KEY` or `VALUE` (stripped vs. preserved).
  3. **Quoting edge cases**: mismatched/unclosed quotes (`"abc`, `'abc"`), whether `KEY=""` / `KEY=''` becomes empty after stripping (and therefore optional in schema / missing in `.env`), and whether escapes inside quotes are unescaped or literal.
  4. **Duplicate keys** in either file: last-wins, first-wins, or validation error.
  5. **Invalid UTF-8** bytes: `UnicodeDecodeError` mapped to exit `1` (parse error) or exit `2` (unreadable input file).
  6. **Inline comments** (e.g., `FOO=bar # note`): literal value vs. comment stripping.
- **Consequence:** Different implementations will accept/reject the same `.env` file or extract different values and exit codes.
- **Proposed repair or decision question:** Decide and state minimal deterministic rules for: splitting on the first `=`; stripping leading/trailing whitespace when detecting blank/comment lines and around keys (and whether values preserve inner whitespace); treating mismatched/unclosed quotes as malformed lines; evaluating emptiness after quote stripping; defining duplicate-key behavior (error vs. last-wins); and mapping UTF-8 decode errors to exit `1` or exit `2`.

### C3-03

- **Claim:** The `--json` contract and redaction rule are underspecified for case sensitivity, secret safety outside `--json` `values`, and `values` contents on failure.
- **Evidence:**
  - `BRIEF.md` § *Output and redaction*:
    - "**`--json` mode:** Print a JSON object containing `ok` (boolean), `errors` (list of strings), and `values` (object mapping keys from `<env_file>` to their values)."
    - "**Redaction:** In `--json` mode, any key whose name contains `SECRET`, `TOKEN`, `KEY`, or `PASSWORD` must have its value replaced with `"[REDACTED]"`."
  - `GOAL.md` § *Human intent and authorization boundaries*: "Strict secret safety: Never print secret values in any output mode (JSON, human-readable text, or error messages)."
- **Test/implementation gap:**
  1. **Cross-mode secret leakage:** `BRIEF.md` restricts redaction to "In `--json` mode" and never forbids echoing raw offending lines or values in malformed-line error messages (text mode or JSON `errors`), directly risking a violation of `GOAL.md`'s strict secret safety requirement.
  2. **Case sensitivity:** It is unclear whether `SECRET`, `TOKEN`, `KEY`, `PASSWORD` matching is case-insensitive (e.g., `api_key`, `db_password`) or uppercase-only.
  3. **Empty/missing sensitive keys and failure states:** For `API_KEY=` in `.env`, implementations diverge on whether `values["API_KEY"]` is `"[REDACTED]"`, `""`, or omitted. On validation failure (`ok: false`, exit `1`), it is unclear whether `values` contains all successfully parsed entries from `<env_file>` (redacted) or `{}`.
  4. **Exact error strings / determinism:** `errors` is typed as "list of strings" with no required ordering or structure, though CI tests may only need substring checks if specified explicitly.
- **Consequence:** Potential secret leaks in CI logs on malformed lines (e.g., `API_KEY=real_secret` with an unclosed quote or stray syntax) and mismatched JSON assertions between implementations.
- **Proposed repair or decision question:** State explicitly that: (1) error messages in all modes must never echo raw line contents or values (e.g., report only filename, line number, and error category); (2) whether redaction substring matching is case-insensitive; (3) whether empty sensitive keys are redacted as `"[REDACTED]"` or omitted/left `""`; and (4) what `values` contains when `ok` is `false` (partially parsed redacted entries vs. `{}`).

### C3-04

- **Claim:** Acceptance examples cover only 3 happy/missing-key scenarios and omit core required behaviors including `--strict`, empty values, quoting, malformed lines, and exit `2`.
- **Evidence:**
  - `BRIEF.md` § *Acceptance examples*:
    1. "Valid file: Schema has `APP_NAME=demo` and `DEBUG=`. `.env` has `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` prints `OK` and exits `0`."
    2. "Missing required key: Schema has `APP_NAME=demo` and `API_KEY=changeme`. `.env` has only `APP_NAME=billing`. Running `python3 -m envcheck .env --schema .env.example` reports `API_KEY` as missing and exits `1`."
    3. "JSON redaction: Schema has `APP_NAME=demo` and `API_KEY=changeme`. `.env` has `APP_NAME=billing` and `API_KEY=supersecret123`. Running `python3 -m envcheck .env --schema .env.example --json` exits `0` and prints JSON with `"APP_NAME": "billing"` and `"API_KEY": "[REDACTED]"`."
- **Test/implementation gap:** No acceptance example verifies:
  - `--strict` failing with exit `1` on an extra key in `<env_file>` (nor non-strict mode succeeding with exit `0` on the same extra key).
  - An empty value in `<env_file>` (e.g., `API_KEY=`) being treated as missing and failing with exit `1`.
  - Quoted values (`'...'` and `"..."`) being stripped in JSON output.
  - Malformed lines in `<env_file>` and `<schema_file>` exiting `1` (both text and `--json`) without leaking sensitive text.
  - Exit `2` for missing `--schema`, unreadable/missing `<env_file>` or `<schema_file>`, or invalid CLI arguments.
- **Consequence:** An implementation can pass all stated acceptance examples while failing core requirements (`--strict`, malformed-line handling, empty-as-missing, quoting, and exit `2`).
- **Proposed repair or decision question:** Add minimal acceptance examples covering: (1) unknown key allowed without `--strict` (`0`) and rejected with `--strict` (`1`); (2) `API_KEY=` treated as missing (`1`); (3) quoted value stripped in `--json` output (`0`); (4) malformed line in `<env_file>` or `<schema_file>` (`1`, no value echoed); and (5) missing input file or missing `--schema` (`2`).

---

## Limitations & Unverified Hypotheses

- **No code or tests inspected:** Because this is a specification-only review, no existing `envcheck` implementation or test suite was read or executed.
- **Line-ending handling (`\r\n` vs `\n`):** Python's universal newlines in text mode normally normalize CRLF, so cross-platform line endings are likely low risk unless binary mode is used; this was not elevated to a finding.
- **Key character set:** `BRIEF.md` only requires "Keys must be non-empty." Whether keys should be restricted to `[A-Za-z_][A-Za-z0-9_]*` or allow dots/hyphens/spaces is a product decision left unraised as a defect beyond the whitespace/malformed-line ambiguity noted in `C3-02`.
