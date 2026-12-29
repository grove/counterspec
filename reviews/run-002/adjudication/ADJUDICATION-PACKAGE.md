# CounterSpec Adjudication 002 — Consolidated Adjudication Package (`A4`)

**Adjudication ID:** `CS-ADJ-002`  
**Package Phase:** `A4 — Audit, package and owner handoff`  
**Owner Handoff Checkpoint:** [`CS-ADJ-002-CP6`](CHECKPOINT-CP6-ADJUDICATION.md)  
**Subject / Review Baseline:** Frozen `CS-REV-001-B2` (`2471eaaac411f104656e21d07ca716e5791a719a`) / `CS-REV-002-B2`  
**Branch / Authorized Execution Base:** `review/run-002-b2` from `19d013d85a5c65a711aab4ed39315b4b195d5924`  
**Binding Plan & Authorization:** [`CS-ADJ-002-PLAN-v1`](PLAN.md) (`bafee10a...`, blob `84f7ff02...`) / [`CS-ADJ-002-AUTH-001`](AUTHORIZATION.md) (`19d013d8...`, blob `750c5594...`)  
**Parent Handoff:** [`CS-REVAL-001-CP5`](../CHECKPOINT-CP5-REVALIDATION-HANDOFF.md) (`e5892d20...`, blob `2cf990e8...`)  
**Governing Policy / Transition:** [`VP-001 v2`](../VALIDATION-POLICY.md) (`814fe884...`) / [`CS-PT-001`](../POLICY-TRANSITION-RECORD.md) (`0b4d9852...`)  
**Wayfinder Map `#1` Status:** **Open** (`0` comments, `0` drift; completion of `CS-ADJ-002` does NOT close Map `#1` or indicate validation pass).  
**Validation Gate Status:** **Not evaluated.** *(Applies to both B1 and B2. No Validation Record created; no condition-level gate verdicts emitted; no Risk Acceptance, Severity Downgrade Confirmation, B3 edits, or Proceed Authorization executed.)*

---

## 1. Phase Ancestry & Auditable Execution Artifact Index

### 1.1 Verified Commit Chain (All Edges Verified via `git merge-base --is-ancestor`)
`B1` (`0b403909...`) → `B2` (`2471eaaa...`) → `CP4` (`0d5f1b65...`) → `RV_AUTH` (`5b17963a...`) → `RV0` (`552b161e...`) → `CP1` (`39b70c83...`) → `RV3` (`1f21838b...`) → `RV4a` (`c01884ee...`) → `RV4b` (`95d0415f...`) → `RV5` (`4c463cb0...`) → `CP5` (`e5892d20...`) → `ADJ_PLAN` (`bafee10a...`) → `ADJ_AUTH` (`19d013d8...`) →
- **Phase A0:** `764c89439b1ae0164a883f5b326c96a8d3c97314` — Intake, pins, ancestry, eligibility, live drift & exact glossary diff
- **Phase A1:** `3766a2c2896824761dd3349863aa5918b64846f2` — Immutable pre-challenge provisional register seal (`ADJUDICATION-REGISTER.md` blob `a038adc4...`, `PREDECESSOR-RECONCILIATION-REGISTER.md` blob `0fcdf3eb...`) + bounded A1 Lookups `#1–4`
- **Phase A2a:** `8e1e658c9b8c9b0d1b1b028853dc727c8ae6e60d` — Sealed verbatim parallel `TCR-01`–`TCR-03` challenge records & `CHALLENGE-LEDGER.json`
- **Phase A2b:** `9f12a68b7dcf0949b5ce2416976fd8536aef0995` — Reconciled challenge responses, D21 severity record, D22 dispute record, final registers & runtime config update
- **Phase A3:** `4e7c07c6f4965318667f6aad4ba9e804f75e9135` — Proposal-only Decision Referrals (`DR-01`–`DR-09`), D21 downgrade confirmation handoff, B3 Revision Proposals (`RP-S01`–`S17`, `RP-B01`–`B09`), topological dependency order & bounded investigations
- **Phase A4:** *(This commit)* — `ADJUDICATION-PACKAGE.md` & `CHECKPOINT-CP6-ADJUDICATION.md` (`CS-ADJ-002-CP6`)

