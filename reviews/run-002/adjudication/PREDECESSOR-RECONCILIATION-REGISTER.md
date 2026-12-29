# CounterSpec Adjudication 002 — Provisional Predecessor & Authority Reconciliation Register (`A1` Seal: Tracks P & A)

**Adjudication ID:** `CS-ADJ-002`  
**Document State:** **PROVISIONAL A1 SEAL (Pre-Challenge Draft — Immutable Once Committed Prior to A2 Disclosure)**  
**Predecessor Baseline:** `CS-REV-001-B1` (`0b403909...`) / `CS-ADJ-001-CP3` (`959fbdc9...`) / immutable `VP-001 v1` (`Not evaluated`)  
**Target Snapshot:** Frozen `CS-REV-001-B2` (`2471eaaac411f104656e21d07ca716e5791a719a`) / `CS-REV-002-B2`  
**Binding Plan & Authorization:** `CS-ADJ-002-PLAN-v1` (`bafee10a...`) / `CS-ADJ-002-AUTH-001` (`19d013d8...`)  
**Governing Policy:** `VP-001 v2` (`814fe884...`, `VP-G02`, `VP-G08`) / `CS-PT-001` (`0b4d9852...`)  
**Primary Adjudicator:** Fresh eligible non-author session `b6faa3b2-9752-4c19-a7de-5b311ad3ea39` (`gemini-4-neon-high`)  
**Companion Register:** [ADJUDICATION-REGISTER.md](ADJUDICATION-REGISTER.md) (Tracks F, X & D)  
**Validation Gate Status:** **Not evaluated.** *(Zero historical B1 states mutated; zero B1 assurance or coverage credit reused.)*

---

## 1. Track P — Reconciled Accounting of All `38/38` B1 Consolidated Findings (`53/53` B1 Originals & Splits)

All historical B1 `CS-ADJ-001` evidential states (`38/38 Substantiated`), severities (`8 High`, `18 Medium`, `12 Low`), splits, and dissents remain **strictly unmodified**. Determinations below assess **B2-specific correction verification and continued applicability** (`VP-G08`, `ADJ-08`, `ADJ-14`, `VAL-10`), preserving `V01`–`V03` independent verifier records and cross-challenges (`XC01`):

