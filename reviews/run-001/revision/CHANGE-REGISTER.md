# CounterSpec B2 Revision — Authoritative Semantic Change Register (`R2`)

**Revision Target:** `CS-REV-001-B2`  
**Phase:** `R2 — Semantic consolidation plan`  
**Date:** `2026-12-28`  
**Predecessor Baseline:** `CS-REV-001-B1` (`SPECIFICATION.md` commit `0b403909...`, blob `626f06f5...`; B1 `GLOSSARY.md` blob `bcd4ddda...`; live D31 `GLOSSARY.md` blob `1019393d...`)  
**Governing Plan & Authorization:** `CS-REV-001-B2-PLAN-v1` (`c98ac560...`) / `CS-REV-001-B2-AUTH-001` (`b2db5a42...`)  
**Author Status:** Prepared by Revision Author (`d8bfe44a-12bb-4c3e-8882-0102dc4195a8`, Gemini Neon High). **Every implementation status in this register is an author-claimed remediation plan / awaiting independent non-author verification — NEVER `Verified addressed`.** No risk acceptance, severity change, re-adjudication, or Validation Gate evaluation is performed.

---

## 1. Scope Accounting Summary

| Authorized Scope Category | Count | Accounting Status |
| --- | --- | --- |
| Approved follow-up design decisions (`D14`–`D31`) | `18 / 18` | `18` mapped (`CR-01`–`CR-18`), all `Q1`–`Q12` obligations traced |
| Direct fidelity / editorial revision proposals (`REVISION-PROPOSALS.md` §1) | `21 / 21` | `21` mapped (`CR-19`–`CR-39`), reconciled against `D02`–`D31` |
| Bounded factual investigations (`PLAN.md` §3) | `2 / 2` | `INV-01` (`CR-27`, `CR-40`) & `INV-02` (`CR-41`) accounted with provenance |
| Structural metadata, header, Appendix A, §13 & glossary sync | `1` | `CR-42` (header, reading map, Appendix A `D02`–`D31`, §13.1/§13.2, glossary count/sync) |
| Consolidated Findings traced (`CF01`–`CF38`) | `38 / 38` | `8` High, `18` Medium, `12` Low (historical severities, splits & dissent preserved) |
| Original Phase 3 findings traced (`C01`–`C05`) | `53 / 53` | Complete lineage including 3 split originals (`C01-F017`, `C03-F003`, `C03-F006`) |
| Historical non-finding observations acknowledged | `2 / 2` | `CS-ADJ-001-OBS-01` & `CS-ADJ-001-OBS-02` preserved untouched in historical records |
| Blocked / unestablished material intent items | `0` | Zero blocking conflicts; concrete schemas, packaging mechanics, corpora, and formal toolchains remain explicitly deferred in `§13.1` |

**B2 Identifier Architecture (preserving 100% of B1 IDs):**
- Existing B1 requirement groups preserved: `114` (`MOD-01`–`06`, `EPI-01`–`08`, `TAX-01`–`05`, `IND-01`–`07`, `FND-01`–`08`, `PRO-01`–`09`, `ADJ-01`–`10`, `EVA-01`–`12`, `VAL-01`–`12`, `INT-01`–`12`, `POR-01`–`13`, `FRM-01`–`12`).
- New B2 requirement groups added (`16`): `MOD-07`, `TAX-06`, `IND-08`, `IND-09`, `IND-10`, `PRO-10`, `ADJ-11`, `ADJ-12`, `ADJ-13`, `ADJ-14`, `EVA-13`, `VAL-13`, `VAL-14`, `VAL-15`, `VAL-16`, `POR-14` → **`130` total requirement groups**.
- Existing B1 named invariants preserved: `52` (`PRO-I1`–`I7`, `ADJ-I1`–`I7`, `EVA-I1`–`I6`, `VAL-I1`–`I8`, `INT-I1`–`I8`, `POR-I1`–`I8`, `FRM-I1`–`I8`).
- New B2 named invariants added (`18`): `MOD-I1`–`I7` (`7`), `TAX-I1`–`I4` (`4`), `PRO-I8` (`1`), `EVA-I7` (`1`), `VAL-I9`–`I12` (`4`), `POR-I9` (`1`) → **`70` total named invariants**.
- Total enumerated B2 units (requirement groups + named invariants): **`200`** (up from B1's `166`).

---

## 2. Part A — Approved Design Decisions (`D14`–`D31`, 18/18)

All `CR-01`–`CR-18` items are classified as **`Design Semantics`** (material specification changes requiring non-author delta review & correction verification under `D19`). All preserve `D02`–`D13` except where expressly superseded (`D30` → `D04` third-party wording only).

### `CR-01` — `D14`: Scoped Semantic Authorship, Lineage & Non-Author Eligibility
- **Classification:** `Design Semantics`
- **Authority:** `D14` (`#14`, comment `8157055958`, `Q1`–`Q12`); clarifies `D02`, `D05`, `D08`, `D10`
- **Linked Findings & History:** `DN-08` → `CF08` (`C01-F003`, `C02-F009`; High, Medium dissent preserved)
- **B1 Locator → B2 Locator:** `IND-02 #2`, `IND-03`, `IND-05`, `PRO-02`, `ADJ-06`, `VAL-07` → Updated `IND-02 #2`, `IND-05`, `PRO-02`, `ADJ-06`, `VAL-07` + new **`IND-08`** (`§4`)
- **Semantic Scope & Rationale:** Attribute `Specification Author` to actual human/agent participants materially shaping adopted semantics (not model family, provider, ownership, or Git commit identity alone); separate decision authority from authorship (`Q1`–`Q4`); distinguish defect discovery/mechanical edits from materially shaping adopted semantic corrections (`Q5`); bind `Authorship Scope` to authored material and dependent relationships (`Q6`), requiring `Mixed-Scope Examination` separation (`Q7`) and persistent `Authorship Lineage` across successor snapshots (`Q8`); mandate `Authorship Provenance`, 3-state `Authorship Assessment` (`Author`/`Non-author`/`Unestablished`), distinction between `Non-Author Eligibility` and context isolation/exposure, and reassessment on new authorship evidence (`Q9`–`Q12`).
- **Dependencies / Cluster:** Cluster 1 (`CF01+CF04+CF05+CF08`); feeds `D15`, `D16`, `D17`, `D19`, `D21`, `D28`.
- **Regression / Verification Scenarios:** Same-model fresh isolated non-author eligibility; adopted critic patch triggering authorship vs mechanical edit not triggering it; mixed-scope partial examination not claimed as whole-spec independent critique; lineage retained across rephrased successor snapshot.
- **Unresolved Limitations / Deferrals:** Concrete JSON schema for `Authorship Provenance` deferred to `§13.1`; private internal model reasoning not required.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent non-author verification).

