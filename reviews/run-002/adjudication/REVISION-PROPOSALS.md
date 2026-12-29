# CounterSpec Adjudication 002 — Proposal-Only B3 Revision Inputs, Dependency Order & Bounded Investigations (`A3`)

**Adjudication ID:** `CS-ADJ-002`  
**Phase:** `A3 — Decision referrals, bounded investigations and proposed revision inputs`  
**Document State:** **PROPOSAL ONLY — ZERO EDITS TO `SPECIFICATION.md` OR `GLOSSARY.md`; ZERO AUTHORED B3 PROSE; PROPOSALS DO NOT VERIFY CORRECTION**  
**Subject / Review Baseline:** Frozen `CS-REV-001-B2` (`2471eaaac411f104656e21d07ca716e5791a719a`) / `CS-REV-002-B2`  
**Reconciled Basis:** [ADJUDICATION-REGISTER.md](ADJUDICATION-REGISTER.md) & [PREDECESSOR-RECONCILIATION-REGISTER.md](PREDECESSOR-RECONCILIATION-REGISTER.md) (`9f12a68b...`); [DECISION-REFERRALS.md](DECISION-REFERRALS.md)  
**Governing Policy:** `VP-001 v2` (`814fe884...`) / `CS-PT-001` (`0b4d9852...`)  
**Validation Gate Status:** **Not evaluated.**

---

## 0. Complete Traceability Accounting Across All Findings & Tracks

Every substantiated item across Track F (`31/31` fresh `CS-REV-002-CF01`–`CF31`), Track P (`20` `Partially addressed` + `4` `Regression / new concern` + `2` qualified `Verified addressed` seams = `26` B1 items with open B2 obligations; `12` unconditional `Verified addressed` require no B3 action), Track X (`3/3` observations `X01`–`X03`), and all `9` partial/regressed `CR-19`–`CR-39` + `13` partial/divergent `D14`–`D31` decisions maps uniquely below into either **Part 1 (Settled Fidelity / Regression / Consistency B3 Revision Proposals: `RP-S01`–`RP-S17`)** or **Part 2 (Decision-Blocked B3 Revision Proposals: `RP-B01`–`RP-B09`)**, with split findings (`CF06`, `CF07`, `CF19`, `CF22`, `CF24`, `CF26`) cleanly separated without erasing any subclaim or verification obligation.

> **No Promotion to Authored B3 Text:** Every entry specifies desired normative obligations, counterexamples to eliminate, and verification checks — **NOT** authored replacement specification prose or implemented patches. Executing any proposal requires separate owner revision authorization (`CS-REV-002-B3-AUTH-*`) and subsequent independent non-author correction verification (`D19` / `VAL-10`).

---

## Part 1 — Settled Fidelity, Regression & Consistency B3 Revision Proposals (`17` Proposals, Grounded in Existing `D02`–`D31`)

These proposals require **no new human intent decision** to specify their normative direction (though executing them requires separate owner B3 revision authorization; optional non-blocking owner checks on `CF16`, `CF17`, `CF18`, `CF26` are flagged explicitly).

### `RP-S01` — Repair `VAL-14` Ordered Decision Matrix Regressions & `Unknown` Monotonicity (`D25` Fidelity)
- **Affected IDs & CRs:** `CS-REV-002-CF02` (`High`), `CF03` (`Med`), `CF04` (`Med`); `CS-REV-001-CF09` (`Regression`), `CF02` (`Partial`); `D25`/`CR-12`, `D19`/`CR-06`, `D20`/`CR-07`.
- **Source Authority:** Verbatim `D25` Q5/Q7/Q8/Q11/L1825–1826, `D20 Q6`, `D19 Q7`.
- **Defect Rationale:** B2 introduced two direct literal regressions against `D25` (`VAL-14` Ord.3 `"known absence of verified correction"` shadowing Ord.4 `"unverified correction"` on `addressed awaiting revalidation`; Ord.3 parenthetical violating legitimately disposed `Low` defects under `VAL-05`/`VAL-14(c)`/`D25 Q8`), plus decision-table non-monotonicity where uncontested `Severity = Unknown` falls to `Unresolved` even when every concrete severity violates.
- **Semantic Impact & Dependencies:** Central Gate Matrix (`§9`); closely coupled to `RP-S02` (`VAL-02`), `RP-S03` (`VAL-04`/`15`), `RP-S05` (`CF18`), `RP-S06` (`FND-02`), and `RP-B01` (`DN-01` `VAL-05`).
- **Desired Obligation & Verification Check:** Restore `D25` L1826 epistemic uncertainty wording (`actual correction uncertainty`, NOT `unverified correction`) in Ord.4; align Ord.3 parenthetical strictly to `VAL-05` Q5–Q9 treatments so legitimately disposed `Low` items satisfy `VAL-14(c)` while missing justified disposition violates; extend Ord.3 / rule `(b)` dominance to uncontested `Unknown` whenever all admissible concrete severities violate (preserving `Unresolved` when a `Low`-eligible justified disposition exists). *Verification Counterexamples:* (1) patched `High`/`Med` finding in `addressed awaiting revalidation` with zero verification → `Violated` (`Fail`); (2) legitimately disposed `Low` with established absence of remaining material risk → `Satisfied`; (3) uncontested `Unknown` with no correction, no acceptance, no justified disposition → `Violated`.
- **Revalidation Scope (`D19`):** Mandatory revalidation of `§9` (`VAL-02`, `VAL-05`, `VAL-14`, `VAL-I9`, `VAL-I11`). **Modality (`D26`):** Fidelity restoration (document in `CHANGE-REGISTER`). **Glossary/Crosswalk:** Verify `Validation Result` & `Risk Eligibility Record` alignment. **Deferral:** None (core v0.1).

