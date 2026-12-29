# CounterSpec Experimental MVP v0.1

An intentionally minimal, plain-Markdown implementation of the CounterSpec workflow to test whether lightweight adversarial specification review helps developers deliver better software with less specification-related rework.

> **Experimental scope notice:** This MVP is a bounded prototype for empirical learning. It does **not** implement the full B2 specification, does **not** constitute a Validation Gate Pass, and makes **no** production, safety-critical, or regulated assurance claims.

## Layout

- `skills/review/SKILL.md` — Freeze a short brief, dispatch three fresh read-only critics in parallel, and seal immutable originals plus `manifest.md`.
- `skills/adjudicate/SKILL.md` — Fresh non-author adjudication: traceable deduplication, evidence check, separation of supported defects vs. human intent questions vs. non-defects, minimal repair proposals.
- `skills/verify-corrections/SKILL.md` — Fresh non-author verification of applied minimal edits against adjudicated findings, regressions, and open blockers (one bounded iteration, at most one targeted follow-up).
- `roles/` — Three neutral critic mandates:
  - `roles/critic-intent.md` (intent, missing behavior, ambiguity)
  - `roles/critic-consistency.md` (consistency, counterexamples, edge cases)
  - `roles/critic-implementability.md` (implementability, acceptance criteria, tests)
- `examples/envcheck/` — Complete runnable smoke test (`GOAL.md`, frozen/revised `BRIEF.md`, sealed critic reviews, adjudication, two-pass verification, Python CLI, acceptance tests, and `REPORT.md`).

## Quickstart

### 1. Prepare and freeze a short brief

Write a concise brief (`BRIEF.md`: intended behavior, explicit constraints, acceptance examples) and optionally a short `GOAL.md` defining human intent boundaries. Freeze it before review:

```bash
git commit -m "Freeze initial brief"
git rev-parse HEAD
shasum -a 256 BRIEF.md
```

### 2. Run the workflow (tested coding-agent subagent path)

This path was exercised end to end in Antigravity CLI using read-only subagents (`EnableWriteTools: false`):

1. **Challenge (`skills/review/SKILL.md`):** Launch three fresh, read-only subagents in parallel on the exact same frozen `BRIEF.md` (and optional `GOAL.md`), one per mandate in `mvp/roles/`. Do not share outputs across critics or continue the author session. Save each verbatim response to `reviews/critic-1-intent.md`, `reviews/critic-2-consistency.md`, and `reviews/critic-3-implementability.md`, plus `reviews/manifest.md`.
2. **Adjudicate (`skills/adjudicate/SKILL.md`):** Launch a fresh, read-only non-author subagent to read `BRIEF.md`, `GOAL.md`, and all sealed `reviews/` files and produce `adjudication/ADJUDICATION.md`.
3. **Correct & Verify (`skills/verify-corrections/SKILL.md`):** Apply only the accepted minimal repairs within human authorization (leave unresolved intent questions open for the human). Launch a fresh, read-only non-author verifier on the original brief, revised brief (`git diff`), and `ADJUDICATION.md` to produce `verification/VERIFICATION.md`. Allow at most one targeted follow-up if verification finds a regression.
4. **Build & Test:** Implement the software strictly within the verified contract, run automated acceptance tests, and report any unresolved human-intent items honestly.

**Recommended experimental model configuration** (used in the smoke test):
- Main coding session: Gemini Neon Medium
- Three fresh critics: 1× Gemini Neon Medium + 2× Gemini Helium Medium
- Independent adjudicator: Gemini Helium Medium
- Independent correction verifier: Gemini Neon Medium (Pass 1) / Gemini Helium Medium (Pass 2)

*(Model diversity alone does not establish independence; always record shared harness/vendor limits in `manifest.md`.)*

### 3. Manual fresh-session fallback

If your coding agent does not support isolated read-only subagents:

1. Open three separate fresh chat sessions (no shared history). Paste the frozen `BRIEF.md`, optional `GOAL.md`, and one mandate from `mvp/roles/` into each.
2. Save each verbatim output into `reviews/critic-{1,2,3}-*.md` and record models/timestamps/limits in `reviews/manifest.md`.
3. Open a fourth fresh session with `skills/adjudicate/SKILL.md`, the frozen brief, and the sealed reviews to produce `adjudication/ADJUDICATION.md`.
4. Edit `BRIEF.md` with only authorized minimal fixes, then open a fifth fresh session with `skills/verify-corrections/SKILL.md`, the `git diff`, and `ADJUDICATION.md` to produce `verification/VERIFICATION.md`.

## Run the smoke-test example (`envcheck`)

Inspect the actual review→adjudicate→correct→verify trail and run the acceptance tests (Python 3 standard library only, zero dependencies):

```bash
# Run all 9 acceptance tests
python3 -m unittest discover -s mvp/examples/envcheck/tests -v

# Run the CLI directly
PYTHONPATH=mvp/examples/envcheck/src python3 -m envcheck --help
```

To inspect the exact specification changes made after adjudication and verification:

```bash
git diff e79474e4e89b036abd75ae3dda6c6629a8b0647c..7c49189e1321a7c3e550995f1adda207cd54bf5b -- mvp/examples/envcheck/BRIEF.md
```

See `mvp/examples/envcheck/REPORT.md` for full smoke-test outcomes, limitations, and the proposed real-world comparative pilot.

## Expected outputs

- `reviews/critic-{1,2,3}-*.md` + `reviews/manifest.md` (sealed originals and provenance)
- `adjudication/ADJUDICATION.md` (traceable deduplication, outcomes, dissent, and human intent questions)
- Minimal `git diff` on `BRIEF.md`
- `verification/VERIFICATION.md` (honest non-author verification verdict)
- Runnable code, passing acceptance tests, and a short `REPORT.md`

## Known limitations

- **Repository-local only:** Plain Markdown skills co-located in `mvp/`; no standalone installer, schema compiler, or cross-harness conformance claim.
- **Common-harness caveat:** Subagents dispatched from one coordinator share the same CLI harness, workspace, and (in the smoke test) model vendor family.
- **Human authority still required:** CounterSpec surfaces product-intent ambiguities (like `ADJ-07` and `ADJ-08` in the smoke test) rather than resolving them autonomously; affected work stops or stays provisional until a human decides.