| A1 Reconciled B2 Correction Status | Count | `CS-REV-001` CF IDs | Variance vs CP5 (`CORRECTION-VERIFICATION-REGISTER.md`) |
| --- | ---: | --- | --- |
| **`Verified addressed` (unconditional)** | **`12`** | `CF13`, `CF16`, `CF21`, `CF25`, `CF29`, `CF30`, `CF31`, `CF34`, `CF35`, `CF36`, `CF37` (`CR-38` editorial equiv. verified), `CF38` | `0` variance (12/12 confirmed) |
| **`Verified addressed` (qualified — tracked adjacent seams)** | **`2`** | `CF04` (3 seams tracked: `CF20`, `CF30`, `X02`), `CF12` (3 seams tracked: `X02`, `CF01`, `CF12`) | `0` variance (2/2 confirmed with seams preserved) |
| **`Partially addressed`** | **`20`** | `CF01`*(split s1–3)*, `CF02`, `CF03`, `CF05`, `CF06`, `CF07`*(split)*, `CF08`, `CF10`, `CF11`, `CF14`*(split)*, `CF15`*(split)*, `CF17`, `CF18`, `CF19`, `CF20`, `CF26`*(AUTH-001 proven; 3 defects open)*, `CF27`, `CF28`*(P1 Ver. / P2 Part.)*, `CF32`*(boundary w/ Reg.; CR-34 rejected)*, `CF33` | `0` variance (20/20 confirmed; `CF26` `AUTH-001` fact locked in) |
| **`Regression / new concern`** | **`4`** | **`CF09`** (`D25`/`VAL-14`), **`CF22`** (`PRO-09`/`PRO-I6`), **`CF23`** (`IND-09` `Participant` & `paused`), **`CF24`** *(A1 update: **P1 pins now `Verified addressed`** via A1 Lookups #1–2; **P2 remains `Regression / new concern`**)* | `0` aggregate variance (`CF24` P1 sub-status upgraded from `Partial` to `Verified addressed` after raw GitHub SHA/blob/SHA-256 verification; combined `CF24` stays `Regression / new concern`!) |
| **Total Track P** | **`38`** | **`53/53` B1 originals uniquely accounted** (`C01`:17, `C02`:9, `C03`:9, `C04`:9, `C05`:9; splits: `C01-F017`→`CF31/32`, `C03-F003`→`CF07/09`, `C03-F006`→`CF14/15`, plus `CF01` s3, `CF24` P1/P2, `CF28` P1/P2) | **Author claimed `38/38` remediations; independent adjudication supports `14` verified (`12`+`2` qual.), `20` partial, `4` regressions.** |

### Complete `38/38` Predecessor B1 → B2 Adjudication Table

| B1 CF | B1 Originals / Splits (`53/53`) | B1 Hist. State / Sev (Preserved Dissent) | Linked D / CR | Run 002 Verif. (`V01`–`V03` + `XC01`) | A1 Adjudicated B2 Status | Linked B2 Track F / X / D & Remaining B2 Obligation | TCR Lead |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `CS-REV-001-CF01` | `C05-F001`, `C03-F004`, `C01-F002` *(s1–2 vs s3)* | Subst. / `High` | `D16`/`CR-03`; `D08 §1`/`CR-19` | `V01` Part. (`V02/03` concur) | **`Partially addressed`** | Sub-1–2 fixed (`ADJ-11`/`VAL-I12`/`PRO-02`); sub-3 fixed lexical `"its author"` but dropped `D16 Q4` `"Prefer"` (`CF10`) + `ADJ-04` `Consolidate` omissions (`CF30`). | TCR-02 |
| `CS-REV-001-CF02` | `C02-F001`, `C03-F002` | Subst. / `High` *(class diss.)* | `D19`/`CR-06` | `V01` Part. (`V02` concur) | **`Partially addressed`** | `ADJ-14`/`VAL-10` resolve B1 trilemma, but `VAL-14` Ord.3/4 breaks `D19 Q7` (`CF02`), `MOD-07` `Acceptance Applicability` unmodeled (`CF09`), `§0.3` L53 conflation (`CF31`), `POR-03` omits `Editorial Immateriality Assessment` (`CF20`). | TCR-02 |
| `CS-REV-001-CF03` | `C02-F002` | Subst. / `High` | `D20`/`CR-07` | `V01` Part. (`V02/03` concur) | **`Partially addressed`** | `TAX-02` L162/`VAL-02/06`/`VAL-I9` faithful, but `§0.2` L22 & `App. A` L903/L910 falsely state `"preserving all other D04 semantics"` omitting `D20` (`CF12`). | TCR-01 |
| `CS-REV-001-CF04` | `C03-F001` | Subst. / `High` | `D22`/`CR-09` | `V01` Ver. (`V02` qualify) | **`Verified addressed` *(qualified)*** | Core Branch A/B closed (`ADJ-13`, `VAL-03/09`). Three tracked seams preserved: orphaned `Dissent Record` (`CF20`), `ADJ-04` `Consolidate` omits `dissent` (`CF30`), `FND-07` L298 omits `Dispute Outcome = Unresolved` (`X02`). | TCR-01 |
| `CS-REV-001-CF05` | `C05-F002` | Subst. / `High` | `D21`/`CR-08` | `V01` Part. (`V02` concur) | **`Partially addressed`** | `ADJ-12` core faithful; `VAL-05` leaves default `High→Med` `Severity Threshold` indeterminate (`CF01`/`DN-01`) & `ADJ-12` omits uncontested `Unknown→Low/Med` confirmation rule (`CF23`/`DN-09`). | TCR-01 |
| `CS-REV-001-CF06` | `C04-F001` | Subst. *(int.)* / `High` *(`med-high`)* | `D17`/`CR-04`; `INV-02`/`CR-41` | `V01` Part. (`V02/03` concur) | **`Partially addressed`** | `IND-10` profiles faithful; `PRO-09`/`POR-08` narrow checkpoint parenthetical & `POR-07` Phase-3 read omission (`CF13`, A1 `High`). `INV-02` Claude Code `blockReadsOutsideWorkingDirectories` nuance preserved. | TCR-02 |
| `CS-REV-001-CF07` | `C03-F003` (a) *(split)* | Subst. / `Med` *(`High` diss.)* | `D24`/`CR-11` | `V01` Part. (`V02/03` concur) | **`Partially addressed`** | `VAL-13`/`VAL-I10` close 5%-coverage loophole; `VAL-07` omits Phase-5 XE (`CF22`/`DN-08`) & `VAL-13` L574 omits live inventory custody (`CF14`). | TCR-01 |
| `CS-REV-001-CF08` | `C01-F003`, `C02-F009` | Subst. / `High` *(`Med` diss.)* | `D14`/`CR-01` | `V01` Part. (`V02` concur) | **`Partially addressed`** | `IND-08` core faithful; `IND-09` L235 drops `"and relevant session continuity"` vs `IND-03` & `GLOSSARY.md` omits `Participant` (`CF08`/`DN-02`). | TCR-02 |
| **`CS-REV-001-CF09`** | `C01-F008`, `C02-F003`, `C03-F003` (b) | Subst. / `High` *(`Med` diss.)* | `D25`/`CR-12` | `V01` **Reg.** (`V02/03` concur) | **`Regression / new concern`** | 2 direct `D25` regressions (`CF02` High, `CF03` Med) + circular `VAL-05` `High/Med/Low` (`CF01` High/`DN-01`) + `Unknown` non-monotonicity (`CF04` Med) + `"material risk"` (`CF18`) + `FND-02` (`CF28`) + `VAL-02` `|A|=0` (`CF05`). | TCR-01 |
| `CS-REV-001-CF10` | `C04-F003` | Subst. / `Med` *(`High` diss.)* | `D27`/`CR-14` | `V01` Part. (`V02` concur) | **`Partially addressed`** | `EVA-13`/`EVA-I7` core boundary established; unassigned human auth role & Table 21 active-case raw run outputs (`CF24`/`DN-10`) + `POR-03` `Reference Assessment` (`CF20`). | TCR-03 |
| `CS-REV-001-CF11` | `C01-F001`, `C05-F004` | Subst. / `Med` *(`High`/class)* | `D26`/`CR-13` | `V01` Part. (`V02/03` concur) | **`Partially addressed`** | `§0.2` L25/27/31 + `ADJ-01` (`CF10`), untracked `EPI-03` shift (`CF17`, settled `D03 Q7`), `POR-02` `"one level deep"` (`CF16`), `CHANGE-REGISTER` §5 refuted. | TCR-03 |
| `CS-REV-001-CF12` | `C05-F003`, `C01-F009` | Subst. / `Med` *(`High`/`Low-Med`)* | `D23`/`CR-10` | `V01` Ver. (`V02` qualify) | **`Verified addressed` *(qualified)*** | Core `"override"` & adapted Critical rules fixed (`VAL-04/15`, `VAL-I5`). Three tracked seams preserved: `VAL-04` L545 & `VAL-15` L595 retain `"unresolved"` (`X02`), naming only `Critical` fuels `CF01` Interp B, `§0.2` silent on `D23` `"reformulates"` (`CF12`). | TCR-01/02 |
| `CS-REV-001-CF13` | `C01-F012`, `C04-F006`, `C05-F005` | Subst. / `Med` | `D12 Q17`/`CR-20` | `V02` Ver. (`V03` concur) | **`Verified addressed`** | Mandatory 4-category `MUST` restored in `POR-12`/`POR-I8` (`CF16` & `CF20` tracked separately). | TCR-01 |
| `CS-REV-001-CF14` | `C01-F005`, `C03-F006` (a), `C04-F005` | Subst. / `Med` | `D28`/`CR-15` | `V02` Part. (`V01` concur) | **`Partially addressed`** | 12 B1 items added, but `POR-03` omits `Defect Taxonomy`, `Protocols`, `Reference Assessments`, `D31` records, `Dissent Record`, `Editorial Immateriality Assessment` & Row 13 orig. response (`CF20`); `§13.1` omissions (`CF27`). | TCR-03 |
| `CS-REV-001-CF15` | `C03-F006` (b) *(split)* | Subst. / `Med` | `D05/07/12`/`CR-21` | `V02` Part. (`V01` concur) | **`Partially addressed`** | `Review Checkpoints` added to `POR-06`, but `PRO-09`/`POR-08` narrow custody parenthetical & `POR-07` read scope (`CF13`, A1 `High`). | TCR-03 |
| `CS-REV-001-CF16` | `C01-F011`, `C03-F005` | Subst. / `Med` | `D19 Q9/11`/`CR-06` | `V02` Ver. (`V03` concur) | **`Verified addressed`** | Non-author editorial immateriality & distinct successor `Validation Record` cleanly closed (`POR-03` home tracked under `CF20`). | TCR-03 |
| `CS-REV-001-CF17` | `C02-F004` | Subst. / `Med` | `D10/13`/`CR-22` | `V02` Part. (`V01` concur) | **`Partially addressed`** | `VAL-02` Table 23 leaves `|A|=0` unmapped & `GLOSSARY.md` `Validation Result` L989 omits `|A|>=1` (`CF05`, `CF19`). | TCR-03 |
| `CS-REV-001-CF18` | `C01-F007` | Subst. / `Med` | `D06/08/09/10`/`CR-23` | `V02` Part. (`V01/03` concur) | **`Partially addressed`** | `VAL-04` L545 & `VAL-15` L595 still retain `"unresolved"` (`X02`); `FND-07` L298 cites `unestablished (FND-03)` instead of `Insufficient` (`CF19`) & omits `Dispute Outcome = Unresolved` (`X02`). | TCR-03 |
| `CS-REV-001-CF19` | `C01-F004` | Subst. / `Med` | `D29`/`CR-16` | `V02` Part. (`V01` concur) | **`Partially addressed`** | `Acceptance Applicability` unmodeled in `MOD-05`/`07` (`CF09`/`DN-03`); `GLOSSARY.md` L41 & L820–821 omit `"withdrawal without replacement"` (`CF19`). | TCR-03 |
| `CS-REV-001-CF20` | `C03-F007`, `C04-F007` | Subst. / `Med` *(`low-med`)* | `D04/06/09/12`/`CR-24` | `V02` Part. (`V03` concur) | **`Partially addressed`** | B1 sites updated, but no taxonomy version ID (`CF21`), no `POR-03`/`01`/`09` home (`CF20`), `EVA-06` metric inclusion gaps (`CF25`). | TCR-03 |
| `CS-REV-001-CF21` | `C04-F004` | Subst. / `Med` | `D09/12/13`/`CR-25` | `V02` Ver. (`V03` concur) | **`Verified addressed`** | `EVA-08` covers all exercised invariants (`GLOSSARY.md` L891 `"including"` parenthetical minor hygiene only). | TCR-01 |
| **`CS-REV-001-CF22`** | `C02-F006` | Subst. / `Med` | `D07/13`/`CR-26` | `V02` **Reg.** (`V01` concur) | **`Regression / new concern`** | `PRO-09` `"planned examination accounted for"` → `Completed` collides with `IND-09`/`PRO-I6`; missing mixed-state precedence & cancelled/superseded exit (`CF06`, `X01`, `DN-04a`). | TCR-02 |
| **`CS-REV-001-CF23`** | `C02-F008` | Subst. / `Med` | `D15`/`CR-02` | `V02` **Reg.** (`V01` concur) | **`Regression / new concern`** | 2 High defects inside `IND-09`: dropped session-continuity / missing `Participant` (`CF08`/`DN-02`) + `paused` omitted from 5-state barrier & `PRO-10(a)` intra-cohort split (`CF07`/`DN-04b`). | TCR-02 |
| **`CS-REV-001-CF24`** | `C04-F002` *(P1+P2)* | Subst. / `Med` *(`C04` prio; `Seek dec.`)* | `D03/11/12` + `INV-01`/`CR-27,40` | `V02` **Reg.** *(P1 Part./P2 Reg.)* | **`Regression / new concern`** *(P1 **`Verified`**, P2 **`Reg.`**)* | **A1 Update:** P1 commit SHAs/blobs/SHA-256s (`217be548...`, `61703f8f...`) **independently verified** via A1 Lookups #1–2 (`Verified addressed`). **P2 remains `Regression / new concern`:** `§13.1` L886 `"documented co-installation"` contradicts `POR-02`/`POR-10` (`CF15`), `INV-01` §2.5 bypassed `Seek decision` contingency (`X03`/`DN-06a`), `POR-02` `"one level deep"` modality (`CF16`/`DN-06b`). | TCR-03 |
| `CS-REV-001-CF25` | `C02-F005` | Subst. / `Med` *(`low-med`)* | `D18`/`CR-05` | `V02` Ver. (`V01` concur) | **`Verified addressed`** | `VAL-01/05/10/11/16` & `VAL-I1/I7` faithful (`PRO-09` cancelled exit tracked under `CF06`/`B1:CF22`). | TCR-03 |
| `CS-REV-001-CF26` | `C02-F007` | Subst. / `Med` *(`low-med`)* | `D13`+`AUTH-001`/`CR-28` | `V02` Part. (`V01` qual., `V03` resolved `AUTH-001`) | **`Partially addressed`** | `AUTH-001` **did** authorize execution (`REVISION-PROPOSALS.md` §1); 3 defects remain: misclassified as `D02–D13`, sole `[D13]` attribution, `FRM-I5` narrowing & `GLOSSARY` lag (`CF11`/`CF19`/`DN-05`). | TCR-03 |
| `CS-REV-001-CF27` | `C01-F006` | Subst. / `Low` *(`Med` diss.)* | `D06/07/08`/`CR-29` | `V03` Part. (`V01` concur) | **`Partially addressed`** | Phase 6 vs `ADJ-04` & ID deferral fixed; `ADJ-04` Table 17 `Consolidate` omits `Agent`, `ADJ-11` scrutiny & `original claims`/`dissent` (`CF30`). | TCR-02 |
| `CS-REV-001-CF28` | `C01-F010`, `C03-F008` *(P1/P2)* | Subst. / `Low` *(`Med` diss.)* | `D07/08/11`/`CR-30`; `D31`/`CR-18` | `V03` Part. (`V01/02` concur) | **`Partially addressed`** *(P1 Ver./P2 Part.)* | P1 link fixed (adjacent `POR-03` Row 13 ref in `CF20`); P2 open: `INT-04` omits `authority`/`INT-05` (`CF29`), `paused` barrier (`CF07`), checkpoint custody (`CF13`), orphaned `Decision Escalation Record` (`CF20`). | TCR-02 |
| `CS-REV-001-CF29` | `C05-F006` | Subst. / `Low` *(`Med` diss.)* | `D11 Q18`/`CR-31` | `V03` Ver. (`V02` concur) | **`Verified addressed`** | `INT-12` L676 faithful (`ADJUDICATION-REGISTER.md` stale body text logged in §5 hygiene). | TCR-03 |
| `CS-REV-001-CF30` | `C01-F016`, `C05-F007` | Subst. / `Low` | `D06/08`/`CR-32` | `V03` Ver. | **`Verified addressed`** | `ADJ-08` `"disposition"` → `"resolution"` fixed cleanly. | TCR-01 |
| `CS-REV-001-CF31` | `C01-F017` (a), `C04-F009` | Subst. / `Low` | `D10`/`CR-33` | `V03` Ver. (`XC01` re-check) | **`Verified addressed`** | `§13` heading → `"review handoff"`. | TCR-03 |
| `CS-REV-001-CF32` | `C04-F008`, `C01-F017` (b) | Subst. / `Low` *(`C05` diss.)* | `D08/10/11/13`/`CR-34,42` | `V03` Part. (`V02` qual. boundary w/ Reg.) | **`Partially addressed`** *(boundary w/ Reg.)* | Original 4 omissions fixed, but fresh drift (`CF31`) + materially false `§0.2`/`App. A` `D04`/`D20` statement (`CF12`). **`CR-34` editorial equivalence REJECTED.** | TCR-03 |
| `CS-REV-001-CF33` | `C03-F009` | Subst. / `Low` | `D30`/`CR-17` | `V03` Part. (`V01` concur) | **`Partially addressed`** | Core `D30` `TAX-02/05/06`/`TAX-I1–I4` faithful; missing taxonomy version ID (`CF21`), missing `POR-03`/`01`/`09` home (`CF20`), `§0.2`/`App. A` `D04`/`D20` & phantom `[D30]` (`CF12`/`CF31`). | TCR-01 |
| `CS-REV-001-CF34` | `C05-F008` | Subst. / `Low` | `D08 §2`/`CR-35` | `V03` Ver. (`XC01` re-check) | **`Verified addressed`** | `ADJ-07` restores `D08 §2` phrasing verbatim. | TCR-02 |
| `CS-REV-001-CF35` | `C05-F009` | Subst. / `Low` | `D11 Q19.8`/`CR-36` | `V03` Ver. (`XC01` re-check) | **`Verified addressed`** | `INT-I8` restores `D11 Q19.8` clause verbatim. | TCR-02 |
| `CS-REV-001-CF36` | `C01-F013` | Subst. / `Low` | `D02`/`CR-37` | `V03` Ver. (`XC01` re-check) | **`Verified addressed`** | `MOD-02` restores `"reveal cross-boundary defects"`. | TCR-02 |
| `CS-REV-001-CF37` | `C01-F014` | Subst. / `Low` | `D02`/`CR-38` | `V03` Ver. (`V01` concur) | **`Verified addressed`** | `MOD-03` two-sentence split; **`CR-38` editorial equivalence VERIFIED.** | TCR-02 |
| `CS-REV-001-CF38` | `C01-F015` | Subst. / `Low` | `D06 §3`/`CR-39` | `V03` Ver. (`V02` concur) | **`Verified addressed`** | `FND-06` restores `"such as"`. | TCR-02 |

---

## 2. Track A — Authority, Decisions (`30/30`), Proposals (`21/21`), Change Register (`42/42`), Modality & Glossary

### 2.1 Authoritative Decisions (`D02`–`D13` Preserved + `D14`–`D31` `18/18` Fidelity)
- **Live Drift Verified (`A0`):** `30/30` resolution comments (`#2`–`#31`) and Map `#1` (`open`) confirmed `0` drift vs pinned `reviews/run-001/revision/SOURCE-MANIFEST.json`.
- **`D02`–`D13` Retained Intent & Scoped Supersession:** Preserved except `D30` expressly supersedes ONLY `D04`'s third-party-only limit in `Invalid External Dependency`, `D20` refines/narrows `D04`'s `Grounding gap`, `D23 Q12` reformulates `D10` `VAL-I5`, and `D31` confirms `D11 Q7`. Open items on `D02`–`D13`: `D03 Q7` (`CF17`, settled fidelity), `D04`/`D20` (`CF12`), `D09` (`CF25` settled / `CF26` minor optional check), `D12 Q2` (`CF16`), `D13 Q19 #5` (`CF11`/`DN-05`).
- **`D14`–`D31` (`18/18`):** Confirmed **`5` `faithful`** (`D17`, `D18`, `D19`*[2 tracked seams]*, `D22`*[3 tracked seams]*, `D23`*[3 tracked seams]*), **`12` `partial`** (`D14`, `D15`, `D16`, `D20`, `D21`, `D24`, `D26`, `D27`, `D28`, `D29`, `D30`, `D31`), **`1` `divergent`** (**`D25`** — 2 direct literal `VAL-14` regressions + `Unknown` non-monotonicity + circular `VAL-05`).

### 2.2 `42/42` Change Register Entries & `21/21` Fidelity Proposals (`CR-19`–`CR-39`)
- **`42/42` CR Accounting:** `CR-01`–`CR-18` (`18` decisions `D14`–`D31`) + `CR-19`–`CR-39` (`21` fidelity proposals) + `CR-40`–`CR-41` (`2` investigations `INV-01`/`INV-02`) + `CR-42` (`1` header/`§0.3`/`App. A`/`§13`/glossary sync) = **`42/42`** (`PLAN.md` §4 `"CR-01–CR-41"` confirmed exact off-by-one typo overlooking `CR-42`).
- **`21/21` Fidelity Proposals (`CR-19`–`CR-39`):**
  - **Cleanly applied (`12/21`):** `CR-20` (`CF13`), `CR-25` (`CF21`), **`CR-27`** (`CF24` P1 — raw SHAs now verified in A1!), `CR-30` (`CF28` P1), `CR-31` (`CF29`), `CR-32` (`CF30`), `CR-33` (`CF31`), `CR-35` (`CF34`), `CR-36` (`CF35`), `CR-37` (`CF36`), **`CR-38`** (`CF37` — editorial equivalence verified!), `CR-39` (`CF38`).
  - **Partial / Regressed (`9/21`):** `CR-19` (`ADJ-01` dropped `Prefer`), `CR-21` (narrow checkpoint parenthetical + `POR-07`), `CR-22` (`VAL-02` `|A|=0` + `GLOSSARY` `|A|>=1`), `CR-23` (`VAL-04`/`15` `"unresolved"` + `FND-07` `unestablished` + `Dispute Outcome`), `CR-24` (taxonomy version ID + `POR-03` + `EVA-06`), **`CR-26`** (`PRO-09` `"accounted for"` → `Completed` regression), `CR-28` (`CF26` `[D13]` misattribution + `FRM-I5` narrowing + `GLOSSARY` lag), `CR-29` (`ADJ-04` `Consolidate` omissions), **`CR-34`** (**editorial equivalence REJECTED** — phantom `[D30]`, `D26→MOD-04`, `§0.2`/`App. A` `D04`/`D20` error).

### 2.3 `D26` Modality Migration & `GLOSSARY.md` Exact Partition Audit
- **`CHANGE-REGISTER.md` §5 Refuted:** Author's `"95/96 unmarked retained"` and `"0 unresolved modality"` claims are refuted by `EPI-03` (untracked `should…where applicable → MUST…where possible`), `ADJ-01` (`Prefer` → declarative), `PRO-09`, `VAL-14`, `FRM-I5`, `POR-02`, and `§0.2` L25/27/31. No author-claimed editorial immateriality is presumed independent (`CR-38` independently verified; `CR-34` independently rejected).
- **Exact `GLOSSARY.md` B1 → B2 Diff (Directly Recomputed in A0 from Git Blobs `bcd4ddda` → `7be43fd5`):**
  - B1: `244` concepts → B2: `404` concepts (`+160` net).
  - **Exact partition established:** **`160` added, `0` removed, `16` modified, `228` unchanged** (closing Run 002's `Unestablished` exact-partition limit!).
  - **All `9` verified B2 `GLOSSARY.md` vs `SPECIFICATION.md` divergences confirmed** (`Superseded`/`Superseding Decision`, `Validation Result` `|A|>=1`, `Formalization Invariant`, `Review Completion`/`Stopping Reason`, `Collective Sealing Barrier` `paused`, orphaned `Decision Escalation Record`/`Dissent Record`, missing `Participant`/`Material Risk`, reverse lag on `Referral Eligibility`, plus minor `Conformance Assessment` & `Unresolved Claim Rate` notes).

---

## 3. Bounded Primary-Source Fact Lookups (`4/10` API Calls Used) & `INV-01` / `INV-02` Adjudication

Per `CS-ADJ-002-PLAN-v1` §6 (budget cap: `10` read-only lookups across adjudication), this Primary Adjudicator executed **2 targeted upstream GitHub repository verifications (`4` read-only `gh api` calls, `4/10` budget)** strictly to close `INV-01`'s previously `Unestablished` raw commit SHA/blob/SHA-256 provenance gap:

| Lookup | Source / Endpoint (Read-Only `gh api`) | Observed Version / Commit / Timestamp | Verified Result vs `INV-01` §2.2 | Limitations & Fact vs Design Boundary |
| --- | --- | --- | --- | --- |
| **1–2** (`agentskills`) | `repos/agentskills/agentskills/commits/217be548...` & `contents/docs/specification.mdx?ref=217be548...` | Commit `217be548739f21d6008915c29aefe320ea1a90af` (`2026-08-04T22:52:17Z`), blob `d9a2db099d905da8b879a5c6f996728073985279`, `7,166 B`, SHA-256 `b9079c0c10b7930e8c6a20ff2bc10cda2a3343c55185120e3f1116a1a529b220` | **EXACT MATCH (blob & SHA-256).** Verbatim L237: `"Keep file references one level deep from SKILL.md. Avoid deeply nested reference chains."` Verbatim L247: `skills-ref validate` checks only `SKILL.md` frontmatter & naming. | **Fact established:** raw SHA/date/quotes authentic, and `"one level deep"` is advisory reference-chain hop-depth guidance. **Design choice separated:** does NOT authorize `§13.1` `"documented co-installation"` or bypass `CF24`'s `Seek decision` contingency (`DN-06a`). Live HTML `agentskills.io` not re-fetched. |
| **3–4** (`wayfinder`) | `repos/mattpocock/skills/commits/61703f8f...` & `contents/skills/engineering/wayfinder/SKILL.md?ref=61703f8f...` | Commit `61703f8f71d668e40369940cc95e0d758d02e67b` (`2026-12-17T09:23:43Z`), blob `86c3ccac5f012d064e195a169c8d4995c8d8adaf`, `12,452 B`, SHA-256 `b607096a028c2c22e51d332beca34f31ae03c51a52d2e4c6aed3a2e7561ac514` | **EXACT MATCH (blob & SHA-256).** Commit message `"wayfinder: a map isn't done until Not yet specified is empty (#1621)"` confirmed pre-`D11`/pre-`B1`. | **Fact established:** raw SHA/date/blob/SHA-256 authentic (`CF24` P1 upgraded to `Verified addressed`). |

- **`INV-01` Reconciled Verdict:** Factual upstream pins & quotes **independently corroborated** (including raw GitHub commit SHAs/blobs/SHA-256s); **`INV-01` §2.5 normative/design conclusion REFUTED** (`§13.1` `"documented co-installation"` contradicts `POR-02`/`POR-10` AND bypassed `CF24`'s `Seek decision` contingency → `CF15` / `X03` / `DN-06a`).
- **`INV-02` Reconciled Verdict:** Substantively corroborated as dated (`2026-12-28`) vendor-documentation context with `V02`'s Claude Code `blockReadsOutsideWorkingDirectories` qualification; raw HTTP headers/ETags/digests and live runtime harness isolation remain **Unestablished** (and `INV-02` never certifies actual isolation or adapter conformance).

---

## 4. Actual `Evidence Reuse Assessment` Reconciliation (`CS-PT-001` / `VP-001 v2`)

- **Zero B1 coverage or assurance credit granted** under `VP-001 v2` / `CS-PT-001`: B2 was examined freshly across all `200/200` numbered units, `9/9` structural sections, `36/36` tables, `5/5` families/`17/17` classes, and `404` glossary concepts (`0` B1 substitution).
- Author-nominated reuse **rejected** for `EPI-03` (mutated!), `POR-01`, `EVA-05/09/11`, `FRM-05`, and `INV-01` §2.5. Correction verification evidence on B2 (`CS-REVAL-001`) is successor-specific B2 evidence, NOT reuse of B1 assurance. Zero prior Risk Acceptance records or Validation Results exist to transfer (`B1` & `B2` remain **`Not evaluated`**).

---

## 5. Immutable Historical-Record Hygiene Errata (Logged Outside Protected Records)

No protected historical files were modified. Four verified minor historical bookkeeping discrepancies are preserved here for audit completeness:
1. `reviews/run-001/adjudication/ADJUDICATION-REGISTER.md` `CF29`: Summary Table L56 accurately records A2 `uphold` / `Low (dissent preserved: Med)`, while body text L314–317 retains stale A1 text.
2. `reviews/run-002/PLAN.md` §4: `"CR-01–CR-41"` is an exact off-by-one reference typo overlooking `CR-42` (`18+21+2=41`, vs actual `42` entries in `CHANGE-REGISTER.md`).
3. `reviews/run-001/adjudication/REVISION-PROPOSALS.md` §1 footer: says `"19"` standalone CFs while enumerating `20` standalone CFs + `CF01[sub-3]` = `21` table rows exact.
4. `reviews/run-001/revision/CHANGE-REGISTER.md` `CR-42` item 5: says `"ONLY the 4 targeted glossary updates"` while listing `5`–`6` updated glossary entries + `1` added (`CHANGE-IMPACT-ASSESSMENT.md` says `"+1 new, 5 updated vs D31"`).

---

*End of Provisional A1 Seal — `PREDECESSOR-RECONCILIATION-REGISTER.md`. Frozen prior to A2 parallel independent challenge (`TCR-01`, `TCR-02`, `TCR-03`). **Validation Gate Status: Not evaluated.***