### 1.2 Exact Artifact Index (All Execution Artifacts Strictly Under `reviews/run-002/adjudication/`)

| Artifact Path (under `reviews/run-002/adjudication/`) | Phase | Verified Git Blob SHA-1 (at A3 `4e7c07c6`) | File SHA-256 | Size |
| --- | --- | --- | --- | ---: |
| [`SOURCE-MANIFEST.json`](SOURCE-MANIFEST.json) | A0 | `fe4d1c615e0e6d3cddaa2f498c58a32bfda09248` | `ef5f681905ef4ad6bdc53fd300e4856d2c92e2c8ab29f45fb58a741b2179b9f8` | `28,863 B` (`787` L) |
| [`CONFIG-AND-AUTHORITY-RECORD.md`](CONFIG-AND-AUTHORITY-RECORD.md) | A0/A2b | `d89db7fb02a2f188ca0e2bff22c0b4b25756f895` | `e1988db24ad5b37b594ab72f95543430390d69a27dc353b5506fbd76b79aed08` | `16,508 B` (`102` L) |
| [`ADJUDICATION-REGISTER.md`](ADJUDICATION-REGISTER.md) *(A1 immutable at `3766a2c2`: `a038adc4...`)* | A1/A2b | `5e2529749a65fbcca8e380d8d5c1cd1cfe84ba9b` | `0f4c8b4580c6cc739cc0e34928e8b174047c21b2e58f7609d02a2aa5ba6940fb` | `87,981 B` (`372` L) |
| [`PREDECESSOR-RECONCILIATION-REGISTER.md`](PREDECESSOR-RECONCILIATION-REGISTER.md) *(A1 immutable at `3766a2c2`: `0fcdf3eb...`)* | A1/A2b | `ea28cd823e45e0c624ec890bb91fa120f1d5077f` | `c54375b780775522e6d6d411fa47f6b0dbba81ee677d83a0a9708e22a8020368` | `26,321 B` (`127` L) |
| [`challenges/CHALLENGE-LEDGER.json`](challenges/CHALLENGE-LEDGER.json) | A2a | `3437a79acf8eba1c3010063c38c09e401fbe01d1` | `e0e11ebd9dd3fd2a3f71bbd5977bb756a515f7c30257f60edf914e31350a9c2e` | `3,699 B` (`107` L) |
| [`challenges/TCR-01-challenge.md`](challenges/TCR-01-challenge.md) | A2a | `b8a9e92b0412445b8cf08ffe0cd3d42de0dca0ff` | `3b5c40d5c5b1848300adbdae4bc318c44483065dbc617bc986562e471f564680` | `36,044 B` (`225` L) |
| [`challenges/TCR-02-challenge.md`](challenges/TCR-02-challenge.md) | A2a | `b18dd4c3741261f70429a4ac2db21716cdd8e83a` | `230cac670487d630a7e2dfe48d904583956f9a72fd1c811667563ac2bb2f0813` | `38,019 B` (`186` L) |
| [`challenges/TCR-03-challenge.md`](challenges/TCR-03-challenge.md) | A2a | `81b6f49f364bb390714e4fc2a860112319142b2e` | `0f285fa80e13da3ad430d10be027c645086bc7905e289a60277adc7bdf24b3e3` | `38,478 B` (`151` L) |
| [`CHALLENGE-RECORD.md`](CHALLENGE-RECORD.md) | A2b | `f5888b4527699941d52164fa4c1e89792b682f61` | `92798f9b0fba25ef295f0733212b7fd7ddc0fca4b6e08be3a3b978a8ad38a675` | `15,931 B` (`73` L) |
| [`SEVERITY-ASSESSMENT-RECORD.md`](SEVERITY-ASSESSMENT-RECORD.md) | A2b | `6d8d2f7bd092515d7007de09216daa1797fbe0f8` | `7535fb08c94bb1d16f85d473d9cff902529fd16b91103bbdd653c82d58a6fab2` | `14,715 B` (`113` L) |
| [`DISPUTE-RESOLUTION-RECORD.md`](DISPUTE-RESOLUTION-RECORD.md) | A2b | `7497d67ef049d511d1722c30cf4c89a4aaa383e6` | `8e82c03fd893e6c1a51502b47e5e9b7e23e47c8dd827634cb1e85f98719ab5ea` | `11,924 B` (`52` L) |
| [`DECISION-REFERRALS.md`](DECISION-REFERRALS.md) | A3 | `06d56aaa9aa81cc4930c1a115d02a978b05cf5ea` | `3bee03014a25d18e08ea91e0ad9f2227b1a4a0b4e33b4977d1b8c8aafca14a4f` | `48,321 B` (`238` L) |
| [`REVISION-PROPOSALS.md`](REVISION-PROPOSALS.md) | A3 | `2730dbf83c597fcd43e2a594a248c606a679bf1f` | `999b599f32d97707413c8122587abc2065a2b75d9d4cd24f8fa34bba58a93d4c` | `35,547 B` (`187` L) |
| [`ADJUDICATION-PACKAGE.md`](ADJUDICATION-PACKAGE.md) | A4 | *(committed in A4)* | *(sealed in A4 commit)* | — |
| [`CHECKPOINT-CP6-ADJUDICATION.md`](CHECKPOINT-CP6-ADJUDICATION.md) | A4 | *(committed in A4)* | *(sealed in A4 commit)* | — |

