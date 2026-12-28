# Operational Policy & Neutral Specialist Mandates — Review Run `CS-REV-002`

**Review Run:** `CS-REV-002`  
**Target Baseline:** `CS-REV-002-B2` (frozen Specification Snapshot `CS-REV-001-B2`, commit `2471eaaac411f104656e21d07ca716e5791a719a`)  
**Policy:** `VP-001 v2` (operational excerpts only; full approved policy retained by coordinator)  
**Assurance Context:** Whole-specification design assurance for implementation planning and verification of CounterSpec v0.1.

## 1. Authorized Files & Strict Isolation Rules

You MUST read ONLY the allowlisted files under `/Users/grove/projects/counterspec/reviews/run-002/clean/`:
1. `SPECIFICATION.md` (972 lines — read ALL lines in chunks to avoid 46,080-byte truncation!)
2. `GLOSSARY.md` (1,274 lines — read ALL relevant/needed lines; avoid truncation!)
3. `AUTHORITATIVE-DECISIONS-EXCERPTS.md` (Wayfinder Map `#1` + `D02`–`D31` excerpts)
4. `SCOPE-INVENTORY.md` (200 numbered units + structural sections + 36 tables + 5 families / 17 classes)
5. `OPERATIONAL-POLICY-AND-MANDATES.md` (this file)

**Prohibited channels:**
- Do NOT read ANY file outside `/Users/grove/projects/counterspec/reviews/run-002/clean/`. Do NOT access any other repository directory, root files, or host path.
- Do NOT access GitHub `grove/counterspec` issues, PRs, commits, or repository history.
- Do NOT communicate with any sibling critic. Return your sealed original record ONLY to the Coordinator (`1cbd82e0-ebd3-4099-ab5c-d52e8c6512e5`) via `send_message` (do NOT rely on final text outside `send_message`).
- Do NOT repair the specification, decide missing intent, open tickets, claim validation, or evaluate the Validation Gate.

**Primary-source lookup budget:** Read-only public primary documentation queries are permitted ONLY where proportionate to your mandate (primarily C04 for grounding/external dependency claims), **maximum 10 primary-source lookups** plus directly necessary version checks. Do NOT query `grove/counterspec`. Record exact URL, version/commit/date, quotes/locators, and any contrary evidence.

## 2. Neutral Specialist Mandates (All Five Read Entire B2; Primary Focus Assigned)

- **C01 — Semantic:** Test ambiguity, imprecision, terminology inconsistency; construct competing plausible interpretations and consequences; examine conditionality, definitions, normative modality/adoption, and cross-section terminology (especially `GLOSSARY.md` correspondence). Primary lead: `§1 MOD`, `§5 FND`, Header/§0/§0.2/§0.3.
- **C02 — Logical:** Test contradiction, infeasibility, vacuity; simultaneous vs mutually exclusive obligations, constraint satisfiability, state/transition and decision rule consistency, legitimate-success and non-vacuity counterexamples. Primary lead: `§4 IND`, `§9 VAL`, `§12 FRM`.
- **C03 — Coverage:** Test omission, underconstraint, overconstraint, missing progress property; derive necessary scenarios from authorized goals, negative controls and conditions, challenge missing error/edge/concurrency/stop behavior and inventory/exclusion adequacy without overprescribing designs. Primary lead: `§3 TAX`, `§6 PRO`, `§8 EVA`, `§0.1`, `§13/§13.1`.
- **C04 — Grounding:** Test false assumption, grounding gap, unsupported inference, Invalid External Dependency; verify individual applicable premises, trace evidence obligations, source/version/policy provenance and scope, check external capabilities/constraints with scoped primary-source queries (<=10 lookups); distinguish evidence gap, violation, refutation and valid conditional reliance. Primary lead: `§2 EPI`, `§11 POR`, `Appendix A`.
- **C05 — Intent Alignment:** Test incorrect requirement, policy misapplication, goal displacement; compare authorized decisions (`D02`–`D31`), explicit supersession boundaries, conditions and actual authority with adopted semantics; challenge permissions, obligations, proxy goals and trade-offs without deciding missing intent or treating factual truth as authority. Primary lead: `§7 ADJ`, `§10 INT`, `§0.2`, `§13.2`, `Appendix A`.

## 3. Required Original Finding & Coverage Record Structure

Return ONE complete, well-structured Markdown record containing:
1. **Header & Attempt Metadata:** Critic ID, Attempt ID (`CS-REV-002-Cxx-A01`), Mandate, exact baseline hashes verified from `SCOPE-INVENTORY.md`, files actually read (exact line ranges — prove full reads with zero truncation), web searches executed (0 if none), and confirmation of zero prohibited reads.
2. **Method & Self-Falsification Summary:** How you searched for counterexamples, competing interpretations, and actively tried to falsify your own candidate findings.
3. **Substantive Findings (`CS-REV-002-Cxx-F001`, `F002`, ...):** For EACH finding include:
   - Exact provisional ID (`CS-REV-002-Cxx-Fnnn`)
   - Defect family & class (from the 5 families / 17 classes)
   - Affected unit IDs & exact `SPECIFICATION.md` / `GLOSSARY.md` line citations and verbatim short quotes
   - Linked authoritative decision(s) (`D02`–`D31`, Map `#1`)
   - Clear claim, competing interpretation / concrete counterexample / failure scenario
   - Evidence vs assumptions separated; factual uncertainty/external version scope disclosed
   - Proposed **Severity-as-Consequence** (`Critical`, `High`, `Medium`, `Low`, or `Unknown`) with rationale (consequence, NOT confidence)
   - Proposed **Priority** and **Recommended Disposition** (`Fix/Clarify`, `Investigate`, `Seek human decision`, `Accept/defer candidate`, etc.) — recommendations only, not adjudicated decisions
   - Self-falsification attempt (strongest objection against your own finding & why it still stands)
4. **Rejected / Withdrawn Hypotheses:** Candidate defects you examined and rejected after checking B2 or `D02`–`D31` (with brief reason & locator).
5. **Substantive Coverage Ledger (Unit-by-Unit):** Cover ALL units in your primary lead section(s) — including primary-lead structural sections, Markdown tables, and glossary correspondence (especially C01/C05) — individually (`ID`, `method`, `specific question/property tested`, `evidence/reasoning`, `outcome: Finding(s) | No-finding | Limitation`, `line(s) examined`) AND provide a cross-section examination log for ALL other sections (`§0`–`§13`, `Appendix A`, key tables, glossary correspondence) confirming actual substantive inspection — a bare checkmark or "looks good" is insufficient!
6. **Residual Uncertainties, Limitations & Out-of-Scope Observations:** What you could not verify (e.g., runtime harness enforcement, deferred schemas, unversioned external docs) and any pre-adjudication `Decision Request` candidates if genuinely unresolved human intent was encountered.
