# CounterSpec B2 Revision — Independent Revalidation Inputs & Proposal-Only Policy Transition Scope (`R4`)

**Target Successor Snapshot:** `CS-REV-001-B2` (`SPECIFICATION.md` commit `2471eaaac411f104656e21d07ca716e5791a719a`, blob `eba0c957d7a0b4fc1aa5c96c0d0699c81c1810a8`; `GLOSSARY.md` pinned at `0e2d6bcb8536f9435c4f3acb82ed90ed459885d0`, blob `7be43fd5d47db03ef58fad35fe16ecbc8ccc60da`)  
**Predecessor Snapshot:** `CS-REV-001-B1` (`SPECIFICATION.md` commit `0b403909742a59febb2db633eb16c2673075a924`, blob `626f06f5e55df0507c09931c59cceee4e9d040f0`; `GLOSSARY.md` blob `bcd4dddaa1eb505381114db495534031a268697e`)  
**Historical Policy (immutable, B1-bound):** `VP-001 v1` ([../VALIDATION-POLICY.md](../VALIDATION-POLICY.md), blob `1e5f9c421f812dfa6ae9c3056f385352f7ca077e`)  
**Status:** **PROPOSAL-ONLY HANDOFF INPUTS.** Prepared by the Revision Author (`d8bfe44a-12bb-4c3e-8882-0102dc4195a8`) under `CS-REV-001-B2-PLAN-v1` §5. **Nothing in this document authorizes a successor review, authorizes a successor Validation Policy, certifies editorial immateriality, approves evidence reuse, verifies any defect correction, or evaluates the Validation Gate.**

---

## 1. Strict Input Partitioning for Fresh Isolated B2 Critics (`D15`, `D17`, `D19 Q6/Q8`)

To prevent peer/author contamination during fresh independent B2 examination, the separately authorized Revalidation Coordinator MUST enforce a hard partition between **clean initial examination inputs** and **post-seal / separated verification inputs**:

| Input Partition | Allowed Artifacts | Permitted Recipients & Timing |
| --- | --- | --- |
| **A. Clean Initial Examination Baseline** *(pre-seal isolated cohorts)* | - Frozen B2 `SPECIFICATION.md` (`2471eaaa...`, blob `eba0c957...`)<br>- Frozen B2 `GLOSSARY.md` (`0e2d6bcb...`, blob `7be43fd5...`)<br>- Clean decision source capture [SOURCE-MANIFEST.json](SOURCE-MANIFEST.json) (exact `D02`–`D31` owner decisions + Map `#1`; **strip or exclude Run 001/Adjudication finding conclusions if using a separate clean subset** — note `SOURCE-MANIFEST.json` contains `D14`–`D31` resolution text which inherently references `CF*`/`DN*` traceability links from GitHub; disclose that authoritative-source exposure explicitly per `D15 Q7`!)<br>- Newly authorized `CS-REV-002` Review Plan & successor Validation Policy (`VP-001 v2`, once approved by owner)<br>- Neutral specialist critic mandates | Fresh, eligible, non-author B2 critics (`IND-08`, `IND-10`) during Phase 3 Initial Examination **prior to Collective Sealing Barrier (`IND-09`)**. |
| **B. Contaminated / Verification Inputs** *(WITHHELD from isolated initial critics by default)* | - Author-authored [CHANGE-REGISTER.md](CHANGE-REGISTER.md), [CHANGE-IMPACT-ASSESSMENT.md](CHANGE-IMPACT-ASSESSMENT.md), [REVISION-PACKAGE.md](REVISION-PACKAGE.md), [INVESTIGATIONS.md](INVESTIGATIONS.md)<br>- Historical Run 001 `CONSOLIDATED-FINDINGS.md`, `originals/`, `cross-examination/`, `DECISION-NEEDS.md`, `REVIEW-PACKAGE.md`<br>- Historical Adjudication 001 `ADJUDICATION-REGISTER.md`, `CHALLENGE-RECORD.md`, `DECISION-REFERRALS.md`, `REVISION-PROPOSALS.md`, `ADJUDICATION-PACKAGE.md` | Released ONLY to eligible non-author **Revalidation Assessors** (for `ADJ-08` / `D19 Q7` Correction Verification) either **after** the isolated delta/full cohort's `Collective Sealing Barrier`, OR in a demonstrably isolated parallel verification track whose outputs are NEVER disclosed to initial critics (`D19 Q8`). Never count known-finding verification as independent discovery. |

*Important exposure disclosure (`D15 Q7`):* Because the authoritative `D14`–`D31` GitHub resolution comments themselves contain traceability links to `CF01`–`CF38` and `DN-01`–`DN-16`, any fresh B2 critic reading `D14`–`D31` as authoritative design context is exposed to those summary traceability references (NOT the detailed Run 001/Adjudication arguments or author Change Register). The successor Revalidation Plan MUST explicitly record this necessary authoritative-context exposure under `D15 Q7` and distinguish independent discovery of new B2 defects from verification of previously referenced B1 findings.