---

## 2. Verified Participants, Models, Eligibility, Tool Usage & Resource Caps

| Role | Configured / Verified Runtime Model | Conversation ID | Activity & Observed Telemetry | Eligibility & Isolation Controls |
| --- | --- | --- | --- | --- |
| **Primary Adjudicator** | Gemini Neon High (`gemini-4-neon-high`) | `b6faa3b2-9752-4c19-a7de-5b311ad3ea39` | Full A0–A4 execution; `4/10` bounded `gh api` read-only lookups in A1 (`0` web searches) | Fresh session started `2026-12-29` **post-B2-freeze (`2471eaa`) & post-CP5 (`e5892d2`)**; `0` overlap with all `20` historical Run 001/002 UUIDs, owner `grove`, or pre-Run-001 planning assistant; never reviewed own A1 proposals. |
| **TCR-01** (Validation, severity & matrix) | Gemini Helium High (`gemini-helium-high`, `16` turns) | `f3c85a8f-e0c3-4a2f-93d1-476f340bfc8a` | `51` `read_file` (`28` unique files), `0` web/other tools, `0` sibling contacts; `393,585` in / `3,484,527` cache / `29,113` out tokens | Fresh read-only subagent (`EnableWriteTools: false`, `EnableMCPTools: false`, `EnableSubagentTools: false`); parallel pre-seal isolation until A2a commit `8e1e658c`. |
| **TCR-02** (Independence, lifecycle & authority) | Gemini Neon High (`gemini-4-neon-high`, `15` turns) | `71022702-8009-4347-bdf9-26d702bd11cf` | `48` `read_file` (`32` unique files), `0` web/other tools, `0` sibling contacts; `664,325` in / `3,249,822` cache / `44,994` out tokens | Same read-only, post-B2-freeze, disjoint-UUID & parallel pre-seal isolation controls. |
| **TCR-03** (Fidelity, provenance & verification) | Gemini Helium High (`gemini-helium-high`, `14` turns) | `5abaa3ba-0754-4b98-89c5-24bf4ccf98ec` | `52` `read_file` (`30` unique files), `0` web/other tools, `0` sibling contacts; `438,452` in / `2,935,711` cache / `33,555` out tokens | Same read-only, post-B2-freeze, disjoint-UUID & parallel pre-seal isolation controls. |
| **Independent Dispute Assessor** | Alternate model High *(conditional)* | *Not invoked (`0/1`)* | `0` invocations | Zero persistent material evidential disputes across all `31+38+3` items (`DISPUTE-RESOLUTION-RECORD.md` §3). |

