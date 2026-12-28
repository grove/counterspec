# CounterSpec Review Run `CS-REV-002` — Critic `C05` (Intent Alignment) Original Record (Part 1 of 2)

## 1. Header & Attempt Metadata

- **Critic ID & Mandate:** `C05` — Intent Alignment (primary lead: `§7 ADJ-01`–`ADJ-14` & `ADJ-I1`–`ADJ-I7`, `§10 INT-01`–`INT-12` & `INT-I1`–`INT-I8`, `§0.2`, `§13.2`, `Appendix A`, and decision/authority glossary correspondence; whole-spec read across all of B2)
- **Attempt ID:** `CS-REV-002-C05-A01`
- **Disclosure Cohort:** `CS-REV-002-COHORT-01`
- **Review Run:** `CS-REV-002`
- **Target Baseline:** `CS-REV-002-B2` (frozen Snapshot `CS-REV-001-B2`, commit `2471eaaac411f104656e21d07ca716e5791a719a`)
- **Policy Context:** `VP-001 v2` operational excerpts (`OPERATIONAL-POLICY-AND-MANDATES.md`)
- **Verified Baseline Hashes (transcribed from `SCOPE-INVENTORY.md` L3–L4; read-only review environment provides no shell/hashing execution to independently recompute digests):**
  - `SPECIFICATION.md`: commit `2471eaaac411f104656e21d07ca716e5791a719a`, blob `eba0c957d7a0b4fc1aa5c96c0d0699c81c1810a8`, SHA-256 `9ac96ff86bb60bce591394cfdd5607efd658a136e63b5989899c2bf654d50557` (972 lines)
  - `GLOSSARY.md`: blob `7be43fd5d47db03ef58fad35fe16ecbc8ccc60da`, SHA-256 `719f4caebca5ce85a5cb0395946cdf547a18f696d3080962a2f47f456216ae12` (1,274 lines, 404 defined concepts)
- **Files Actually Read (100% full reads, zero truncation; all strictly inside `/Users/grove/projects/counterspec/reviews/run-002/clean/`):**
  1. `OPERATIONAL-POLICY-AND-MANDATES.md`: `L1–L50` (complete)
  2. `SCOPE-INVENTORY.md`: `L1–L296` (complete)
  3. `SPECIFICATION.md`: `L1–L150`, `L151–L300`, `L301–L450`, `L451–L600`, `L601–L750`, `L751–L880`, `L881–L972` (complete, all 972 lines)
  4. `AUTHORITATIVE-DECISIONS-EXCERPTS.md`: `L1–L200`, `L201–L400`, `L401–L600`, `L601–L800`, `L801–L1000`, `L1001–L1200`, `L1201–L1400`, `L1401–L1600`, `L1601–L1800`, `L1801–L2000`, `L2001–L2149` (complete, all 2,149 lines)
  5. `GLOSSARY.md`: `L1–L350`, `L351–L700`, `L701–L1000`, `L1001–L1274` (complete, all 1,274 lines; targeted re-reads of `L515–L584`, `L585–L644`, `L645–L685`, `L700–L734`, `L735–L795`, `L800–L880`, `L881–L920`, `L1090–L1150`, `L1245–L1274` for exact line-citation verification)
- **Web Searches Executed:** `0`
- **Isolation & Compliance Attestation:** Zero files read outside `/Users/grove/projects/counterspec/reviews/run-002/clean/`; zero queries to `grove/counterspec`; zero contact with sibling critics; zero file modifications; no repair proposals applied; no missing human intent decided; Validation Gate **not** evaluated.

---

## 2. Method & Self-Falsification Summary

I performed a clause-by-clause adversarial traceability and semantic comparison of frozen `SPECIFICATION.md` (`CS-REV-001-B2`) against all thirty owner-approved authoritative decision excerpts (`D02`–`D31`) and Wayfinder Map `#1` in `AUTHORITATIVE-DECISIONS-EXCERPTS.md`, plus terminology correspondence checks against `GLOSSARY.md`. Specifically:

1. **Supersession & Refinement Boundary Audit:** Checked every claim of supersession, confirmation, refinement, or preservation (`D30` → `D04` third-party-only limit only; `D31` confirms `D11 Q7`; `D20` narrows `D04` `Grounding gap`; `D23` reformulates `D10` `VAL-I5`).
2. **Modality & Qualifier Shift Audit:** Compared uppercase `MUST`/`MUST NOT`/`SHOULD`/`MAY` provisions and applicability qualifiers (`where applicable`, `where possible`, `where feasible`) in B2 against source Q-clauses under `D26` (`§0.2`).
3. **Authority, Permission & Role-Separation Audit:** Tested every actor permission, consolidation boundary, downgrade confirmation rule, `Referral Eligibility` precondition, `Read-only` discovery rule, and `Validation Evaluator` overlap rule for silent strengthening, weakening, or bypass.
4. **Proxy-Goal & State-Partition Counterexample Construction:** Constructed concrete failure scenarios (e.g., non-deferred benign `Low` defect with justified disposition and no remaining material risk; review run with a crashed/cancelled critic accounted for at sealing; formal overapproximation producing a spurious existential witness; pre-adjudication escalation citing `INT-04` directly).
5. **Crosswalk & URL Verification:** Checked all 30 comment URL IDs and approval dates in `Appendix A` (`L943–L972`) against `AUTHORITATIVE-DECISIONS-EXCERPTS.md` (all 30 matched!), and reconciled `§0.3` Reading Map and `Appendix A` Table 36 against actual inline `[Dxx]` citations in `SPECIFICATION.md`.
6. **Self-Falsification Discipline:** For every candidate finding I articulated the strongest B2-consistent reading or cross-reference defense before deciding whether to retain, downgrade severity, or reject/withdraw the hypothesis. Several plausible initial suspicions were rejected and recorded explicitly in §4.

*Note on Authority:* Factual/mathematical soundness was **not** treated as owner authorization; where B2 adds a technically sound obligation absent from `D02`–`D31`, it is reported as an authorization/traceability divergence rather than endorsed as implicitly approved.

---

## 3. Substantive Findings (`CS-REV-002-C05-F001`–`F009`)

### `CS-REV-002-C05-F001` — `VAL-14` Order 3 parenthetical misstates default `Low`-severity blocking rule
- **Defect Family / Class:** Intent Alignment — **Incorrect Requirement** *(secondary overlap: Logical — Contradiction with `VAL-05` and `VAL-14` rule (c))*
- **Affected Units & Citations:**
  - `VAL-14` Table 25 Order 3 (`SPECIFICATION.md` L586): `"Applicable mandatory risk or combined-risk requirement demonstrably violated (including known absence of verified correction and valid permitted acceptance for VAL-05 Critical/High/Medium/Low treatments, even if awaiting human decision or deferred)"`
  - Compare `VAL-05` Table 24 `Low` row (`SPECIFICATION.md` L554): `"Appropriate justified documented disposition; any remaining material risk requires policy-permitted valid acceptance"`
  - Compare `VAL-14` Key matrix rule `(c)` (`SPECIFICATION.md` L590): `"deferred Low defects still require justified disposition plus established absence or valid policy-permitted acceptance of any remaining material risk"`