---

## 2. Re-Enumerated B2 Review Scope Inventory (`D19 Q10`, `D24 Q2/Q3`)

Do **NOT** assume B1's `114` requirement groups / `52` named invariants (`166` units). `CS-REV-001-B2` (`2471eaaa...`) contains **`130` requirement groups** and **`70` named invariants** = **`200` enumerated semantic units**, plus structural/cross-cutting obligations:

| Section | B1 Units | B2 Requirement Groups (`130`) | B2 Named Invariants (`70`) | B2 Total | Proposed Revalidation Posture *(Author Proposal)* |
| --- | --- | --- | --- | --- | --- |
| **Header & `§0`** | Structural | Header, `§0`, `§0.1`, `§0.2`, `§0.3` | — | Structural | **Fresh review required** (`D26` drafting convention + `CF32`) |
| **`§1 MOD`** | `6` | `MOD-01`–`MOD-07` (`7`) | `MOD-I1`–`MOD-I7` (`7`) | `14` | **Fresh review required** (`D19`, `D26`, `D28`, `D29`, `CF36/37`) |
| **`§2 EPI`** | `8` | `EPI-01`–`EPI-08` (`8`) | — | `8` | **Fresh review** (`EPI-04/07`); verify unchanged deps (`EPI-01/02/03/05/06/08`) |
| **`§3 TAX`** | `5` | `TAX-01`–`TAX-06` (`6`) | `TAX-I1`–`TAX-I4` (`4`) | `10` | **Fresh review required** (`D20`, `D30` partial supersession of `D04`) |
| **`§4 IND`** | `7` | `IND-01`–`IND-10` (`10`) | — | `10` | **Fresh review required** (`D14`, `D15`, `D17`, `D19`) |
| **`§5 FND`** | `8` | `FND-01`–`FND-08` (`8`) | — | `8` | **Fresh review required** (`D20`–`D22`, `D25`, `CF18/20/38`) |
| **`§6 PRO`** | `16` | `PRO-01`–`PRO-10` (`10`) | `PRO-I1`–`PRO-I8` (`8`) | `18` | **Fresh review required** (`D14`–`D16`, `D19`, `D24`, `D31`, `CF15/22/27/28`) |
| **`§7 ADJ`** | `17` | `ADJ-01`–`ADJ-14` (`14`) | `ADJ-I1`–`ADJ-I7` (`7`) | `21` | **Fresh review required** (`D14`, `D16`, `D19`, `D21`, `D22`, `D31`, `CF01[3]/18/27/30/34`) |
| **`§8 EVA`** | `18` | `EVA-01`–`EVA-13` (`13`) | `EVA-I1`–`EVA-I7` (`7`) | `20` | **Fresh review** (`EVA-02/03/06/08/09/12/13`, `EVA-I7`); candidate reuse check on `EVA-01/04/05/07/11` |
| **`§9 VAL`** | `20` | `VAL-01`–`VAL-16` (`16`) | `VAL-I1`–`VAL-I12` (`12`) | `28` | **Fresh review required** (`D16`–`D25`, `CF17/18`) |
| **`§10 INT`** | `20` | `INT-01`–`INT-12` (`12`) | `INT-I1`–`INT-I8` (`8`) | `20` | **Fresh review** (`§10` intro, `INT-04/07/09`–`12`, `INT-I8`); candidate reuse check on `INT-01`–`03/05/06/08` |
| **`§11 POR`** | `21` | `POR-01`–`POR-14` (`14`) | `POR-I1`–`POR-I9` (`9`) | `23` | **Fresh review required** (`D17`, `D27`, `D28`, `INV-01`, `CF13/15/20/24`) |
| **`§12 FRM`** | `20` | `FRM-01`–`FRM-12` (`12`) | `FRM-I1`–`FRM-I8` (`8`) | `20` | **Fresh review** (`FRM-05`–`08/10/12`, `FRM-I2/I4/I5`); candidate reuse check on `FRM-01`–`04/09/11` |
| **`§13` & `App. A`** | Structural | `§13`, `§13.1`, `§13.2`, Appendix A (`D02`–`D31`) | — | Structural | **Fresh verification required** (`D28`, `CF31/32`, `INV-01`) |
| **`GLOSSARY.md`** | `244` (B1) | `404` defined concepts (synced at `0e2d6bc`) | — | Terminology | **Verify consistency** of all `160` concepts added/updated since B1 |
| **Cross-Cutting** | `5` clusters | All `5` interacting clusters, global `§0.2` modality convention, missing-behavior checks, `17` defect classes across `5` families | — | Cross-cutting | **Mandatory fresh whole-spec cross-cutting scrutiny** |

