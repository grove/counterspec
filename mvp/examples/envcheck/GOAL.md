# Goal: `envcheck` (Disposable Smoke-Test Task)

## Purpose

Build a tiny, zero-dependency Python 3 command-line utility (`envcheck`) that validates a `.env` configuration file against a `.env.example` schema file before an application starts, and optionally outputs a safe redacted JSON summary suitable for CI logs.

This is a **disposable, low-risk smoke-test task** used to exercise the CounterSpec MVP v0.1 workflow end to end. It is not a benchmark or production utility.

## Human intent and authorization boundaries

When resolving specification defects during CounterSpec adjudication and correction, minimal edits to `BRIEF.md` are authorized **within** the following human intent:

1. **Read-only & zero dependencies:** Use only the Python 3 standard library. Never modify input files.
2. **Fail-closed validation:** Catch missing required keys and malformed lines rather than silently ignoring them.
3. **Strict secret safety:** Never print secret values in any output mode (JSON, human-readable text, or error messages).
4. **Keep scope minimal:** Do **not** add variable interpolation (`${VAR}`), multiline values, `export` shell syntax, file writing, or environment-variable fallback.
5. **Deterministic CI contract:** Exit codes, stdout/stderr separation, and JSON schema should be concrete enough to write deterministic automated acceptance tests.

Any material product decision outside these boundaries must be recorded as a human decision question rather than invented by agents.