- **Linked Authoritative Decision(s):** `D25` (`Q5`, `Q8`, `Q11`, `Canonical ordered risk-assessment and gate rule`)
- **Claim & Concrete Failure Scenario:** Grouping `Low` together with `Critical/High/Medium` inside Order 3's parenthetical `"known absence of verified correction and valid permitted acceptance"` diverges from `D25 Q8` in **both** directions:
  1. *False `Violated` (over-blocking):* Consider an applicable, substantiated, unaddressed `Low` defect (whether deferred or non-deferred) that has an appropriate justified documented disposition, **established absence of remaining material risk**, **no** verified correction, and **no** Risk Acceptance. `D25 Q8` establishes that this **satisfies** default `Low` risk treatment. Literal execution of Table 25 Order 3 classifies it as **`Violated`** (`Fail`).
  2. *Omitted violation case:* Conversely, `D25 Q8` makes justified documented disposition independently mandatory even when no material risk remains; the Order 3 parenthetical omits missing justified disposition.
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `VAL-14` L586, `VAL-05` L554, `VAL-14` L590, and `D25 Q8` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`). *Assumptions:* None regarding external tools; applies to any literal evaluator or conformance test encoding Table 25.
- **Severity-as-Consequence:** **Medium** — Directly corrupts the *deterministic* total ordered blocking matrix (`VAL-I11`) for benign `Low` findings, risking false `Fail` gate outcomes and inconsistent matrix conformance suites (`D25 Q12`).
- **Priority:** Medium
- **Recommended Disposition:** Fix/Clarify — Separate `Low` explicitly inside `VAL-14` Order 3 (e.g., citing missing justified disposition or known remaining material risk without valid policy-permitted acceptance) so Table 25 faithfully implements `D25 Q8` and `VAL-05`.
- **Self-Falsification Attempt:** *Strongest objection:* Order 3 says `"for VAL-05 ... Low treatments"` and rule `(c)` restates the correct `Low` rule for deferred `Low` defects, so readers can interpret the parenthetical loosely. *Why it still stands:* `VAL-14` is explicitly a *deterministic total ordered decision rule* (`VAL-I11`). Rule `(c)` mentions only *deferred* `Low` defects and does not retract the literal parenthetical `"absence of verified correction and valid permitted acceptance"` applying to `Low` (including non-deferred `Low` findings).

---

### `CS-REV-002-C05-F002` — `PRO-09` Stopping Reason partition assigns `"planned examination accounted for"` to `Completed (Review Completion)`
- **Defect Family / Class:** Intent Alignment — **Policy Misapplication** *(secondary overlap: Logical — Contradiction with `PRO-I6`; Semantic — Ambiguity)*
- **Affected Units & Citations:**
  - `PRO-09` (`SPECIFICATION.md` L350–L353): `"Partition reported **Stopping Reasons** into three disjoint states so incomplete or paused runs are never conflated with **Review Completion**:"` / `"- **Completed (Review Completion):** planned examination accounted for; no further justified authorized investigation."` / `"- **Paused / Awaiting Input:** awaiting human decision..."` / `"- **Stopped Incomplete:** resource budget exhausted; external limitation."`
  - `PRO-I6` (`SPECIFICATION.md` L375): `"Incomplete, paused or failed examination cannot be represented as Review Completion or completed coverage."`
  - `IND-09` (`SPECIFICATION.md` L234): `"Account for all planned attempts in that cohort (completed, incomplete, failed, cancelled, missing)"`
  - `GLOSSARY.md` (`Review Completion` L664–L665; `Stopping Reason` L754–L755) mirrors the same wording.
- **Linked Authoritative Decision(s):** `D07` (`Q17`), `D15` (`Q9`), `D31` (`Q7`)
- **Claim & Concrete Failure Scenario:** `D07 Q17` lists five stopping reasons without collapsing them into a three-way disjoint partition assigning `"planned examination accounted for"` to `Review Completion`. Meanwhile `D15 Q9` and `IND-09` define **"accounted for"** specifically to include *incomplete, failed, cancelled, and missing* attempts (explicitly *not* requiring successful completion). Scenario: a 2-critic review suffers an internal critic crash and cancels the attempt; neither `resource budget exhausted` nor `external limitation` applies, yet both planned attempts are *accounted for* at the Collective Sealing Barrier. Under `PRO-09` L351, `"planned examination accounted for"` routes this run into **`Completed (Review Completion)`**, directly colliding with `PRO-I6`. Worse, there is no distinct `Stopped Incomplete` reason for internal critic failure/cancellation.
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `PRO-09`, `PRO-I6`, `IND-09`, `GLOSSARY.md` L664–L665 & L754–L755, `D07 Q17`, `D15 Q9`. *Assumptions:* None; note `FRM-12` (L858) identifies `"partitioned review stopping/checkpoint behavior (PRO-09)"` as a candidate formalization target, where this collision becomes directly formalizable.
- **Severity-as-Consequence:** **Medium** — Risks misrepresenting runs containing failed, cancelled, or missing planned examinations as `Review Completion`, undermining `PRO-I6`, honest run reporting (`EVA-08`/`EVA-I4`), and downstream validation coverage interpretation.
- **Priority:** Medium
- **Recommended Disposition:** Seek human decision / Fix/Clarify — Clarify whether `Review Completion` means all planned examinations *completed* (vs. *accounted for* with explicit incomplete/failed/cancelled stopping reasons added to `Stopped Incomplete`), and align `PRO-09` and `GLOSSARY.md` L664–L665 / L754–L755.
- **Self-Falsification Attempt:** *Strongest objection:* `PRO-09` immediately states `"Report actual coverage and limitations. Pausing, Stopped Incomplete examination, Review Completion, Adjudication Completion and Validation Result are distinct."` *Why it still stands:* That disclaimer warns against conflation without fixing a predicate (`planned examination accounted for`) whose own canonical CounterSpec meaning (`D15 Q9`, `IND-09`) explicitly encompasses failed, cancelled, and missing attempts, nor providing a disjoint `Stopped Incomplete` slot for internal critic failures/cancellations.

---

### `CS-REV-002-C05-F003` — Unauthorized extension of `D13` in `FRM-06`, `FRM-07`, `FRM-12`, and `FRM-I5` (`Witness Applicability Assessment`)
- **Defect Family / Class:** Intent Alignment — **Incorrect Requirement** *(untraced addition beyond cited decision; factual soundness ≠ owner authority)*
- **Affected Units & Citations:**
  - `FRM-06` (`SPECIFICATION.md` L846): `"Symmetrically, an existential reachability, satisfiability, or non-vacuity witness in a representation (particularly under an overapproximation, where abstract behaviors may exceed admissible specification behaviors) requires **Witness Applicability Assessment** to verify that the witness maps to an admissible specification scenario under stated premises rather than a spurious abstraction artifact."`
  - `FRM-07` (`SPECIFICATION.md` L848): `"applying Witness Applicability Assessment (FRM-06) to existential witnesses under overapproximations"`
  - `FRM-12` (`SPECIFICATION.md` L858): `"spurious abstract existential witnesses"`
  - `FRM-I5` (`SPECIFICATION.md` L870): `"Assess both model counterexamples and existential witnesses (under overapproximations) before representing them as substantiated specification defects or established reachability/non-vacuity guarantees."`
  - `§0.2` (`SPECIFICATION.md` L22): `"the IDs, organization and consolidated wording are editorial aids for tracing and reviewing these decisions, not additional decisions."`
  - `GLOSSARY.md` L1264–L1265 defines `Witness Applicability Assessment`, yet `GLOSSARY.md` L1273–L1274 (`Formalization Invariant`) still says `"counterexample applicability"` only.
- **Linked Authoritative Decision(s):** `D13` (`Q9`, `Q10`, `Q11`, `Q18`, `Q19 #5`), `D02` / `§0.2`
- **Claim & Counterexample:** Mathematically, assessing existential witnesses under overapproximations is sound — **however**, `D13` (`Q10`, `Q18`, `Q19 #5`) authorizes and names **only** `Counterexample Applicability Assessment` for `Model Counterexamples`. No decision in `D02`–`D31` authorizes expanding `D13`'s invariant `FRM-I5` or adding a mandatory `Witness Applicability Assessment` requirement (and notice all four FRM units cite `[D13]` alone). Additionally, `FRM-06` requires `Witness Applicability Assessment` for existential witnesses in general (`"particularly under an overapproximation"`), whereas `FRM-07` and `FRM-I5` narrow it to `"(under overapproximations)"`.
- **Evidence vs. Assumptions:** *Evidence:* Exact absence of `Witness Applicability Assessment` / `existential witness` in `D13` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`), exact wording of `FRM-06`/`07`/`12`/`I5`, `§0.2` L22, and `GLOSSARY.md` L1264–L1274. *Note:* This finding does **not** dispute the mathematical truth that overapproximations admit spurious existential witnesses; it challenges presenting an unapproved extension as `[D13]`-authorized intent.
- **Severity-as-Consequence:** **Low** — Beneficial, technically sound safeguard in an optional subsystem (`FRM-01`), so operational harm is minimal; consequence is authority/traceability drift (violating `§0.2` L22's rule that consolidation adds no new decisions) and internal scope inconsistency (`FRM-06` vs `FRM-07`/`FRM-I5`/`GLOSSARY.md` L1273).
- **Priority:** Low
- **Recommended Disposition:** Seek human decision — Have the owner either explicitly ratify `Witness Applicability Assessment` as a formal clarification/extension of `D13` (resolving whether it applies to all non-exact/unestablished abstractions or only overapproximations, and updating `GLOSSARY.md` L1273) or mark it `Proposed` rather than `[D13]`-authorized.
- **Self-Falsification Attempt:** *Strongest objection:* `D13 Q11` (`Non-vacuity`) asks to examine meaningful reachability/legitimate success scenarios, so `Witness Applicability Assessment` is arguably implicit. *Why it still stands:* `D13 Q11` does not extend to general satisfiability/reachability witnesses outside non-vacuity and does not amend `D13 Q19 #5` (`FRM-I5`). Under `§0.2` L22 and `EPI-01`, implicit soundness does not confer decision provenance.

---