**Authorized Resource Caps Used:** TCR replacements `0/3`; Independent Dispute Assessor `0/1`; Read-only primary-source fact lookups `4/10` (`2` upstream GitHub repos at `2026-12-29T06:18Z`).

---

## 3. Reproducible End-to-End Accounting Across All Tracks (`F`, `P`, `X`, `A`, `D`)

### 3.1 Track F — Fresh `CS-REV-002` Findings (`31/31` CFs → `46/46` Originals → `93/93` Scrutinies)
- **Evidential States (`FND-03`):** **`31/31 Substantiated`**, `0 Insufficient`, `0 Refuted`, `0 Unassessed` (unanimous across Primary + `TCR-01`–`TCR-03`).
- **Active Effective Severity Distribution NOW (`D21` Compliant — Zero Owner Confirmations Executed):**
  - **`0 Critical`**
  - **`10 High` Active:** `8` established `High` (`CF01`, `CF02`, `CF06`, `CF07`, `CF08`, `CF09`*[Unresolved sev.]*, **`CF10`** *[A1 downgrade withdrawn post-TCR-01/03]*, **`CF13`** *[A2-supported upgrade `Med→High`, `D21 Q8`]*) + **`2` `High` retained active pending `D21 Q7` owner `Severity Downgrade Confirmation` (`CF11`, `CF12`)**.
  - **`13 Medium` Active:** `12` established `Medium` (`CF03`, `CF04`, `CF05`, `CF15`, `CF17`, **`CF18`** *[A1 downgrade withdrawn post-TCR-01]*, `CF19`, `CF20`, `CF22`, `CF23`, `CF24`, `CF25`) + **`1` `Medium` retained active pending `D21 Q7` owner `Severity Downgrade Confirmation` (`CF26`)**.
  - **`8 Low` Active:** `CF14`, `CF16`, `CF21`, `CF27`, `CF28`, `CF29`, `CF30`, `CF31`.
- **Conditional Severity Distribution ONLY IF Owner Explicitly Confirms All `3` A2-Supported Downgrades (`CF11`, `CF12`, `CF26`):** **`8 High`, `14 Medium`, `9 Low`, `0 Critical`**.
- **D22 Dispute Outcomes (`15` Total Contested/Split Items Reconciled in `DISPUTE-RESOLUTION-RECORD.md`):**
  - `0` persistent material evidential disputes (`0/1` Dispute Assessor needed).
  - `2` factual disputes **`Reconciled`** (`CF11` `AUTH-001` execution proven; `CF16` Agent Skills `SHOULD` hop-depth verified via Lookups `#1–2`).
  - `4` open/confirmation-pending severity disputes (**`CF09`** genuine `Unresolved` `High` vs `C05` `Med`; **`CF11`**, **`CF12`**, **`CF26`** A2-supported downgrades pending explicit `D21 Q7` owner confirmation).
  - `7` severity dissents **`Determined`** with critic dissent preserved (`CF06`, `CF07`, `CF10`, `CF13`, `CF17`, `CF18`, `CF20`).
  - `9` findings / splits carry **`Decision required`** (`CF01`, `CF06`, `CF07`, `CF08`, `CF09`, `CF11`, `CF15`, `CF22`, `CF23`, `CF24` → `9` referrals `DR-01`–`DR-09`, with `CF06`/`CF07` bundled under `DR-04`).
- **Resolution States (`FND-07`):** Zero B2 findings are `verified corrected` (`0` edits made to B2); every Track F finding is `action proposed` (`Proposed: Revise specification`), `awaiting decision` (`Proposed: Seek decision`), or split across both (`CF06`, `CF07`, `CF19`, `CF22`, `CF24`, `CF26`).

