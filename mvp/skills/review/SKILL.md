---
name: counterspec-review
description: Coordinate three fresh, independent, read-only adversarial specification critics on a frozen brief, preserve immutable initial reviews before peer disclosure, and record provenance and limitations.
---

# CounterSpec Review Skill (MVP v0.1)

Use this skill to challenge a short software brief **before** implementation by running three fresh, independent, read-only critics in parallel and sealing their original outputs before any synthesis or adjudication.

## Inputs required

1. **Frozen brief:** Path to the brief (e.g., `BRIEF.md`) and its frozen identity (git commit SHA or SHA-256 hash).
2. **Authorized context (optional):** Any explicitly allowed background file (e.g., `GOAL.md`), kept strictly identical across all three critics. Never pass a seeded defect list or prior review outputs.
3. **Three critic mandates:**
   - `mvp/roles/critic-intent.md`
   - `mvp/roles/critic-consistency.md`
   - `mvp/roles/critic-implementability.md`
4. **Output directory:** Where to seal the three raw critic reviews and `manifest.md` (e.g., `reviews/`).

## Procedure

### 1. Freeze the input

- Verify the brief is saved and record its exact commit SHA (preferred) or content hash (`shasum -a 256 <brief>`).
- Confirm that no peer review, adjudication, or seeded defect inventory is included in the critic prompt or authorized context.

### 2. Dispatch three fresh, independent, read-only critics

- Launch **three separate fresh sessions or read-only subagents in parallel**, one per mandate:
  1. **Critic 1 (Intent):** `mvp/roles/critic-intent.md`
  2. **Critic 2 (Consistency):** `mvp/roles/critic-consistency.md`
  3. **Critic 3 (Implementability):** `mvp/roles/critic-implementability.md`
- **Isolation rules:**
  - Do **not** continue the author's session.
  - Do **not** share one critic's output with another critic.
  - Do **not** grant write tools to critics.
  - Provide each critic the **exact same** brief path/content and authorized context, differing only in its mandate.
- **Model configuration (recommended experimental default):**
  - One critic on a primary medium-tier model (e.g., Gemini Neon Medium) and two critics on a secondary medium-tier model (e.g., Gemini Helium Medium), or whatever distinct fresh sessions are available.
  - Record actual models and session IDs honestly. Model diversity alone does **not** guarantee independence—always note shared harness, prompt, or vendor limits.

### 3. Seal and join (immutable originals)

- Save each critic's verbatim output to its own file **before** any adjudication or cross-comparison:
  - `<output-dir>/critic-1-intent.md`
  - `<output-dir>/critic-2-consistency.md`
  - `<output-dir>/critic-3-implementability.md`
- Do **not** edit, normalize, or merge the sealed originals.
- Write `<output-dir>/manifest.md` recording:
  - Target brief path and frozen commit SHA / content hash.
  - Authorized context files provided.
  - For each critic: mandate, actual model/effort, session/subagent ID, completion status (including any failed or incomplete attempts), and timestamp.
  - Isolation and common-harness limitations (e.g., same orchestrator, same repo visibility, subagent vs manual fresh-session execution).

### 4. Manual fresh-session fallback

If your coding agent does not support isolated read-only subagents:
1. Open three separate fresh chat sessions (no shared history).
2. Paste the exact frozen brief (and authorized context) plus one mandate per session.
3. Copy each verbatim response into `critic-1-intent.md`, `critic-2-consistency.md`, and `critic-3-implementability.md`, and fill in `manifest.md`.

## Guardrails

- Never simulate or fabricate critic runs.
- Never disclose one critic's findings to another before all originals are sealed.
- Do not treat review completion as validation or a release gate.
- Zero findings from a critic is a valid outcome—do not re-prompt a critic to manufacture more defects.