### `RP-S02` — Close `VAL-02` Table 23 `|A| = 0` Partial Function & Sync `GLOSSARY.md` `Validation Result`
- **Affected IDs & CRs:** `CS-REV-002-CF05` (`Med`), `CF19` (Mismatch 2); `CS-REV-001-CF17` (`Partial`); `D10`/`D20`/`D25`/`CR-22`.
- **Source Authority:** `D10`, `D20`, `D25 Q12`, `VAL-I2`, `VAL-04`.
- **Defect Rationale:** `VAL-02` Table 23 leaves `|A| = 0` unmapped (all 3 rows `false`) while `GLOSSARY.md` L988–989 omits `|A| >= 1` and vacuously yields `Pass`.
- **Desired Obligation & Verification Check:** Explicitly map attempted gate evaluation with `|A| = 0` to **`Fail`** (mandatory foundational `VAL-04`/`VAL-I2` violation; per `TCR-01`, do NOT invent a 4th primary `Validation Result`; malformed policies caught pre-evaluation remain **`Not evaluated`**), and add `|A| >= 1` to `GLOSSARY.md` `Validation Result`. *Verification:* Exhaustive partition check over `|A| = 0` vs `|A| >= 1` in Table 23 & `GLOSSARY.md`.
- **Revalidation Scope (`D19`):** `VAL-02`, `VAL-04`, `VAL-I2`, `GLOSSARY.md` L988–989. **Modality (`D26`):** Clarifying totalization (record in `CHANGE-REGISTER`).

