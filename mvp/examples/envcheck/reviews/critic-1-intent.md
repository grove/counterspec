# CounterSpec Critic Review — Intent, Missing Behavior, and Ambiguity

## 1. Review metadata

- **Mandate:** Critic Mandate 1: Intent, Missing Behavior, and Ambiguity (`/Users/grove/projects/counterspec/mvp/roles/critic-intent.md`)
- **Target brief:** `/Users/grove/projects/counterspec/mvp/examples/envcheck/BRIEF.md` (frozen commit `e79474e4e89b036abd75ae3dda6c6629a8b0647c`, SHA-256 `dbf834ac3b71a5d9ce95fcc484615724a8f099b1b854a0d2865e6dadd43f1c1a`)
- **Authorized context:** `/Users/grove/projects/counterspec/mvp/examples/envcheck/GOAL.md` (SHA-256 `dfa5594db87641d601bc5b7cf65969a3f4d5c38a75f7c11dd22998a7b98782ef`)
- **Session identifier:** `1a57b438-2180-48a8-ae3a-a4851d4f9fd7`
- **Scope limitations:** Read-only inspection of `BRIEF.md` and `GOAL.md` only; no repository code, tests, peer reviews, or adjudication artifacts were read or executed.

---

## 2. Findings

### `C1-01`

- **Claim:** `BRIEF.md` fails to enforce `GOAL.md`'s strict secret-safety requirement across error messages and leaves redaction key matching case-sensitivity unspecified.
- **Evidence:**
  - `GOAL.md` (line 13): `3. **Strict secret safety:** Never print secret values in any output mode (JSON, human-readable text, or error messages).`
  - `BRIEF.md` (`Output and redaction`, lines 32–34):
    - `**Default (text) mode:** Print OK if valid, or list the errors if invalid.`
    - `**Redaction:** In --json mode, any key whose name contains SECRET, TOKEN, KEY, or PASSWORD must have its value replaced with "[REDACTED]".`
- **Scenario:**
  1. `.env` contains `api_key=supersecret123` (lowercase key name) and is run with `--json`. A developer using case-sensitive substring matching (`"KEY" in key`) outputs `"api_key": "supersecret123"` unredacted, whereas another using case-insensitive matching redacts it.
  2. `.env` contains a malformed line with a secret value, such as `API_KEY="supersecret123` (unclosed quote) or `API_KEY supersecret123` (missing `=`). A developer who includes the raw offending line in the parse error message leaks `supersecret123` in both default text mode and `--json` `errors`.
- **Consequence:** Secret values can be printed to CI logs in direct violation of `GOAL.md` #3, and two developers will produce incompatible redaction behavior for non-uppercase key names.
- **Proposed repair or decision question:** Update `BRIEF.md` (`Output and redaction`) to: (1) specify **case-insensitive** substring matching for `SECRET`, `TOKEN`, `KEY`, and `PASSWORD`; and (2) require that error messages in both text and `--json` modes never include raw line text or parsed values (report only file path/role, line number, key name when parsed, and error reason).

---

### `C1-02`

- **Claim:** `BRIEF.md` omits stdout/stderr separation and the `--json` output contract on failure exit codes (`1` and `2`), conflicting with `GOAL.md`'s deterministic CI contract.
- **Evidence:**
  - `GOAL.md` (line 15): `5. **Deterministic CI contract:** Exit codes, stdout/stderr separation, and JSON schema should be concrete enough to write deterministic automated acceptance tests.`
  - `BRIEF.md` (`CLI interface`, line 13): `--json: Print a JSON summary to stdout instead of human-readable text.`
  - `BRIEF.md` (`Output and redaction`, lines 32–33):
    - `**Default (text) mode:** Print OK if valid, or list the errors if invalid.`
    - `**--json mode:** Print a JSON object containing ok (boolean), errors (list of strings), and values (object mapping keys from <env_file> to their values).`
  - `BRIEF.md` (`Exit codes`, lines 38–40): `0: Validation succeeded.`, `1: Validation failed (missing keys, unknown keys in --strict mode, or parse errors).`, `2: Invalid CLI arguments or unreadable/missing input files.`