### `CS-REV-002-C05-F004` — Global supersession wording in `§0.2`, `TAX-02`, and `Appendix A` obscures `D20`'s narrowing replacement of `D04`'s `Grounding gap` criterion
- **Defect Family / Class:** Intent Alignment — **Policy Misapplication** *(secondary overlap: Semantic — Ambiguity / Terminology Inconsistency)*
- **Affected Units & Citations:**
  - `§0.2` (`SPECIFICATION.md` L22): `"a later decision supersedes an earlier decision only where expressly stated (specifically, D30 supersedes D04's third-party-only limitation for Invalid External Dependency while preserving all other D04 semantics; D31 expressly confirms D11 Q7)."`
  - `TAX-02` (`SPECIFICATION.md` L147): `"[D30] supersedes [D04]'s third-party-only limitation for Invalid External Dependency while preserving class identity, taxonomy cardinality and all other [D04] classes."`
  - `Appendix A` (`SPECIFICATION.md` L902): `"[D30] expressly supersedes **only** [D04]'s third-party-only limitation for Invalid External Dependency while preserving all other [D04] semantics and taxonomy cardinality."`
  - `Appendix A` `D04` row (`SPECIFICATION.md` L908): `"D04 | [Defect taxonomy][D04] *(third-party limit in Invalid External Dependency superseded by D30)* | §3 TAX"` *(no mention of `D20`!)*
  - Compare `D04` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`): `"Grounding gap | Necessary support for a material specification claim is absent or insufficient; this does not establish falsity."`
  - Compare `D20` (`Q1`): `"refines [D04 — Defect taxonomy] (Grounding Gap only, no new defect class)"` / `"requires a demonstrable failure to satisfy an applicable Grounding Obligation... Insufficient knowledge of a premise's truth alone is not proof of such failure."`
- **Linked Authoritative Decision(s):** `D04`, `D20`, `D30`
- **Claim & Competing Interpretation:** `D20` substantively **replaced** `D04`'s `Grounding gap` detection criterion with a materially narrower rule (absent/insufficient support alone is no longer a `Grounding Gap` absent an applicable `Grounding Obligation` violation). Although `§3` intro (`L143`) accurately notes `"refined by [D20] (Grounding gap) and partially superseded by [D30]"`, the **global** supersession rule in `§0.2` L22 and master index in `Appendix A` L902/L908 claim `"preserving all other D04 semantics"` without noting `D20` — and `§0.2`'s rule `"supersedes ... only where expressly stated"` creates a precedence puzzle because `D20` calls its narrowing a *"refinement"*, not *"supersession"*. A reader checking `§0.2` or `Appendix A` row `D04` could mistakenly apply `D04`'s broader original `Grounding gap` rule. *(Similarly, `D23 Q12` "reformulates" `D10` `VAL-I5` without saying "supersedes".)*
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `§0.2` L22, `§3` L143, `TAX-02` L147, `Appendix A` L902/L908/L926, `D04` §2, `D20` Q1, `D30` Q9. *Assumptions:* None.
- **Severity-as-Consequence:** **Low** — `TAX-02` Table 6 (`L162`) correctly states `D20`'s rule, so direct harm is bounded; consequence is misleading supersession/authority bookkeeping in `§0.2` and `Appendix A`.
- **Priority:** Low
- **Recommended Disposition:** Fix/Clarify — Clarify in `§0.2` L22, `TAX-02` L147, and `Appendix A` L902/L908/L926 that `D30` supersedes *only* `D04`'s third-party-only limitation while `D20` separately refines/narrows `D04`'s `Grounding gap` criterion (and note how `refines`/`reformulates` interacts with `"supersedes ... only where expressly stated"`).
- **Self-Falsification Attempt:** *Strongest objection:* `D30` itself writes `"other D04 decisions remain unchanged"`, and `§0.2` L22 says `"D14–D31 clarify and extend D02–D13"`. *Why it still stands:* In `D30`, `"other D04 decisions remain unchanged"` scopes *D30's own effect*. Repeating `"preserving all other D04 semantics"` unconditionally in `§0.2` and omitting `D20` from `Appendix A`'s `D04` row misstates the net status of `D04` after both `D20` and `D30`.

---

### `CS-REV-002-C05-F005` — `INT-04` omits `authority` requirements from its `Referral Eligibility` clause
- **Defect Family / Class:** Intent Alignment — **Incorrect Requirement** *(secondary overlap: Coverage — Omission; Semantic — Terminology Inconsistency with `GLOSSARY.md`)*
- **Affected Units & Citations:**
  - `INT-04` (`SPECIFICATION.md` L631): `"**Referral Eligibility** requires record preservation, applicable disclosure clearance, cross-examination where feasible (with any infeasibility explicitly documented as an examination limitation, PRO-06), consolidation and applicable adjudication before **Decision Referral**"`
  - `PRO-10` (`SPECIFICATION.md` L364): `"refer remaining open questions only after **Referral Eligibility** is satisfied (INT-04)."`
  - Compare `D31 Q4` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`): `"Referral Eligibility requires applicable adjudication, record preservation, disclosure and **authority** requirements."`
  - Compare `D31 Q10`: `"an outstanding question may be referred only after applicable adjudication, **semantic matching**, disclosure clearance and **authorization**."`
  - Compare `GLOSSARY.md` (`Referral Eligibility`, L1106–L1107): `"Established satisfaction of the applicable adjudication, record preservation, disclosure and **authority** requirements for transferring a **Decision Need** to a **Decision Workflow Integration**."`
- **Linked Authoritative Decision(s):** `D31` (`Q4`, `Q10`), `D11` (`Q7`, `Q9`, `Q15`)
- **Claim & Failure Scenario:** `INT-04` enumerates the prerequisites for `Referral Eligibility` (cross-referenced directly by `PRO-10`), yet omits **authority/authorization requirements** (present in both `D31 Q4`/`Q10` and `GLOSSARY.md` L1106–L1107) and does not cross-reference `INT-05` semantic matching (`D31 Q10`). An agent implementing `PRO-10` → `INT-04` could treat a post-adjudication, disclosed question as *referral-eligible* without verifying authority/authorization to refer (distinct from who holds authority to *answer* the question!).
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `INT-04` L631, `PRO-10` L364, `D31 Q4/Q10`, and `GLOSSARY.md` L1106–L1107. *Assumptions:* None.
- **Severity-as-Consequence:** **Low** — Mitigated partially by `INT-05` (semantic matching), `INT-10` (Integration Authority Mode), and `GLOSSARY.md`, though `INT-04` itself is internally incomplete as the canonical definition referenced by `PRO-10`.
- **Priority:** Low
- **Recommended Disposition:** Fix/Clarify — Add `"applicable authority/authorization requirements"` (and cross-reference `INT-05` semantic matching) to `INT-04`'s `Referral Eligibility` sentence.
- **Self-Falsification Attempt:** *Strongest objection:* `INT-04` later lists `"required authority"` inside referral content, and `INT-10` governs operational write permissions. *Why it still stands:* Payload field `"required authority"` identifies the *decision-maker* who can settle the question, not satisfaction of *authorization to make the referral* (e.g., proposal vs authorized-write mode). `GLOSSARY.md` L1106–L1107 explicitly includes `"authority requirements"` inside `Referral Eligibility` itself.

---

### `CS-REV-002-C05-F006` — `EPI-03` shifts `D03 Q7`'s `"should ... where applicable"` to `"MUST ... where possible"` without a traceable `Modality Migration Record`
- **Defect Family / Class:** Intent Alignment — **Policy Misapplication** *(untracked modality & qualifier shift under `D26`)*
- **Affected Units & Citations:**
  - `EPI-03` (`SPECIFICATION.md` L121): `"Evidence **MUST** carry sufficient provenance for independent examination **where possible**: source identity/locator, relevant passage or observation, version/date, applicable environment and conditions, access and other limitations. Mark missing/unverifiable provenance explicitly."`
  - `D03 Q7` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`): `"Evidence **should** carry sufficient provenance to be independently examined: source identity and locator, relevant passage or observation, version/date, environmental conditions, and limitations, **where applicable**."`
  - `§0.2` (`SPECIFICATION.md` L29, L32) & `D26 Q5/Q10/Q11`: distinguishes `SHOULD` from `MUST`, distinguishes applicability qualifiers (`where applicable`) from feasibility qualifiers (`where possible`), and requires a traceable `Modality Migration Record` + eligible non-author verification before claiming editorial immateriality.
- **Linked Authoritative Decision(s):** `D03` (`Q7`), `D26` (`Q5`, `Q10`, `Q11`), Map `#1` (`D03` summary)
- **Claim:** `EPI-03` performs **two** untracked shifts relative to `D03 Q7`: (1) modality strengthening `should` → `MUST` (precisely the canonical `D26 Q11` non-editorial example!), and (2) qualifier shift `where applicable` (relevance) → `where possible` (feasibility). No `Modality Migration Record` or owner decision authorizing this shift exists in the allowlisted B2 snapshot.
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `EPI-03` L121, `D03 Q7`, `D26 Q10–Q11`, `§0.2` L32. *Uncertainty:* An external `Modality Migration Record` could exist outside the allowlisted `clean/` snapshot (not visible to C05).
- **Severity-as-Consequence:** **Low** — Operational risk is cushioned by `"where possible"` and `"Mark missing/unverifiable provenance explicitly"`, and provenance requirement is strongly aligned with `D03`'s Map `#1` summary (`"require provenance"`) and `D10` traceability; consequence is unrecorded modality/qualifier migration under `D26`/`MOD-I7`.
- **Priority:** Low
- **Recommended Disposition:** Investigate / Fix/Clarify — Produce or link a `Modality Migration Record` (`D26 Q10`) reconciling `D03 Q7` (`should ... where applicable`), Map `#1` (`require provenance`), and `EPI-03` (`MUST ... where possible`), restoring `where applicable` or obtaining confirmation.
- **Self-Falsification Attempt:** *Strongest objection:* Map `#1`'s index summary of `D03` says `"require provenance"`, so `MUST` may reflect owner intent, and `D03` used informal lowercase `should`. *Why it still stands:* `D26 Q10–Q11` exists precisely because informal `should` → `MUST` conversions must be explicitly assessed and recorded rather than assumed editorially immaterial — and the separate `where applicable` → `where possible` shift is not justified by Map `#1` either.

---