### `CR-02` — `D15`: Per-Attempt Disclosure Boundaries & Cohort Sealing Barriers
- **Classification:** `Design Semantics`
- **Authority:** `D15` (`#15`, comment `8157303611`, `Q1`–`Q12`); clarifies `D05`, `D07`, applies `D14`
- **Linked Findings & History:** `DN-15a` → `CF23` (`C02-F008`; Medium)
- **B1 Locator → B2 Locator:** `IND-04`, `PRO-03`, `PRO-06`, `PRO-08`, `PRO-I2` → Updated `IND-04`, `PRO-03`, `PRO-06`, `PRO-08`, `PRO-I2`, `FRM-12` + new **`IND-09`** (`§4`)
- **Semantic Scope & Rationale:** Track `Disclosure Boundary` and `Exposure History` per identifiable `Examination Attempt` and participant (`Q1`); define `Disclosure Cohort` and `Collective Sealing Barrier` (`Q2`); permit fresh isolated attempts in later rounds with explicit objectives and preserved history (`Q3`); disallow exposure reset across rounds (`Q4`); govern neutral `Coverage-Driven Mandates`, disclosed necessary context (`Independent Verification` vs `Independent Discovery`), and `Concurrent Disclosure Cohorts` without cross-cohort leakage (`Q5`–`Q8`); require explicit attempt accounting (completed/incomplete/failed/cancelled/missing), `Disclosure Breach` handling, continuity-verified resumption vs new attempt ID, and auditable `Disclosure Record` (`Q9`–`Q12`).
- **Dependencies / Cluster:** Cluster 2 (`CF02+CF16+CF23`); feeds `D17`, `D19`, `D27`, `D28`, `D31`.
- **Regression / Verification Scenarios:** Round 2 fresh isolated cohort after Round 1 disclosure; returning exposed critic limited to independent verification; concurrent cohorts with independent sealing barriers; failed cohort member accounted before release; premature cross-cohort disclosure recorded as `Disclosure Breach`.
- **Unresolved Limitations / Deferrals:** Cryptographic sealing not mandated; concrete `Disclosure Record` schema deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-03` — `D16`: Scope-Sensitive Adjudicator & Validation Evaluator Independence
- **Classification:** `Design Semantics`
- **Authority:** `D16` (`#16`, comment `8157501672`, `Q1`–`Q12`); clarifies `D05`, `D07`, `D08`, `D10`; builds on `D14`, `D15`
- **Linked Findings & History:** `DN-01` → `CF01` sub-claims 1–2 (`C05-F001`, `C03-F004`, `C01-F002`; High; sub-claim 3 tracked separately in `CR-19`)
- **B1 Locator → B2 Locator:** `PRO-02`, `PRO-03` Phase 6, `ADJ-01/03/04/10`, `VAL-03/07/09` → Updated `PRO-02` (adds `Validation Evaluator` role), `PRO-03` Phase 6, `ADJ-01/03/04/10`, `VAL-03/07/09` + new **`ADJ-11`** (`§7`) + new **`VAL-I12`** (`§9.1`)
- **Semantic Scope & Rationale:** Define distinct logical `Validation Evaluator` role (`Q1`); treat scoped `Specification Author` status (`D14`) as conflict of interest in evidential adjudication and validation evaluation (`Q2`); preserve solo human normative authority over intent/trade-offs/risk without creating factual truth or independent assurance (`Q3`); separate `Specification Author` vs `Finding Originator` conflicts (`Q4`); allow transparent author consolidation with non-author scrutiny of material consolidation decisions (`Q5`); bar authors from sole material evidential judgments (`Q6` — require substantive `Independent Assessment Review`) and from being sole `Validation Evaluator` issuing `Pass` (`Q7`); prefer separate Adjudicator/Evaluator with disclosed overlap rules (`Q8`); require substantive independent examination, unavailability limits (`Fail`/`Unresolved`/`Not evaluated`, never waiver), `Assessment Independence Record`, and reassessment on newly discovered conflicts (`Q9`–`Q12`).
- **Dependencies / Cluster:** Cluster 1 (`CF01+CF04+CF05+CF08`); feeds `D17`, `D18`, `D19`, `D21`, `D22`, `D24`, `D25`, `D28`, `D31`.
- **Regression / Verification Scenarios:** Author-associated assessment reviewed substantively by non-author vs rubber-stamp; sole author prohibited from issuing `Pass`; unavailable independent assessor yielding `Unresolved` (or `Fail` on violation / `Not evaluated` if unevaluated), never self-certified `Pass`; solo human owner retaining intent authority.
- **Unresolved Limitations / Deferrals:** Concrete `Assessment Independence Record` schema deferred (`§13.1`); no fixed instance count or mandatory model diversity.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-04` — `D17`: Positive Context Isolation Evidence Minimum & Mode-Specific Profiles
- **Classification:** `Design Semantics`
- **Authority:** `D17` (`#17`, comment `8157679066`, `Q1`–`Q12`); clarifies `D03`, `D05`, `D09`, `D10`, `D12`; builds on `D14`–`D16`
- **Linked Findings & History:** `DN-06` → `CF06` internal claim (`C04-F001`; High, `medium–high` dissent preserved; external Evidence #7 tracked separately in `INV-02` / `CR-41`)
- **B1 Locator → B2 Locator:** `IND-02 #3`, `IND-06`, `POR-04/06/08/12`, `POR-I5`, `VAL-04/07/09` → Updated `IND-02 #3`, `IND-06`, `POR-04/06/08/12`, `VAL-04/07/09` + new **`IND-10`** (`§4`)
- **Semantic Scope & Rationale:** Mode-neutral obligation realized through positive sufficient evidence (not declared features or mere absence of detected breaches, and without demanding impossible universal certainty, `Q1`–`Q4`); 5-item common evidence minimum (`Q5`); mode-specific `Isolation Evidence Profiles` for human-mediated manual (attributable `Custody Attestation` + examinable records; unsupported self-attestation insufficient), native agent-harness (actual invocation/inheritance/memory/workspace/permission/disclosure records), and external automation (auditable executed controls/records, `Q6`–`Q8`); permit mixed-mode & `Equivalent Isolation Evidence` (`Q9`), separate evidence production (`Custody Attestation` by coordinating author) from independent assessment (`D16`, `Q10`), 3-state condition semantics (`Satisfied`/`Violated`/`Unresolved`, distinguishing unproduced mandatory record vs inaccessible record, `Q11`), reassessment without retroactive breach repair, `Isolation Assessment Record`, and `Isolation Evidence Gaps` (`Q12`).
- **Dependencies / Cluster:** Cluster 2 (`CF02+CF16+CF23`) & `CF15`; feeds `D19`, `D24`, `D27`, `D28`.
- **Regression / Verification Scenarios:** Manual mode with attributable custody attestation + records (`Satisfied`) vs bare self-attestation (`Unresolved`); native mode declaring subagent isolation without execution evidence (`Unresolved`); demonstrated `Disclosure Breach` (`Violated` → `Fail`); mixed-mode equivalent evidence.
- **Unresolved Limitations / Deferrals:** Makes zero claims about actual Codex/Claude Code/Antigravity runtime conformance; concrete `Isolation Assessment Record` schema deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-05` — `D18`: Immutable Validation Policy Evolution, Evidence Reuse & Transition Protocol
- **Classification:** `Design Semantics`
- **Authority:** `D18` (`#18`, comment `8157813251`, `Q1`–`Q12`); clarifies `D02`, `D03`, `D08`, `D10`; applies `D14`–`D17`
- **Linked Findings & History:** `DN-12b` → `CF25` (`C02-F005`; Medium, `low–med` & class dissent preserved)
- **B1 Locator → B2 Locator:** `VAL-01`, `VAL-05`, `VAL-10`, `VAL-11`, `VAL-I1` → Updated `VAL-01/05/10/11`, `VAL-I1` + new **`VAL-16`** (`§9`)
- **Semantic Scope & Rationale:** Immutable authorized `Validation Policy` versions (`Q1`); pre-examination authorization of successor policies without retroactive review claims (`Q2`); ban on post-review relaxation for an unchanged material `Assurance Context` even with human authorization (`Q3`); permit distinct bounded policy/evaluation for genuinely changed intended use/scope/context (`Q4`, never relabeling); evidence reuse based on established applicability/sufficiency distinct from condition judgment reuse (`Q5`); `Condition Correspondence`, actual historical review eligibility (pre-established conditions cannot be made true retroactively), and reassessment of prior `Risk Acceptance Records` (`Q6`–`Q8`); no silent mid-review rebinding (`Q9`); `Policy Impact Assessment`, `Policy Transition Plan` & `Policy Transition Record` (`Q10`–`Q11`); distinct `Successor Policy Evaluation` producing a new `Validation Record` (`Q12`).
- **Dependencies / Cluster:** Cluster 2 & Cluster 3; feeds `D19`, `D23`, `D24`, `D25`, `D28`.
- **Regression / Verification Scenarios:** Post-review threshold relaxation for unchanged context prohibited; genuinely different prototype vs production use yielding distinct bounded evaluations; evidence reuse with condition correspondence when strengthening isolation threshold; mid-review policy change requiring explicit pause/checkpoint.
- **Unresolved Limitations / Deferrals:** Future product semantics only; does NOT modify immutable `VP-001 v1` or authorize a Run 001 successor policy.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-06` — `D19`: Compositional Successor-Snapshot Revalidation & Editorial Verification
- **Classification:** `Design Semantics`
- **Authority:** `D19` (`#19`, comment `8157999173`, `Q1`–`Q12`); clarifies `D02`, `D05`, `D07`, `D08`, `D10`, `D11`; applies `D14`–`D18`
- **Linked Findings & History:** `DN-02` → `CF02` (`C02-F001`, `C03-F002`; High, class dissent preserved) & `CF16` (`C01-F011`, `C03-F005`; Medium)
- **B1 Locator → B2 Locator:** `MOD-02/06`, `IND-02/05`, `PRO-08`, `PRO-I1/I2`, `ADJ-06/08/09`, `ADJ-I4`, `VAL-04/07/09/10/12`, `VAL-I1/I4/I6/I7`, `INT-07` → Updated across `MOD-06`, `IND-02/05`, `PRO-08`, `ADJ-06/08/09`, `ADJ-I4`, `VAL-07/09/10/12`, `INT-07` + new **`ADJ-14`** (`§7`)
- **Semantic Scope & Rationale:** Adopt `Compositional Revalidation` (or full fresh review when policy mandates or composite assurance cannot be established, `Q1`); semantic `Change Impact Assessment` covering added/changed/removed and unchanged impacted dependencies (`Q2`); evidence reuse without automatic assurance transfer (`Q3`); separate `Delta Review`, `Correction Verification`, and `Gate Revalidation` (`Q4`); >= 2 eligible non-author isolated delta critics on impacted-scope successor baseline without prior findings by default (`Q5`–`Q6`); >= 1 eligible non-author `Revalidation Assessor` verifying claimed corrections — no author self-certification (`Q7`); post-seal or isolated-parallel correction verification without counting known-finding checks as independent discovery (`Q8`); eligible non-author verification of claimed editorial immateriality (`Q9`); `Composite Coverage Record` reconciling re-enumerated successor obligations (`Q10`); distinct successor-bound `Validation Record` for every successor including editorial-only (`Q11`); explicit `Revalidation Plan` (`Q12`).
- **Dependencies / Cluster:** Cluster 2 (`CF02+CF16+CF23`); integrates `D14`–`D18`, feeds `D21`, `D22`, `D24`, `D25`, `D26`, `D28`, `D29`, `D30`, `D31`.
- **Regression / Verification Scenarios:** Changed requirement invalidating unchanged dependent requirement; author-proposed editorial change failing non-author immateriality check; delta critic verifying corrections only after sealing; editorial-only successor still receiving lightweight successor-bound `Validation Record`.
- **Unresolved Limitations / Deferrals:** Concrete `Revalidation Plan` / `Composite Coverage Record` schemas deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-07` — `D20`: Grounding Gap Refinement, Condition-First Gate Semantics & Framing Invariance
- **Classification:** `Design Semantics`
- **Authority:** `D20` (`#20`, comment `8158154761`, `Q1`–`Q12`); refines `D04` (`Grounding Gap` only), clarifies `D03`, `D06`, `D10`
- **Linked Findings & History:** `DN-03` → `CF03` (`C02-F002`; High, `C05` XE01 update preserved)
- **B1 Locator → B2 Locator:** `EPI-04/07`, `TAX-02/03`, `FND-01/02/03/04`, `VAL-02/05/06/07/09/12`, `VAL-I3`, `FRM-10` → Updated `EPI-04/07`, `TAX-02` (`Grounding Gap` row), `TAX-03`, `FND-01/03`, `VAL-02/05/06`, `VAL-I3`, `FRM-10` + new **`VAL-I9`** (`Framing Invariance`, `§9.1`)
- **Semantic Scope & Rationale:** Require demonstrable violation of an applicable `Grounding Obligation` for substantiated `Grounding Gap` (`Q1`); separate `Unestablished Premise` from false premise or obligation violation (`Q2`); derive gate outcomes from applicable mandatory `Gate Condition Assessments` (`Fail`/`Unresolved`/`Pass`/`Not evaluated`), not labels or framing (`Q3`); separate meta-level findings (`Material Uncertainty`, `Evidence Conflict`) from underlying defect claims (`Q4`); ground obligations in authority without inventing obligations (`Q5`); distinguish demonstrable absence vs inaccessible/unlocated evidence (`Q6`); preserve `Fail` vs `Unresolved` even for Critical/High consequences (`Q7`); separate and link coexisting grounding violations and underlying uncertainty with `Finding–Condition Links` (`Q8`); scope `Risk Acceptance` strictly to policy-permitted risk conditions (`Q9`); condition-based `Evidence Conflict` and `Blocking Uncertainty` assessment (`Q10`–`Q11`); adopt `Framing Invariance` invariant + paired conformance test obligations (`Q12`).
- **Dependencies / Cluster:** Cluster 3 (`CF03+CF09+CF12+CF17+CF18+CF25`); feeds `D21`, `D22`, `D23`, `D24`, `D25`, `D29`, `D30`.
- **Regression / Verification Scenarios:** Demonstrably absent required compatibility report (`Violated` → `Fail`) vs inaccessible report without access-obligation violation (`Unresolved`) vs unestablished premise with no grounding violation (`Unresolved`); equivalent paired reformulations yielding identical gate outcome.
- **Unresolved Limitations / Deferrals:** Conformance test implementation deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-08` — `D21`: Consequential Severity Governance, Independent Challenge & Downgrade Confirmation
- **Classification:** `Design Semantics`
- **Authority:** `D21` (`#21`, comment `8158288329`, `Q1`–`Q12`); clarifies `D03`, `D06`, `D08`, `D10`; applies `D14`, `D16`, `D18`–`D20`
- **Linked Findings & History:** `DN-05` → `CF05` (`C05-F002`; High, consequence/value-judgment qualification preserved)
- **B1 Locator → B2 Locator:** `FND-04/07`, `ADJ-01`–`05`, `ADJ-10`, `VAL-02/05/06/08/09` → Updated `FND-04/07`, `ADJ-02/10`, `VAL-05` + new **`ADJ-12`** (`§7`)
- **Semantic Scope & Rationale:** Critics propose initial `Severity Assessments`; Adjudicator establishes `Adjudicated Severity Assessment` within `D16` independence (`Q1`); separate human normative importance authority from factual consequence truth (`Q2`); preserve initial assessments without automatic max/majority rule (`Q3`); define policy-relative `Severity Threshold` and `Consequential Severity Change` (`Q4`); require evidence-based consequence rationale, disallowing confidence/cost/pass-seeking downgrades (`Q5`); require substantive independent `Severity Challenge` by distinct eligible non-author (`Q6`); require explicit authorized human `Severity Downgrade Confirmation` for consequential downgrades relaxing blocking/acceptance requirements — including from materially supported initial critic ratings (`Q7`); asymmetric upgrade rule (evidence + independent challenge; human refusal cannot suppress supported High/Critical, `Q8`); preserve `Severity Disputes` under `D20` condition-first gate semantics (`Q9`–`Q10`); `Severity Assessment Record` (`Q11`); reassessment + conformance test obligations (`Q12`).
- **Dependencies / Cluster:** Cluster 1 & Cluster 3; feeds `D22`, `D23`, `D25`, `D28`.
- **Regression / Verification Scenarios:** Downgrade High→Medium awaiting confirmation leaving established High active (`Fail`); credible High/Medium dispute preventing eligibility (`Unresolved`); unsupported High assertion not automatically blocking; attempt to substitute `Risk Acceptance` for `Severity Downgrade Confirmation` rejected.
- **Unresolved Limitations / Deferrals:** Concrete `Severity Assessment Record` schema & conformance tests deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-09` — `D22`: Reasoned Dissent, Evidence-Conflict Handling & Bounded Non-Voting Dispute Resolution
- **Classification:** `Design Semantics`
- **Authority:** `D22` (`#22`, comment `8158443169`, `Q1`–`Q12`); clarifies `D03`, `D06`, `D08`, `D10`; applies `D07`, `D13`–`D16`, `D19`–`D21`
- **Linked Findings & History:** `DN-04` → `CF04` (`C03-F001`; High, `C01`/`C02` wording qualification & narrowed progress property preserved)
- **B1 Locator → B2 Locator:** `EPI-01/04/06/07`, `FND-01/03/05`–`07`, `PRO-08/09`, `ADJ-01`–`04/10`, `ADJ-I3/I7`, `VAL-02/03/05/06/09/12`, `VAL-I3`, `FRM-10` → Updated `EPI-04`, `FND-03/05`, `ADJ-03/10`, `ADJ-I3`, `VAL-03/09` + new **`ADJ-13`** (`§7`)
- **Semantic Scope & Rationale:** Make material `Reasoned Dissent` and unresolved `Evidence Conflicts` first-class `Validation Record` elements with substantive `Dissent Assessment` and condition links — indirect Adjudication Package citation alone is insufficient (`Q1`, `Q3`); match dispute method to dispute type (empirical/logical/semantic/normative/severity, `Q2`); assess dissent under `D20` condition-first rules without voting or automatic veto (`Q4`); clarify contested propositions/premises/conditions (`Q5`); refer persistent material evidential disputes to eligible non-party `Independent Dispute Assessor` (`Q6`); resolve logical disputes via premise reconciliation, examinable `Derivation Checks`, counterexamples, or optional formal analysis (`Q7`); enforce bounded stopping without manufacturing consensus (`Q8`); record justified `Dispute Outcome` (`Reconciled`/`Determined`/`Decision required`/`Unresolved`, `Q9`), allow `Adjudication Completion` with accounted unresolved disputes (`Q10`), maintain `Dispute Resolution Record` (`Q11`), reassessment & conformance test obligations (`Q12`).
- **Dependencies / Cluster:** Cluster 1 (`CF01+CF04+CF05+CF08`) & Cluster 3; feeds `D25`, `D28`, `D31`.
- **Regression / Verification Scenarios:** Solitary valid applicable counterexample defeating unanimous agreement (`Fail`); contested dismissal without substantive dissent assessment; irreconcilable empirical dispute terminating honestly as `Unresolved`; unsupported objection not vetoing valid derivation (`Determined`).
- **Unresolved Limitations / Deferrals:** Concrete `Dispute Resolution Record` schema & conformance tests deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-10` — `D23`: Proceed Authorization, Non-Waivable Constraint Taxonomy & Adapted Critical Risk Safeguards
- **Classification:** `Design Semantics`
- **Authority:** `D23` (`#23`, comment `8158616008`, `Q1`–`Q12`); clarifies `D03`, `D08`, `D10`; applies `D16`, `D18`–`D22`
- **Linked Findings & History:** `DN-12a` → `CF12` (`C05-F003`, `C01-F009`; Medium, High/Low–Med & class dissent preserved)
- **B1 Locator → B2 Locator:** `EPI-01/07`, `ADJ-02/07`, `VAL-01/03/04/05/08/09/11/12`, `VAL-I5` → Updated `VAL-03/04/05/12`, reformulated **`VAL-I5`** (`§9.1`) + new **`VAL-15`** (`§9`)
- **Semantic Scope & Rationale:** Strictly separate epistemic validation, `Risk Acceptance`, and operational `Proceed Authorization` (`Q1`, `Q4`); distinguish 3 constraint categories (`Q2`, `Q3`, `Q8`): universally protected `Assurance Integrity Conditions`, `Policy-Specific Non-waivable Conditions` (including default Critical defect blocking), and `Binding Operational Constraints` beyond mandate; preserve default ban on accepting Critical defects (`Q5`); permit exceptional `Critical Risk Acceptance` only under pre-established, explicitly authorized `Adapted Validation Policy` for a justified bounded context under heightened independent non-author assessment and demonstrated human mandate (`Q6`–`Q7`, subject to `D18` non-relaxation); require bounded activities, `Proceed Authorization Record`, continuing `Authorization Boundary` verification (`Q9`–`Q11`); adopt exact `D23 Q12` `VAL-I5` reformulation + conformance scenarios (`Q12`).
- **Dependencies / Cluster:** Cluster 3 (`CF03+CF09+CF12+CF17+CF18+CF25`); feeds `D24`, `D25`, `D28`.
- **Regression / Verification Scenarios:** `Fail` with authorized bounded remediation permitted while `Fail` persists; `Fail` blocked from deployment under binding Pass requirement; policy-permitted risk acceptance without operational permission; expired/inapplicable authorization stopping downstream activity; exceptional Critical acceptance under pre-authorized adapted policy.
- **Unresolved Limitations / Deferrals:** Future product semantics only — does NOT relax `VP-001 v1`, accept risk, or issue Proceed Authorization.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-11` — `D24`: Minimum Default Coverage Adequacy & Independent Coverage Reconciliation
- **Classification:** `Design Semantics`
- **Authority:** `D24` (`#24`, comment `8158851163`, `Q1`–`Q12`); extends `D10` `VAL-07`, clarifies `D07`, `D09`; applies `D16`–`D20`, `D23`
- **Linked Findings & History:** `DN-07` → `CF07` (`C03-F003` Part a, split from `CF09`; Medium, original High dissent preserved)
- **B1 Locator → B2 Locator:** `PRO-04/06/07`, `PRO-I6`, `VAL-01/07/09` → Updated `PRO-04/06/07`, `VAL-07/09` + new **`VAL-13`** (`§9`) + new **`VAL-I10`** (`Coverage Adequacy`, `§9.1`)
- **Semantic Scope & Rationale:** Default Validation Policy requires >= 1 evidenced `Substantive Examination` of every applicable mandatory review obligation across the combined review (`Q1`, `Q4`), without per-critic Cartesian requirements; enumerate semantic `Review Units` and cross-cutting/missing-behavior obligations in `Review Scope Inventory` (`Q2`–`Q3`); define `Substantive Examination` (method, investigated question/property, evidence/reasoning, outcome, limitations — reading/checklists alone insufficient; no finding required, `Q5`); establish inventory pre-review with traceable refinements and no silent obligation removal (`Q6`); require justified `Coverage Exclusions` (`Not examined` ≠ `Not Applicable`, `Q7`); separate `Coverage Gap` (`Violated`) from `Coverage Evidence Gap` (`Unresolved`, `Q8`); independent coverage reconciliation by `Validation Evaluator` (`D16`, `Q9`); justified compositional coverage via `Composite Coverage Record` (`D19`, `Q10`); adapted-policy coverage bounds under `D18`/`D23` (`Q11`); invariant + conformance tests & distinction from `D09` empirical `Defect-Class Coverage` (`Q12`).
- **Dependencies / Cluster:** Cluster 3 & Cluster 2; feeds `D25`, `D28`, B2 revalidation inventory.
- **Regression / Verification Scenarios:** Omitted mandatory unit (`Violated` → `Fail`); unsubstantiated checklist coverage (`Unresolved`); substantive no-finding examination (`Satisfied`); justified `Not Applicable` exclusion; over-coarse grouping concealing unexamined obligations; focused review improperly claiming whole-spec assurance.
- **Unresolved Limitations / Deferrals:** Concrete `Review Scope Inventory` schema deferred (`§13.1`); Run 001's 166 units are run-specific precedent, not universal denominator.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-12` — `D25`: Total Ordered Deterministic Validation Blocking Matrix
- **Classification:** `Design Semantics`
- **Authority:** `D25` (`#25`, comment `8159015217`, `Q1`–`Q12`); clarifies `D04`, `D06`, `D08`, `D10`; synthesizes `D20`–`D24`; applies `D16`, `D18`, `D19`
- **Linked Findings & History:** `DN-09` → `CF09` (`C01-F008`, `C02-F003`, `C03-F003` Part b; High, Medium/Med-High dissent preserved)
- **B1 Locator → B2 Locator:** `VAL-02/05/06/08/09/12`, `FND-01/03/04`, `ADJ-04/07` → Updated `VAL-02/05/06/08/09` + new **`VAL-14`** (`§9`) + new **`VAL-I11`** (`Blocking Matrix Completeness & Determinism`, `§9.1`)
- **Semantic Scope & Rationale:** Condition-level risk eligibility matrix aggregated with all other mandatory conditions under `VAL-02` (`Q1`–`Q2`); ordered 5-step canonical precedence (1. demonstrably non-applicable → justified `Not Applicable`; 2. refuted or verified corrected on applicable snapshot → no remaining blocking contribution from that claim/defect; 3. demonstrably violated mandatory risk/combined-risk requirement → `Violated`; 4. unestablished required satisfaction/material uncertainty → `Unresolved`; 5. all applicable requirements satisfied → `Satisfied`, `Q3`, `Q11`); close all 5 `CF09` gaps (`Q4`–`Q8`: known absence of required treatment for waivable defects = `Violated` even if awaiting human decision; uniform applicability/support/resolution qualifiers across all 5 severities; Critical+Insufficient = `Blocking Uncertainty` under default policy; persistent `Unknown` & `Policy-Relevant Severity Uncertainty` never silently mapped to `Low`; deferred `Low` requires justified disposition + assessment/acceptance of any remaining material risk); require both `Risk Acceptance Eligibility` and `Risk Acceptance Applicability` (`Q9`), cumulative/interacting risk assessment without double counting (`Q10`), `Risk Eligibility Record`, and matrix completeness/consistency/framing-invariance/non-vacuity conformance tests (`Q12`).
- **Dependencies / Cluster:** Cluster 3 (`CF03+CF09+CF12+CF17+CF18+CF25`); synthesizes `D20`–`D24`, feeds `D26`, `D28`, `D29`, `D30`.
- **Regression / Verification Scenarios:** All logically admissible input combinations (Critical/High blockers, unaccepted Medium awaiting decision, deferred Low with/without remaining material risk, Critical+Insufficient, persistent Unknown, contested severity with identical vs divergent policy treatment, expired acceptance, cumulative risk violation, empty finding list with unestablished coverage).
- **Unresolved Limitations / Deferrals:** Future product semantics only; `VP-001 v1` unchanged; concrete `Risk Eligibility Record` schema & test suite deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-13` — `D26`: Prose-Compatible Normative Drafting Convention & Modality Integrity
- **Classification:** `Design Semantics` (with targeted `Proposed Editorial Equivalence` / `Fidelity Repair` migration accounting in §5 below)
- **Authority:** `D26` (`#26`, comment `8159220247`, `Q1`–`Q12`); clarifies `D02`, `D03`, `D07`, `D10`; applies `D16`, `D19`, `D20`, `D24`, `D25`
- **Linked Findings & History:** `DN-11` → `CF11` (`C01-F001`, `C05-F004`; Medium, High & class dissent preserved)
- **B1 Locator → B2 Locator:** `§0.2`, Appendix A, normative prose & invariant tables across `§1`–`§12` → Revised **`§0.2`** (`Normative Drafting Convention`) + new **`MOD-I7`** (`Normative Force Preservation`, `§1.1`) + Modality Migration Record in §5 of this register
- **Semantic Scope & Rationale:** Retain ordinary unambiguous normative prose imperatives and `Required property` invariant tables without mechanical wholesale uppercase `MUST` conversion (`Q1`, `Q4`, `Q10`); define local meanings of `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY` and equivalent lowercase normative usage while distinguishing descriptive possibility (`Q2`); separate normative provisions from definitions/goals/assumptions/examples/illustrative layouts (`Q3`); separate `Applicability Qualifiers` (`where applicable`/`where feasible`/`when material`) from modality (`Q5`); bound permissions and `Normative Exceptions` by authority (`Q6`); resolve `Modality Conflicts` via authority/scope/conditions rather than capitalization or order (`Q7`); separate modality from `Acceptance Status` (`Q8`); require traceable `Modality Migration Record`, non-author verification of editorial equivalence under `D19`, and normative-force preservation integrity property + conformance tests (`Q9`–`Q12`).
- **Dependencies / Cluster:** Cross-cutting across `§0.2` and `§1`–`§12`; interacts with `CF13` (`POR-12` modality repair) and `D29` (modality vs acceptance).
- **Regression / Verification Scenarios:** Unmarked normative imperative treated as mandatory; descriptive `"may be unavailable"` not treated as permission; `Required property` invariant row mandatory without uppercase `MUST`; proposed `MUST` not treated as accepted; departure from `SHOULD` not automatically `Violated`; silent strengthening/weakening caught in migration verification.
- **Unresolved Limitations / Deferrals:** Author-claimed semantic equivalence of any editorial rewording requires independent non-author verification (`D19 Q9`, `D26 Q11`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-14` — `D27`: Held-Out Evaluation Storage Boundary, Custody, Contamination & Retirement
- **Classification:** `Design Semantics`
- **Authority:** `D27` (`#27`, comment `8159359239`, `Q1`–`Q12`); clarifies `D09`, `D12`; respects `D15`, `D17`
- **Linked Findings & History:** `DN-10` → `CF10` (`C04-F003`; Medium, High & `med–high` dissent preserved)
- **B1 Locator → B2 Locator:** `EVA-02/03/09/10/11/12`, `EVA-I1`, `POR-07/09/10/13` → Updated `EVA-02/03/09/12`, `POR-09/13` + new **`EVA-13`** (`§8`) + new **`EVA-I7`** (`§8.1`)
- **Semantic Scope & Rationale:** Partition public monorepo `evaluation/` (methodology, runners, authorized dev/pilot & retired fixtures) from protected storage holding active `Held-Out Evaluation Corpus` cases and separately restricted `Reference Assessments` (`Q1`–`Q4`); designate `Evaluation Custodian` least-privilege access (`Q5`); require positive `Answer Isolation Evidence` across workspace/tools/context/logs/caches/feedback without presuming unobserved training exposure absent (`Q6`); `Protected Evaluation Manifest` vs non-disclosing public manifests (`Q7`); cross-run feedback isolation across comparative runs (`Q8`); `Evaluation Contamination Incident` assessment preserving unfavorable results (`Q9`); recorded `Corpus Retirement` prior to compromising publication — deletion cannot restore withheld status (`Q10`); `Evaluation Publication Review` (`Q11`); storage/custody boundary conformance test obligations (`Q12`).
- **Dependencies / Cluster:** Cluster 4 (`CF10+CF13+CF14+CF15+CF20+CF21+CF24`); feeds `D28` (`Protected Evaluation Manifest`).
- **Regression / Verification Scenarios:** Active held-out/reference file blocked from public repo/release artifacts; case-family partition leak detection; public manifest metadata leak check; cross-run feedback contamination; attempt to relabel exposed/retired fixture as fresh blind held-out case rejected.
- **Unresolved Limitations / Deferrals:** Does NOT construct held-out corpora, private repos, or storage infrastructure (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-15` — `D28`: Complete Portable Artifact Representation Coverage & Reference Integrity
- **Classification:** `Design Semantics`
- **Authority:** `D28` (`#28`, comment `8159517436`, `Q1`–`Q12`); extends `D12 Q4` & `D13`; accounts for `D02`–`D27` (+ `D29`–`D31` records)
- **Linked Findings & History:** `DN-13` → `CF14` (`C01-F005`, `C03-F006` Part a, `C04-F005`; Medium, unanimous)
- **B1 Locator → B2 Locator:** `POR-03/05/08/11/12`, `MOD-05/06`, `FRM-08`, `§13.1` row 1 → Expanded **`POR-03`** (`Artifact Representation Inventory` covering all logical categories incl. `D14`–`D31` records), updated `POR-08/11/12`, `MOD-05/06`, `FRM-08`, `§13.1` row 1 + new **`POR-14`** (`§11`) + new **`POR-I9`** (`§11.1`)
- **Semantic Scope & Rationale:** Complete `Artifact Representation Inventory` accounting for every required logical artifact category via standalone JSON, structured embedded components, Markdown presentations, preserved native/original payloads, or authoritative external references (`Q1`–`Q4`); explicit 20-row canonical high-level assignment table (`Q5`–`Q8`) extending `D12`'s 9 rows; cover all `D14`–`D31` record families (`Q9`: authorship/disclosure/assessment/isolation, policy transition/revalidation/impact/composite coverage, severity/dispute, proceed authorization/risk eligibility, modality migration, evaluation custody/contamination/retirement, acceptance, dependency assessment, escalation/reconciliation); defer concrete versioned schemas/converters/tooling while requiring `Artifact Migration Records` (`Q10`); mandate `Artifact Reference Integrity` (immutable exact version/provenance/access restrictions; mutable paths insufficient; reference ≠ access permission, `Q11`); conformance test obligations & exact `§13.1` clarification (`Q12`).
- **Dependencies / Cluster:** Cluster 4 (`CF13+CF14+CF15+CF20+CF21+CF24`); links to `D27`, `D29`, `D30`, `D31`.
- **Regression / Verification Scenarios:** Cross-harness checkpoint handoff; sealed original payload preservation with JSON metadata wrapper; Markdown report referencing canonical JSON without competing authority; missing/inaccessible reference reporting; lossy vs meaning-preserving migration; protected evaluation reference access enforcement.
- **Unresolved Limitations / Deferrals:** Concrete JSON schemas, field names, converters, adapters, and conformance fixtures explicitly deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-16` — `D29`: Finite Acceptance Status State Model, Authorized Reliance & Unknown Resolution
- **Classification:** `Design Semantics`
- **Authority:** `D29` (`#29`, comment `8159685423`, `Q1`–`Q12`); clarifies `D02`, `D03`, `D06`; applies `D19`, `D20`, `D25`, `D26`, `D28`
- **Linked Findings & History:** `DN-14` → `CF19` (`C01-F004`; Medium, unanimous)
- **B1 Locator → B2 Locator:** `MOD-03/04/05/06`, `EPI`, `VAL` cross-refs → Updated `MOD-03/04/05/06` + new **`MOD-07`** (`§1`) + new **`MOD-I1`–`MOD-I6`** (`§1.1`)
- **Semantic Scope & Rationale:** Six logical `Acceptance Status` values (`Proposed`, `Accepted`, `Rejected`, `Superseded`, `Unestablished`, `Not applicable`, `Q1`); separate `Challenge Status`, evidential support, modality, priority, and finding disposition/resolution (`Q2`); `Accepted Assumption` = scoped `Authorized Reliance`, not truth or Risk Acceptance (`Q3`); `Unknown` has `Acceptance Status = Not applicable` and separate 3-state `Unknown Resolution Status` (`Open`, `Resolved`, `Retired`, `Q4`, `Q8`); explicit authority-governed `Acceptance Transitions` and `Acceptance Provenance` (`Q5`–`Q6`); challenge/refutation vs `Acceptance Applicability` (`Q7`); logical `Acceptance Record` (`Q9`); condition-based validation treatment under `D20`/`D25` (`Q10`); dependency-aware `Acceptance Applicability Assessment` across snapshots under `D19` (`Q11`); six conceptual `Acceptance Integrity` invariants (`MOD-I1`–`MOD-I6`) + conformance test obligations (`Q12`).
- **Dependencies / Cluster:** Cluster 5 + cross-links to `D19`, `D20`, `D25`, `D26`, `D28`.
- **Regression / Verification Scenarios:** Accepted but refuted assumption; `Unknown` prevented from silent promotion; `Unestablished` provenance reconciled vs fabricated acceptance; editorial equivalence preserving approval vs material edit requiring renewed authorization; `Retired` Unknown distinct from `Resolved`.
- **Unresolved Limitations / Deferrals:** Logical state space only; concrete JSON enum serialization deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-17` — `D30`: Ownership-Neutral External Dependency Scope (Partial Supersession of `D04`)
- **Classification:** `Design Semantics` (**Explicit partial supersession of `D04` third-party limitation only**)
- **Authority:** `D30` (`#30`, comment `8159800246`, `Q1`–`Q12`); partially supersedes `D04` (`Invalid External Dependency` third-party wording only), clarifies `D03`, coordinates with `D12`, `D19`, `D20`, `D25`, `D28`
- **Linked Findings & History:** `DN-15b` → `CF33` (`C03-F009`; Low, `C01` Overconstraint qualification preserved)
- **B1 Locator → B2 Locator:** `TAX-02` (`Invalid external dependency` row), `TAX-01/03/04/05`, `§8` negative controls → Updated `TAX-02` (exact `D30 Q9` row wording), `TAX-05` + new **`TAX-06`** (`§3`) + new **`TAX-I1`–`TAX-I4`** (`§3.1`)
- **Semantic Scope & Rationale:** Broaden `Invalid External Dependency` from third-party only to all external dependencies (first-party and third-party, direct and materially relevant transitive reliance) relative to semantic `Dependency Boundary` (`Q1`–`Q5`); require condition-specific evidence/reasoning establishing mismatch (`Q4`, `Q6`); preserve non-exclusive overlap with `False Assumption`/`Grounding Gap`/`Unsupported Inference`/`Contradiction` (`Q7`) and legitimate conditional reliance (`Q8`); apply exact `D30 Q9` `TAX-02` successor row (`A relied-upon external capability, behavior or constraint does not apply as assumed under applicable conditions.`); logical `Dependency Assessment Record` (`Q10`), `D20`/`D25` gate integration & `D19` revalidation without continuous monitoring (`Q11`), four `Dependency Scope Integrity` invariants (`TAX-I1`–`TAX-I4`) + 6 positive/negative evaluation controls (`Q12`).
- **Dependencies / Cluster:** Cluster 4 + `D19`/`D20`/`D25`/`D28`; explicit note that ONLY `D04`'s third-party limitation is superseded (5-family/17-class taxonomy preserved).
- **Regression / Verification Scenarios:** Unsupported first-party shared-service capability; unsupported third-party guarantee; material transitive mismatch; merely unverified capability (not invalid); legitimate conditional reliance; unavailability outside stated conditions.
- **Unresolved Limitations / Deferrals:** No standalone per-dependency registry or continuous automated monitoring required; historical taxonomy versions preserved.
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-18` — `D31`: Pre-Adjudication Decision Escalation & Request–Referral Boundary
- **Classification:** `Design Semantics` (confirming `D11 Q7` / `INT-04` timing while defining pre-adjudication `PRO-08` routing & reconciliation)
- **Authority:** `D31` (`#31`, comment `8159938452`, `Q1`–`Q12`); confirms `D11 Q7`, clarifies `D07`, `D08`; applies `D15`, `D16`, `D19`, `D22`, `D29`
- **Linked Findings & History:** `DN-16` → `CF28` Part 2 (`C01-F010`, `C03-F008`; Low, Medium dissent from `C01`/`C04` preserved; Part 1 tracked in `CR-30`)
- **B1 Locator → B2 Locator:** `PRO-03/06/07/08/09`, `ADJ-02`, `INT-02/04/06/07/09/10/11` → Updated `PRO-06/08/09`, `ADJ-02`, `INT-04/07/09/10/11` + new **`PRO-10`** (`§6`) + new **`PRO-I8`** (`Escalation & Continuity Integrity`, `§6.1`)
- **Semantic Scope & Rationale:** Retain strict post-adjudication `Decision Referral` timing (`D11 Q7`/`INT-04`); route pre-adjudication intake/mid-review human questions via `PRO-08` `Decision Requests` through controlled channels preserving critic isolation and disclosure boundaries (`Q1`–`Q3`, `Q5`); define `Referral Eligibility` including documented infeasible cross-examination limitations (`Q4`); preserve authority/evidence separation on responses (`Q6`); localized pauses with `Review Checkpoint` & pending `Collective Sealing Barrier` protection (`Q7`); `Review Resumption Assessment` (same-attempt vs new shared baseline vs exposure reassessment vs new attempt ID, `Q8`); `Request–Referral Correspondence` (`Q9`, aligned with `CR-30` / `CF28` Part 1); `Decision Request Reconciliation` during adjudication without duplicate tickets (`Q10`); retain 6-operation `INT-09` contract without adding a 7th operation (`Q11`); six conceptual `Escalation Integrity` properties (`PRO-I8`) + conformance tests (`Q12`).
- **Dependencies / Cluster:** Cluster 5 + links to `D15`, `D19`, `D22`, `D28`, `D29`, and `CF28` Part 1 (`CR-30`).
- **Regression / Verification Scenarios:** Controlled intake request without premature shared ticket; prohibited pre-adjudication Wayfinder ticket; indirect peer exposure via human response triggering reassessment; material baseline change triggering new baseline; answered request reconciled without duplicate ticket; eligible post-adjudication referral after documented infeasible XE.
- **Unresolved Limitations / Deferrals:** Concrete escalation channels/APIs/schemas deferred (`§13.1`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

---

## 3. Part B — Direct Fidelity & Editorial Revision Proposals (`REVISION-PROPOSALS.md` §1, 21/21)

Every proposal is reconciled against `D02`–`D13` AND `D14`–`D31`. Note per `PLAN.md` §2.3: fidelity repairs may be material for assurance and are **not** automatically assumed editorially immaterial; independent non-author assessment is required under `D19 Q9`.

| CR ID | CF (Origs) | Hist. Sev / Dissent | Class | Authority | B1 Locator → B2 Locator | Exact Change & Reconciliation vs `D14`–`D31` | Regression / Check Target | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **`CR-19`** | `CF01` sub-claim 3 (`C05-F001`, `C03-F004`, `C01-F002`) | Part of High | `Fidelity Repair` | `D08 §1`, confirmed `D16 Q4` | `SPECIFICATION.md` `ADJ-01` (L290) → `ADJ-01` | Replace `"distinct from its author"` with `"distinct from the Finding Originator (originating critic of the contested finding)"`, explicitly separating `Finding Originator` conflicts from `Specification Author` conflicts (`D16 Q4`). `GLOSSARY.md` (`Adjudicator`, `Self-Review`) already updated in live D31 glossary — verified synced. | `ADJ-01`, `ADJ-11`, `PRO-02`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-20`** | `CF13` (`C01-F012`, `C04-F006`, `C05-F005`) | Medium (unanimous) | `Fidelity Repair` *(material modality restoration)* | `D12 Q17`, `D26 Q10` | `POR-12` (L582–586) → `POR-12` | Restore mandatory phrasing from `D12 Q17`: `"Evidence should cover:"` → `"MUST provide evidence-bounded checks against documented harness versions before claiming first-class native compatibility, covering all four categories:"`. | `POR-12`, `POR-I8`, `D26` modality migration | Author-claimed planned |
| **`CR-21`** | `CF15` (`C03-F006` Part b) | Medium (unanimous) | `Fidelity Repair` *(material isolation guard)* | `D05`, `D07`, `D12`; harmonized with `D15`, `D17`, `D28` | `POR-06` (L549), `POR-08` (L553), `PRO-09` (L270) → `POR-06`, `POR-08`, `PRO-09` | Add `Review Checkpoints` to `POR-06`'s leakage channel list; add Phase-3 coordinator-only custody / split-input rule in `PRO-09` & `POR-08` prohibiting disclosure of peer-restricted `sealed records, findings/evidence` inside checkpoints to isolated Phase-3 critics prior to the `Collective Sealing Barrier` (`D15`). | `PRO-I2`, `POR-I5`, `POR-I7`, `IND-09`, `IND-10` | Author-claimed planned |
| **`CR-22`** | `CF17` (`C02-F004`) | Medium (unanimous) | `Fidelity Repair` *(material vacuity guard)* | `D10`, `D13`; harmonized with `D20`, `D23`, `D25` | `VAL-02` (L398–406), `VAL-04` (L410), `VAL-I2` (L445), `VAL-I5` (L448) → `VAL-02`, `VAL-04`, `VAL-I2`, `VAL-I5` | Require non-empty set of applicable mandatory conditions (`>= 1`) for `Pass` in `VAL-02` & `VAL-I2` (preventing vacuous `Pass` when applicable set is empty); prohibit `Not Applicable` exclusion of universally foundational non-waivable `Assurance Integrity Conditions` in `VAL-04` & `VAL-I5`. | `VAL-02/04`, `VAL-I2/I5`, `VAL-14`, `FRM-12` | Author-claimed planned |
| **`CR-23`** | `CF18` (`C01-F007`) | Medium (unanimous) | `Fidelity Repair` *(terminological disambiguation)* | `D06`, `D08`, `D09`, `D10`; harmonized with `D20`, `D25`, `D29` | `FND-03/07`, `ADJ-08/10` (L314/318), `EVA-06`, `VAL-02/05/06` → same sections + `VAL-14` | Disambiguate `"unresolved"` across its 4 distinct meanings: (1) gate/condition state **`Unresolved`** (insufficient evidence absent established violation), (2) finding resolution **`unaddressed`** (not yet verified corrected/resolved), (3) hypothesis/premise **`unestablished`** (not yet established or refuted), (4) evaluation metric **`unadjudicated` / `unresolved` claim** (distinct from valid/invalid). Fix `ADJ-10` L318 direct clash (`"even when unaddressed (including deferred, risk-accepted, pending investigation, or awaiting decision)"`). | Full scan of `unresolved` in `SPECIFICATION.md` & `GLOSSARY.md` | Author-claimed planned |
| **`CR-24`** | `CF20` (`C03-F007`, `C04-F007`) | Medium (`low–med` dissent preserved) | `Fidelity Repair` | `D04`, `D06`, `D09`, `D12`; harmonized with `D28`, `D30` | `FND-02`, `EVA-06`, `POR-07/08/11/13`, `GLOSSARY.md` (`Release Manifest`) → same locations | Add versioned `Defect Taxonomy` and canonical `GLOSSARY.md` vocabulary versions to `POR-11` `Release Manifest` (and `GLOSSARY.md` `Release Manifest`), `POR-07/08`, and `FND-02`; add taxonomy extension governance to `POR-13`; clarify `EVA-06` `Defect-Class Coverage` accounting for `provisional`/`unclassified` valid defects. | `TAX-02`, `POR-I3`, `POR-11`, `EVA-06`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-25`** | `CF21` (`C04-F004`) | Medium (unanimous) | `Fidelity Repair` | `D09`, `D12 Q19`, `D13 Q19`; harmonized with `D26`–`D31` | `EVA-08` (L369), `GLOSSARY.md` (`Conformance Assessment`) → same locations | Expand `Conformance Assessment` scope from `"independence contract and protocol/adjudication invariants"` to all applicable CounterSpec invariants exercised in the run (including `PRO-I1`–`I8`, `ADJ-I1`–`I7`, `POR-I1`–`I9`, `FRM-I1`–`I8`, and applicable `MOD-I*`/`TAX-I*`/`VAL-I*`/`INT-I*`). Sync `GLOSSARY.md` (`Conformance Assessment`). | `EVA-08`, `POR-12`, `FRM-12`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-26`** | `CF22` (`C02-F006`) | Medium (unanimous) | `Fidelity Repair` *(state-machine consistency)* | `D07`, `D13`; harmonized with `D31` | `PRO-09` (L270), `GLOSSARY.md` (`Review Completion`, `Stopping Reason`) → same locations | Partition the five `PRO-09` stopping reasons into three disjoint terminal/suspension states: **Completed** (`planned examination accounted for`; `no further justified authorized investigation`), **Paused / Awaiting Input** (`awaiting human decision`), and **Stopped Incomplete** (`resource budget exhausted`; `external limitation`). Resolve `GLOSSARY.md` `Review Completion` self-contradiction so only Completed reasons satisfy `Review Completion`. | `PRO-09`, `PRO-10`, `PRO-I6`, `FRM-12`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-27`** | `CF24` Part 1 (`C04-F002`) | Medium (`low` for P1 alone; `C04` high-priority dissent preserved) | `Fidelity Repair` + `Evidence-Dependent Clarification` (`INV-01`) | `D03`, `D11`, `D12`; verified in `INV-01` | `§10` intro (L455), `POR-02` (L531) → `§10` intro, `POR-02`, Appendix A | Pin Wayfinder skill to immutable commit `61703f8f71d668e40369940cc95e0d758d02e67b` (`2026-12-17`); pin Agent Skills standard to `https://agentskills.io/specification` and authoritative repository source `agentskills/agentskills` `docs/specification.mdx` commit `217be548739f21d6008915c29aefe320ea1a90af` (`2026-08-04`, live page verified `2026-12-28`); record `2026-12-28` observation date for D12 Codex/Claude Code references. *(Part 2 tracked in `CR-40`.)* | `EPI-03`, `§10`, `POR-02`, `INVESTIGATIONS.md` | Author-claimed planned |
| **`CR-28`** | `CF26` (`C02-F007`) | Medium (`low–med` & class dissent preserved) | `Fidelity Repair` *(logical soundness symmetry)* | `D13` | `FRM-06/07` (L643–645), `FRM-I5` (L667), `GLOSSARY.md` → same locations + new `Witness Applicability Assessment` glossary entry | Add symmetric **`Witness Applicability Assessment`** for existential reachability, satisfiability, and non-vacuity witnesses under overapproximations (`FRM-06`, `FRM-07`, `FRM-I5`), ensuring spurious abstract witnesses cannot establish spec reachability or non-vacuity. Add `Witness Applicability Assessment` to `GLOSSARY.md` alongside `Counterexample Applicability Assessment`. | `FRM-05/06/07`, `FRM-I2/I4/I5`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-29`** | `CF27` (`C01-F006`) | Low (contested `Med`/`Low–Med` dissent preserved) | `Fidelity Repair` | `D06`, `D07`, `D08`; harmonized with `D16 Q5`, `D28` | `PRO-03` Phase 6 (L247), `PRO-07` (L266), `ADJ-04` (L305) → same locations | Distinguish Phase 6 provisional structural grouping/deduplication candidates from `ADJ-04`'s adjudicated `Consolidate` disposition; explicitly note that `Consolidated Finding` identifier syntax is a concrete schema choice deferred to `§13.1`. | `PRO-I3`, `ADJ-I3`, `FND-01/06`, `ADJ-11` | Author-claimed planned |
| **`CR-30`** | `CF28` Part 1 (`C01-F010`, `C03-F008`) | Low (`Med` dissent preserved) | `Fidelity Repair` | `D07`, `D08`, `D11`; harmonized with `D31 Q9` | `PRO-08` (L268), `INT-04` (L463), `GLOSSARY.md` (`Decision Request`, `Decision Referral`) → same locations + `PRO-10` | Explicitly cross-reference `Decision Request` (`PRO-08`) ↔ `Decision Referral` (`INT-04`) shared logical core and distinguishing workflow fields (`Request–Referral Correspondence`, `D31 Q9`): adjudication references optional for Requests and required for Referrals; external workflow refs when established. Sync `GLOSSARY.md` cross-references. *(Part 2 settled by `D31` / `CR-18`.)* | `PRO-08/10`, `INT-04`, `GLOSSARY.md` | Author-claimed planned |
| **`CR-31`** | `CF29` (`C05-F006`) | Low (`Med` dissent preserved) | `Fidelity Repair` | `D11 Q18` | `INT-12` (L508) → `INT-12` | Restore general conditional Map-Completion rule and empty-map prohibition from `D11 Q18`: *"Neither closing a ticket nor an empty map establishes a passing gate. When a map's destination explicitly requires a validated specification, as `[MAP]` does, both planning completion and applicable validation success are required to reach it."* | `INT-12`, `INT-I6`, `VAL-02` | Author-claimed planned |
| **`CR-32`** | `CF30` (`C01-F016`, `C05-F007`) | Low (unanimous) | `Fidelity Repair` | `D06`, `D08` | `ADJ-08` (L314) → `ADJ-08` | One-word fidelity repair: `"established not-applicable disposition"` → `"established not-applicable resolution"` (restoring `FND-07`/`ADJ-I2` distinction). | `FND-07`, `ADJ-08`, `ADJ-I2` | Author-claimed planned |
| **`CR-33`** | `CF31` (`C01-F017` Part a, `C04-F009`) | Low (unanimous) | `Fidelity Repair` | `D10` | `§13` heading (L672) → `§13` heading | Rename `"## 13. Remaining work, unknowns and validation handoff"` → `"## 13. Remaining work, unknowns and review handoff"` to eliminate collision with post-gate `Validation Handoff` (`VAL-12`). | `§0.3` row 13, `§13`, `§13.2`, `VAL-12` | Author-claimed planned |
| **`CR-34`** | `CF32` (`C04-F008`, `C01-F017` Part b) | Low (`C05` materiality dissent on `§0`/`§0.1` preserved) | `Proposed Editorial Equivalence` *(source attribution cleanup)* | `D08`, `D10`, `D11`, `D13` (+ `D14`–`D31`) | `§0` (L10), `§0.1` (L14), `§0.3` row 13 (L45), `MOD-06` (L73) → same locations | Restore missing `[D11]` in `§0.3` row 13 & `§0.1`, `[D10]` (plus `[D19]`, `[D28]`, `[D29]`) in `MOD-06`, and `[D08]`/`[D10]`/`[D13]` in `§0` intro, aligned with Appendix A (`D02`–`D31`). | Crosswalk consistency check vs Appendix A | Author-claimed planned |
| **`CR-35`** | `CF34` (`C05-F008`) | Low (unanimous) | `Fidelity Repair` | `D08 §2`; harmonized with `D23` | `ADJ-07` (L312) → `ADJ-07` | Restore `D08 §2` phrasing: replace `"admission to the gate depends on policy"` with `"which risks qualify for validation belongs to the validation gate and applicable policy"` (eliminating tension with `ADJ-10`/`ADJ-I7`/`VAL-03`). | `ADJ-07/10`, `ADJ-I7`, `VAL-03/05/15` | Author-claimed planned |
| **`CR-36`** | `CF35` (`C05-F009`) | Low (unanimous) | `Fidelity Repair` | `D11 Q19.8` | `INT-I8` (L523) → `INT-I8` | Restore omitted `D11 Q19.8` clause: `"Disclose synchronization conflicts, failures, stale references and missing evidence; do not conceal them or silently claim synchronization or assurance."` | `INT-I8` vs `D11 Q19.8` | Author-claimed planned |
| **`CR-37`** | `CF36` (`C01-F013`) | Low (unanimous) | `Fidelity Repair` | `D02` | `MOD-02` (L54) → `MOD-02` | Restore `D02` wording: `"supply evidence or cross-boundary findings"` → `"supply evidence or reveal cross-boundary defects"` (matching `GLOSSARY.md` `Review Context`). | `MOD-02`, `GLOSSARY.md` (`Review Context`, `Finding`) | Author-claimed planned |
| **`CR-38`** | `CF37` (`C01-F014`) | Low (unanimous) | `Proposed Editorial Equivalence` *(syntactic clarity)* | `D02` | `MOD-03` (L56) → `MOD-03` | Split merged sentence back into `D02`'s two sentences so `"until resolved"` attaches solely to competing interpretations, never to preserving original `Source Statements`. | `MOD-03` vs `D02` | Author-claimed planned |
| **`CR-39`** | `CF38` (`C01-F015`) | Low (unanimous) | `Fidelity Repair` | `D06 §3` | `FND-06` (L217) → `FND-06` | Restore `"such as"` before `duplicate-of, root-cause-of, depends-on, conflicts-with, related-to, supersedes and recurs-from` (matching `D06 §3` & `GLOSSARY.md` `Finding Relationship`). | `FND-06`, `GLOSSARY.md` (`Finding Relationship`) | Author-claimed planned |

---

## 4. Part C — Bounded Investigation Outcomes & Structural Consolidation (`CR-40`–`CR-42`)

### `CR-40` — `INV-01` Outcome (`CF24` Part 2): Standalone Skill Root vs Monorepo Layout Clarification
- **Classification:** `Evidence-Dependent Clarification` (strictly within `D12 Q2/Q14/Q15`) + `Deferred` (concrete packaging mechanics in `§13.1`)
- **Authority & Evidence:** `D12 Q2/Q14/Q15` + `INV-01` (`agentskills/agentskills` `docs/specification.mdx` commit `217be548...`, live `agentskills.io/specification` verified `2026-12-28`)
- **Linked Findings & History:** `CF24` Part 2 (`C04-F002`; Medium; provisional `Invalid external dependency` subclaim now qualified by primary source)
- **B1 Locator → B2 Locator:** `POR-02` (L531), `POR-09` (L555–576), `POR-10` (L578), `§13.1` → same locations
- **Exact Scope:** Distinguish the illustrative canonical monorepo source layout (`POR-09`) from portable standalone distributed/installed skill directories (`POR-02`/`POR-10`), which MUST use skill-root-relative paths to supporting resources inside the skill root and MUST NOT assume unbundled parent-traversal access to sibling repository directories outside the skill root; generalize `POR-09`'s anti-drift rule so both adapter-specific renderings and any packaged skill-local copies of canonical core resources are references where supported or reproducibly derived from canonical core sources rather than independently maintained alternatives. Explicitly do **not** require a build tool or select among vendoring, release-time bundling utility, or co-installation; record concrete standalone-skill packaging mechanics as deferred implementation design in `§13.1`.
- **Dependencies / Cluster:** Cluster 4 (`CF13+CF14+CF15+CF20+CF21+CF24`).
- **Status:** Author-claimed remediation planned (`R3` → awaiting independent verification).

### `CR-41` — `INV-02` Outcome (`CF06` External Evidence #7): Optional Harness Documentation Provenance Note
- **Classification:** `Evidence-Dependent Clarification` (optional, non-blocking — zero change to `D17` core semantics)
- **Authority & Evidence:** `INV-02` (`learn.chatgpt.com/docs/agent-configuration/subagents.md`, `code.claude.com/docs/en/sub-agents.md`, `worktrees.md`, accessed `2026-12-28`)
- **Linked Findings & History:** `CF06` external Evidence #7 (`C04-F001`; High internal claim resolved via `CR-04`/`D17`; external sub-premise corroborated with versioned qualifiers)
- **B1 Locator → B2 Locator:** `POR-02` / `POR-06` (reference observation date only; no mutable product-specific behavior hard-coded into Portable Core)
- **Exact Scope:** Record `2026-12-28` observation date on D12 native harness documentation references in `POR-02` and preserve `INV-02` findings in `INVESTIGATIONS.md`; explicitly state that documented harness features do not establish actual run isolation, availability, or adapter conformance (`POR-06`, `POR-12`, `IND-10`).
- **Status:** Recorded in R1 (`INVESTIGATIONS.md`); reference date applied in R3.

### `CR-42` — B2 Candidate Header, Reading Map, Appendix A (`D02`–`D31`), `§13` & Glossary Synchronization
- **Classification:** `Design Semantics` + `Fidelity Repair` + `Proposed Editorial Equivalence` (structural consolidation)
- **Authority:** `CS-REV-001-B2-PLAN-v1` §4 R3, `D02`–`D31`, `MAP`
- **B1 Locator → B2 Locator:** Header (L1–10), `§0.3` (L28–47), `§13` (L672–695), Appendix A (L697–728), `GLOSSARY.md`
- **Exact Scope:**
  1. Update `SPECIFICATION.md` header: candidate `CS-REV-001-B2` successor to `CS-REV-001-B1` (`0b403909...`), status **`Consolidated design candidate (B2); not yet validated`**, validation result **`Not evaluated`**, planning authority `[MAP]` + all thirty owner-approved resolution comments `[D02]`–`[D31]`, pinned `[GLOSSARY]` referencing the pre-committed final B2 glossary commit (avoiding self-reference) with recalculated exact concept count (`404` after adding `Witness Applicability Assessment` for `CF26`).
  2. Update `§0.3` reading map to list all thirty decisions `[D02]`–`[D31]` per section accurately (and update logical flow for compositional revalidation / pre-adjudication escalation).
  3. Update `§13` heading (`review handoff` per `CF31`), `§13.1` deferrals table (clarifying `D28` logical contracts vs concrete schemas, `D27` held-out storage/corpora, `INV-01` concrete skill-packaging mechanics, `D20`–`D31` conformance test suites, and Run 001 / B1 → B2 status), and `§13.2` review handoff (successor revalidation framing under `D18`/`D19`, not claiming validation).
  4. Expand Appendix A to index all thirty owner-approved resolution comments `[D02]`–`[D31]` with exact canonical GitHub comment URLs, noting explicit partial supersession (`D30` supersedes only `D04`'s third-party limitation) and exact `D11 Q7` confirmation (`D31`).
  5. Apply ONLY the `4` targeted glossary updates required by the 21 fidelity proposals (`Conformance Assessment` for `CF21`, `Review Completion` & `Stopping Reason` for `CF22`, `Release Manifest` for `CF20`, `Decision Request`/`Decision Referral` cross-reference for `CF28` Part 1, plus adding `Witness Applicability Assessment` for `CF26`), committed BEFORE the B2 `SPECIFICATION.md` commit so `[GLOSSARY]` pins an earlier immutable commit with identical final glossary blob!
- **Status:** Planned for R3 (two-step commit sequence: glossary commit → B2 candidate commit).

---

## 5. Modality Migration Record (`D26 Q10` / `CF11`)

Per `D26 Q10`, this table records our systematic modality audit of B1's `114` requirement groups and `52` named invariants against `D02`–`D13` and `D14`–`D31`:

| Category (`D26 Q10`) | Scope & Specific Provisions | Action Taken in B2 | Verification Requirement (`D26 Q11`) |
| --- | --- | --- | --- |
| **(i) Preserved unambiguous normative prose & `Required property` invariant tables** | `95/96` unmarked B1 requirement groups (all except `POR-12` below) and all `52/52` existing invariant rows + `18` new invariant rows | **Retained prose-compatible drafting without mechanical uppercase `MUST` conversion.** Clarified in `§0.2` (`Normative Drafting Convention`) that unambiguous normative imperatives and `Required property` invariant tables carry mandatory normative force; descriptive lowercase uses of `"may"` remain descriptive. | Independent non-author verification that `§0.2` + retained prose preserve `D02`–`D31` normative force. |
| **(ii) Established fidelity divergence from authorized decision** | `POR-12` (`CF13` / `CR-20`): B1 weakened `D12 Q17`'s `"Require evidence-bounded checks ... with the following categories"` to `"Evidence should cover:"`. Also `INT-I8` (`CF35` / `CR-36`), `INT-12` (`CF29` / `CR-31`), `ADJ-07` (`CF34` / `CR-35`). | **Restored authorized mandatory modality and exact decision obligations.** | Independent non-author `ADJ-08` correction verification against `D12 Q17`, `D11 Q18/Q19.8`, `D08 §2`. |
| **(ii-b) Explicit modal keywords added in newly authored `D14`–`D31` clauses** | New `MOD-07`, `TAX-06`, `IND-08`–`10`, `PRO-10`, `ADJ-11`–`14`, `EVA-13`, `VAL-13`–`16`, `POR-14` | Drafted with explicit `MUST`/`MUST NOT`/`SHOULD`/`MAY` where disambiguation is helpful while preserving `Applicability Qualifiers` (`where applicable`, `where feasible`, `when material`) separately from modality. | Independent non-author delta review (`D19 Q5`) checking zero silent strengthening or weakening vs `D14`–`D31`. |
| **(iii) Genuinely unresolved normative modality intent** | **None (`0`)** identified across `D02`–`D31` | None required. Any newly discovered modality conflict during independent B2 review escalates via `D26 Q7` / `D31`. | N/A |

---

## 6. Complete 38/38 Consolidated Findings & 53/53 Original Findings Traceability Matrix

Historical severities (`8` High, `18` Medium, `12` Low), evidential states (`38` Substantiated), splits, and dissents from `ADJUDICATION-REGISTER.md` are preserved unmodified. Every B2 remediation claim remains **`author-claimed / awaiting independent verification`**.

| CF | Hist. Sev (Dissent) | Orig. Finding(s) (53 total) | DN / Inv | Governing Authority | Change ID(s) | B2 Target Unit(s) |
| --- | --- | --- | --- | --- | --- | --- |
| `CF01` | High *(split sub-3)* | `C05-F001`, `C03-F004`, `C01-F002` | `DN-01` + Fidelity | `D16` (sub 1–2); `D08 §1` (sub 3) | `CR-03`, `CR-19` | `PRO-02/03`, `ADJ-01/03/04/10/11`, `VAL-03/07/09`, `VAL-I12` |
| `CF02` | High *(class dissent)* | `C02-F001`, `C03-F002` | `DN-02` | `D19` | `CR-06` | `MOD-06`, `IND-02/05`, `ADJ-06/08/09/14`, `ADJ-I4`, `VAL-07/09/10/12`, `INT-07` |
| `CF03` | High | `C02-F002` | `DN-03` | `D20` | `CR-07` | `EPI-04/07`, `TAX-02/03`, `FND-01/03`, `VAL-02/05/06`, `VAL-I3/I9`, `FRM-10` |
| `CF04` | High *(narrowed)* | `C03-F001` | `DN-04` | `D22` | `CR-09` | `EPI-04`, `FND-03/05`, `ADJ-03/10/13`, `ADJ-I3`, `VAL-03/09` |
| `CF05` | High | `C05-F002` | `DN-05` | `D21` | `CR-08` | `FND-04/07`, `ADJ-02/10/12`, `VAL-05` |
| `CF06` | High *(`med–high`)* | `C04-F001` | `DN-06` + `INV-02` | `D17` (internal) + `INV-02` (ext. #7) | `CR-04`, `CR-41` | `IND-02/06/10`, `POR-04/06/08/12`, `VAL-04/07/09` |
| `CF07` | Med *(High dissent)* | `C03-F003` (a) | `DN-07` | `D24` | `CR-11` | `PRO-04/06/07`, `VAL-07/09/13`, `VAL-I10` |
| `CF08` | High *(Med dissent)* | `C01-F003`, `C02-F009` | `DN-08` | `D14` | `CR-01` | `IND-02/05/08`, `PRO-02`, `ADJ-06`, `VAL-07` |
| `CF09` | High *(Med dissent)* | `C01-F008`, `C02-F003`, `C03-F003` (b) | `DN-09` | `D25` | `CR-12` | `VAL-02/05/06/08/09/14`, `VAL-I11` |
| `CF10` | Med *(High dissent)* | `C04-F003` | `DN-10` | `D27` | `CR-14` | `EVA-02/03/09/12/13`, `EVA-I7`, `POR-09/13` |
| `CF11` | Med *(High/class)* | `C01-F001`, `C05-F004` | `DN-11` | `D26` | `CR-13` | `§0.2`, `MOD-I7`, Modality Migration Record |
| `CF12` | Med *(High/Low-Med)* | `C05-F003`, `C01-F009` | `DN-12a` | `D23` | `CR-10` | `VAL-03/04/05/12/15`, `VAL-I5` |
| `CF13` | Med | `C01-F012`, `C04-F006`, `C05-F005` | Fidelity | `D12 Q17` | `CR-20` | `POR-12` |
| `CF14` | Med | `C01-F005`, `C03-F006` (a), `C04-F005` | `DN-13` | `D28` | `CR-15` | `POR-03/08/11/12/14`, `POR-I9`, `MOD-05/06`, `FRM-08`, `§13.1` |
| `CF15` | Med | `C03-F006` (b) | Fidelity | `D05`, `D07`, `D12` | `CR-21` | `POR-06/08`, `PRO-09` |
| `CF16` | Med | `C01-F011`, `C03-F005` | `DN-02` | `D19` | `CR-06` | `MOD-06`, `ADJ-14`, `VAL-10` |
| `CF17` | Med | `C02-F004` | Fidelity | `D10`, `D13` | `CR-22` | `VAL-02/04`, `VAL-I2/I5` |
| `CF18` | Med | `C01-F007` | Fidelity | `D06`, `D08`, `D09`, `D10` | `CR-23` | `FND-03/07`, `ADJ-08/10`, `EVA-06`, `VAL-02/05/06/14` |
| `CF19` | Med | `C01-F004` | `DN-14` | `D29` | `CR-16` | `MOD-03/04/05/06/07`, `MOD-I1`–`I6` |
| `CF20` | Med *(`low–med`)* | `C03-F007`, `C04-F007` | Fidelity | `D04`, `D06`, `D09`, `D12` | `CR-24` | `FND-02`, `EVA-06`, `POR-07/08/11/13`, `GLOSSARY.md` |
| `CF21` | Med | `C04-F004` | Fidelity | `D09`, `D12 Q19`, `D13 Q19` | `CR-25` | `EVA-08`, `GLOSSARY.md` (`Conformance Assessment`) |
| `CF22` | Med | `C02-F006` | Fidelity | `D07`, `D13` | `CR-26` | `PRO-09`, `GLOSSARY.md` (`Review Completion`, `Stopping Reason`) |
| `CF23` | Med | `C02-F008` | `DN-15a` | `D15` | `CR-02` | `IND-04/09`, `PRO-03/06/08`, `PRO-I2` |
| `CF24` | Med *(prio/ext)* | `C04-F002` | Fidelity + `INV-01` | `D03`, `D11`, `D12` + `INV-01` | `CR-27`, `CR-40` | `§10` intro, `POR-02/09/10`, `§13.1` |
| `CF25` | Med *(`low–med`)* | `C02-F005` | `DN-12b` | `D18` | `CR-05` | `VAL-01/05/10/11/16`, `VAL-I1` |
| `CF26` | Med *(`low–med`)* | `C02-F007` | Fidelity | `D13` | `CR-28` | `FRM-06/07`, `FRM-I5`, `GLOSSARY.md` (`Witness Applicability Assessment`) |
| `CF27` | Low *(Med dissent)* | `C01-F006` | Fidelity | `D06`, `D07`, `D08` | `CR-29` | `PRO-03` Ph.6, `PRO-07`, `ADJ-04` |
| `CF28` | Low *(Med dissent)* | `C01-F010`, `C03-F008` | Fidelity (P1) + `DN-16` (P2) | `D07`/`D08`/`D11` (P1); `D31` (P2) | `CR-30`, `CR-18` | `PRO-06/08/09/10`, `PRO-I8`, `ADJ-02`, `INT-04/07/09/10/11`, `GLOSSARY.md` |
| `CF29` | Low *(Med dissent)* | `C05-F006` | Fidelity | `D11 Q18` | `CR-31` | `INT-12` |
| `CF30` | Low | `C01-F016`, `C05-F007` | Fidelity | `D06`, `D08` | `CR-32` | `ADJ-08` |
| `CF31` | Low | `C01-F017` (a), `C04-F009` | Fidelity | `D10` | `CR-33` | `§13` heading |
| `CF32` | Low *(`C05` dissent)* | `C04-F008`, `C01-F017` (b) | Fidelity | `D08`, `D10`, `D11`, `D13` | `CR-34`, `CR-42` | `§0`, `§0.1`, `§0.3`, `MOD-06`, Appendix A |
| `CF33` | Low | `C03-F009` | `DN-15b` | `D30` *(supersedes `D04` 3p limit)* | `CR-17` | `TAX-02/05/06`, `TAX-I1`–`I4` |
| `CF34` | Low | `C05-F008` | Fidelity | `D08 §2` | `CR-35` | `ADJ-07` |
| `CF35` | Low | `C05-F009` | Fidelity | `D11 Q19.8` | `CR-36` | `INT-I8` |
| `CF36` | Low | `C01-F013` | Fidelity | `D02` | `CR-37` | `MOD-02` |
| `CF37` | Low | `C01-F014` | Fidelity | `D02` | `CR-38` | `MOD-03` |
| `CF38` | Low | `C01-F015` | Fidelity | `D06 §3` | `CR-39` | `FND-06` |

**Historical observations acknowledged (immutable in historical records):**
- `CS-ADJ-001-OBS-01`: `reviews/run-001/DECISION-NEEDS.md` §2 prose count typo (`"17"`/`"8"`/`"7"` vs actual `20`/`12`/`8`). Untouched in historical file; accurate count (`21` proposals in `REVISION-PROPOSALS.md` §1) tracked here.
- `CS-ADJ-001-OBS-02`: `reviews/run-001/cross-examination/` `135` distinct peer ID references vs `130` reported formal scrutinies. Untouched in historical files; preserved accurately.