### `RP-S03` — Eliminate Residual Overloaded `"unresolved"` in `VAL-04`/`VAL-15` & Disambiguate `FND-07` / `GLOSSARY.md`
- **Affected IDs & CRs:** `CS-ADJ-002-X02` (`Med`), `CS-REV-002-CF19` (`FND-07` L298 slip); `CS-REV-001-CF18` (`Partial`), `CF04` (seam #3), `CF12` (seam #1); `D06`/`D08`/`D09`/`D10`/`D22`/`D23`/`CR-23`.
- **Source Authority:** `D06`, `D08`, `D09`, `D10`, `D22`, `D23`, `CR-23`.
- **Defect Rationale:** `VAL-04` L545 & `VAL-15` L595 still say `"unresolved substantiated applicable Critical defects"` (disproving `CR-23`'s claimed full scan); `FND-07` L298 writes `unestablished (FND-03)` instead of `Insufficient` and omits `Dispute Outcome = Unresolved` (`ADJ-13` L430); `GLOSSARY.md` `Unresolved Claim Rate` L881–882 lacks distinctness note.
- **Desired Obligation & Verification Check:** Replace `"unresolved"` in `VAL-04` L545 & `VAL-15` L595 with `unaddressed (not verified corrected)` (synchronized with `RP-B01` once `DN-01` resolves); fix `FND-07` L298 (`Insufficient (FND-03)` + add `Dispute Outcome = Unresolved (ADJ-13)`); add distinctness note in `GLOSSARY.md` L881–882. *Verification:* Repo-wide regex check for every occurrence of `unresolved`/`unestablished` in `SPECIFICATION.md` & `GLOSSARY.md`.
- **Revalidation Scope (`D19`):** `VAL-04`, `VAL-15`, `FND-07`, `GLOSSARY.md`. **Modality:** Terminology hygiene (`CR-23` completion).

### `RP-S04` — Repair `§0.2` Normative Drafting Conventions & Restore `D16 Q4` `Prefer`/`SHOULD` in `ADJ-01`
- **Affected IDs & CRs:** `CS-REV-002-CF10` (`High` — A1 downgrade withdrawn post-TCR-01/03); `CS-REV-001-CF11` (`Partial`), `CS-REV-001-CF01` sub-3 (`Partial`); `D16`/`CR-03`, `D26`/`CR-13`, `CR-19`.
- **Source Authority:** `D16 Q4`, `D26 Q1/Q9/Q10/Q11`.
- **Defect Rationale:** `§0.2` L25–31 governs all 130 requirement groups yet clashes `"unqualified imperative"` vs L29 `Applicability Qualifiers`, fails to classify indicative normative sentences (`PRO-06`, `VAL-09`, `ADJ-03`, etc.) and soft imperatives (`Prefer`, `Aim to`), concretely dropped `D16 Q4`'s `"Prefer"` in `ADJ-01` L383, and narrowed L31 `Modality Migration Record` scope.
- **Desired Obligation & Verification Check:** Clarify `§0.2` L25/27/29/31 so (i) qualified imperatives with explicit `Applicability Qualifiers` remain clearly classified, (ii) indicative normative obligations and soft imperatives (`Prefer`/`SHOULD`) have unambiguous binding semantics, and (iii) L31 reflects `D26 Q10`'s full 3-category `Modality Migration Record` scope; restore `Prefer`/`SHOULD` in `ADJ-01` L383 (matching `ADJ-11` L418 & `D16 Q4`). *Verification:* Spot-check across all 130 requirement groups (specifically `ADJ-01`, `PRO-06`, `VAL-09`, `ADJ-03`, `MOD-05`, `FND-06`, `EVA-09`, `FRM-03`) for zero unclassified normative forms.
- **Revalidation Scope (`D19`):** `§0.2`, `ADJ-01`, `D26` Modality Migration audit. **Modality (`D26`):** Mandatory `Modality Migration Record` entry for `ADJ-01` L383.

### `RP-S05` — Define `Material Risk` & Clarify `"absence of remaining material risk"` Bounded Strictly to `D25 Q8`
- **Affected IDs & CRs:** `CS-REV-002-CF18` (`Medium` — A1 downgrade withdrawn post-TCR-01); `CS-REV-001-CF09` (`Regression`); `D06`, `D25 Q8`.
- **Source Authority:** `D25 Q8`, `FND-04` L289, `VAL-05` L554, `VAL-14(c)` L590.
- **Defect Rationale:** Undefined `"material risk"` vs `FND-04` `Low` (`"Limited material consequences"`) splits evaluators `Pass` vs `Fail` on deferred `Low` defects (`VAL-I11`).
- **Desired Obligation & Verification Check:** Define `Material Risk` in `GLOSSARY.md` and clarify `VAL-05`/`VAL-14(c)` strictly within `D25 Q8`'s settled basis (compensating mitigation, bounded Assurance Context, or verified containment establishing absence of remaining material risk for deferred `Low` defects; per `TCR-01`, do NOT invent an unratified operational floor for *unmitigated* deferred `Low` — flag any such preference to owner). *Verification:* Test deferred `Low` with compensating mitigation (`Satisfied`) vs unmitigated deferred `Low` without established absence of remaining material risk (`Violated` / requires authorized Risk Acceptance).
- **Revalidation Scope (`D19`):** `FND-04`, `VAL-05`, `VAL-14(c)`, `GLOSSARY.md`.

### `RP-S06` — Add Explicit `Applicability` & `Materiality` Capacity to `FND-02` Table 10
- **Affected IDs & CRs:** `CS-REV-002-CF28` (`Low`); `CS-REV-001-CF09`; `D06`, `D25 Q2`.
- **Source Authority:** `D25 Q2`, `VAL-14` Ord.1 L584.
- **Desired Obligation & Verification Check:** Add explicit `Applicability` (`applicable` / `non-applicable` / `unestablished`) and adjudicated `Materiality` fields to `FND-02` Table 10 `Assessment` row so `FND-02` carries all inputs consumed by `VAL-14` Ord.1. *Verification:* Field-level input-output crosswalk between `FND-02` and `VAL-14`.
- **Revalidation Scope (`D19`):** `FND-02`, `VAL-14`.

### `RP-S07` — Harden Phase-3 Checkpoint Custody (`PRO-09`/`POR-08`/`POR-06`) & Phase-3 Peer Read Exclusions (`POR-07`)
- **Affected IDs & CRs:** `CS-REV-002-CF13` (**Established `High`**, upgraded post-A2 per `D21 Q8`); `CS-REV-001-CF15` (`Partial`), `CF06` (`Partial`), `CF28` P2 (`Partial`); `D15`, `D17`, `D28`, `D31`, `CR-21`.
- **Source Authority:** `D15`, `D17`, `D31`, `PRO-I2`, `PRO-I8`, `POR-I5`.
- **Defect Rationale:** Narrow parenthetical `(sealed records, peer findings/evidence)` in `PRO-09` L355 & `POR-08` L751 (delegated by `POR-06` L747) permits leaking Critic 1's `Pre-adjudication Decision Requests`, `pending investigations`, `gaps`, and exact record references to Critic 2 pre-seal; compounded by `POR-07` L749 omitting Phase-3 peer outputs/checkpoints from critic read exclusions across all shared-workspace runs.
- **Desired Obligation & Verification Check:** Broaden `PRO-09` L355, `POR-08` L751, and `POR-06` L747 so **ALL** peer-originated checkpoint data, metadata, `Pre-adjudication Decision Requests`, `pending investigations`, `gaps`, and record references remain strictly in coordinator-only custody pre-seal (providing a Phase-3 critic ONLY its own attempt-scoped state); expand `POR-07` L749 read exclusions to prohibit Phase-3 critics from reading peer outputs, peer checkpoints, or coordinator-only pre-seal records (parallel to `EVA-13`). *Verification Counterexample:* Attempted split-input Phase-3 resumption or shared-workspace run where Critic 2 reads Critic 1's `Pre-adjudication Decision Request` or `gap` → MUST be explicitly prohibited as a pre-seal `Disclosure Breach` (`PRO-I2`/`PRO-I8`/`POR-I5`).
- **Revalidation Scope (`D19`):** Mandatory revalidation of `PRO-09`, `POR-06`, `POR-07`, `POR-08`, `IND-10`. **Modality (`D26`):** Mandatory `MUST` isolation strengthening (grounded in `PRO-I2`/`PRO-I8`/`POR-I5`).

### `RP-S08` — Add Pre-Seal Coordinator-Only Custody & Baseline Separation for Live Phase-3 `Review Scope Inventory` Additions (`VAL-13`)
- **Affected IDs & CRs:** `CS-REV-002-CF14` (`Low`); `CS-REV-001-CF07` (`Partial`); `D15`, `D24 Q6`.
- **Source Authority:** Verbatim `D24 Q6` (`"preserve the original plan and record traceable additions"`), `D15`/`IND-05`/`IND-09`.
- **Desired Obligation & Verification Check:** Require `VAL-13` L574 to keep the pre-review `Review Scope Inventory` baseline immutable and record live Phase-3 emerged additions in coordinator-only custody pre-seal so one critic's emerged scope cannot leak to peers prior to `Collective Sealing Barrier`. *Verification:* Cross-reference check against `PRO-04` and `RP-S07`.
- **Revalidation Scope (`D19`):** `VAL-13`, `PRO-04`.

### `RP-S09` — Settled `PRO-09`/`PRO-I6` Completion Guard, `paused` Barrier Accounting & Anti-Intra-Cohort Split (`CF06`/`CF07` Settled Sub-Parts)
- **Affected IDs & CRs:** Settled sub-parts of `CS-REV-002-CF06` (`High`) & `CF07` (`High`); `CS-REV-001-CF22` (`Regression`), `CF23` (`Regression`), `CF28` P2 (`Partial`); `D15`/`CR-02`, `D31`/`CR-18`, `CR-26`.
- **Source Authority:** `D15 Q2/Q8/Q9/Q11`, `D31 Q7–Q8`, `PRO-I6` L375.
- **Desired Obligation & Verification Check:** (1) Ensure `PRO-09` NEVER maps unrecovered `failed`/`incomplete`/`cancelled`/`missing` planned examinations to `Completed (Review Completion)` (eliminating direct `PRO-I6` contradiction); (2) Add `paused` explicitly as a barrier-holding non-terminal state across `IND-09` L234, `PRO-03` L327, `PRO-06` L344, and `GLOSSARY.md` L706–707; (3) Clarify `PRO-10(a)` so once partial output is sealed as `incomplete` and the cohort barrier opens, any later resumption MUST execute as a fresh attempt/cohort (never re-entering the opened Phase-3 cohort). *(Unsettled 3-vs-4 run states, retry-replacement aggregation, and stalled-`paused` termination authority wait on `RP-B04` / `DN-04`.)*
- **Revalidation Scope (`D19`):** Mandatory revalidation of `IND-09`, `PRO-03`, `PRO-06`, `PRO-09`, `PRO-10`, `PRO-I6`, `GLOSSARY.md`.

### `RP-S10` — Align `INT-04` `Referral Eligibility` & `ADJ-04` Table 17 `Consolidate` Row (`D31`/`D08`/`D16` Fidelity)
- **Affected IDs & CRs:** `CS-REV-002-CF29` (`Low`), `CF30` (`Low`); `CS-REV-001-CF28` P2, `CF27`, `CF01`, `CF04` (seam #2); `D08 §2`, `D16 Q5`, `D31 Q4/Q10`, `CR-18`, `CR-29`.
- **Source Authority:** `D31 Q4/Q10` (`GLOSSARY.md` L1106–1107), `D08 §2`, `D16 Q5`.
- **Desired Obligation & Verification Check:** (1) Add `authority` requirements and `INT-05` semantic matching to `INT-04` L631 `Referral Eligibility` (matching `GLOSSARY.md` L1106–1107 & `D31`); (2) Complete `ADJ-04` Table 17 `Consolidate` row with authorized actor (`Agent`/`Adjudicator`), `ADJ-11` non-author scrutiny, and `original claims`/`dissent` preservation (matching `Dismiss` L397, `D08 §2`, `D16 Q5`).
- **Revalidation Scope (`D19`):** `INT-04`, `ADJ-04` Table 17.

### `RP-S11` — Correct `§0.2`, `TAX-02` L147 & `Appendix A` `D04`/`D20`/`D23`/`D30` Supersession & Refinement Statements
- **Affected IDs & CRs:** `CS-REV-002-CF12` (`High` active; A2-supported downgrade to `Medium` pending `D21 Q7` owner confirmation); `CS-REV-001-CF03` (`Partial`), `CF12` (seam #3), `CF32` (`Partial` — `CR-34` rejected), `CF33` (`Partial`); `D04`, `D20`, `D23 Q12`, `D30`, `CR-07`, `CR-17`, `CR-34`.
- **Source Authority:** `D04`, `D20 Q1`, `D23 Q12` (`"reformulates"`), `D30 Q9`.
- **Desired Obligation & Verification Check:** Repair `§0.2` L22, `Appendix A` L903/L910, and **`TAX-02` L147** (`"all other [D04] classes"`, added per `TCR-03`) so they accurately record: `D30` supersedes `D04`'s third-party-only limit in `Invalid External Dependency`, **`D20` refines/narrows `D04`'s `Grounding gap`**, and **`D23 Q12` reformulates `D10`'s `VAL-I5`**, clarifying how `"refines"`/`"reformulates"` interact with `§0.2`'s `"only where expressly stated"` conflict rule.
- **Revalidation Scope (`D19`):** `§0.2`, `TAX-02`, `Appendix A`.

### `RP-S12` — Restore `EPI-03` `D03 Q7` Modality (w/ Non-Blocking `Map #1` Check) & Align `POR-02` Advisory `SHOULD` Hop-Depth (`D12 Q2`)
- **Affected IDs & CRs:** `CS-REV-002-CF17` (`Med`, `Low` diss.), `CF16` (`Low`); `CS-REV-001-CF11` (`Partial`), `CF24` P2 (`Regression`); `D03 Q7`, `D12 Q2`, `D26 Q10/Q11`, `A1 Lookups #1–2`.
- **Source Authority:** Verbatim `D03 Q7` (`L233`), `D26 Q10` Cat. (ii), `D12 Q2`, verified `agentskills/agentskills` `docs/specification.mdx` @ `217be548` L237/L247.
- **Desired Obligation & Verification Check:** (1) Restore `EPI-03` L121 to `SHOULD ... where applicable` (matching `D03 Q7` & `EPI-06`) and log in a `Modality Migration Record` — **unless** owner `grove` explicitly elects to supersede `D03 Q7` to `MUST` under the non-blocking `Map #1` L79 preference check (`DECISION-REFERRALS.md` §3.1); (2) Clarify `POR-02` L699 parenthetical as advisory `SHOULD` reference-chain hop-depth guidance (distinguished from directory nesting) under `D12 Q2` — **unless** owner explicitly elects `MUST` under optional `DN-06b` (§3.2).
- **Revalidation Scope (`D19`):** `EPI-03`, `POR-02`, `POR-12 #1`, `CHANGE-REGISTER.md` `Modality Migration Record`. **Modality (`D26`):** Mandatory `Modality Migration Record` entry.

### `RP-S13` — Complete `POR-03` Artifact Inventory, Assign Homes for Orphaned Records, Add Taxonomy Version ID & Complete `§13.1` Deferrals
- **Affected IDs & CRs:** `CS-REV-002-CF20` (`Med`, `Low` diss.), `CF21` (`Low`), `CF27` (`Low`); `CS-REV-001-CF14` (`Partial`), `CF20` (`Partial`), `CF28` P2 (`Partial`), `CF33` (`Partial`), `CF04` (seam #1), `CF10`/`CF16` (seams); `D11`, `D12`, `D27`, `D28 Q1/Q9`, `D30`, `D31`, `CR-15`, `CR-17`, `CR-24`.
- **Source Authority:** `D28 Q1/Q9`, `D27`, `D30`, `D31`, `D11`, `D12`.
- **Desired Obligation & Verification Check:** (1) Add `Versioned Defect Taxonomy` (with explicit version identifier/pinning convention per `CF21`, also added to `POR-01`/`POR-09`), `Protocols`, and `Reference Assessments`/`Benchmark Cases` to `POR-03` Table 30; (2) Assign explicit standalone or embedded homes in `POR-03` & `SPECIFICATION.md` for orphaned `GLOSSARY.md` terms `Decision Escalation Record` & `Dissent Record`, plus `Review Resumption Assessment`, `Decision Request Reconciliation`, and `Editorial Immateriality Assessment`; (3) Add original human response reference preservation to `POR-03` Row 13 (`Decision Request`); (4) Complete `§13.1` Table 35 deferral inventory (`skills/`, `roles/`, `protocols/`, `policies/` core content & `INT-09`/`D31` endpoints/channels).
- **Revalidation Scope (`D19`):** `POR-01`, `POR-03`, `POR-09`, `POR-11`, `TAX-02`/`06`, `§13.1`, `GLOSSARY.md`.

### `RP-S14` — Clarify `EVA-06` Metric-Inclusion Rules (`D09` Fidelity) & Add `EVA-13` Table 21 Active-Case Raw Outputs Row (`CF24` Settled Sub-Part)
- **Affected IDs & CRs:** `CS-REV-002-CF25` (`Med`), settled sub-part of `CF24` (`Med`); `CS-REV-001-CF20` (`Partial`), `CF10` (`Partial`); `D09` L674–686, `D27`, `PRO-05`, `EPI-05`, `EVA-I2`–`I4`, `CR-14`, `CR-24`.
- **Source Authority:** Verbatim `D09` L674–686, `EVA-I2`–`I4`, `EVA-12`/`EVA-13` L512, `D27`.
- **Desired Obligation & Verification Check:** (1) Specify in `EVA-06`/`EVA-10` that responsibly hedged hypotheses (`PRO-05`/`EPI-05`) are excluded from defect-claim false-positive penalties and reported separately (`D09` L686), unevaluated negative-control counts are reported alongside NC-FPR (`EVA-I3`/`I4`), and partial-match scoring & multi-label class aggregation rules are explicitly declared in `Experiment Manifest` (`EVA-10`) with strict vs partial separate reporting (`D09` L674); (2) Add an explicit row to `EVA-13` Table 21 classifying raw evaluated-run outputs, Review/Adjudication Packages, discovered defects, logs, and case-level scores of active held-out cases as contamination-restricted (`EVA-12`/`EVA-13` L512). *(Human authorization role for `Corpus Retirement`/`Publication Review` waits on `RP-B09` / `DN-10`.)*
- **Revalidation Scope (`D19`):** `EVA-06`, `EVA-10`, `EVA-13` Table 21.

### `RP-S15` — Extend `EVA-05` Versioning to Reference Retraction/Correction (`CF26` Settled Parallel Repair)
- **Affected IDs & CRs:** Settled sub-part of `CS-REV-002-CF26` (`Medium` active; A2-supported downgrade to `Low` pending `D21 Q7` owner confirmation); new B2 coverage gap; `D09` L674, `EVA-I4`/`I5`.
- **Source Authority:** `EVA-05`/`EVA-I4`/`EVA-I5` (parallel to `D09` L674 reference augmentation).
- **Desired Obligation & Verification Check:** Extend `EVA-05`'s versioned change-logging and cross-run comparability rules to cover retraction/correction of invalid `Reference Defects` and mislabeled `Negative Controls` without silent historical mutation. *(Optional/deferrable post-freeze runner/metric bugfix confirmatory rule noted in `DECISION-REFERRALS.md` §3.4.)*
- **Revalidation Scope (`D19`):** `EVA-05`, `EVA-09`, `EVA-11`.

### `RP-S16` — Map Feasible-but-Skipped Phase-5 Cross-Examination to `Violated` in `VAL-07` (`CF22` Settled Sub-Part)
- **Affected IDs & CRs:** Settled sub-part of `CS-REV-002-CF22` (`Med`); `CS-REV-001-CF07` (`Partial`); `D07`, `D10`, `D24`, `PRO-06`, `VAL-01`.
- **Source Authority:** `PRO-06` L344, `VAL-01`, `D07`/`D10`.
- **Desired Obligation & Verification Check:** Explicitly add Phase-5 cross-examination to `VAL-07` mapping feasible-but-skipped cross-examination to mandatory protocol violation (`Violated` / `Fail`). *(Documented-infeasible Phase-5 XE mapping waits on `RP-B07` / `DN-08`.)*
- **Revalidation Scope (`D19`):** `VAL-07`.

### `RP-S17` — Reconcile `GLOSSARY.md` Withdrawal Mismatch (`CF19`), Crosswalk Tables, `§0.3` Flow & `§13.2` Commit Pins (`CF31`)
- **Affected IDs & CRs:** `CS-REV-002-CF19` (Mismatch 1: `GLOSSARY.md` L41 & L820–821 `"withdrawal without replacement"`), `CF31` (`Low`); `CS-REV-001-CF19` (`Partial`), `CF32` (`Partial` — `CR-34` rejected), `CF33` (`Partial`), `CF02` (`Partial`); `D29`, `CR-34`, `CR-42`.
- **Source Authority:** `D29` (`MOD-07`/`MOD-I2`), `D02`–`D31` canonical manifest.
- **Desired Obligation & Verification Check:** (1) Add `"withdrawal without replacement"` to `GLOSSARY.md` L41 (`Acceptance Status`) & L820–821 (`Superseding Decision`) (note: `GLOSSARY.md` L1273 `Formalization Invariant` is **explicitly blocked on `DN-05` / `RP-B05`** per `TCR-03`, and `Validation Result` L988–989 is covered in `RP-S02`); (2) Remove phantom `[D30]` in `§0.3`, fix `App. A` `D26 → MOD-04` error, complete omitted `D13`–`D31` crosswalk units, fix `§0.3` L53 lifecycle flow conflation, pin `§13.2` external references to exact verified commit SHAs/dates, and note minor `GLOSSARY.md` L891 `"including"` hygiene (`CR-25`). *Verification:* Automated script checking every `[Dxx]` tag in `SPECIFICATION.md` against `Appendix A` Table 36 and `§0.3` Table 1 (`0` orphans/phantoms).
- **Revalidation Scope (`D19`):** `§0.3`, `§11.1`, `§13.2`, `Appendix A`, `GLOSSARY.md`. **Note:** Execute **last** after all settled & decision-blocked B3 edits are finalized so crosswalks and Glossary pins stay 100% synchronized.

---

## Part 2 — Decision-Blocked B3 Revision Proposals (`9` Proposals, Blocked on `CS-ADJ-002-DR-01`–`DR-09`)

None of these proposals may be authored into B3 until owner `grove` records an explicit decision on the blocking Decision Referral in [DECISION-REFERRALS.md](DECISION-REFERRALS.md) §2:

| Proposal ID | Blocking Referral | Affected B2 / B1 / X IDs & CRs | Desired B3 Obligation (Parametric on Owner Decision) & Mandatory Verification Check | Revalidation Scope (`D19`) & Glossary Sync |
| --- | --- | --- | --- | --- |
| **`RP-B01`** | **`DR-01`** (`DN-01`) | `CF01` (`High`); `B1:CF09`, `CF05`, `CF12` s2; `CR-10`, `CR-12` | Encode owner's explicit Default Validation Policy Risk Acceptance booleans/rules for `High`/`Medium`/`Low` in `VAL-05` Table 24; remove undefined `"expressly policy-permitted"` vs `"policy-permitted"` split; align `VAL-04`/`VAL-15` wording and `ADJ-12` `Severity Threshold` without altering `VP-001 v2`. *Verification:* Deterministic truth table over `(Severity, Applicability, Substantiation, Correction, Acceptance, Disposition)` satisfying `VAL-I11`. | `§9` (`VAL-04`, `VAL-05`, `VAL-14`, `VAL-15`, `VAL-I11`), `ADJ-12`, `GLOSSARY.md` (`Default Validation Policy`, `Severity Threshold`). |
| **`RP-B02`** | **`DR-02`** (`DN-02`) | `CF08` (`High`); `B1:CF23`, `CF08`; `CR-01`, `CR-02` | Define `Participant` in `GLOSSARY.md` per owner's session-continuity boundary (humans vs stateful agents vs stateless fresh AI sessions) and reconcile `IND-03` L207, `IND-08` L228, and `IND-09` L235 (`"and relevant session continuity"`). *Verification:* Counterexample check proving stateless fresh session eligibility AND persistent/human/continued-session non-reset simultaneously hold. | `§4` (`IND-03`, `IND-08`, `IND-09`, `IND-10`), `VAL-07`, `GLOSSARY.md` (new `Participant` entry). |
| **`RP-B03`** | **`DR-03`** (`DN-03`) | `CF09` (`High` active; `Unresolved` sev.); `B1:CF19`, `CF02`; `CR-06`, `CR-16` | Implement owner's chosen model for (1) Event 1 `S2` material-edit initial status and (2) Event 2 unchanged-snapshot expiry/invalidation (`Acceptance Applicability` tracked state with enumerated codomain in `MOD-05`/`MOD-07` L93/L98 vs explicit status-reset transition). *Verification:* State-transition table covering `S1→S2` unrenewed edit AND unchanged-`S1` authorization expiry without violating `MOD-I1`/`MOD-I2`/`MOD-I6`. | `§1` (`MOD-05`, `MOD-06`, `MOD-07`, `MOD-I1`, `MOD-I6`), `FRM-12`, `GLOSSARY.md` (`Acceptance Applicability`, `Acceptance Status`). |
| **`RP-B04`** | **`DR-04`** (`DN-04a`/`b`) | `CF06` (`High`), `CF07` (`High`), `X01` (`Med`); `B1:CF22`, `CF23`, `CF28` P2; `CR-02`, `CR-18`, `CR-26` | Encode owner's chosen `PRO-09` terminal state codomain (3 vs 4 disjoint states including `Cancelled/Superseded`), total per-attempt (`6` states) → run-level aggregation predicate (including replacement-retry rule & mixed-state precedence), and `PRO-10` authority to close an indefinitely unanswered `paused` attempt to unblock the cohort barrier (layered onto `RP-S09`). *Verification:* Exhaustive state-aggregation check over all combinations of the 6 attempt states satisfying `PRO-I6` & liveness. | `§6` (`PRO-03`, `PRO-06`, `PRO-09`, `PRO-10`, `PRO-I6`), `IND-09`, `VAL-16`, `FRM-12`, `GLOSSARY.md` (`Review Completion`, `Stopping Reason`, `Collective Sealing Barrier`). |
| **`RP-B05`** | **`DR-05`** (`DN-05`) | `CF11` (`High` active / `Med*`), `CF19` (`L1273`, `Med`); `B1:CF26`; `CR-28` | Update provenance tags on `FRM-06`/`07`/`12`/`I5` (citing new owner ratification decision + `AUTH-001` alongside `D13` where applicable) and align `FRM-06`, `FRM-07`, `FRM-12`, `FRM-I5`, and **`GLOSSARY.md` L1260 & L1273 (`Formalization Invariant`)** to owner's selected abstraction & witness-class scope (`unestablished`/non-exact + `satisfiability` vs overapproximations only). *Verification:* Exact 4-way consistency check across `FRM-06`, `FRM-I5`, `GLOSSARY` L1260, and `GLOSSARY` L1273. | `§12` (`FRM-05`, `FRM-06`, `FRM-07`, `FRM-12`, `FRM-I5`), `GLOSSARY.md` L1260 & L1273, `Appendix A`. |
| **`RP-B06`** | **`DR-06`** (`DN-06a`) | `CF15` (`Med`), `X03` (`Med`); `B1:CF24` P2 (`Reg.`); `CR-27`, `CR-40` | Reconcile `§13.1` L886 (`"documented co-installation"`) with `POR-02`/`POR-10` standalone skill-root self-containment per owner's decision (removing `"documented co-installation"` from standalone mechanics while preserving or resolving packaging deferral, OR explicitly amending `POR-02`/`POR-10`). *Verification:* Consistency check across `POR-02`, `POR-09`, `POR-10`, `POR-12 #1`, and `§13.1` L886. | `§11` (`POR-02`, `POR-09`, `POR-10`), `§13.1` L886. |
| **`RP-B07`** | **`DR-07`** (`DN-08`) | `CF22` (`Med`, infeasible XE); `B1:CF07`; `CR-11`, `CR-18` | Add owner's Default Validation Policy condition outcome (`Unresolved` vs `Violated` vs qualified `Satisfied`) for **documented-infeasible** Phase-5 cross-examination (`PRO-06`/`D31 Q4`) into `VAL-07` alongside `RP-S16` (preserving `VP-001 v2` `VP-G05` unmodified). *Verification:* Truth check distinguishing completed XE vs documented-infeasible XE vs feasible-but-skipped XE. | `§9` (`VAL-07`, `VAL-14`), `PRO-06`. |
| **`RP-B08`** | **`DR-08`** (`DN-09`) | `CF23` (`Med`); `B1:CF05`; `CR-08` | Encode owner's rule in `ADJ-12` L424–425 governing whether resolving **uncontested** `Severity = Unknown → Medium/Low` requires human `Severity Downgrade Confirmation` vs independent `Severity Challenge` alone (preserving `D21 Q7` confirmation whenever any materially supported `High`/`Critical` rating exists). *Verification:* Transition matrix over all `(Initial Severity, Target Severity, Contested?)` pairs. | `§7` (`ADJ-12`), `§9` (`VAL-05`). |
| **`RP-B09`** | **`DR-09`** (`DN-10`) | `CF24` (`Med`, auth role); `B1:CF10`; `CR-14` | Designate owner's authorized human governance role(s) for `Corpus Retirement` and `Evaluation Publication Review` in `EVA-13`/`EVA-I7` and explicitly prohibit AI-agent / unilateral self-authorization (layered onto `RP-S14`). *Verification:* Accountability check confirming every privileged held-out transition names an authorized non-self human approver. | `§8` (`EVA-13`, `EVA-I7`). |

---

## Part 3 — Topologically Coherent Dependency-Ranked Resolution Order

Ranked strictly from technical/authority dependencies (zero circular deadlocks detected; two tightly coupled clusters flagged for atomic B3 wave authoring so cross-references stay coherent):

1. **Stage 1 — Owner Authority Prerequisites (`CS-ADJ-002-DR-01`–`DR-09` + Optional `D21 Q7` Confirmations & Non-Blocking Checks):**
   - Resolve `DR-01` (`DN-01`) before authoring Gate Cluster (`RP-B01`, `RP-S01`, `RP-S02`, `RP-S03`, `RP-S05`, `RP-B07`, `RP-B08`).
   - Resolve `DR-02`, `DR-03`, `DR-04` before authoring Lifecycle/Acceptance Cluster (`RP-B02`, `RP-B03`, `RP-B04`, `RP-S07`, `RP-S08`, `RP-S09`).
   - Resolve `DR-05`, `DR-06`, `DR-09` before authoring Formal/Portability/Evaluation Cluster (`RP-B05`, `RP-B06`, `RP-B09`).
2. **Stage 2 — Normative Drafting Foundation (No Blockers; Must Precede All B3 Edits):**
   - **`RP-S04`** (`§0.2` drafting conventions & `ADJ-01`) + **`RP-S11`** (`§0.2`/`TAX-02`/`App. A` `D04`/`D20`/`D23`/`D30` rules) — establishes the exact drafting & supersession grammar used by every subsequent B3 edit!
3. **Stage 3 — Coupled Cluster A: Validation Gate & Severity Semantics (Author Atomically):**
   - **`RP-B01`** (`VAL-05`/`04`/`15`) + **`RP-S01`** (`VAL-14` Ord.3/4 & `Unknown`) + **`RP-S02`** (`VAL-02` `|A|=0`) + **`RP-S03`** (`VAL-04`/`15` `"unresolved"` & `FND-07`) + **`RP-S05`** (`Material Risk`) + **`RP-S06`** (`FND-02`) + **`RP-S16`** + **`RP-B07`** (`VAL-07` XE) + **`RP-B08`** (`ADJ-12` `Unknown`).
4. **Stage 4 — Coupled Cluster B: Independence, Isolation, Lifecycle & Acceptance (Author Atomically):**
   - **`RP-B02`** (`Participant`/`IND-09`) + **`RP-S07`** (`PRO-09`/`POR-08`/`POR-07` Phase-3 custody) + **`RP-S08`** (`VAL-13` inventory custody) + **`RP-S09`** + **`RP-B04`** (`PRO-09`/`PRO-10` states, aggregation & `paused`) + **`RP-B03`** (`MOD-05`/`07` `Acceptance Applicability`) + **`RP-S10`** (`INT-04`/`ADJ-04`).
5. **Stage 5 — Domain Modules: Epistemic, Formal, Portability & Evaluation:**
   - **`RP-S12`** (`EPI-03`/`POR-02` modality) + **`RP-B06`** (`§13.1`/`POR-10` packaging) + **`RP-B05`** (`FRM-06`/`I5` + `GLOSSARY` L1273) + **`RP-S13`** (`POR-03` inventory, Taxonomy version ID, `§13.1` deferrals) + **`RP-S14`** + **`RP-B09`** (`EVA-06`/`EVA-13`) + **`RP-S15`** (`EVA-05` retraction).
6. **Stage 6 — Final Synchronization, Crosswalk & Glossary Pinning (Always Last):**
   - **`RP-S17`** (`GLOSSARY.md` withdrawal sync + complete `§0.3`/`Appendix A`/`§13.2` crosswalk & commit-pin reconciliation + full `D26` `Modality Migration Record` verification) → followed by mandatory independent non-author B3 review & correction verification (`D19` / `VAL-10`).

---

## Part 4 — Bounded Outstanding Factual Investigations & Non-Certified External Limits

No open-ended investigations remain blocking v0.1 specification adjudication (`A1 Lookups #1–4` closed `INV-01`'s raw GitHub commit SHA/blob/SHA-256 gap). Three bounded external-fact / empirical limits remain **Unestablished** and explicitly non-certified:

| Bounded Topic | Concrete Question | Primary Evidence / Method & Version | Current Limit & Stopping Rule | Contingency & Responsible Role |
| --- | --- | --- | --- | --- |
| **`INV-EX-01`** *(Low priority — optional check)* | Does live rendered HTML on `agentskills.io/specification` diverge materially from verified Git `agentskills/agentskills` `docs/specification.mdx` @ `217be548...` (`2026-08-04`, blob `d9a2db09...`, SHA-256 `b9079c0c...`)? | Direct HTTP fetch comparing rendered HTML against pinned `docs/specification.mdx` L224–247. | Live HTML was not re-fetched during `CS-ADJ-002` (Git source already verified verbatim). **Stop** after single read-only diff; zero need unless live site supersedes `217be548`. | If live spec changed normatively, log version delta and refer any design trade-off to owner (`DR-06` / `DN-06b`). Role: B3 Revision Author or independent verifier (read-only). |
| **`INV-EX-02`** *(Deferred to implementation / `§13.1` / `POR-12`)* | Do actual Codex CLI and Claude Code runtime harnesses enforce read isolation (including Claude Code `blockReadsOutsideWorkingDirectories` nuance) and `POR-12` 4-category adapter conformance empirically? | Live empirical adapter test suite + raw HTTP headers/ETags/version pins of vendor docs at implementation time. | `INV-02` reflects dated (`2026-12-28`) vendor docs only (no raw HTTP headers/ETags/digests; **zero** empirical isolation or adapter certification claimed). **Stop** at v0.1 spec design; do NOT execute during adjudication. | Must be empirically executed before any `Conformance Assessment` or isolation-profile certification (`IND-10`, `POR-12`, `§13.1`). Role: Implementation & independent Conformance Evaluator. |
| **`INV-EX-03`** *(Deferred to implementation / `§13.1` / `§12 FRM`)* | Do formal models (`FRM-12`) and held-out benchmark evaluations (`EVA-01`–`EVA-13`) empirically validate CounterSpec protocols and thresholds? | Formal solver execution (`§12`) + governed held-out benchmark corpus execution (`§8`). | Zero formal solver runs and zero held-out corpus artifacts exist in v0.1 (`§13.1`). **Stop** at spec design; no formal verification or empirical performance claimed. | Separate future authorization required for formal modeling and benchmark construction/execution. Role: Formal Verifier & Evaluation Steward. |

---

*End of Proposal-Only `REVISION-PROPOSALS.md` (`A3`). Zero edits to `SPECIFICATION.md` or `GLOSSARY.md`. Zero authored B3 prose. **Validation Gate Status: Not evaluated.***
