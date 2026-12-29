# CounterSpec Adjudication: `envcheck` CLI

## 1. Adjudication Metadata

- **Adjudicator session ID:** `de730348-8755-4fd2-8396-ca3541fcfe01`
- **Adjudicator model / effort:** Subagent (independent, read-only non-author session; exact model/effort label not exposed inside subagent context — *coordinator dispatch record: `Gemini Helium (Medium)`*)
- **Skill followed:** `mvp/skills/adjudicate/SKILL.md` (CounterSpec Adjudicate Skill, MVP v0.1)
- **Frozen brief:** `mvp/examples/envcheck/BRIEF.md`
  - **Frozen commit SHA:** `e79474e4e89b036abd75ae3dda6c6629a8b0647c`
  - **Brief SHA-256:** `dbf834ac3b71a5d9ce95fcc484615724a8f099b1b854a0d2865e6dadd43f1c1a`
- **Authorized context:** `mvp/examples/envcheck/GOAL.md` (SHA-256 `dfa5594db87641d601bc5b7cf65969a3f4d5c38a75f7c11dd22998a7b98782ef`)
- **Sealed inputs read:**
  - `mvp/examples/envcheck/reviews/manifest.md`
  - `mvp/examples/envcheck/reviews/critic-1-intent.md` (`C1-01`–`C1-05`)
  - `mvp/examples/envcheck/reviews/critic-2-consistency.md` (`C2-01`–`C2-05`)
  - `mvp/examples/envcheck/reviews/critic-3-implementability.md` (`C3-01`–`C3-04`)
- **Original findings accounted for:** 14/14 (`C1-01`–`C1-05`, `C2-01`–`C2-05`, `C3-01`–`C3-04`)
- **Eligibility / harness limitations:**
  - This adjudication ran as a fresh, read-only subagent conversation with no write tools and no shared conversation history with the brief author or the three critics.
  - **Common-harness caveat:** As recorded in `reviews/manifest.md`, all three critics and this adjudicator were dispatched by the same coordinator inside the same Antigravity CLI harness and workspace. Critic models were all from the same vendor family (Gemini Neon Medium and Gemini Helium Medium). Process separation does **not** establish full model-vendor or harness independence.
  - **Scope limitation:** Specification-only adjudication; no implementation code or test suites were read or executed.

---

## 2. Actionable Findings Table

