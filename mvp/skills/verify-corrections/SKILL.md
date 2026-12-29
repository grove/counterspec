---
name: counterspec-verify-corrections
description: Independently verify minimal corrections made to a brief after adjudication using a fresh eligible non-author session, checking defect resolution, preservation of existing behavior, and remaining concerns.
---

# CounterSpec Verify Corrections Skill (MVP v0.1)

Use this skill **after** minimal corrections have been applied to the brief, using a **fresh, eligible non-author session** (not the session that edited the brief).

## Inputs required

1. **Original frozen brief** (commit SHA or prior version) and **revised brief** (or exact `git diff`).
2. **Adjudication record:** `adjudication/ADJUDICATION.md`.
3. **Authorized context** (e.g., `GOAL.md`) and any human intent responses received.
4. **Output path:** e.g., `verification/VERIFICATION.md`.

## Procedure

### 1. Check every accepted repair

For each `Accept for repair` item in `ADJUDICATION.md`:
- Verify the revised brief actually resolves the substantiated defect and its concrete scenario/counterexample.
- Verify the change stayed **minimal** and **within authorized intent** (no unapproved scope creep or invented product decisions).

### 2. Check preservation and regressions

- Confirm that previously correct requirements, constraints, and acceptance examples were not accidentally weakened, contradicted, or broken by the edits.
- Check whether the edits introduced any new contradiction or untestable requirement.

### 3. Check unresolved items and blockers

- Confirm that any `Needs human intent` or `Deferred / Open` item was handled honestly (either explicitly answered by the human, or left open with affected work bounded/stopped).

### 4. Issue an honest verification verdict

Write `verification/VERIFICATION.md` containing:

1. **Verification metadata:** Verifier model/effort, session ID, original commit/hash, revised commit/hash, and eligibility/harness notes.
2. **Per-item verification table:**
   - `Adj ID`
   - `Verification status` (`Verified` | `Partially resolved` | `Unresolved` | `Regression introduced`)
   - `Evidence` (exact revised brief text or diff reference)
   - `Notes / Remaining concerns`
3. **Regression & preservation check:** Explicit check of unaffected behaviors and acceptance criteria.
4. **Overall outcome:**
   - `Ready for bounded implementation` (no unresolved material blockers), OR
   - `Targeted follow-up required` (at most **one** bounded follow-up iteration within budget), OR
   - `Blocked — stop affected work` (material blocker or unresolved human intent persists).

## Guardrails

- **One bounded iteration:** Allow at most one targeted follow-up after the initial correction pass. If a blocker still persists, record it honestly and stop affected work—do not loop indefinitely.
- **No rubber-stamping:** Report unresolved concerns, partial fixes, and residual ambiguities directly.
- **No over-claiming:** Passing verification means the specific adjudicated defects were checked against the revised brief; it is **not** a validation gate pass or proof of specification completeness.
