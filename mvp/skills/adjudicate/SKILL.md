---
name: counterspec-adjudicate
description: Independently adjudicate sealed critic reviews by deduplicating traceably, classifying evidence-backed defects vs insufficient evidence vs human decision questions, and proposing minimal repairs without fabricating intent.
---

# CounterSpec Adjudicate Skill (MVP v0.1)

Use this skill **after** all three initial critic reviews are sealed. Run it in a **fresh, eligible non-author session** (neither the brief author nor one of the critics whose work is being merged, unless explicitly noted as a limitation).

## Inputs required

1. **Frozen brief** (exact same commit SHA / hash reviewed by the critics) and any authorized context (e.g., `GOAL.md`).
2. **Sealed critic reviews:**
   - `critic-1-intent.md`
   - `critic-2-consistency.md`
   - `critic-3-implementability.md`
   - `manifest.md`
3. **Output path:** e.g., `adjudication/ADJUDICATION.md`.

## Procedure

### 1. Inventory and traceable deduplication

- Read the frozen brief and all three sealed critic files.
- Group overlapping findings into a single adjudicated item while **preserving every original finding ID** (e.g., `C1-01 + C2-03`).
- Never silently drop a critic's finding; every original finding ID must appear in the adjudication table or in the "Non-actionable / Insufficient Evidence" section.

### 2. Evaluate merits independently

For each deduplicated item, check the claim directly against the frozen brief and authorized context. Classify it into one of three categories:

1. **Supported defect (within authorized intent):** Clearly substantiated by brief text and a concrete scenario/counterexample, and repairable without inventing new product intent.
2. **Genuine decision question (human intent required):** Substantiated ambiguity or conflict where resolving it requires a product/intent choice not settled by the brief or authorized goal.
3. **Insufficient evidence / out of scope / non-defect:** Unsupported claim, misreading of the brief, speculative architecture expansion, or nitpick with no material implementation impact.

### 3. Optional bounded challenge (only for material disputes)

- If two critics directly contradict each other on a material point, or a critical defect is borderline, you may run **one** bounded independent check (not a full peer-review matrix). Record any dissent explicitly rather than forcing consensus.

### 4. Produce the actionable findings table

Write `adjudication/ADJUDICATION.md` containing:

1. **Adjudication metadata:** Adjudicator model/effort, session ID, frozen brief commit/hash, sealed inputs read, and any eligibility/harness limitations.
2. **Actionable findings table** with columns:
   - `Adj ID` (`ADJ-01`, `ADJ-02`, ...)
   - `Source IDs` (e.g., `C1-01, C2-02`)
   - `Category` (`Supported defect` | `Decision question` | `Insufficient evidence / Out of scope`)
   - `Claim & evidence / counterexample`
   - `Consequence`
   - `Proposed minimal repair or human question`
   - `Outcome` (`Accept for repair` | `Needs human intent` | `Deferred / Open` | `Rejected`)
   - `Dissent / Notes`
3. **Summary of proposed minimal brief edits** (only for `Accept for repair` items within authorized intent).
4. **Unresolved blockers & human decisions required:**
   - Clearly separate **blocking** intent questions (must stop affected build work until answered) from **non-blocking** deferrals.
   - Optionally link to a human decision tracker (e.g., Wayfinder issue URL) for genuine unresolved decisions—do **not** automatically create tickets or write integration code.

## Guardrails

- **Human authority over intent:** Never invent product intent or accept risk on a human's behalf.
- **No fabricated evidence:** Verify every quote and counterexample against the actual frozen brief.
- **Preserve dissent:** A supported finding may remain open; never force agreement.
- **Minimal repairs only:** Fix the substantiated defect with the smallest clear change; do not rewrite the whole brief or expand scope.