### Author Recommendation: Full Fresh Review vs Narrow Compositional Reuse
Because **`12` of `14` sections** contain direct material `D14`–`D31` semantic changes AND `§0.2` (`D26`) applies globally to all `200` units, the Revision Author recommends that the owner consider authorizing a **full fresh independent non-author examination of `CS-REV-001-B2`** (with at least two—or five specialist—eligible non-author critics under positive `D17` isolation evidence), rather than relying heavily on B1 predecessor evidence reuse!
- If the owner prefers **Compositional Revalidation** (`D19`), candidate predecessor evidence reuse is limited strictly to narrowly unchanged units (`MOD-01`, `EPI-01/02/03/05/06/08`, `TAX-01/04`, `PRO-01/05`, `EVA-01/04/05/07/11`, `INT-01`–`03/05/06/08`, `POR-01/04/05`, `FRM-01`–`04/09/11`), subject to independent non-author `Evidence Reuse Assessment` (`D18 Q5`, `D19 Q3`) explicitly disclosing Run 001's known limitations: (1) all five B1 critics ran on the same model family/tier (`Gemini Neon High`, Antigravity CLI), and (2) raw Run 001 `transcript_full.jsonl` files were unavailable for replay at `CP3` and remain unavailable (so Run 001 isolation rests on the reported CP1 audit rather than re-playable transcripts).

---

## 3. Correction Verification Targets (`ADJ-08` / `D19 Q7`)

At least one eligible non-author **Revalidation Assessor** (distinct from Revision Author session `d8bfe44a-12bb-4c3e-8882-0102dc4195a8`) MUST substantively verify:
1. **All `38` B1 Consolidated Findings (`CF01`–`CF38`)** traced in [CHANGE-REGISTER.md](CHANGE-REGISTER.md) §6 (covering all `53` original findings, preserving historical severities `8` High / `18` Medium / `12` Low, splits `CF01`/`CF24`/`CF28`, and preserved dissent).
2. **All `18` follow-up decisions (`D14`–`D31`)** fidelity check: verify every `Q1`–`Q12` obligation is accurately represented in `SPECIFICATION.md` without omission, unauthorized invention, silent strengthening, or silent weakening.
3. **All `21` fidelity/editorial proposals (`CR-19`–`CR-39`)** plus `INV-01` (`CR-40`) & `INV-02` (`CR-41`): verify each edit against its originating `D02`–`D13` authority and `D14`–`D31` harmonization, including independent verification of any item proposed as `Proposed Editorial Equivalence` (`CR-34`, `CR-38`, and `§0.2` retained prose under `D26 Q11`).
4. **All `5` high-risk interacting clusters** from [CHANGE-IMPACT-ASSESSMENT.md](CHANGE-IMPACT-ASSESSMENT.md) §3:
   - Cluster 1: `CF01 + CF04 + CF05 + CF08` (`D14 + D16 + D21 + D22`)
   - Cluster 2: `CF02 + CF16 + CF23` (+ `CF06`/`CF25`) (`D15 + D17 + D18 + D19`)
   - Cluster 3: `CF03 + CF09 + CF12 + CF17 + CF18 + CF25` (+ `CF07`) (`D18 + D20 + D23 + D24 + D25` + `CF17/18`)
   - Cluster 4: `CF13 + CF14 + CF15 + CF20 + CF21 + CF24` (+ `CF10`/`CF33`) (`D27 + D28 + D30` + `INV-01`)
   - Cluster 5: `CF22 + CF26` (+ `CF11`/`CF19`/`CF28`) (`D26 + D29 + D31`)
5. **Non-author eligibility & independence verification (`D14`/`D16`/`D17`):** Independently establish `Authorship Assessment`, positive `Isolation Evidence Profile` (with actual invocation/workspace/access/disclosure evidence, not mere tool declarations or parallel execution), `Assessment Independence Record`, and fresh model/harness diversity where available.

---

## 4. Proposal-Only Successor Validation Policy (`VP-001 v2` Proposal) & Policy Transition Scope (`D18`)

**`VP-001 v1` (`1e5f9c42...`) is immutable, B1-bound, and MUST NOT be edited or silently reused for B2** because it encodes B1-specific unit counts (`114` requirement groups / `52` named invariants) and predates `D14`–`D31`. Prior to authorizing any B2 examination, the project owner (`grove`) must separately review and authorize a distinct versioned successor policy (proposed ID: **`VP-001 v2`**) and a **`Policy Transition Record`** under `D18` (`VAL-16`):