- **Scenario:**
  1. Validation fails (exit `1`) in default text mode: Developer A prints errors to `stdout` (parallel to `OK`), while Developer B prints errors to `stderr`. Automated tests checking `stdout` vs `stderr` fail on one implementation.
  2. `<env_file>` is missing (exit `2`) when `--json` is passed: Developer A prints a plain error to `stderr` and nothing to `stdout`; Developer B prints `{"ok": false, "errors": [...], "values": {}}` to `stdout`.
  3. `<env_file>` has 1 valid key and 1 malformed line (exit `1`) with `--json`: Developer A returns `values: {"APP_NAME": "billing"}` (partial parsed keys, redacted), while Developer B returns `values: {}` on any parse failure.
- **Consequence:** CI callers and automated acceptance tests cannot reliably parse `stdout`/`stderr` or assert JSON `values` on non-zero exits.
- **Proposed repair or decision question:** Specify in `BRIEF.md`:
  - Exact stream routing (`stdout` vs `stderr`) for exit `0`, exit `1`, and exit `2` in both default and `--json` modes.
  - **Decision question for human:** On exit `1` in `--json` mode (especially when `<env_file>` or `<schema_file>` has parse errors), should `values` contain all successfully parsed (and redacted) entries from `<env_file>`, or be `{}`? And on exit `2` with `--json`, should output be plain text on `stderr` (standard CLI/argparse behavior) or a JSON error object on `stdout`?

---

### `C1-03`

- **Claim:** The rule `"Empty values in <env_file> are treated as missing"` is ambiguous for optional keys, `--strict` unknown keys, quoted empty values, and JSON `values` output.
- **Evidence:**
  - `BRIEF.md` (`Validation rules`, lines 25–27):
    - `Every key present in <schema_file> is required, unless its value in <schema_file> is empty (e.g. DEBUG=), in which case it is optional.`
    - `Empty values in <env_file> are treated as missing.`
    - `When --strict is set, any key in <env_file> not listed in <schema_file> is a validation error.`
  - `BRIEF.md` (`Parsing rules`, line 21): `Values may be wrapped in single quotes ('...') or double quotes ("..."), which should be stripped when reading the value.`
- **Scenario:**
  1. Schema has `DEBUG=` (optional) and `.env` has `DEBUG=`. Validation should succeed, but in `--json` mode Developer A omits `"DEBUG"` from `values` (because it is "treated as missing"), whereas Developer B includes `"DEBUG": ""`.
  2. Schema has `APP_NAME=demo`, `.env` has `APP_NAME=billing` and `EXTRA=`, and `--strict` is set. If `EXTRA=` is "treated as missing", Developer A ignores `EXTRA=` and exits `0`, while Developer B treats `EXTRA` as an unknown key and exits `1`.
  3. `.env` has `APP_NAME=""` or `APP_NAME=   ` (whitespace only), or schema has `DEBUG=""`. Developers may disagree on whether "empty" is checked before or after quote stripping and whether whitespace-only counts as empty.
- **Consequence:** Incompatible validation outcomes under `--strict`, incompatible required-key checks for `""`/whitespace values, and incompatible JSON `values` keys for optional entries.
- **Proposed repair or decision question:** Clarify in `BRIEF.md`: (1) whether emptiness is evaluated after quote stripping (and whether whitespace-only values are considered empty or non-empty) in both `<schema_file>` and `<env_file>`; and (2) **Decision question for human:** When an optional key is present with an empty value in `<env_file>` (e.g., `DEBUG=`), should it be omitted from `--json` `values` or emitted as `""`? And when `--strict` is enabled, should an unknown key with an empty value (`EXTRA=`) still fail validation?

---

### `C1-04`

- **Claim:** `.env` parsing rules do not define what makes a line malformed or how to handle `=` inside values, whitespace, and mismatched quotes.
- **Evidence:**
  - `BRIEF.md` (`Parsing rules`, lines 18–22):
    - `Ignore blank lines and lines starting with #.`
    - `Each entry is KEY=VALUE.`
    - `Values may be wrapped in single quotes ('...') or double quotes ("..."), which should be stripped when reading the value.`
    - `Keys must be non-empty.`
  - `BRIEF.md` (`Validation rules`, line 28): `Malformed lines in <env_file> or <schema_file> should be reported as errors.`