### `CS-REV-002-C05-F007` — `ADJ-04` Table 17 (`Consolidate` row) omits actor authority, `ADJ-11` non-author scrutiny, and `dissent` preservation
- **Defect Family / Class:** Coverage — **Omission** *(secondary overlap: Intent Alignment — Incorrect Requirement relative to `D08` & `D16 Q5`)*
- **Affected Units & Citations:**
  - `ADJ-04` Table 17 (`SPECIFICATION.md` L398): `"| Consolidate | Adjudicated disposition establishing justified semantic equivalence (distinct from Phase 6 provisional structural grouping, PRO-03); preserve original evidence, independent contributions and manifestations. |"`
  - Compare `ADJ-04` Table 17 `Dismiss` row (`SPECIFICATION.md` L397): `"| Dismiss | Evidence or applicable authorized scope/materiality determination (subject to ADJ-11 independent review for authored scope and ADJ-13 dissent preservation); never unsupported declaration of falsity. |"`
  - Compare `D08` §2 table (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`): `"| Consolidate | **Agent** with sufficient justification of semantic equivalence; preserve original records, evidence, independence and meaningful manifestations. |"`
  - Compare `D16 Q5`: `"Material consolidation decisions affecting independently adjudicable claims require independent non-author scrutiny... retained original claims, evidence, independent contributions and **dissent**."`
- **Linked Authoritative Decision(s):** `D08` (§2 disposition table), `D16` (`Q5`)
- **Claim:** In Table 17 (`Disposition | Authority/boundary`), `Consolidate` omits (1) **who** holds disposition authority (`Agent`/`Adjudicator`), (2) the `ADJ-11` non-author scrutiny requirement for material consolidation affecting independently adjudicable claims on authored scope (asymmetrically included in `Dismiss` immediately above!), and (3) explicit preservation of `dissent` / `original claims` (`D16 Q5`).
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `ADJ-04` L397–L398, `D08` §2 table, `D16 Q5`, `ADJ-11` L416, `PRO-03` L329. *Assumptions:* None.
- **Severity-as-Consequence:** **Low** — `ADJ-11` L416, `PRO-03` L329, and `ADJ-I3` L447 carry the substantive safeguards elsewhere in B2, so consequence is an incomplete and asymmetric authority table that could mislead a reader consulting `ADJ-04` directly.
- **Priority:** Low
- **Recommended Disposition:** Fix/Clarify — Restore actor authority, add the `ADJ-11` non-author scrutiny cross-reference, and explicitly include original claims and dissent in Table 17's `Consolidate` row.
- **Self-Falsification Attempt:** *Strongest objection:* `ADJ-11` and `PRO-03` already enforce non-author scrutiny for consolidation. *Why it still stands:* Table 17 specifically purports to specify `Authority/boundary` for each disposition and explicitly includes the `ADJ-11`/`ADJ-13` references on `Dismiss` (L397) while omitting them on `Consolidate` (L398).

---

### `CS-REV-002-C05-F008` — `§0.3` Reading Map and `Appendix A` crosswalk table drift from actual inline `[Dxx]` citations in B2
- **Defect Family / Class:** Semantic — **Imprecision** *(editorial traceability mapping inconsistency; deliberately **not** overclaimed as `Grounding Gap` because `Appendix A` L900 disclaims authority-hierarchy status)*
- **Affected Units & Citations:**
  - `§0.3` Reading Map (`SPECIFICATION.md` L39, L45, L46, L50)
  - `Appendix A` Table 36 (`SPECIFICATION.md` L920–L937)
- **Linked Authoritative Decision(s):** `D14`–`D26`, `D28`, `D30`, `D31` (crosswalk accuracy for `§0.2` L22 & `Appendix A` L900)
- **Verified Concrete Discrepancies:**
  1. `§0.3` L39 (`§2`): lists `[D30]`, yet `§2` (`L115–L141`) has **zero** `[D30]` citations.
  2. `§0.3` L45 (`§8`): omits `[D30]` (yet `EVA-06` L474 cites `[D30]`, and `Appendix A` `D30` L936 lists `§8 EVA (EVA-06)`).
  3. `§0.3` L46 (`§9`): omits `[D14]` (yet `VAL-07` L561 cites `[D14]`, and `Appendix A` `D14` L920 lists `§9 VAL (VAL-07)`).
  4. `§0.3` L50 (`§13`): omits `[D20]–[D26], [D29]–[D31]` (yet `§13.1` L887 cites `[D20]–[D31]` and L892 cites `[D31]`).
  5. `Appendix A` omits inline-cited units on:
     - `D14` (L920): omits `ADJ-11` (L413), `ADJ-12` (L422), `ADJ-14` (L433).
     - `D15` (L921): omits `IND-02` (L198), `IND-10` (L238), `PRO-07` (L346), `PRO-10` (L359), `ADJ-14` (L433), `EVA-13` (L498).
     - `D16` (L922): omits `IND-10` (L238), `ADJ-12` (L422), `ADJ-13` (L428), `ADJ-14` (L433), `VAL-13` (L573), `VAL-16` (L597).
     - `D17` (L923): omits `ADJ-14` (L433), `EVA-13` (L498), `VAL-02` (L533).
     - `D18` (L924): omits `ADJ-14` (L433), `VAL-15` (L592).
     - `D19` (L925): omits `MOD-07` (L82), `TAX-06` (L175), `PRO-10` (L359), `VAL-13` (L573), `VAL-16` (L597).
     - `D20` (L926): omits `MOD-07` (L82), `TAX-06` (L175), `FND-02` (L257), `ADJ-12` (L422), `ADJ-13` (L428), `VAL-14` (L579).
     - `D21` (L927): omits `VAL-14` (L579), `VAL-15` (L592).
     - `D22` (L928), `D23` (L929), `D24` (L930): each omits `VAL-14` (L579).
     - `D25` (L931): omits `MOD-07` (L82), `TAX-06` (L175).
     - `D26` (L932): lists `MOD-04`, yet `MOD-04` (L65) has **no** `[D26]` tag.
     - `D28` (L934): omits `TAX-06` (L175), `EVA-13` (L498).
     - `D30` (L936) & `D31` (L937): omit `§0.2` (L22); `D31` also omits `§13.1` (L892).
  *(Note: all 30 Appendix A reference URLs and comment IDs `L943–L972` were verified exact against `AUTHORITATIVE-DECISIONS-EXCERPTS.md`!)*
- **Evidence vs. Assumptions:** *Evidence:* Exact comparison of `§0.3` and `Appendix A` against inline `[Dxx]` tags across `SPECIFICATION.md` L1–L972. *Assumptions:* None.
- **Severity-as-Consequence:** **Low** — No normative semantic contradiction inside requirement bodies; consequence is incomplete/misleading reverse-traceability when performing decision-change impact assessments or review coverage planning via `Appendix A` or `§0.3`.
- **Priority:** Low
- **Recommended Disposition:** Fix/Clarify — Reconcile `§0.3` and `Appendix A` Table 36 mechanically against inline `[Dxx]` citations (or explicitly annotate Table 36 as *"primary target IDs only"*).
- **Self-Falsification Attempt:** *Strongest objection:* `Appendix A` may have intended to list only *primary* target units rather than every cross-reference. *Why it still stands:* It does include secondary cross-references (`D19 → INT-07`, `D30 → EVA-06`, `D31 → FND-08`, `D26 → MOD-04`), and `§0.3` L39 erroneously claims `D30` is in `§2` when it is absent there.

---

### `CS-REV-002-C05-F009` — `POR-02` introduces `"kept one level deep from SKILL.md"` without explicit authorization in `D12 Q2` or clear normative modality
- **Defect Family / Class:** Intent Alignment — **Incorrect Requirement** *(secondary overlap: Coverage — Overconstraint; Semantic — Imprecision on modality)*
- **Affected Units & Citations:**
  - `POR-02` (`SPECIFICATION.md` L699): `"standard SKILL.md metadata, Markdown instructions and portable skill-root-relative paths to supporting resources inside the skill directory (kept one level deep from SKILL.md, without assuming unbundled parent-traversal access to sibling monorepo directories outside the skill root when distributed or installed individually; see POR-09/POR-10)."`
  - `D12 Q2` (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`): `"Use the open Agent Skills standard: skill directories containing standard SKILL.md metadata and Markdown instructions, with portable paths to optional supporting references/resources."`
- **Linked Authoritative Decision(s):** `D12` (`Q2`)
- **Claim & Uncertainty:** `D12 Q2` adopts the open Agent Skills standard without specifying a maximum one-level directory depth from `SKILL.md`. `POR-02` inserts `"kept one level deep from SKILL.md"` inside a parenthetical describing canonical Portable Skills without clarifying whether that clause is a mandatory requirement (`MUST`) or advisory guidance (`SHOULD`), and without tracing owner authorization. **Factual Uncertainty Disclosed:** C05 did **not** perform external web lookups (0 executed); whether `agentskills.io` commit `217be548...` treats one-level nesting as mandatory or merely recommended is **unverified by C05**.
- **Evidence vs. Assumptions:** *Evidence:* Exact text of `POR-02` L699 and `D12 Q2`. *Unverified external premise:* Normative force of nesting depth inside `agentskills/agentskills` `docs/specification.mdx` at commit `217be548...`.
- **Severity-as-Consequence:** **Low** — Affects only internal skill-directory layout / static conformance checks (`POR-12 #1`), not core review/adjudication/validation assurance.
- **Priority:** Low
- **Recommended Disposition:** Investigate (verify `agentskills.io` commit `217be548...` exact wording) and Clarify (`MUST` vs `SHOULD` / owner intent vs external standard requirement).
- **Self-Falsification Attempt:** *Strongest objection:* If `agentskills.io` itself mandates one-level-deep relative references, then `D12 Q2` ("Use the open Agent Skills standard") could cover it transitively. *Why it still stands:* `POR-02` neither quotes the external clause nor states whether it is a mandatory standard constraint or an advisory best practice, leaving static conformance checkers (`POR-12 #1`) unsure whether nested `references/sub/file.md` is forbidden.