### 3.2 Track P — Predecessor `CS-REV-001` Findings (`38/38` B1 CFs → `53/53` B1 Originals & Splits)
Historical B1 judgments (`38/38 Substantiated`; `8 High`, `18 Med`, `12 Low`; `VP-001 v1 = Not evaluated`) remain **strictly unmodified**; **zero B1 assurance or coverage credit is reused** under `VP-001 v2` / `CS-PT-001`.
- **`12` unconditional `Verified addressed`:** `CF13`, `CF16`, `CF21`, `CF25`, `CF29`, `CF30`, `CF31`, `CF34`, `CF35`, `CF36`, `CF37` (`CR-38` editorial equivalence independently verified), `CF38`.
- **`2` qualified `Verified addressed` (always reported separately as `12 unconditional + 2 qualified`, never bare `14`):** `CF04` (3 tracked seams: `CF20`, `CF30`, `X02`) and `CF12` (3 tracked seams: `X02`, **seam #2 `High`-impact coupling to `CF01`/`DN-01`**, `CF12`).
- **`20` `Partially addressed`:** `CF01`, `CF02`, `CF03`, `CF05`, `CF06`, `CF07`, `CF08`, `CF10`, `CF11`, `CF14`, `CF15`, `CF17`, `CF18`, `CF19`, `CF20`, `CF26` (`AUTH-001` proven; 3 defects open), `CF27`, `CF28` (P1 Ver./P2 Part.), `CF32` (boundary w/ Reg.; `CR-34` rejected), `CF33`.
- **`4` `Regression / new concern`:** `CF09` (`D25`/`VAL-14`), `CF22` (`PRO-09`/`PRO-I6`), `CF23` (`IND-09` `Participant` & `paused`), **`CF24`** (**P1 raw GitHub SHAs/blobs/SHA-256s upgraded to `Verified addressed` via A1 Lookups `#1–4`**; **P2 remains `Regression / new concern`** due to `§13.1` `"documented co-installation"`, bypassed `INV-01` contingency & `POR-02` hop-depth).

### 3.3 Track X (`3/3` Separate Observations) & Historical Hygiene (`5` Notes)
- **`CS-ADJ-002-X01`** (`CS-REV-002-C02-PD-F001`, post-disclosure synthesis): `Substantiated` | `Medium` (`High` prio) | `awaiting decision` / `Decision required` → `DR-04` (`DN-04a`) & `RP-B04`.
- **`CS-ADJ-002-X02`** (V02 `CF18` verification discovery): `Substantiated` | `Medium` | `action proposed` / `Determined` (`VAL-04` L545 & `VAL-15` L595 residual `"unresolved"`, `FND-07` L298, `GLOSSARY` L881–882) → `RP-S03`.
- **`CS-ADJ-002-X03`** (V02 `CF24` verification discovery): `Substantiated` | `Medium` (`High` prio) | `awaiting decision` / `Decision required` (`INV-01` §2.5 bypassed `CF24` `Seek decision` contingency) → `DR-06` (`DN-06a`) & `RP-B06`.
- **`5` Immutable Historical-Record Hygiene Notes** logged outside protected records in `PREDECESSOR-RECONCILIATION-REGISTER.md` §5 (`ADJUDICATION-REGISTER` `CF29` stale body, Run 002 `PLAN.md` `"CR-41"` typo, Run 001 `REVISION-PROPOSALS.md` `"19"` footer, `CR-42` glossary count wording, `CR-22` `VAL-I5` citation caught by `TCR-03`).

### 3.4 Track A — Decisions (`30/30`), Proposals (`21/21`), Change Register (`42/42`), Modality, Glossary & Investigations
- **`D02`–`D13` (`12` retained)** + **`D14`–`D31` (`18` follow-up):** `5` `faithful` (`D17`, `D18`, `D19`, `D22`, `D23` — all with explicitly tracked seams), `12` `partial`, `1` `divergent` (**`D25`**).
- **`42/42` Change Register Entries (`CR-01`–`CR-42`) & `21/21` Fidelity Proposals (`CR-19`–`CR-39`):** `12` cleanly applied (`CR-20`, `25`, `27`[P1], `30`–`33`, `35`–`39`), `9` partial/regressed (`CR-19`, `21`–`24`, `26`, `28`, `29`, `34`). `CR-38` editorial equivalence verified; `CR-34` rejected; `CHANGE-REGISTER.md` §5 `"95/96 retained"` / `"0 unresolved modality"` claim refuted.
- **`GLOSSARY.md` Exact Diff (`bcd4ddda` → `7be43fd5`):** `244` → `404` concepts = **`160` added, `0` removed, `16` modified, `228` unchanged** (closing Run 002's `Unestablished` exact-partition limit); `9` verified `GLOSSARY.md` vs `SPECIFICATION.md` divergences mapped to B3 proposals.
- **`INV-01` & `INV-02`:** `INV-01` raw GitHub SHAs/blobs/SHA-256s independently corroborated (A1 Lookups `#1–4`), while `INV-01` §2.5 design/contingency conclusion is **refuted** (`CF15`/`X03`/`DR-06`); `INV-02` corroborated as dated (`2026-12-28`) vendor-doc context only (zero runtime isolation or adapter conformance certification).

### 3.5 Track D — Proposals & Owner Handoff (`10/10` DNs + `19` Direct Candidates + `D09` / `D21` Checks)
- **`9` `INT-04`-Eligible Proposal-Only Decision Referrals (`DECISION-REFERRALS.md` §2):** `CS-ADJ-002-DR-01` (`DN-01`) through `CS-ADJ-002-DR-09` (`DN-10`, skipping settled `DN-07`).
- **`3` Non-Blocking Optional Owner Preference Checks (`DECISION-REFERRALS.md` §3):** `DN-07`/`CF17` (`Map #1` L79 `"require provenance"`), `DN-06b`/`CF16` (optional `MUST` hop-depth), `CF26` post-freeze bugfix confirmatory policy (plus `CF18` optional unmitigated-`Low` floor note). `CF25` confirmed settled under `D09` (zero referral needed).
- **`3` A2-Supported `D21 Q7` Owner `Severity Downgrade Confirmations` (`DECISION-REFERRALS.md` §4):** `CF11` (`High→Med`), `CF12` (`High→Med`), `CF26` (`Med→Low`) — NOT Risk Acceptance; higher ratings remain active until confirmed.
- **`26` Proposal-Only B3 Revision Groups (`REVISION-PROPOSALS.md`):** `17` settled fidelity/regression/consistency proposals (`RP-S01`–`RP-S17`) + `9` decision-blocked proposals (`RP-B01`–`RP-B09`), ordered in a 6-stage topological dependency plan with `3` bounded non-certified investigation limits (`INV-EX-01`–`03`).

---

## 4. Conditional `VP-001 v2` Policy Relevance (`VP-G01`–`VP-G09` — NOT a Gate Evaluation!)

> **STRICT BOUNDARY:** The table below documents ONLY **conditional policy relevance and required inputs** for a future distinct eligible non-author Validation Evaluator (`VP-G09` / `VAL-I12`). **NO condition-level verdict (`Satisfied`/`Violated`/`Unresolved`) and NO aggregate Validation Result are computed or emitted. Validation Gate status remains `Not evaluated`.**

| `VP-001 v2` Condition | Relevant Reconciled Evidence, Open Findings & Cross-Cutting Risk Interactions | Required Inputs / Preconditions for Future Separate Gate Evaluation |
| --- | --- | --- |
| **`VP-G01`** (Baseline & Provenance Integrity) | `30/30` CP5 pins, `12/12` ancestry edges, `41/41` Run 001 files, live GitHub Wayfinder (`0` drift), and A1 Lookups `#1–4` (`INV-01` raw SHAs) verified. Open low-severity provenance items: `CF21` (Taxonomy version ID), `CF31` (`§13.2` pins/crosswalk). | Frozen successor candidate snapshot + verified `CHANGE-REGISTER` / `SOURCE-MANIFEST` pins. |
| **`VP-G02`** (Decision Fidelity & Authority Compliance) | `1` divergent decision (`D25`: `CF02`, `CF03`, `CF04`, `CF01`), `12` partial decisions, `CHANGE-REGISTER` §5 refuted (`CF10` `High`, `CF17` `Med`), `CF11` (`[D13]` attribution), `CF12` (`§0.2`/`TAX-02`/`App. A`), `CF15`/`X03` (`INV-01` bypassed `CF24` contingency), `X02` (`VAL-04`/`15`). | Owner resolutions on `DR-01`–`DR-09`, B3 fidelity repairs (`RP-S01`–`S17`, `RP-B01`–`B09`), independent `Modality Migration Record` verification. |
| **`VP-G03`** (Independence & Isolation) | Positive local transcript verification for Run 002 `C01`–`C05`/`V01`–`V03` and `CS-ADJ-002` `TCR-01`–`TCR-03` (`0` unauthorized reads/contacts). **Disclosed limitations:** shared Antigravity harness & Gemini provider (`Neon`/`Helium`), detective-only controls (no OS sandbox), raw transcripts non-portable outside Git, Run 002 `QC01`/`XC01` timestamps ledger-verified only. **Open High spec defects:** `CF08` (`Participant`), `CF13` (Phase-3 checkpoint custody/`POR-07`). | Independent evaluator assessment of disclosed isolation limitations plus verified B3 fixes for `CF08`/`CF13`. |
| **`VP-G04`** (Complete Fresh Coverage) | Independently verified `200/200` numbered units (`130` req + `70` inv), `36/36` tables, `9/9` sections, `404` glossary concepts (`160` add/`0` rem/`16` mod/`228` unch), `5/5` families/`17/17` classes, zero B1 coverage reuse. Disclosed Run 002 limit: `C02` unread excerpt ranges covered by peers; `CF14` (`VAL-13` live inventory custody). | Fresh B3 coverage record + independent verification of B3 changes (`D19`). |
| **`VP-G05`** (Protocol, Sealing & Cross-Examination) | `46/46` sealed Run 002 originals, `93/93` peer scrutinies, `3/3` parallel verbatim TCRs. **Open High spec defects:** `CF06`/`CF07`/`X01` (`PRO-09`/`PRO-I6`/`paused`/intra-cohort split), `CF13` (Phase-3 custody), `CF22` (`VAL-07` XE omission). | Verified B3 protocol repairs (`RP-S07`, `RP-S09`, `RP-S16`, `RP-B04`, `RP-B07`). |
| **`VP-G06`** (Adjudication, D21 Severity & D22 Dispute Governance) | `31/31` fresh + `38/38` predecessor + `3/3` Track X adjudicated & independently challenged (`TCR-01`–`03`). **Open governance items:** `3` A2-supported `D21 Q7` downgrades awaiting owner confirmation (`CF11`, `CF12`, `CF26` — higher ratings active), `1` genuine `Unresolved` severity dispute (`CF09` `High` vs `Med`), `9` `Decision required` referrals (`DR-01`–`DR-09`), `CF23` (`ADJ-12` `Unknown`), `X03`. | Owner confirmation/decline on `CF11`/`CF12`/`CF26`, resolution of `DR-01`–`DR-09` (incl. `CF09`/`DR-03`). |
| **`VP-G07`** (Defect Thresholds & Residual Risk under `VP-001 v2` §3) | **Active unaddressed substantiated B2 defects NOW:** **`10 High`** (`8` est. + `2` pend. D21 conf.; **no Risk Acceptance exception under `VP-001 v2` §3**), **`13 Medium`** (`12` est. + `1` pend. D21 conf.; require verified correction or expressly policy-permitted authorized Risk Acceptance), **`8 Low`** (require justified disposition + established absence of remaining material risk or permitted acceptance), plus `3` `Medium` Track X observations (`X01`–`X03`). **Cross-cutting clusters:** Gate Cluster (`CF01`–`05`, `CF18`, `CF22`–`23`, `X02`) and Lifecycle/Isolation Cluster (`CF06`–`09`, `CF13`, `X01`) interact directly. | Verified B3 corrections (or policy-permitted authorized Risk Acceptance where eligible on `Medium`/`Low` ONLY; zero acceptance exception for `High`/`Critical`) evaluated on a successor snapshot. |
| **`VP-G08`** (Predecessor B1 Correction Verification — Zero B1 Reuse) | `12` unconditional + `2` qualified `Verified addressed` (`CF04`, `CF12` w/ `High`-impact `CF01` coupling), **`20` `Partially addressed`**, **`4` `Regression / new concern`** (`CF09`, `CF22`, `CF23`, `CF24` [P1 Ver./P2 Reg.]). Zero B1 assurance/coverage credit reused. | Independent verification of B3 corrections closing all `20` partial + `4` regressed + `2` qualified-seam B1 obligations. |
| **`VP-G09`** (Distinct Eligible Non-Author Validation Evaluator & Honest Claims) | `CS-ADJ-002` explicitly withholds gate evaluation, makes zero formal-verification or empirical runtime-adapter claims (`INV-EX-02`/`03`), and preserves all limitations (`CF25`/`CF26` evaluation-protocol honesty). | Separate future eligible non-author Validation Evaluator distinct from B1/B2/B3 authors & prior participants (`VAL-I12`). |

---

## 5. Complete Disclosed Limitations & Non-Certified Boundaries

1. **Shared harness & model provider:** All `CS-ADJ-002` roles (`Primary`, `TCR-01`–`TCR-03`) ran inside the Antigravity CLI harness on Google Gemini models (`Gemini Neon High` & `Gemini Helium High`); model diversity ≠ independence, and shared-provider correlated-error risk persists.
2. **Detective-only isolation & non-portable raw logs:** No OS chroot/container sandbox enforced read-only boundaries; controls relied on tool restrictions (`EnableWriteTools: false`, etc.), fresh contexts, parallel pre-seal isolation, and post-hoc `transcript_full.jsonl` checks. Raw `transcript_full.jsonl` files for Run 001, Run 002, and `CS-ADJ-002` reside on local host disk outside Git (full verbatim TCR outputs and audited digests are committed in `challenges/`). Run 002 `QC01` and `XC01` sub-phase timestamps were ledger-verified rather than locally replayed.
3. **Unknown host internals:** Exact harness build/commit SHA, model weights/checkpoints, temperature/sampling parameters, and monetary costs are `unknown` and are not fabricated.
4. **Unestablished external/empirical checks:** Live rendered HTML `agentskills.io` was not re-fetched (`INV-EX-01`, Git commit `217be548` verified); `INV-02` lacks raw vendor HTTP headers/ETags and certifies zero empirical harness isolation (`INV-EX-02`); zero formal solver runs or held-out benchmark executions occurred (`INV-EX-03`).
5. **Protected-path & live-drift audit (re-verified at A4):** `git diff --name-only 19d013d8...HEAD` contains **exclusively** new execution files under `reviews/run-002/adjudication/`; `SPECIFICATION.md` (`eba0c957`), `GLOSSARY.md` (`7be43fd5`), `PLAN.md` (`84f7ff02`), `AUTHORIZATION.md` (`750c5594`), `41/41` `reviews/run-001/*`, and `30/30` CP5 core blobs are byte-identical; `main` (`88b9a577...`) and `revision/run-001-b2` (`0d5f1b65...`) are untouched locally and on `origin`; live GitHub Wayfinder (`#1` open, `0` comments; `#2`–`#31` `30/30` closed) shows `0` drift.

---

*End of `ADJUDICATION-PACKAGE.md` (`A4`). Proceed strictly to [`CHECKPOINT-CP6-ADJUDICATION.md`](CHECKPOINT-CP6-ADJUDICATION.md) (`CS-ADJ-002-CP6`) Hard Stop. **Validation Gate Status: Not evaluated.***