- **Scenario:**
  1. `DATABASE_URL=postgres://user:pass@host/db?sslmode=require` or `JWT_TOKEN=abc==`: Developer A splits on the first `=` (`line.split("=", 1)`), while Developer B treats multiple `=` as a malformed line.
  2. `APP_NAME="demo` (unclosed quote), `APP_NAME="demo'` (mismatched quotes), or `APP_NAME="demo"extra` (trailing characters): Developer A reports a malformed-line error (fail-closed), while Developer B strips nothing and keeps the raw string as the value.
  3. Indented comments (`  # note`), whitespace-only lines (`   `), or spaces around `=` (`APP_NAME = demo`): Developer A strips leading/trailing whitespace before checking blank/`#`/key/value, while Developer B treats `  # note` as a malformed line and `APP_NAME ` as a key containing a trailing space.
- **Consequence:** Real-world `.env` files will either falsely fail validation or silently parse wrong keys/values depending on which developer implements the parser, directly undermining `GOAL.md` #2 ("Fail-closed validation") and #5 ("Deterministic CI contract").
- **Proposed repair or decision question:** Add a concise parsing specification to `BRIEF.md`: split each entry on the first `=`; define whether leading/trailing whitespace is stripped for blank/comment lines, keys, and unquoted values; and explicitly list malformed-line conditions (e.g., no `=`, empty key after trimming, unclosed or mismatched quotes, or non-whitespace characters after a closing quote).

---

### `C1-05`

- **Claim:** Behavior for duplicate keys and non-UTF-8 input files is unspecified, creating a conflict between permissive defaults and fail-closed validation.
- **Evidence:**
  - `BRIEF.md` (`Parsing rules`, line 18): `Read both files as UTF-8 text.`
  - `BRIEF.md` (`Exit codes`, lines 39–40):
    - `1: Validation failed (missing keys, unknown keys in --strict mode, or parse errors).`
    - `2: Invalid CLI arguments or unreadable/missing input files.`
  - `GOAL.md` (line 12): `2. **Fail-closed validation:** Catch missing required keys and malformed lines rather than silently ignoring them.`
- **Scenario:**
  1. `<env_file>` defines `APP_NAME=staging` on line 1 and `APP_NAME=prod` on line 5 (or `<schema_file>` defines `DEBUG=` and later `DEBUG=true`). Developer A silently overwrites (last-wins), while Developer B reports a duplicate-key error and exits `1`.
  2. `<env_file>` contains invalid UTF-8 bytes (e.g., Latin-1 `0xff`). Developer A catches `UnicodeDecodeError` as an unreadable file and exits `2`, while Developer B treats it as a parse error and exits `1`.
- **Consequence:** Duplicate keys can silently mask misconfiguration in production or flip optional/required schema status, and invalid-UTF-8 test cases will fail on exit-code assertions.
- **Proposed repair or decision question:**
  - **Decision question for human:** Should duplicate keys in `<env_file>` and/or `<schema_file>` be rejected as parse/validation errors (exit `1`, fail-closed) or resolved as last-wins?
  - Clarify in `BRIEF.md` (`Exit codes`) whether a UTF-8 decoding error (`UnicodeDecodeError`) exits with `1` (parse error) or `2` (unreadable input file).

---

## 3. Limitations & Unverified Hypotheses

- **Unverified syntax edge cases (lower priority / may be out of scope):** `BRIEF.md` does not specify whether escape sequences inside double-quoted values (e.g., `\"`, `\n`) are interpreted or kept literal, whether inline comments (`KEY=val # comment`) are supported or part of the value, whether a UTF-8 BOM (`\ufeff`) at the start of a file should be stripped, or whether key names are restricted to a character set (e.g., `[A-Za-z_][A-Za-z0-9_]*`). Given `GOAL.md` #4 ("Keep scope minimal"), keeping values literal (no escape processing, no inline comment stripping) is likely intended, but this is not stated explicitly.
- **Error ordering and collection:** `BRIEF.md` does not state whether validation stops on the first parse error or collects all parse and validation errors in deterministic order (e.g., file order / sorted key order). If acceptance tests assert exact `errors` list ordering in `--json` mode, this would need to be pinned down.
- **Review scope:** Because no implementation or test suite was inspected, this review identifies specification defects solely from `BRIEF.md` and `GOAL.md`.