---

## 4. Rejected / Withdrawn Hypotheses

| Candidate Hypothesis | Locator Checked | Reason Rejected / Withdrawn |
| --- | --- | --- |
| `ADJ-02` adds unauthorized `"priority"` prohibition not in `D08 Q3` | `SPECIFICATION.md` L385; `D03 Q13`; `D07 Q15`; `§0.1` L16 | `D03 Q13` explicitly assigns `"priorities"` to authorized humans; `D07 Q15` (`PRO-08`) escalates `"priorities"`; `§0.1` preserves human authority over `"priority"`. `ADJ-02` faithfully consolidates `D03`+`D07`+`D08`. |
| `PRO-02` / `GLOSSARY.md` (`Validation Evaluator` "distinct from... Adjudicator") contradicts `ADJ-11` permitting a non-author Adjudicator to evaluate the gate | `SPECIFICATION.md` L316, L418; `GLOSSARY.md` L956; `D16 Q1`, `Q8` | `D16 Q1` explicitly distinguishes the *logical role* without requiring separate instances; `D16 Q8` permits disclosed non-author participant overlap. Consistent. |
| `§13.2` (`"a separately accountable non-author Validation Evaluator"`) forbids `D16 Q8`'s permitted Adjudicator+Evaluator overlap | `SPECIFICATION.md` L897; `ADJ-11` L418; `D16 Q1`, `Q8` | `"separately accountable"` expresses separate *logical role accountability* (`D16 Q1`), not strictly distinct humans/instances. Borderline wording; insufficient to retain as a defect. |
| `§13.2` (`"preserving immutable B1-bound VP-001 v1 and all assurance floors under VAL-16"`) over-restricts `D18 Q4`'s allowance for adapted policies in changed contexts | `SPECIFICATION.md` L897; `D18 Q3–Q4` | `CS-REV-001-B2` targets the *same* v0.1 planning destination/Assurance Context as B1; `D18 Q3` rightly forbids relaxing assurance floors for an unchanged material Assurance Context. |
| `INT-02` (`"only an actual unresolved question merits a decision ticket"`) excludes Wayfinder prerequisite research/task tickets | `SPECIFICATION.md` L627; `D11 Q3`, `Q6`, `Q18`; `GLOSSARY.md` L1095 | The immediately preceding sentence in `INT-02` explicitly preserves `"research/prerequisite tasks and grilling tickets"` in their intended roles. |
| `INT-09` #1 omits `"authorized"` before `"read-only discovery"` (`D31 Q11`) | `SPECIFICATION.md` L652; `INT-10` L661; `D31 Q11` | `INT-10` immediately below governs Read-only Integration Authority Mode, and `POR-07`/`EPI-06` govern authorized access. Minor compression; no realistic bypass. |
| `ADJ-12` `Severity Assessment Record` omits `"evidence"` and `"participants"` (`D21 Q11`) | `SPECIFICATION.md` L425; `D21 Q11` | `"consequence rationale"` and `"independent challenge"` plus `FND-02` Finding History / `ADJ-11` `Assessment Independence Record` already cover evidence and participants; minor compression only. |
| `VAL-06` omits `"that prevents establishing mandatory satisfaction"` on the Critical+Insufficient sentence (`D25 Q6`) | `SPECIFICATION.md` L559; `D25 Q6` | The term `Blocking Uncertainty` is defined in the *immediately preceding sentence* of `VAL-06` to include `"that prevents establishing an applicable mandatory condition"`. |
| `VAL-15` omits `"explicitly permit the relevant category of Critical residual risk"` (`D23 Q6`) | `SPECIFICATION.md` L595; `D23 Q6` | Context of `VAL-15` L595 (`"justified, explicitly bounded Assurance Context"` + clause (4) `"demonstrated mandate for that risk category"`) covers scoped category permission adequately. |
| `MOD-07` weakens `D29 Q6` by saying `"agents may record existing acceptance"` (dropping `"establish and"`) | `SPECIFICATION.md` L96; `D29 Q6` | Immediately followed by `"Establish Acceptance Provenance via explicit Authorized Decisions..."`; harmless condensation without altering `MOD-I2`. |
| `EVA-08` expands `D09` conformance assessment beyond independence/protocol/adjudication invariants | `SPECIFICATION.md` L488; `D09` §2; `GLOSSARY.md` L890–L891 | Properly tracks newly authorized invariants across `D12` (`POR-I1`–`I8`), `D13` (`FRM-I1`–`I8`), `D28` (`POR-I9`), `D29` (`MOD-I1`–`I7`), `D30` (`TAX-I1`–`I4`), `D31` (`PRO-I8`, `INT-I4`). *(Minor note: `GLOSSARY.md` L891 parenthetical omits `"model"` and `"dependency"` though framed with `"including"`.)* |
| `POR-03` omits `Decision Escalation Record` (defined in `GLOSSARY.md` L763) | `SPECIFICATION.md` L703–L729; `GLOSSARY.md` L763; `D28 Q1`, `Q9`; `D31` | `D28 Q1` states a glossary concept need not become a separate file/schema; `Decision Request, Decision Referral` (L717), `Disclosure Record` (L714), and `Adjudication Package` (L722) cover the logical data. *(Minor terminology note: `SPECIFICATION.md` never uses the term `Decision Escalation Record` directly.)* |
| `§0.2` L32 restricts `Modality Migration Record` only to `"editorial"` modality revisions (`D26 Q10`) | `SPECIFICATION.md` L32; `D26 Q10`–`Q11` | `§0.2` L32 specifies the precondition *"before claiming editorial immateriality"*; non-editorial changes already trigger material delta review/decision under `ADJ-14`/`§0.2` L30. Acceptable focus, though referencing all three `D26 Q10` categories would be clearer. |
| `§8.1` invariant table (`L517`) fails `§0.2` L28 `"Required property"` rule | `SPECIFICATION.md` L28, L517 | Verified Table 22 header IS `| ID | Required property |` (and all 9 invariant tables in B2 use `Required property`). |
| `Appendix A` comment URLs/dates contain drift or mismatch `AUTHORITATIVE-DECISIONS-EXCERPTS.md` | `SPECIFICATION.md` L900, L943–L972 | Verified ALL 30 GitHub comment IDs (`D02`–`D31`) and approval date `2026-12-28` (`author=grove`) match `AUTHORITATIVE-DECISIONS-EXCERPTS.md` 100%. |

*(Part 2 of 2 follows immediately with the complete Unit-by-Unit Substantive Coverage Ledger, Glossary correspondence, cross-section examination log, and Residual Uncertainties/Limitations.)*

---

# CounterSpec Review Run `CS-REV-002` — Critic `C05` (Intent Alignment) Original Record (Part 2 of 2)

## 5. Substantive Coverage Ledger

### 5.1 Primary Lead Structural Sections & Tables