### 4.1 Proposed Policy Invariants (Zero Relaxation of Assurance Context)
- **Unchanged Assurance Context:** Intended use remains *"implementation planning and verification baseline for CounterSpec v0.1"* (whole-specification scope). Per `D18 Q3`, **ZERO relaxation** of pre-established risk, independence, coverage, or non-waivable floors is proposed:
  - `Critical` defects: **non-waivable blocker** (no exception).
  - `High` defects: **no High residual-risk acceptance exception** (preserving `VP-001 v1`'s conservative floor).
  - `Medium` / `Low` defects: verified correction or explicitly authorized policy-permitted Risk Acceptance / justified disposition per `VAL-05` & `VAL-14`.
  - Universal `Assurance Integrity Conditions` (`VAL-04`/`VAL-I4`/`VAL-I5`): non-waivable and ineligible for `Not Applicable`.

### 4.2 Proposed Condition Correspondence (`VP-001 v1` → Proposed `VP-001 v2`)

| `VP-001 v1` Condition | Proposed `VP-001 v2` Correspondence | Change Type (`D18 Q6`) | B2 Rationale |
| --- | --- | --- | --- |
| `VP-G01` (Baseline & traceability) | Bind exact B2 commit (`2471eaaa...`), B2 glossary (`0e2d6bcb...`), all `30` closed decisions (`D02`–`D31`), and B1 provenance (`0b403909...`) | **Modified (updated baseline & strengthened)** | Tracks B2 snapshot + 18 new decisions |
| `VP-G02` (Authoritative fidelity) | Verify fidelity against `D02`–`D31` (including `D30` explicit partial supersession of `D04` & `D31` confirmation of `D11 Q7`) and `INV-01` pinned external refs | **Modified (expanded authority)** | Covers all 30 decisions + pinned external refs |
| `VP-G03` (Independent review contract) | Require >= 2 eligible established non-author critics (`IND-08`), positive `IND-10` Isolation Evidence Profile (preferring verifiable workspace/transcript/tool audit), and `IND-09` cohort sealing prior to disclosure | **Strengthened (`D14`, `D15`, `D17`)** | Incorporates positive mode-specific isolation evidence |
| `VP-G04` (Coverage adequacy) | Require >= 1 evidenced `Substantive Examination` across the re-enumerated B2 `Review Scope Inventory` (`130` req groups + `70` named invariants = `200` units + structural/cross-cutting obligations + `5` families / `17` classes) and independent `Composite Coverage Record` reconciliation (`VAL-13`) | **Modified & Strengthened (`D19`, `D24`)** | Re-enumerated `200`-unit B2 inventory & `D24` floor |
| `VP-G05` (Protocol & invariant conformance) | Verify conformance with `PRO-I1`–`I8`, `IND-08`–`10`, `POR-I5`/`I9`, and `ADJ-11`–`14` | **Strengthened (`D15`–`D19`, `D31`)** | Covers newly authorized protocol & independence invariants |
| `VP-G06` (Adjudication & dissent integrity) | Require independent non-author adjudication/challenge (`ADJ-11`), consequential severity governance (`ADJ-12`), non-voting dispute resolution (`ADJ-13`), and first-class `Dissent Assessment` in `Validation Record` (`VAL-09`) | **Strengthened (`D16`, `D21`, `D22`)** | Closes Run 001 self-grading, severity & dissent gaps |
| `VP-G07` (Risk-sensitive blocking & matrix) | Apply `VAL-14` total ordered blocking matrix with `VAL-I9` Framing Invariance, `VAL-I2` non-vacuity (`>= 1` applicable condition), preserving `VP-001 v1`'s zero-exception floor for Critical & High defects | **Strengthened (`D20`, `D23`, `D25`, `CF17`)** | Deterministic condition-first blocking without relaxing High/Critical floor |
| `VP-G08` (Correction Verification & Revalidation) | Require substantive non-author `Correction Verification` (`ADJ-14`) of all `38` B1 CFs, non-author editorial-immateriality verification, and independent CIA/reuse assessment | **Introduced / Strengthened (`D19`)** | Explicit B1→B2 revalidation condition |
| `VP-G09` (Distinct non-author Validation Evaluator & handoff) | Require eligible non-author `Validation Evaluator` (`VAL-I12`, `Assessment Independence Record`) producing a distinct B2-bound `Validation Record` (`VAL-09`/`VAL-10`), keeping `Proceed Authorization` strictly separate (`VAL-15`) | **Strengthened (`D16`, `D19`, `D23`)** | Enforces non-author gate evaluation & handoff boundaries |

*Authorization reminder:* This `VP-001 v2` outline is strictly a **proposal for owner review**. No policy is authorized, and no B2 examination or Validation Gate evaluation may begin until the owner separately authorizes a successor Revalidation Plan and successor Validation Policy (`VP-001 v2` + `Policy Transition Record`).