| Adj ID | Source IDs | Category | Claim & evidence / counterexample | Consequence | Proposed minimal repair or human question | Outcome | Dissent / Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ADJ-01` | `C1-01, C2-01, C3-03` | `Supported defect` | `BRIEF.md` limits redaction to `--json` (`"In --json mode, any key whose name contains SECRET, TOKEN, KEY, or PASSWORD must have its value replaced with \"[REDACTED]\"."`) and does not forbid echoing raw lines/values in error messages or specify case-sensitivity. `GOAL.md` #3 requires: `"Never print secret values in any output mode (JSON, human-readable text, or error messages)."` Counterexamples: (1) `api_key=supersecret123` leaks under case-sensitive matching; (2) malformed line `API_KEY="supersecret123` leaks if error messages print the raw line. | Secret values can leak into CI logs in text mode, `--json` `errors`, and lowercase/mixed-case keys in `--json` `values`. | Specify case-insensitive substring matching (`SECRET`, `TOKEN`, `KEY`, `PASSWORD` matched on uppercased key name) in `--json` `values`. Explicitly forbid echoing raw line contents or parsed values in any error message or human-readable output (report only file role/path, line number, key name when safely parsed, and error reason). | `Accept for repair` | Authorized by `GOAL.md` #3. `C2-01`'s separate question about expanding the substring list is split out to `ADJ-09`. |
| `ADJ-02` | `C1-02, C2-05, C3-01` | `Supported defect` | `BRIEF.md` only states `stdout` for `--json` (`"--json: Print a JSON summary to stdout instead of human-readable text."`). It omits `stdout`/`stderr` routing for text-mode failures (exit `1`), `--json` parse/validation failures (exit `1`), and exit `2` errors with or without `--json`. `GOAL.md` #5 requires concrete `"stdout/stderr separation"` for deterministic CI tests. | Implementations diverge on whether errors go to `stdout` or `stderr` and whether exit `2` with `--json` emits JSON or plain text, breaking deterministic automated tests. | Define stream routing: exit `0` → `OK` or JSON object on `stdout` (empty `stderr`); exit `1` → errors on `stderr` in text mode (empty `stdout`), or JSON object with `ok: false` on `stdout` in `--json` mode (empty `stderr`), including parse errors in either file; exit `2` → plain error message on `stderr` (empty `stdout`) regardless of `--json`. | `Accept for repair` | Authorized by `GOAL.md` #5. **Dissent / caveat:** `C1-02` framed exit-`2` format under `--json` as a human question (plain text on `stderr` vs JSON on `stdout`). Standard Python `argparse`/CLI behavior uses `stderr` for exit `2`, so `stderr` is proposed as the minimal repair; a human may override if JSON on exit `2` is preferred. |
| `ADJ-03` | `C1-04, C2-04, C3-02` | `Supported defect` | `BRIEF.md` (`Parsing rules`) says `"Ignore blank lines and lines starting with #."`, `"Each entry is KEY=VALUE."`, `"Values may be wrapped in single quotes ('...') or double quotes (\"...\"), which should be stripped when reading the value."`, and `"Keys must be non-empty."`, without defining `=` inside values, whitespace trimming, or malformed quote handling. `GOAL.md` #2 requires fail-closed validation of malformed lines. Counterexamples: `DATABASE_URL=postgres://u:p@h/db?sslmode=require`, `API_TOKEN=abc==`, `APP_NAME="demo`, `APP_NAME="demo'`, `APP_NAME="demo"extra`, `   `, and `  # note`. | Implementations either reject valid real-world values containing `=` or silently accept malformed/unclosed quotes instead of failing closed. | State minimal deterministic parsing rules: treat lines empty after trimming whitespace as blank and lines starting with `#` after leading whitespace as comments; split entries on the first `=`; trim whitespace around `KEY` and require non-empty `KEY`; trim leading/trailing whitespace on unquoted `VALUE`; for values starting with `'` or `"`, require a matching closing quote with no trailing non-whitespace characters, otherwise report a malformed-line error (exit `1`). Keep values literal (no escape unescaping or inline `#` comment stripping, per `GOAL.md` #4). | `Accept for repair` | Authorized by `GOAL.md` #2, #4, and #5. All three critics converged on these exact gaps. |
| `ADJ-04` | `C1-05, C2-05, C3-02` | `Supported defect` | `BRIEF.md` requires `"Read both files as UTF-8 text."` and defines exit `1` as `"parse errors"` and exit `2` as `"unreadable/missing input files"`, but does not assign `UnicodeDecodeError` to either code. Counterexample: `<env_file>` contains invalid UTF-8 byte `0xff`. | Implementations diverge between exit `1` and exit `2` for non-UTF-8 input files, breaking deterministic CI assertions (`GOAL.md` #5). | Explicitly assign `UnicodeDecodeError` when reading `<env_file>` or `<schema_file>` to exit `2` (unreadable input file, error reported on `stderr` without echoing raw bytes). | `Accept for repair` | Authorized by `GOAL.md` #5. **Dissent / caveat:** All three critics left exit `1` vs exit `2` open. Assigning exit `2` treats UTF-8 decoding failure as an unreadable-file error before parsing begins; a human may reassign it to exit `1` if preferred as a parse error. |
| `ADJ-05` | `C1-03, C2-02, C3-02` | `Supported defect` | `BRIEF.md` (`Validation rules`) says `"Empty values in <env_file> are treated as missing."` and `"When --strict is set, any key in <env_file> not listed in <schema_file> is a validation error."` It does not specify whether emptiness is checked after quote stripping (e.g. `APP_NAME=""`, `DEBUG=""`, whitespace-only values) or whether `--strict` still flags `EXTRA=`. | Under `--strict`, `EXTRA=` yields exit `0` if "treated as missing" removes the key before `--strict` runs, vs exit `1` if `--strict` checks all parsed keys. `APP_NAME=""` also diverges depending on quote-stripping order. | Clarify that: (1) emptiness is evaluated **after** stripping matching quotes (and whitespace-only values after stripping quotes count as empty); (2) `"treated as missing"` applies only to required-key validation, so under `--strict` any parsed key in `<env_file>` absent from `<schema_file>` (including `EXTRA=`) fails validation (exit `1`). | `Accept for repair` | Authorized by `GOAL.md` #2 (fail-closed) and #5 (deterministic CI contract). `C1-03` and `C2-02` also asked whether `EXTRA=` might be ignored under `--strict`; fail-closed `GOAL.md` #2 resolves it as an error, though a human could explicitly override. |
| `ADJ-06` | `C3-04` | `Supported defect` | `BRIEF.md` (`Acceptance examples`) contains only 3 examples (valid file, missing required key, JSON redaction) and omits `--strict`, empty values in `<env_file>`, quoted values, malformed lines (without secret leaks), and exit `2`. | An implementation can pass all stated acceptance examples while failing core requirements. | Add concise acceptance examples for: (4) unknown key allowed without `--strict` (exit `0`) vs rejected with `--strict` (exit `1`); (5) `API_KEY=` treated as missing (exit `1`); (6) quoted value stripped in `--json` (exit `0`); (7) malformed line in `<env_file>` or `<schema_file>` (exit `1`, no raw value/line echoed); (8) missing input file or missing `--schema` (exit `2`, error on `stderr`). | `Accept for repair` | Authorized by `GOAL.md` #5 (deterministic automated acceptance tests). |
| `ADJ-07` | `C1-05, C2-03, C3-02` | `Decision question` | Duplicate keys in `<env_file>` or `<schema_file>` have no defined behavior (e.g., `API_KEY=first` followed by `API_KEY=` in `.env`, or `DEBUG=` followed by `DEBUG=true` in schema). | Validation outcome, optional/required status, and `--json` `values` depend on unstated dictionary overwrite behavior (first-wins vs last-wins vs error). | **Human question:** Should duplicate keys in `<env_file>` and/or `<schema_file>` be rejected as errors (exit `1`, fail-closed) or resolved as last-write-wins? | `Needs human intent` | **Blocking** for deterministic duplicate-key behavior/tests. `GOAL.md` #2 leans toward rejecting duplicates, but last-write-wins is a common `.env` convention; not invented here. |
| `ADJ-08` | `C1-02, C1-03, C2-02, C2-05, C3-03` | `Decision question` | `BRIEF.md` states `--json` outputs `values (object mapping keys from <env_file> to their values)`, leaving three edge cases ambiguous: (a) optional empty key `DEBUG=` in `<env_file>` (`"DEBUG": ""` vs omitted); (b) empty sensitive key `API_KEY=` (`"[REDACTED]"`, `""`, or omitted); (c) `values` on exit `1` (especially on parse errors: partially parsed redacted entries vs `{}`). | All options are deterministic and secret-safe, so implementations can produce valid yet incompatible JSON `values` objects, breaking exact JSON equality tests. | **Human question:** Confirm desired `--json` `values` shape for: (a) optional empty keys (`""` vs omitted), (b) empty sensitive keys (`"[REDACTED]"` vs `""` vs omitted), and (c) exit `1` / parse-error runs (partial redacted entries vs `{}`). | `Needs human intent` | **Blocking** for strict `--json` schema acceptance tests on empty/failure cases. |
| `ADJ-09` | `C2-01` | `Decision question` | `C2-01` asks whether the four redaction substrings (`SECRET`, `TOKEN`, `KEY`, `PASSWORD`) are sufficient or should expand to terms like `CREDENTIAL`, `AUTH`, `PASS`, `DSN`. | `BRIEF.md` explicitly enumerates those four substrings; expanding them alters the product contract and may trigger unexpected redaction of benign keys (e.g., `BYPASS_CACHE`). | **Human question (non-blocking):** Keep the four stated substrings (`SECRET`, `TOKEN`, `KEY`, `PASSWORD`) for this disposable smoke test, or add others? | `Deferred / Open` | Non-blocking deferral; no edit proposed. |
| `ADJ-10` | `C2-05, C3-03` | `Insufficient evidence / Out of scope` | Exact `errors` list ordering, collection strategy (collect all errors vs fail-fast on first parse error), and exact error message wording are unspecified (also noted in `C1-01` §3). | Strict string-equality tests on error prose would be brittle, though substring/line-number assertions still work deterministically. | Consider leaving exact error prose unspecified (test via substrings, line numbers, and keys). If exact ordering/collection is required, clarify whether all parse and validation errors should be collected in deterministic order (file order / key order) rather than stopping on the first error. | `Deferred / Open` | Non-blocking unless acceptance tests assert exact `errors` array equality. |

### Note on non-defect / out-of-scope observations from critic Limitations sections

All three critics explicitly respected `GOAL.md` #4 (minimal scope) and did **not** elevate the following to defects; they are recorded here for completeness only:

- **CRLF (`\r\n`) line endings:** Handled transparently by Python universal newlines in text mode (`C2`, `C3`).
- **Key character set** (e.g., restricting to `[A-Za-z_][A-Za-z0-9_]*` vs allowing hyphens/dots): Unspecified beyond non-empty (`C1` §3, `C2`, `C3`).
- **UTF-8 BOM (`\ufeff`)** and **schema-file value redaction:** Mentioned as low-priority notes (`C1` §3, `C2`); under `ADJ-01`, no schema values are ever echoed in error messages regardless.
- **Explicitly excluded by `GOAL.md` #4:** Variable interpolation (`${VAR}`), multiline values, `export` shell syntax, file writing, and environment-variable fallback remain out of scope.

---

## 3. Summary of Proposed Minimal Brief Edits (`Accept for repair` only)

These minimal edits are authorized by `GOAL.md` boundaries #2, #3, #4, and #5 and do **not** resolve `ADJ-07`–`ADJ-10`:

1. **`Parsing rules` (`ADJ-03`, `ADJ-04`):**
   - Clarify that reading non-UTF-8 input raises an unreadable-file error (exit `2`) without echoing raw bytes.
   - Define blank lines as empty after trimming whitespace (`line.strip() == ""`) and comment lines as starting with `#` after leading whitespace (`line.lstrip().startswith("#")`).
   - Split each entry on the first `=` (allowing `=` in values); trim surrounding whitespace on `KEY` and require non-empty `KEY`.
   - Trim leading/trailing whitespace on unquoted values. If a value starts with `'` or `"`, require a matching closing quote with no non-whitespace characters after it; otherwise report a malformed-line error (exit `1`). Keep values literal (no escape interpretation, no inline `#` comment stripping).
2. **`Validation rules` (`ADJ-05`):**
   - Clarify that emptiness is evaluated **after** stripping matching quotes (and whitespace-only values count as empty).
   - Clarify that `"Empty values in <env_file> are treated as missing"` applies only to the required-key check; `--strict` still rejects any parsed key in `<env_file>` not present in `<schema_file>` (including `EXTRA=`).
3. **`Output and redaction` (`ADJ-01`, `ADJ-02`):**
   - Make redaction matching **case-insensitive** for `SECRET`, `TOKEN`, `KEY`, and `PASSWORD` in `--json` `values`.
   - Require that error messages in **all** modes (default text and `--json` `errors`) never echo raw line contents or parsed values (report only file role/path, line number, key name when safely parsed, and error reason).
   - Specify `stdout`/`stderr` routing:
     - Exit `0`: `OK` (text) or JSON object (`--json`) on `stdout`; `stderr` empty.
     - Exit `1`: error lines on `stderr` in text mode (`stdout` empty); JSON object with `ok: false` on `stdout` in `--json` mode (`stderr` empty), including parse errors in either file.
     - Exit `2`: plain error message on `stderr` (`stdout` empty) regardless of `--json`.
4. **`Exit codes` (`ADJ-04`):**
   - Note that invalid UTF-8 (`UnicodeDecodeError`) in `<env_file>` or `<schema_file>` exits `2` as an unreadable input file.
5. **`Acceptance examples` (`ADJ-06`):**
   - Add 5 minimal examples covering: (4) unknown key without vs with `--strict` (exit `0` vs `1`); (5) `API_KEY=` treated as missing (exit `1`); (6) quoted value stripped in `--json` (exit `0`); (7) malformed line in `<env_file>` or `<schema_file>` (exit `1`, no value/line echoed); (8) missing file or missing `--schema` (exit `2`, error on `stderr`).

---

## 4. Unresolved Blockers & Human Decisions Required

### Blocking intent questions (stop affected build/test decisions until answered)

1. **`ADJ-07` — Duplicate keys (`C1-05, C2-03, C3-02`):** Should duplicate keys in `<env_file>` and/or `<schema_file>` be rejected as errors (exit `1`, fail-closed) or resolved as last-write-wins?
2. **`ADJ-08` — `--json` `values` on empty and failure cases (`C1-02, C1-03, C2-02, C2-05, C3-03`):**
   - Optional key with empty value (`DEBUG=`): emit `"DEBUG": ""` or omit `"DEBUG"`?
   - Sensitive key with empty value (`API_KEY=`): emit `"[REDACTED]"`, `""`, or omit?
   - Validation/parse failure (`ok: false`, exit `1`): emit partially parsed (redacted) entries or `{}`?

### Non-blocking deferrals

1. **`ADJ-09` — Redaction keyword list (`C2-01`):** Keep `SECRET`, `TOKEN`, `KEY`, `PASSWORD` as specified, or expand to additional substrings?
2. **`ADJ-10` — Error collection & exact formatting (`C2-05, C3-03`):** Confirm whether collecting all errors in deterministic order is desired, or leave exact ordering/prose unspecified and test via substrings/line numbers.
3. **Optional override check on `ADJ-02` & `ADJ-04`:** Confirm default repairs (exit `2` uses `stderr` plain text even with `--json`; `UnicodeDecodeError` exits `2` rather than `1`).