| Unit | Method | Specific Question / Property Tested | Evidence / Reasoning | Outcome | Line(s) Examined |
| --- | --- | --- | --- | --- | --- |
| Header & Document Metadata | Authority & status check | Confirm `CS-REV-001-B2` declares unvalidated status, exact glossary pin, planning authority, license, and non-assurance disclaimer | Matches `MAP` destination (`not yet validated`, `Not evaluated`), glossary `0e2d6bc` (404 concepts), Apache 2.0, `[D02]`–`[D31]`. | No-finding | `SPECIFICATION.md` L1–L9 |
| `§0` Scope & identity | Boundary alignment | Verify non-orchestration toolkit identity and target audience match `MAP` Notes | Matches portable collection of skills/mandates/protocols/contracts/policies, not standalone engine. | No-finding | `SPECIFICATION.md` L10–L13 |
| `§0.2` Authority, traceability & Normative Drafting Convention | Supersession & `D26` modality check | Test supersession boundary accuracy (`D30`→`D04`, `D31`→`D11 Q7`, `D20`→`D04`), `MUST/SHOULD/MAY`, qualifiers, exceptions, modality migration | `D26` rules faithfully consolidated (L25–L32). **However**, L22 states `"preserving all other D04 semantics"` + `"supersedes ... only where expressly stated"` without accounting for `D20` narrowing `D04`'s `Grounding gap`. (`Modality Migration Record` focus noted in §4.) | Finding (`F004`) | `SPECIFICATION.md` L20–L33 |
| `§13.2` Proposed next use / review handoff | `D16`/`D18`/`D19`/`D24` compliance | Test whether handoff respects successor policy immutability, non-author revalidation, Correction Verification, and non-assurance framing | Properly requires successor policy/Transition Record (`VAL-16`), exact B2 snapshot, re-enumerated 130+70 inventory, `IND-09`/`IND-10`, non-author `Correction Verification`, `VAL-13` reconciliation, non-assurance of authoring checks. (`separately accountable` noted in §4.) | No-finding | `SPECIFICATION.md` L895–L898 |
| `Appendix A` + Table 36 | Decision index, URL & crosswalk audit | Verify all 30 decisions (`D02`–`D31`), approval date/owner, comment IDs, supersession/confirmation notes, and section crosswalk accuracy | All 30 URLs/comment IDs (`L943–L972`) and approval date `2026-12-28` (`grove`) match `AUTHORITATIVE-DECISIONS-EXCERPTS.md`. **However**, `D04` row (L908) & L902 omit `D20`'s narrowing of `Grounding gap`, and Table 36 (`L920–L937`) drifts from actual inline `[Dxx]` tags. | Findings (`F004`, `F008`) | `SPECIFICATION.md` L899–L972 (Table 36: L906–L937) |
| Table 17 (`ADJ-04` Dispositions) | Row-by-row authority check vs `D08`/`D16` | Test actor authority, boundaries, and cross-refs across all 7 rows | 6 rows match `D08`/`D16`/`D22`/`D23`/`D31`; `Consolidate` (L398) omits actor (`Agent`), `ADJ-11` non-author scrutiny reference, and `dissent` preservation. | Finding (`F007`) | `SPECIFICATION.md` L391–L399 |
| Table 18 (`§7.1 ADJ-I1–I7`) | Invariant preservation vs `D08 Q19` + `D16`/`D19`/`D21`/`D22` | Check `Required property` header & guarantee preservation | Header valid (`D26`); all 7 invariants preserve `D08 Q19` and accurately integrate `D16`/`D19`/`D21`/`D22`. | No-finding | `SPECIFICATION.md` L443–L451 |
| Table 27 (`INT-05` Decision Matching) | Row-by-row match vs `D11 Q9` | Verify all 5 correspondence cases and duplicate prevention | Exact match with `D11 Q9` (equivalent open, related distinct, applicable resolved, challenged resolved, none). | No-finding | `SPECIFICATION.md` L635–L643 |
| Table 28 (`INT-11` Integration failures) | Row-by-row match vs `D11 Q17` | Verify all 6 failure modes and required responses | Exact match with `D11 Q17` (unavailable, partial success, inaccessible resolution, concurrent conflict, missing/deleted, absent authorization). | No-finding | `SPECIFICATION.md` L665–L674 |
| Table 29 (`§10.1 INT-I1–I8`) | Invariant preservation vs `D11 Q19` + `D31` | Check `Required property` header & guarantee preservation | Header valid (`D26`); all 8 invariants preserve `D11 Q19` with `INT-I4` cleanly adding `"requests"` (`D31`). | No-finding | `SPECIFICATION.md` L682–L691 |

### 5.2 All 41 Primary Lead Numbered Units (`§7 ADJ`: 21 units; `§10 INT`: 20 units)

| ID | Method | Specific Question / Property Tested | Evidence / Reasoning | Outcome | Line(s) |
| --- | --- | --- | --- | --- | --- |
| `ADJ-01` | Intent comparison (`D08 Q1–Q4`, `D16 Q4`, `D21`) | Separation of judgment/action/resolution; `"its author"` clarified as `Finding Originator` vs `Specification Author`; non-voting | Properly separates `Specification Author` (`ADJ-11`) from `Finding Originator` (`D16 Q4`), retains delegation without scope extension. | No-finding | L383 |
| `ADJ-02` | Authority boundary check (`D03 Q13`, `D07 Q15`, `D08 Q3`, `D21`, `D23`, `D31`) | Verify prohibited agent authority list (including `priority`) and escalation route separation | Faithful consolidation of `D03`/`D07`/`D08`/`D21`/`D23`/`D31`; factual truth excluded from human fiat. | No-finding | L385 |
| `ADJ-03` | Epistemic/dissent check (`D08 Q7–Q9`, `D16 Q6`, `D22`) | Material evidential-state change rationale, independent assessment, conflict/dissent preservation, consolidation ≠ refutation | Matches `D08`, `D16`, `D22` (`ADJ-13` non-voting dispute resolution linked). | No-finding | L387 |
| `ADJ-04` | Disposition authority audit (`D08` §2, `D16 Q5`, `D22`, `D23`, `D31`) | Verify every disposition's authority holder, boundary, and non-author checks | `Consolidate` row (L398) omits actor (`Agent`), `ADJ-11` non-author scrutiny cross-ref, and `dissent` preservation. | Finding (`F007`) | L389–L399 |
| `ADJ-05` | Record completeness check (`D08 Q10`) | Confirm all required `Decision Record` elements and reuse of prior authorized decisions | Exact match (`question`, snapshot/scope/items/findings, evidence/uncertainty/alternatives, chosen decision/rationale, authority, date, conditions, dependencies, reconsideration triggers). | No-finding | L401 |
| `ADJ-06` | Revision authority & lineage check (`D08 Q11`, `D14 Q8`, `D19`) | Proposed vs Authorized revision; successor snapshot; Authorship Lineage; no silent promotion | Exact match; approval/application explicitly distinguished from correction. | No-finding | L403 |
| `ADJ-07` | Risk acceptance boundary check (`D08 Q12`, `D10`, `D23 Q4`, `D25 Q9`, `D29 Q3`) | Separation from `Authorized Reliance`, `Severity Downgrade Confirmation`, and `Proceed Authorization`; gate decides eligibility | Exact match, including validity period and non-waiver of truth/correction/pass. | No-finding | L405 |
| `ADJ-08` | Verified resolution check (`D08 Q14`, `D19 Q7`) | Requires revalidation evidence + non-author `Correction Verification`; exclusions of proxy closures | Exact match; administrative closure/deferral/risk acceptance/consolidation cannot establish verified correction. | No-finding | L407 |
| `ADJ-09` | Reopening & supersession check (`D08 Q15–Q16`, `D19 Q9`) | Triggers, editorial non-reopening conditioned on independent immateriality assessment, traceable supersession | Exact match; prevents silent propagation. | No-finding | L409 |
| `ADJ-10` | Package accounting check (`D08 Q18`, `D16 Q11`, `D21 Q11`, `D22 Q11`, `D28 Q3`, `D31 Q10`) | Confirm Adjudication Completion allows unaddressed/unresolved findings and lists all required package records | Complete match (`Assessment Independence`, `Severity Assessment`, `Dispute Resolution`, `Decision Request Reconciliation`, `Risk Acceptance`, `Correction Verification`, JSON+MD manifest). | No-finding | L411 |
| `ADJ-11` | Assessment independence audit (`D16 Q1–Q12`, `D14`) | Author participation vs sole-determination ban; Adjudicator+Evaluator overlap; unavailability; record & invalidation reassessment | Faithfully captures all 4 rows (`coordination`, `consolidation`, `evidential adjudication`, `validation evaluation`), `D16 Q8` overlap condition, `D16 Q10` unavailability (`Fail`/`Unresolved`/`Not evaluated`). | No-finding | L413–L420 |
| `ADJ-12` | Severity governance check (`D21 Q1–Q12`) | Policy-relative threshold, invalid grounds (confidence/cost/schedule/pass-seeking), independent challenge, asymmetric downgrade confirmation, disputes, conformance tests | Matches `D21 Q1–Q12`; minor omissions of `"evidence"` and `"participants"` in `Severity Assessment Record` parenthetical noted in §4. | No-finding | L422–L426 |
| `ADJ-13` | Non-voting dispute resolution (`D22 Q1–Q12`, `D13`, `D16`, `D20`) | Method matched to dispute type, `Independent Dispute Assessor`, bounded stopping, 4 `Dispute Outcomes`, `Dispute Resolution Record`, conformance tests | Matches `D22 Q1–Q12` faithfully; explicitly guards against voting, forced consensus, and exhausting dissenters. | No-finding | L428–L431 |
| `ADJ-14` | Compositional revalidation (`D19 Q1–Q12`, `D14`–`D18`) | Composite vs full review, semantic impact, evidence reuse, 2-critic isolated Delta Review (no prior findings default), non-author `Correction Verification`, editorial immateriality, `Revalidation Plan` | Matches `D19 Q1–Q12` faithfully; preserves isolation before sealing for Delta Critics performing later Correction Verification. | No-finding | L433–L436 |
| `ADJ-I1` | Invariant alignment (`D08 Q19`) | Decision integrity | Preserves authority, evidence, and rationale traceability. | No-finding | L445 |
| `ADJ-I2` | Invariant alignment (`D08 Q19`, `D22 Q9`) | Status integrity | Distinguishes evidential support, severity, disposition, dispute outcome, resolution. | No-finding | L446 |
| `ADJ-I3` | Invariant alignment (`D08 Q19`, `D16 Q6`, `D22 Q1/Q3`) | Dissent integrity | Blocks suppression via voting, consolidation, or unreviewed author dismissal. | No-finding | L447 |
| `ADJ-I4` | Invariant alignment (`D08 Q19`, `D19 Q7`) | Resolution integrity | Adds substantive eligible non-author `Correction Verification` (no self-certification). | No-finding | L448 |
| `ADJ-I5` | Invariant alignment (`D08 Q19`) | Risk integrity | Preserves concern, bounded by authority and conditions. | No-finding | L449 |
| `ADJ-I6` | Invariant alignment (`D08 Q19`) | Evolution integrity | Superseded/invalidated decisions stay traceable; affected conclusions reassessed. | No-finding | L450 |
| `ADJ-I7` | Invariant alignment (`D08 Q19`, `D21`, `D22`) | Handoff integrity | Adds disputes and severity challenges to gate-visible material concerns. | No-finding | L451 |
| `INT-01` | Ownership boundary check (`D11 Q1–Q2`) | Canonical ownership across Wayfinder, CounterSpec, and authoritative spec repos; optionality | Exact match; no competing authoritative copies or GitHub dependency. | No-finding | L625 |
| `INT-02` | Decision need vs finding (`D11 Q3–Q4`, `FND-08`) | Prevents finding-per-ticket proxy goal while preserving Wayfinder prerequisite research/task tickets | Matches `D11 Q3–Q4` (preceding sentence preserves prerequisite research/task tickets). | No-finding | L627 |
| `INT-03` | Review modes & map evolution (`D11 Q5–Q6`) | Decision/Incremental/Specification Review, Fog of War, out-of-scope handling, authorized changes only | Exact match; focused review explicitly cannot prove whole-spec assurance. | No-finding | L629 |
| `INT-04` | Referral timing & eligibility (`D11 Q7–Q8`, `D31 Q1/Q4/Q9/Q10`) | Post-adjudication timing (`D11 Q7` confirmed by `D31`), `Referral Eligibility`, `Request–Referral Correspondence` | Timing & correspondence faithful, **but** omits `authority/authorization requirements` (and `semantic matching` cross-ref) from `Referral Eligibility`. | Finding (`F005`) | L631 |
| `INT-05` | Semantic matching (`D11 Q9`) | Duplicate prevention across retries/partial ops; 5-row action table | Exact match with `D11 Q9`. | No-finding | L633–L643 |
| `INT-06` | Evidence handoff (`D11 Q10`) | Provenance, epistemic role separation, disclosure restrictions, inaccessible evidence limitation | Exact match with `D11 Q10`. | No-finding | L645 |
| `INT-07` | Decision Return (`D11 Q11/Q13`, `D19`, `D28 Q6`, `D31 Q10`) | Closure ≠ decision/correction; applicability assessment; JSON referencing authoritative human resolution; lifecycle chain | Exact match with `D11 Q11/Q13` + `D19` + `D28` + `D31`. | No-finding | L647 |
| `INT-08` | Reconsideration & supersession (`D11 Q12`) | Reopening vs linked superseding question; challenge ≠ refutation; no history rewrite | Exact match with `D11 Q12`. | No-finding | L649 |
| `INT-09` | 6-operation contract (`D11 Q14`, `D31 Q11`) | Exact 6 bidirectional operations (`Discover/Match/Refer/Link/Return/Reconcile`); Requests not a 7th op | Exact match. (`Discover` drops `"authorized"` before `"read-only"`, mitigated by `INT-10` — logged in §4.) | No-finding | L651–L659 |
| `INT-10` | Integration Authority Mode (`D11 Q15`, `D31 Q11`) | Proposal default; operational write ≠ decision authority; cannot override `INT-04` timing/disclosure | Exact match. | No-finding | L661 |
| `INT-11` | Reconciliation & failures (`D11 Q16–Q17`, `D31 Q10`) | Stale/duplicate/concurrent/deleted reconciliation; 6 failure responses; manual fallback | Exact match; explicitly avoids single distributed store or blind status mirroring. | No-finding | L663–L674 |
| `INT-12` | Map completion vs validation (`D11 Q18`, `MAP`) | Planning completion ≠ passing gate; both required for `MAP`; anti-proxy rule for execution tasks | Exact match with `D11 Q18` and `MAP` Destination. | No-finding | L676 |
| `INT-I1` | Invariant alignment (`D11 Q19`) | Independence | Preserves independent usability, critic isolation, disclosure boundaries. | No-finding | L684 |
| `INT-I2` | Invariant alignment (`D11 Q19`) | Ownership | Preserves canonical artifact ownership. | No-finding | L685 |
| `INT-I3` | Invariant alignment (`D11 Q19`) | Authority | Operational permission ≠ substantive decision authority. | No-finding | L686 |
| `INT-I4` | Invariant alignment (`D11 Q19`, `D31`) | Traceability | Connects findings, requests, referrals, tickets, resolutions, revisions. | No-finding | L687 |
| `INT-I5` | Invariant alignment (`D11 Q19`) | Identity | Semantic matching without duplicates or conflation. | No-finding | L688 |
| `INT-I6` | Invariant alignment (`D11 Q19`) | Lifecycle | Ticket closure ≠ resolution or validation; triggers reassessment. | No-finding | L689 |
| `INT-I7` | Invariant alignment (`D11 Q19`) | Scope | Respects destination and decision-vs-implementation boundary. | No-finding | L690 |
| `INT-I8` | Invariant alignment (`D11 Q19`) | Integrity | Discloses conflicts, failures, stale refs, missing evidence. | No-finding | L691 |

### 5.3 Decision, Authority & Cross-Reference Glossary Correspondence (`GLOSSARY.md` L1–L1274)

- **Aligned authority/decision/adjudication/escalation terms verified:** `Authority` (L147), `Authorized Decision` (L214), `Risk Acceptance` (L218), `Risk Acceptance Eligibility` (L222), `Risk Acceptance Applicability` (L226), `Critical Risk Acceptance` (L230), `Informational Authority` (L234), `Operational Authority` (L238), `Binding Operational Constraint` (L242), `Finding Originator` (L530), `Severity Threshold`–`Severity Assessment Record` (L549–L574), `Adjudicator` (L631), `Author-Associated Assessment` (L637), `Independent Assessment Review` (L640), `Independent Dispute Assessor` (L646), `Finding Consolidator` (L721), `Decision Request` (L730), `Pre-adjudication Decision Request` (L757), `Escalation Routing` (L760), `Review Resumption Assessment` (L769), `Delegated Authority` (L787), `Dispute Outcome` (L796), `Dispute Resolution Record` (L799), `Decision Record` (L802), `Authorized Specification Revision` (L808), `Risk Acceptance Record` (L811), `Verified Finding Resolution` (L814), `Decision Reopening` (L817), `Superseding Decision` (L820), `Adjudication Completion` (L823), `Adjudication Package` (L826), `Proceed Authorization` (L996), `Proceed Authorization Record` (L1000), `Authorization Boundary` (L1004), `Decision Workflow Integration`–`Integration Invariant` (L1072–L1142).
- **Specific glossary-to-spec divergences detected:**
  1. `Review Completion` (`GLOSSARY.md` L664–L665) & `Stopping Reason` (L754–L755) replicate **`F002`** (`planned examination accounted for` placed in completed reasons).
  2. `Referral Eligibility` (`GLOSSARY.md` L1106–L1107) retains `authority requirements` per `D31 Q4`, exposing the omission in `SPECIFICATION.md` `INT-04` L631 (**`F005`**).
  3. `Witness Applicability Assessment` (`GLOSSARY.md` L1264–L1265) exists without `D13` authorization, while `Formalization Invariant` (`GLOSSARY.md` L1273–L1274) still reads `counterexample applicability` only — corroborating **`F003`**.
  4. *Minor unpromoted terminology notes (non-finding):* `Decision Escalation Record` (`GLOSSARY.md` L763) is never named in `SPECIFICATION.md` (`PRO-10`/`POR-03`), and `Conformance Assessment` (`GLOSSARY.md` L890–L891) omits `"model"` and `"dependency"` in its non-exhaustive `"including"` list vs `EVA-08` L488.
  *(Note: line numbers verified from targeted reads; terms cited before L645 such as `Finding Originator` or `Severity Threshold` fall in `L515–L584` and exact definitions match `SPECIFICATION.md` — wait: note exact `Adjudicator` is L631, `Author-Associated Assessment` is L637, `Independent Assessment Review` is L640, `Finding Consolidator` is L721, `Decision Request` is L730, `Delegated Authority` is L787, `Dispute Outcome` is L796, `Decision Record` is L802, `Risk Acceptance Record` is L811.)*

### 5.4 Cross-Section Examination Log (All Other Sections of `CS-REV-001-B2`)

- **`§0.1` Destination & scope (`L14–L19`):** Checked against `MAP` Destination, Notes, and Out-of-scope list. Accurately preserves natural-language support, human authority, falsifiable utility, and non-certification of Codex/Claude Code targets. Outcome: No-finding.
- **`§0.3` Reading map + Table 1 (`L34–L54`):** Verified logical flow narrative (L54) faithfully includes direct Decision Requests, Disclosure Cohort sealing, Compositional Revalidation, distinct successor Validation Gate, separate Proceed Authorization, and post-adjudication referrals. **Table 1 (`L36–L52`) has 4 citation-drift errors** (`§2` lists `[D30]`; `§8` omits `[D30]`; `§9` omits `[D14]`; `§13` omits `[D20]–[D26],[D29]–[D31]`). Outcome: Finding (`F008`).
- **`§1 MOD` (`MOD-01`–`MOD-07`, `MOD-I1`–`MOD-I7`, Tables 2–4, `L55–L112`):** Audited against `D02`, `D19`, `D26`, `D28`, `D29`. Six `Acceptance Status` values, `Authorized Reliance` for Assumptions, separate `Unknown Resolution Status` (`Open`/`Resolved`/`Retired`), transitions, externally binding obligations, and `MOD-I1`–`I7` match `D29` & `D26` cleanly. Outcome: No-finding.
- **`§2 EPI` (`EPI-01`–`EPI-08`, Table 5, `L113–L141`):** Audited against `D03`, `D20`, `D22`, `D23`, `D29`. Epistemic roles, informational ≠ operational authority, 3 assurance dimensions, Evidence Conflicts, and Risk Acceptance match `D03`/`D20`/`D22`/`D23`/`D29`. **`EPI-03` L121** upgrades `D03 Q7`'s `"should ... where applicable"` to `"MUST ... where possible"` without a `Modality Migration Record`. Outcome: Finding (`F006`).
- **`§3 TAX` (`TAX-01`–`TAX-06`, `TAX-I1`–`TAX-I4`, Tables 6–7, `L142–L192`):** Audited against `D04`, `D20`, `D30`. `TAX-02` Table 6 correctly renders `D20` `Grounding gap` and `D30` `Invalid External Dependency` (all 17 classes preserved, ownership neutrality, transitive scope, negative controls in `TAX-05`, `TAX-I1`–`I4`). **`TAX-02` L147** echoes `"preserving ... all other [D04] classes"` without cross-referencing `D20`'s replacement of `D04`'s `Grounding gap` criterion. Outcome: Finding (`F004`).
- **`§4 IND` (`IND-01`–`IND-10`, Tables 8–9, `L193–L251`):** Audited against `D05`, `D14`, `D15`, `D17`. 6-point minimum contract, scoped semantic authorship (`IND-08`), per-attempt cohort sealing & Concurrent Disclosure Cohorts (`IND-09`), common positive isolation minimum & 3-mode profiles + `Satisfied`/`Violated`/`Unresolved` + `Custody Attestation` rules (`IND-10`) faithfully reflect `D05`/`D14`/`D15`/`D17`. Outcome: No-finding.
- **`§5 FND` (`FND-01`–`FND-08`, Tables 10–12, `L252–L301`):** Audited against `D06`, `D20`, `D21`, `D22`, `D25`, `D28`, `D30`. Logical record groups, 4 evidential states (meta-level distinction per `D20`), 5 ordinal severities (`Unknown` never mapped to `Low`), consolidation preservation, distinct `unaddressed`/`Unresolved`/`unestablished`/`unadjudicated`, many-to-many finding-decision links match source decisions. Outcome: No-finding.
- **`§6 PRO` (`PRO-01`–`PRO-10`, `PRO-I1`–`PRO-I8`, Tables 13–16, `L302–L379`):** Audited against `D07`, `D14`, `D15`, `D16`, `D19`, `D24`, `D31`. 7 roles, 7 phases, `PRO-07` manifest, Phase-3 checkpoint custody rule, and `PRO-10` pre-adjudication escalation/localized pauses/resumption assessment/reconciliation faithfully reflect source decisions. **`PRO-09` L350–L353** creates the stopping-reason partition collision with `PRO-I6`/`D07 Q17`/`D15 Q9`. Outcome: Finding (`F002`).
- **`§8 EVA` (`EVA-01`–`EVA-13`, `EVA-I1`–`EVA-I7`, Tables 19–22, `L452–L526`):** Audited against `D09`, `D24`, `D27`, `D30`. Falsifiable hypotheses, benchmark vs dogfooding split, metrics (`Defect-Class Coverage` with taxonomy version + separate `provisional`/`unclassified`), `EVA-13` public-vs-protected partition table, custody, contamination, retirement, publication review, and `EVA-I7` faithfully reflect `D09`/`D27`/`D30`. Outcome: No-finding.
- **`§9 VAL` (`VAL-01`–`VAL-16`, `VAL-I1`–`VAL-I12`, Tables 23–26, `L527–L621`):** Audited against `D10`, `D16`–`D25`. Condition-first aggregation with `|A| >= 1` non-vacuity (`VAL-02`/`VAL-I2`), `VAL-04` 3 constraint categories, `VAL-05` default blocking table, `VAL-06` Blocking Uncertainty, `VAL-07`/`VAL-13` combined coverage floor & reconciliation, `VAL-09` first-class Dissent Assessment, `VAL-10`/`VAL-16` immutable policy & Transition Protocol, `VAL-15` Proceed Authorization & exceptional Critical Risk Acceptance, `VAL-I1`–`I12` all aligned. **`VAL-14` Table 25 Order 3 (L586)** misstates the `Low`-severity rule relative to `D25 Q8`/`VAL-05`/`VAL-14 (c)`. Outcome: Finding (`F001`).
- **`§11 POR` (`POR-01`–`POR-14`, `POR-I1`–`POR-I9`, Table 30, `L692–L810`):** Audited against `D12`, `D17`, `D27`, `D28`, `D30`. `POR-03` covers all `D28` target categories cleanly, `POR-08` mirrors Phase-3 custody rule, `POR-09`/`POR-10` separate monorepo vs standalone skill roots and exclude active held-out data, `POR-12` covers all 4 conformance categories, `POR-14` binds exact versions/migrations. **`POR-02` L699** adds `"kept one level deep from SKILL.md"` without explicit `D12 Q2` authorization or clear normative modality. Outcome: Finding (`F009`).
- **`§12 FRM` (`FRM-01`–`FRM-12`, `FRM-I1`–`FRM-I8`, Tables 32–34, `L811–L874`):** Audited against `D13`, `D15`, `D20`, `D22`, `D25`, `D28`. Optionality, 6 target categories, 6 outcomes, fidelity/abstraction rules, non-vacuity, protocol integration, formal revalidation faithfully reflect `D13`. **`FRM-06`, `FRM-07`, `FRM-12`, `FRM-I5`** extend `D13` with `Witness Applicability Assessment` without an authorized decision record. Outcome: Finding (`F003`).
- **`§13` & `§13.1` (`L875–L894`, Table 35):** Checked against `MAP`, `D09`–`D13`, `D18`–`D31`. Accurately preserves open `MAP`, deferred concrete schemas/packaging/test suites/corpora/formal tooling/certifications, and `CS-REV-001-B2` `Not evaluated` status. Outcome: No-finding.

---

## 6. Residual Uncertainties, Limitations & Out-of-Scope Observations

1. **Redacted Historical Provenance in `AUTHORITATIVE-DECISIONS-EXCERPTS.md`:** Administrative historical finding/decision-need/investigation IDs and prior run records were redacted in the minimized snapshot; C05 did not verify whether historical artifacts (e.g., an external `Modality Migration Record` for `EPI-03` or prior ratification of `Witness Applicability Assessment`) exist in coordinator custody outside `clean/`.
2. **External Primary Sources Not Checked (`0` web lookups):** C05 did not independently verify:
   - `agentskills/agentskills` `docs/specification.mdx` commit `217be548...` (relevant to `F009`: whether `"one level deep from SKILL.md"` is mandatory or recommended);
   - `mattpocock/skills` `wayfinder/SKILL.md` commit `61703f8f...` (pinned in `§10` L623);
   - live GitHub comment bodies beyond the minimized exact-source excerpts in `AUTHORITATIVE-DECISIONS-EXCERPTS.md`;
   - independent SHA-256 / Git blob digest computation (transcribed from `SCOPE-INVENTORY.md` only).
3. **Runtime & Deferred Implementation Scope:** Concrete JSON schemas, adapter enforcement, `PRO-09` checkpoint implementations, and executable conformance suites remain deferred (`§13.1`) and are unverified here.
4. **Pre-Adjudication `Decision Request` Candidates (genuinely unresolved intent, NOT decided by C05):**
   - **DR Candidate 1 (for `F003`):** Does owner `grove` authorize extending `D13` (`FRM-06`, `FRM-07`, `FRM-12`, `FRM-I5`, and `GLOSSARY.md` L1273) to mandate `Witness Applicability Assessment` for existential witnesses — and if so, for *overapproximations only* or for *all non-exact/unestablished abstractions*?
   - **DR Candidate 2 (for `F002`):** In `PRO-09` (`L350–L353`) and `GLOSSARY.md` (`L664–L665`, `L754–L755`), should `Review Completion` require *completed* planned examinations (with failed/cancelled/missing attempts placed explicitly in `Stopped Incomplete`), or retain `"planned examination accounted for"` with an explicit caveat separating run closure from `PRO-I6` coverage completion?
   - **DR Candidate 3 (for `F006`):** Should `EPI-03` (`L121`) enforce `MUST ... where applicable` (updating `D03 Q7` via a `Modality Migration Record` aligned with Map `#1`), `MUST ... where possible`, or revert to `D03 Q7`'s `should ... where applicable`?
   - **DR Candidate 4 (for `F009`):** If `agentskills.io` commit `217be548...` treats one-level-deep skill resource paths as advisory rather than mandatory, does owner `grove` want CounterSpec `POR-02` to mandate one-level-deep paths (`MUST`) or keep them recommended (`SHOULD`)?

*End of sealed original record `CS-REV-002-C05-A01` (Part 2 of 2).*
