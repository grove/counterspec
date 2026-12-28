# Review Run 001 — Consolidated Findings Catalog (`CS-REV-001`)

**Run ID:** `CS-REV-001`  
**Review Baseline:** `CS-REV-001-B1` (`SPECIFICATION.md` commit `0b403909742a59febb2db633eb16c2673075a924`, blob `626f06f5e55df0507c09931c59cceee4e9d040f0`)  
**Review Plan / Policy:** `CS-REV-001-PLAN-v1` / `VP-001 v1` (authorized by `CS-REV-001-AUTH-001`, commit `4a9aa06f4b9b5c17d776f7b1926f4640c5e2c609`)  
**Sealed Phase 3 Originals:** Commit `4e3199e40a6a8fc2d9a32f00226fc9e7dad3c244` (`CS-REV-001-CP1`) — **53 original findings** (`C01`: 17, `C02`: 9, `C03`: 9, `C04`: 9, `C05`: 9)  
**Phase 5 Cross-Examination:** Commit `5d2834f5d35c9543de4aa24ebe2615ef183b2829` (`XE01`) — **130 independent peer scrutinies** covering **53 / 53 (100%)** original findings (`>= 2` peers per finding); **0** post-disclosure new findings  
**Consolidation Result:** **38 independently adjudicable Consolidated Findings (`CS-REV-001-CF01`–`CF38`)** preserving all 53 original IDs, distinct manifestations, exact normalized line locators, causal links, and every point of reasoned dissent.  
**Adjudication / Validation Status:** **Not adjudicated; Validation Gate Not evaluated.** All dispositions below are **proposed** for downstream adjudication and owner decision only (`PRO-03` Phase 6).

---

## 1. Original-to-Consolidated Traceability Matrix (53 / 53 Original Findings)

Every sealed Phase 3 finding is preserved verbatim in `originals/` and mapped below without deletion. Three compound findings (`C01-F017`, `C03-F003`, `C03-F006`) are split across two Consolidated Findings per `FND-01` (and explicit Phase 5 peer recommendations) so each independently adjudicable concern receives dedicated adjudication.

| Original ID | Critic | Orig. Severity | Peer Scrutineers (Phase 5) | Consolidated ID(s) | Convergence / Link Type |
| --- | --- | --- | --- | --- | --- |
| `CS-REV-001-C01-F001` | C01 | high | C03 (qualified), C04 (qualified) | `CF11` | Pre-disclosure convergence (`C05-F004`) |
| `CS-REV-001-C01-F002` | C01 | high | C03 (verified), C04 (verified) | `CF01` | Pre-disclosure convergence (`C03-F004`, `C05-F001`) |
| `CS-REV-001-C01-F003` | C01 | high | C02 (verified), C03 (verified), C04 (qualified) | `CF08` | Pre-disclosure convergence (`C02-F009`) |
| `CS-REV-001-C01-F004` | C01 | medium | C03 (verified), C04 (verified) | `CF19` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C01-F005` | C01 | medium | C03 (verified), C04 (verified) | `CF14` | Pre-disclosure convergence (`C03-F006a`, `C04-F005`) |
| `CS-REV-001-C01-F006` | C01 | medium | C02 (qualified), C03 (qualified), C04 (verified) | `CF27` | Unique specialist discovery (qualified dissent) |
| `CS-REV-001-C01-F007` | C01 | medium | C02 (verified), C03 (verified), C04 (verified) | `CF18` | Unique specialist discovery (3-peer verified) |
| `CS-REV-001-C01-F008` | C01 | medium | C03 (verified), C04 (verified) | `CF09` | Pre-disclosure convergence (`C02-F003`, `C03-F003b`) |
| `CS-REV-001-C01-F009` | C01 | medium | C03 (qualified), C04 (verified) | `CF12` | Pre-disclosure convergence (`C05-F003`) |
| `CS-REV-001-C01-F010` | C01 | medium | C03 (qualified), C04 (verified) | `CF28` | Partial pre-disclosure convergence (`C03-F008`) |
| `CS-REV-001-C01-F011` | C01 | medium | C03 (verified), C04 (verified) | `CF16` | Pre-disclosure convergence (`C03-F005`) |
| `CS-REV-001-C01-F012` | C01 | medium | C03 (verified), C04 (verified) | `CF13` | 3-critic pre-disclosure convergence (`C04-F006`, `C05-F005`) |
| `CS-REV-001-C01-F013` | C01 | low | C03 (qualified), C04 (verified) | `CF36` | Unique specialist discovery (2-peer verified/qualified) |
| `CS-REV-001-C01-F014` | C01 | low | C03 (qualified), C04 (verified) | `CF37` | Unique specialist discovery (2-peer verified/qualified) |
| `CS-REV-001-C01-F015` | C01 | low | C03 (verified), C04 (verified) | `CF38` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C01-F016` | C01 | low | C03 (verified), C04 (verified) | `CF30` | Pre-disclosure convergence (`C05-F007`) |
| `CS-REV-001-C01-F017` | C01 | low | C03 (qualified), C04 (verified) | `CF31`, `CF32` | Split: heading (`C04-F009`) + `§0.3` crosswalk (`C04-F008`) |
| `CS-REV-001-C02-F001` | C02 | high | C01 (qualified), C03 (verified), C05 (verified) | `CF02` | Pre-disclosure convergence (`C03-F002`) |
| `CS-REV-001-C02-F002` | C02 | high | C01 (verified), C03 (verified), C04 (verified), C05 (verified) | `CF03` | Unique specialist discovery (4-peer verified!) |
| `CS-REV-001-C02-F003` | C02 | medium | C01 (verified), C05 (verified) | `CF09` | Pre-disclosure convergence (`C01-F008`, `C03-F003b`) |
| `CS-REV-001-C02-F004` | C02 | medium | C01 (verified), C03 (verified), C05 (verified) | `CF17` | Unique specialist discovery (3-peer verified; overturned C01-R6) |
| `CS-REV-001-C02-F005` | C02 | medium | C01 (qualified), C04 (qualified), C05 (qualified) | `CF25` | Unique specialist discovery (3-peer class qualification) |
| `CS-REV-001-C02-F006` | C02 | medium | C01 (verified), C05 (verified) | `CF22` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C02-F007` | C02 | medium | C01 (qualified), C03 (qualified), C05 (verified) | `CF26` | Unique specialist discovery (3-peer verified/qualified) |
| `CS-REV-001-C02-F008` | C02 | medium | C01 (verified), C03 (verified), C05 (verified) | `CF23` | Unique specialist discovery (3-peer verified) |
| `CS-REV-001-C02-F009` | C02 | medium | C01 (verified), C05 (verified) | `CF08` | Pre-disclosure convergence (`C01-F003`) |
| `CS-REV-001-C03-F001` | C03 | high | C01 (verified), C02 (verified), C05 (verified) | `CF04` | Unique specialist discovery (3-peer verified) |
| `CS-REV-001-C03-F002` | C03 | high | C02 (verified), C05 (verified) | `CF02` | Pre-disclosure convergence (`C02-F001`) |
| `CS-REV-001-C03-F003` | C03 | high | C02 (verified), C05 (verified) | `CF07`, `CF09` | Split per `FND-01`: Part (a) unique (`CF07`); Part (b) converges (`CF09`) |
| `CS-REV-001-C03-F004` | C03 | high | C02 (verified), C05 (verified) | `CF01` | Pre-disclosure convergence (`C05-F001`, `C01-F002`) |
| `CS-REV-001-C03-F005` | C03 | medium | C02 (verified), C05 (verified) | `CF16` | Pre-disclosure convergence (`C01-F011`) |
| `CS-REV-001-C03-F006` | C03 | medium | C02 (verified), C05 (verified) | `CF14`, `CF15` | Split per `FND-01`: Part (a) converges (`CF14`); Part (b) unique (`CF15`) |
| `CS-REV-001-C03-F007` | C03 | medium | C02 (verified), C04 (verified), C05 (verified) | `CF20` | Pre-disclosure convergence (`C04-F007`) |
| `CS-REV-001-C03-F008` | C03 | low | C02 (qualified), C04 (verified), C05 (qualified) | `CF28` | Partial pre-disclosure convergence (`C01-F010`) |
| `CS-REV-001-C03-F009` | C03 | low | C01 (qualified), C02 (verified), C04 (verified), C05 (verified) | `CF33` | Unique specialist discovery (4-peer verified/qualified; updated C01-R9) |
| `CS-REV-001-C04-F001` | C04 | high | C01 (verified), C02 (verified), C03 (verified), C05 (verified) | `CF06` | Unique specialist discovery (4-peer verified on internal baseline) |
| `CS-REV-001-C04-F002` | C04 | medium | C02 (qualified), C03 (qualified), C05 (qualified) | `CF24` | Unique specialist discovery (external `agentskills.io` premise bounded) |
| `CS-REV-001-C04-F003` | C04 | high | C02 (verified), C03 (qualified), C05 (verified) | `CF10` | Unique specialist discovery (severity dissent `high` vs `medium`) |
| `CS-REV-001-C04-F004` | C04 | medium | C02 (verified), C05 (verified) | `CF21` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C04-F005` | C04 | medium | C02 (verified), C05 (verified) | `CF14` | Pre-disclosure convergence (`C01-F005`, `C03-F006a`) |
| `CS-REV-001-C04-F006` | C04 | medium | C02 (verified), C05 (verified) | `CF13` | 3-critic pre-disclosure convergence (`C01-F012`, `C05-F005`) |
| `CS-REV-001-C04-F007` | C04 | medium | C02 (verified), C05 (verified) | `CF20` | Pre-disclosure convergence (`C03-F007`) |
| `CS-REV-001-C04-F008` | C04 | low | C02 (verified), C05 (qualified) | `CF32` | Partial pre-disclosure convergence (`C01-F017` crosswalk half) |
| `CS-REV-001-C04-F009` | C04 | low | C01 (verified), C02 (verified), C05 (verified) | `CF31` | Pre-disclosure convergence (`C01-F017` heading half) |
| `CS-REV-001-C05-F001` | C05 | high | C01 (verified), C02 (verified), C04 (verified) | `CF01` | Pre-disclosure convergence (`C03-F004`, `C01-F002`) |
| `CS-REV-001-C05-F002` | C05 | high | C01 (verified), C02 (verified), C03 (verified), C04 (verified) | `CF05` | Unique specialist discovery (4-peer verified!) |
| `CS-REV-001-C05-F003` | C05 | high | C01 (verified), C02 (qualified/dissent), C04 (qualified) | `CF12` | Pre-disclosure convergence (`C01-F009`) |
| `CS-REV-001-C05-F004` | C05 | medium | C01 (verified), C04 (qualified) | `CF11` | Pre-disclosure convergence (`C01-F001`) |
| `CS-REV-001-C05-F005` | C05 | medium | C01 (verified), C04 (verified) | `CF13` | 3-critic pre-disclosure convergence (`C01-F012`, `C04-F006`) |
| `CS-REV-001-C05-F006` | C05 | medium | C01 (verified), C04 (verified) | `CF29` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C05-F007` | C05 | low | C01 (verified), C04 (verified) | `CF30` | Pre-disclosure convergence (`C01-F016`) |
| `CS-REV-001-C05-F008` | C05 | low | C01 (verified), C04 (verified) | `CF34` | Unique specialist discovery (2-peer verified) |
| `CS-REV-001-C05-F009` | C05 | low | C01 (verified), C04 (verified) | `CF35` | Unique specialist discovery (2-peer verified) |

---

## 2. Consolidated Findings Summary Table (`CF01`–`CF38`)

Severity below reports **Severity If Valid** (consequence if valid, distinct from certainty). Where critics differed, the full range is shown without forcing consensus. Under `VP-001 v1` §3, unresolved substantiated applicable **Critical** or **High** defects block validation (no high-risk acceptance exception in `VP-001 v1`), while **Medium** defects require verified correction or documented policy-permitted risk acceptance. Zero findings were rated `Critical`.

| ID | Title | Contributing Originals | Primary Class(es) | Evidential State | Severity If Valid (Range / Consensus) | Priority | Linked Decision Need / Proposed Action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `CF01` | AI specification-author overlap in Consolidation, Adjudication, & Gate Evaluation; `ADJ-01` `"its author"` & missing `Evaluator` role | `C05-F001`, `C03-F004`, `C01-F002` | Goal displacement; Underconstraint; Ambiguity | `substantiated` | **`high`** (unanimous) | `high` | `DN-01` (`Seek decision`) |
| `CF02` | Unreconciled successor-snapshot (`S1→S2`) revalidation trilemma (`MOD-06`/`VAL-07`/`IND-02`) & author self-revalidation (`ADJ-08`) | `C02-F001`, `C03-F002` | Omission / Contradiction (qualified); Underconstraint | `substantiated` | **`high`** (unanimous) | `high` | `DN-02` (`Seek decision`) |
| `CF03` | Framing-dependent gate contradiction (`Fail` vs `Unresolved` & waivability) between `Substantiated` `Grounding gap`/meta-uncertainty and `Insufficient` semantics | `C02-F002` | Contradiction; Imprecision | `substantiated` | **`high`** (unanimous, 5/5) | `high` | `DN-03` (`Seek decision`) |
| `CF04` | Unspecified gate, evidential, & progress semantics for preserved `Reasoned Dissent` and unresolved `Evidence Conflicts` (`§9 VAL`) | `C03-F001` | Underconstraint; Omission; Missing progress property | `substantiated` | **`high`** (unanimous) | `high` | `DN-04` (`Seek decision`) |
| `CF05` | No authority boundary or dispute rule for assigning or downgrading Finding `Severity` despite `Severity` controlling `VAL-05` blocking | `C05-F002` | Goal displacement; Omission; Underconstraint | `substantiated` | **`high`** (unanimous, 5/5) | `high` | `DN-05` (`Seek decision`) |
| `CF06` | Missing mode-specific evidential standard for establishing `Context Isolation` (`IND-02`/`POR-06`/`VAL-04`/`VAL-07`) | `C04-F001` | Grounding gap; Imprecision; conditional Infeasibility | `substantiated` (internal baseline) | **`high`** (`medium–high` per C02) | `high` | `DN-06` (`Seek decision`) |
| `CF07` | Default Validation Policy (`VAL-07`) omits any minimum scope-coverage adequacy floor over declared `Review Scope` | `C03-F003` (Part a) | Underconstraint; Omission | `substantiated` | **`high`** (`C03`, `C02`, `C05`) | `high` | `DN-07` (`Seek decision`) |
| `CF08` | Undefined `"non-author"` critic identity boundary for AI-drafted specs (`IND-02(2)` vs `IND-03`) & adopted-revision critics (`ADJ-06`) | `C01-F003`, `C02-F009` | Ambiguity; Imprecision | `substantiated` | **`high` / `medium`** (dissent: `C01`/`C03` high vs `C02`/`C04`/`C05` medium) | `high` | `DN-08` (`Seek decision`) |
| `CF09` | Incomplete `VAL-05` default blocking matrix (`Fail` vs `Unresolved`, missing qualifiers, `Critical`+`Insufficient`, persistent `Unknown`, `Low`+`Defer`) | `C01-F008`, `C02-F003`, `C03-F003` (Part b) | Imprecision; Omission | `substantiated` | **`medium`** (`medium–high` per C02/C03) | `high` | `DN-09` (`Seek decision`) |
| `CF10` | Unspecified storage & publication boundary between public monorepo `evaluation/` (`POR-09`/`POR-13`) and withheld Held-Out Corpus / Reference Assessments | `C04-F003` | Grounding gap; Omission | `substantiated` | **`high` / `medium`** (dissent: `C04` high vs `C03` medium; `C02`/`C05` med–high) | `medium` | `DN-10` (`Seek decision`) |
| `CF11` | Inconsistent normative modality (`§0.2` uppercase `MUST`/`SHOULD`/`MAY` vs ~84% unmarked requirements and 0/52 invariants) | `C01-F001`, `C05-F004` | Ambiguity; Imprecision (dissent: Policy misapplication) | `substantiated` | **`medium` / `high`** (dissent: `C03`/`C04`/`C05` med vs `C01` high) | `high` | `DN-11` (`Seek decision`) |
| `CF12` | Ambiguity of `"cannot override non-waivable conditions"` (`VAL-I5`) regarding `Proceed Authorization` (`VAL-03`) & adapted-policy `Critical` defects | `C05-F003`, `C01-F009` | Ambiguity (dissent: Policy misapplication) | `substantiated` | **`medium` / `low–med` / `high`** (dissent: `C05` high, `C01`/`C04` med, `C02` low–med) | `medium`–`high` | `DN-12` (`Seek decision`) |
| `CF13` | `POR-12` weakens mandatory 4-category adapter conformance requirement (`D12 Q17`: `Require` → `Evidence should cover`) | `C01-F012`, `C04-F006`, `C05-F005` | Incorrect requirement | `substantiated` | **`medium`** (unanimous, 5/5) | `medium` | Fidelity fix under `D12 Q17` (`Revise specification`) |
| `CF14` | Missing canonical target representations in `POR-03` for required portable artifacts & overstated `§13.1` row 1 claim | `C01-F005`, `C03-F006` (Part a), `C04-F005` | Omission; Unsupported inference; Grounding gap | `substantiated` | **`medium`** (unanimous, 5/5) | `medium`–`high` | `DN-13` (`Seek decision`) |
| `CF15` | Phase-3 context-isolation custody hazard for cross-harness `Review Checkpoints` (`POR-06`, `POR-08`, `PRO-09`) | `C03-F006` (Part b) | Underconstraint; Omission | `substantiated` | **`medium`** (unanimous) | `medium` | `Revise specification` (owner auth) |
| `CF16` | Editorial / non-semantic change exemption (`MOD-06`/`VAL-10`) lacks authority/independence rules & successor `Validation Record` binding (`VAL-I1`/`VAL-12`) | `C01-F011`, `C03-F005` | Imprecision; Underconstraint; Omission | `substantiated` | **`medium`** (unanimous, 5/5) | `medium` | `DN-02` (sub-item) / `Seek decision` |
| `CF17` | Vacuous `Pass` in gate aggregation (`VAL-02`/`VAL-I2`) when applicable mandatory conditions = ∅ & missing `Not Applicable` guard on `VAL-04`/`VAL-I5` | `C02-F004` | Vacuity; Underconstraint | `substantiated` | **`medium`** (unanimous) | `medium` | `Revise specification` (aligned w/ `D10`) |
| `CF18` | Overloading of `"unresolved"` across `§5`/`§7`/`§8`/`§9` and direct status conflict in `ADJ-10` | `C01-F007` | Terminology inconsistency; Ambiguity | `substantiated` | **`medium`** (unanimous) | `medium` | `Revise specification` (owner auth) |
| `CF19` | Undefined logical semantics and state space of `Acceptance Status` across the six `Specification Item` types (`MOD-04`, `MOD-05`) | `C01-F004` | Imprecision; Ambiguity | `substantiated` | **`medium`** (unanimous) | `medium` | `DN-14` (`Seek decision`) |
| `CF20` | Versioned `Defect Taxonomy` (`TAX-02`) & canonical `GLOSSARY.md` omitted from `POR-11` `Release Manifest`, `POR-07`/`POR-08`, `FND-02`, `POR-13`, & `EVA-06` | `C03-F007`, `C04-F007` | Grounding gap; Omission | `substantiated` | **`medium`** (`low–med` per C02/C05) | `medium` | `Revise specification` (owner auth) |
| `CF21` | Evaluation `Conformance Assessment` (`EVA-08` & Glossary) omits later Portability & Formalization invariants (`POR-I1`–`I8`, `FRM-I1`–`I8`) | `C04-F004` | Grounding gap; Omission | `substantiated` | **`medium`** (unanimous) | `medium` | `Revise specification` (aligned w/ `D12`/`D13`) |
| `CF22` | State-machine contradiction between `PRO-09` stopping reasons, `GLOSSARY.md` `Review Completion`, and `PRO-I6` | `C02-F006` | Contradiction; Terminology inconsistency | `substantiated` | **`medium`** (unanimous) | `medium` | `Revise specification` (aligned w/ `D07`) |
| `CF23` | Run-level vs per-critic `Disclosure Boundary` ambiguity when remediating coverage gaps in further Review Rounds (`IND-04`/`PRO-03`/`PRO-08`/`PRO-I2`) | `C02-F008` | Ambiguity; conditional Contradiction | `substantiated` | **`medium`** (unanimous) | `medium` | `DN-15` (`Seek decision`) |
| `CF24` | Unpinned external normative dependencies (`agentskills.io`, Wayfinder `blob/main/`) & packaging tension between `POR-09` siblings and `POR-10` individual skill reuse | `C04-F002` | Invalid external dependency; Grounding gap; Omission | `substantiated` (Part 2 external premise conditional on C04 check) | **`medium`** (`low` for Part 1 alone) | `medium` (`high` per C04) | `Revise specification` (owner auth) |
| `CF25` | Temporal precondition tension between pre-review policy establishment (`VAL-01`/`VAL-05`) & post-review policy evolution (`VAL-11`) | `C02-F005` | Imprecision / Ambiguity (dissent vs Contradiction) | `substantiated` | **`medium`** (`low–med` per C05) | `medium` | `DN-12` / `Seek decision` |
| `CF26` | Vacuity-preservation asymmetry in `§12 FRM`: overapproximations admit spurious reachability/non-vacuity witnesses without symmetric `Witness Applicability Assessment` | `C02-F007` | Omission / Underconstraint (C02: Vacuity) | `substantiated` | **`medium` / `low–med`** (`C03`/`C05` low–med) | `medium` | `Revise specification` (aligned w/ `D13`) |
| `CF27` | Phase-boundary & identity ambiguity between Phase 6 `Finding Consolidation` (`PRO-03`), `Consolidate` disposition (`ADJ-04`), & `Consolidated Finding` IDs (`FND-01`/`FND-06`) | `C01-F006` | Ambiguity; Terminology inconsistency | `substantiated` | **`medium` / `low`** (dissent: `C01`/`C04` med vs `C02` low–med, `C03` low) | `low`–`medium` | `Revise specification` / defer ID syntax to `§13.1` |
| `CF28` | Unspecified link & divergent fields between `Decision Request` (`§6`/`§7`) & `Decision Referral` (`§10`), plus `INT-04` pre-adjudication timing overconstraint | `C01-F010`, `C03-F008` | Imprecision; Overconstraint | `substantiated` | **`medium` / `low`** (`C01`/`C04` med vs `C03`/`C02`/`C05` low) | `low`–`medium` | `Revise specification` (owner auth) |
| `CF29` | `INT-12` replaces `D11 Q18`'s general Wayfinder Map-Completion rule with a CounterSpec-specific `[MAP]` statement | `C05-F006` | Incorrect requirement; Omission | `substantiated` | **`medium` / `low`** (`C05`/`C04` med vs `C01` low) | `low`–`medium` | Fidelity fix under `D11 Q18` (`Revise specification`) |
| `CF30` | `ADJ-08` misclassifies `"established not applicable"` (`Finding Resolution`) as `"disposition"`, violating `FND-07`/`ADJ-I2` | `C01-F016`, `C05-F007` | Terminology inconsistency | `substantiated` | **`low`** (unanimous) | `low` | Fidelity fix (`Revise specification`) |
| `CF31` | `§13` heading misuses glossary-defined term `"Validation Handoff"` (`VAL-12`) for an unevaluated pre-review handoff | `C01-F017` (heading), `C04-F009` | Terminology inconsistency | `substantiated` | **`low`** (unanimous, 5/5) | `low` | Editorial fix (`Revise specification`) |
| `CF32` | Source-attribution & crosswalk omissions across `§0.3` row 13, `§13`, `MOD-06`, `§0.1`, & `§0` | `C04-F008`, `C01-F017` (crosswalk) | Grounding gap | `substantiated` | **`low`** (materiality dissent by `C05` on `§0`/`§0.1`) | `low` | Editorial fix (`Revise specification`) |
| `CF33` | `TAX-02` narrows `Invalid external dependency` to `"third-party"` (from `D04`), conflicting with `GLOSSARY.md` (`"external"`) | `C03-F009` | Terminology inconsistency (C03: Overconstraint) | `substantiated` | **`low`** (unanimous) | `low` | Owner confirmation to harmonize `D04`/`GLOSSARY` |
| `CF34` | `ADJ-07` distorts `D08 §2` (`"admission to the gate depends on policy"` vs qualification for passing gate result) | `C05-F008` | Incorrect requirement; Ambiguity | `substantiated` | **`low`** (unanimous) | `low` | Fidelity fix under `D08 §2` (`Revise specification`) |
| `CF35` | `INT-I8` drops owner-approved prohibition against `"silently claiming synchronization or assurance"` (`D11 Q19.8`) | `C05-F009` | Incorrect requirement | `substantiated` | **`low`** (unanimous) | `low` | Fidelity fix under `D11 Q19.8` (`Revise specification`) |
| `CF36` | `MOD-02` conflates `Finding` with `Specification Defect` (`"supply ... cross-boundary findings"`) & leaves cross-boundary scope anchor imprecise | `C01-F013` | Terminology inconsistency; Ambiguity | `substantiated` | **`low`** (unanimous) | `low` | Fidelity fix under `D02` (`Revise specification`) |
| `CF37` | Syntactic attachment ambiguity of `"until resolved"` in `MOD-03` from merging two `D02` sentences | `C01-F014` | Ambiguity | `substantiated` | **`low`** (`C03` borderline editorial) | `low` | Editorial fix under `D02` (`Revise specification`) |
| `CF38` | `FND-06` omits `"such as"` from `D06 §3` / `GLOSSARY.md`, turning illustrative `Finding Relationship` types into an ambiguous fixed 7-item list | `C01-F015` | Ambiguity; Imprecision | `substantiated` | **`low`** (unanimous) | `low` | Fidelity fix under `D06 §3` (`Revise specification`) |

---

## 3. Detailed Consolidated Finding Records (`CF01`–`CF38`)

*(All `SPECIFICATION.md` line numbers below are verified directly against commit `0b403909742a59febb2db633eb16c2673075a924`, blob `626f06f5e55df0507c09931c59cceee4e9d040f0`. Full original quotes, counterexamples, and self-falsifications are preserved verbatim in `originals/C01-original.md`–`C05-original.md` and `cross-examination/C01-xe01.md`–`C05-xe01.md`.)*

### Tier 1 — High-Severity Material Concerns (`CF01`–`CF10`)

#### `CS-REV-001-CF01` — AI Specification-Author Overlap in Phase 6 Consolidation, Adjudication, and Validation Gate Evaluation; `ADJ-01` `"its author"` & Missing `Evaluator` Role
- **Originals:** `C05-F001`, `C03-F004`, `C01-F002` (3-critic independent pre-disclosure convergence). **Scrutineers:** All 5 critics (`C01-XE01`, `C02-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`).
- **Verified Affected Units & Locators:** `PRO-02` (`L229`–`L238`), `PRO-03` Phase 6 (`L247`), `IND-02` (`L146`), `ADJ-01` (`L290`), `ADJ-04` (`L296`–`L306`), `VAL-03` (`L408`), `VAL-07` (`L426`), `VAL-09` (`L430`), `EVA-10` (`L373`, anti-self-grading asymmetry), `GLOSSARY.md` (`Adjudicator`, missing `Evaluator`), `missing_behavior`.
- **Consolidated Claim & Distinct Manifestations:**
  1. **Architectural Self-Grading Gap (`C05-F001`, `C03-F004`):** `IND-02` bars specification-author self-review in Phase 3 and `EVA-10` bars an evaluated agent from being the sole grader of its own results in evaluation, yet `PRO-02`, `ADJ-01`, `VAL-03`, and `VAL-09` impose no non-author boundary preventing an AI specification-author agent from controlling Phase 6 consolidation, unilaterally refuting/dismissing critics' findings as sole Adjudicator, and declaring mandatory conditions `Satisfied` → `Pass` as sole Validation Gate Evaluator (while solo *human* authors must remain permitted as `Authorized human` for intent/trade-offs/risk).
  2. **Role & Disclosure Omissions (`C03-F004`, `C05-F001`):** Neither `PRO-02` nor `GLOSSARY.md` defines a Validation Gate `Evaluator` role; `PRO-02` assigns Phase 6 `Finding Consolidation` to no role; `VAL-09` records `"evaluator"` without requiring disclosure of evaluator-author overlap.
  3. **Terminological Collision of `"its author"` (`C01-F002`):** `ADJ-01` (`"a contested finding's adjudicator is distinct from its author"`) uses `"author"` to mean originating Critic (`D08` §1), colliding with `"author"` = `Specification author` everywhere else—already producing a live divergent reading in `PLAN.md` §3 (`L63`: `"non-author assessor"`).
- **Cross-Examination Refinements & Preserved Dissent:**
  - `C02-XE01` updated its Phase 3 `Rejected #2` view after seeing the AI-agent-author vs solo-human-author distinction, and tightened `C05-F001`'s counterexample: an authoring Adjudicator reaches `Pass` directly via `Refuted` or materiality `Dismiss` (whereas `Insufficient` triggers `VAL-06` `Unresolved`).
  - `C02-XE01` and `C05-XE01` noted that `D08` §1 and `GLOSSARY.md` unambiguously establish `"its author"` = finding's author, meaning specification-author adjudication is a pure *Omission/Underconstraint* (compounded by `C01-F002`'s terminological collision).
- **Causal / Relationship Links:** `related-to` `CF02` (author self-revalidation), `CF04` (dissent bypass), `CF05` (ungoverned Severity downgrade), `CF08` (AI non-author definition), `CF16` (author editorial certification). *(Note by `C02-XE01`: `CF01` + `CF04` + `CF05` interact multiplicatively as a complete literal bypass chain around `IND-02` and `VAL-05`.)*
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (unanimous). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-01`).

#### `CS-REV-001-CF02` — Unreconciled Successor-Snapshot (`S1 → S2`) Revalidation Trilemma & Author Self-Revalidation
- **Originals:** `C02-F001`, `C03-F002` (2-critic independent pre-disclosure convergence). **Scrutineers:** `C01-XE01`, `C02-XE01`, `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `MOD-02` (`L54`), `MOD-06` (`L73`), `IND-02` (`L143`–`L147`), `IND-05` (`L166`), `PRO-08` (`L268`), `PRO-I1` (`L278`), `PRO-I2` (`L279`), `ADJ-06` (`L310`), `ADJ-08` (`L314`), `ADJ-I4` (`L329`), `VAL-04` (`L410`), `VAL-07` (`L426`), `VAL-10` (`L432`), `VAL-I1` (`L444`), `VAL-I7` (`L450`), `INT-07` (`L479`).
- **Consolidated Claim & Distinct Manifestations:**
  1. **Three-Horn Compositional Trilemma (`C02-F001`):** Remediating a blocking defect (`S1 → S2`) under the default whole-specification gate forces an unreconciled choice among Horn A (targeted `ADJ-08` verification + `S1` reuse → newly revised text gets zero isolated `IND-02` review, violating `VAL-04`/`VAL-07`, and `ADJ-08` sees prior verdict `F1`, colliding with `IND-02(3)`/`PRO-I2`), Horn B (focused fresh `IND-02` delta review of revised sections + `S1` reuse → contradicts `VAL-07`'s unqualified rule `"A focused review may support a bounded claim if the policy allows it, not whole-specification assurance"`), and Horn C (full fresh whole-spec `IND-02` rerun + separate `ADJ-08` check → nullifies `MOD-06`/`PRO-08` evidence reuse and diverges from `INT-07`'s typical lifecycle).
  2. **Ungoverned Author Self-Revalidation (`C03-F002`):** `ADJ-08` and `ADJ-I4` specify zero actor-independence constraint on who produces `Revalidation` evidence, literally permitting the editing specification author to self-certify S1→S2 fixes and claim zero regressions.
- **Cross-Examination Refinements & Preserved Dissent:** `C01-XE01` and `C05-XE01` concurred on `substantiated` and `high` severity/priority, while qualifying primary defect class from unconditional `Logical: Contradiction` to `Coverage: Omission` / `Semantic: Ambiguity` because Horn C (full fresh rerun) is logically satisfiable.
- **Causal / Relationship Links:** `related-to` `CF01`, `CF08` (`ADJ-06` revision-proposing critic), `CF16` (editorial-change horn), `CF23` (multi-round disclosure).
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (unanimous). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-02`) — directly needed before Run 001's own `B1 → B2` remediation cycle.

#### `CS-REV-001-CF03` — Framing-Dependent Gate Contradiction (`Fail` vs `Unresolved` & Waivability) Between `Substantiated` `Grounding gap` / Meta-Uncertainty Findings and Insufficient-Evidence Gate Semantics
- **Originals:** `C02-F002`. **Scrutineers:** ALL FOUR peers (`C01-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`) — unanimous independent verification.
- **Verified Affected Units & Locators:** `EPI-04` (`L85`), `EPI-07` (`L91`), `TAX-02` (`L123`–`L124`: `False assumption`, `Grounding gap`), `FND-01` (`L176`), `FND-03` (`L192`–`L198`), `FND-04` (`L203`–`L213`), `VAL-02` (`L398`), `VAL-05` (`L416`), `VAL-06` (`L424`), `VAL-07` (`L426`), `VAL-12` (`L436`), `VAL-I3` (`L446`), `FRM-10` (`L651`).
- **Consolidated Claim:** Encoding the exact same epistemic state—a Critical factual premise `A1` lacking supporting evidence while falsity is unestablished—as `False assumption` (`Evidential State = Insufficient`) triggers `VAL-06` → **`Unresolved`** (and potentially policy-permitted uncertainty acceptance), whereas encoding it as `Grounding gap` (`Evidential State = Substantiated`, since absent support satisfies `TAX-02`'s detection criterion and `FND-04` forbids lowering severity for uncertainty) triggers `VAL-05` → **non-waivable `Fail`**, colliding directly with `EPI-04`/`VAL-06`/`VP-001` §3 (`L55`). The identical meta-claim collapse affects `FND-01` `evidence conflict` and `uncertainty` findings.
- **Cross-Examination Refinements & Preserved Dissent:** `C05-XE01` explicitly updated its Phase 3 `C05-R09` after tracing C02's gate-level contradiction. `C04-XE01` and `C05-XE01` highlight a constructive owner design distinction: separating a *normative provenance-citation violation* (where a policy explicitly mandates citing a source → `Fail`) from *empirically unavailable external evidence* (`Unresolved`).
- **Causal / Relationship Links:** `related-to` `CF04`, `CF09`, `CF18`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (unanimous 5/5). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-03`).

#### `CS-REV-001-CF04` — Unspecified Gate, Evidential, and Progress Semantics for Preserved `Reasoned Dissent` and Unresolved `Evidence Conflicts`
- **Originals:** `C03-F001`. **Scrutineers:** `C01-XE01`, `C02-XE01`, `C05-XE01` — unanimous independent verification.
- **Verified Affected Units & Locators:** `EPI-01` (`L79`), `EPI-04` (`L85`), `FND-03` (`L192`–`L199`), `ADJ-02` (`L292`), `ADJ-03` (`L294`), `ADJ-10` (`L318`), `ADJ-I3` (`L328`), `VAL-02` (`L398`), `VAL-05` (`L412`–`L422`), `VAL-06` (`L424`), `VAL-09` (`L430`), `VAL-I3` (`L446`), `FRM-10` (`L651`), `missing_behavior`.
- **Consolidated Claim:** `§9 VAL` (`L392`–`L451`) and `D10` contain **zero** references to `Reasoned Dissent` or `Evidence Conflict` and omit dissent from `VAL-09` (`Validation Record`, patched ad hoc in `VP-001` §5 `L63`). Combined with `FND-03`'s four-state set lacking a contested-state rule, this produces a two-branch failure: (A) **Bypass** — an Adjudicator marks a contested Critical finding `Refuted`/`Dismiss`, attaches substantiated `Reasoned Dissent` per `ADJ-I3`, and the gate returns `Pass` without even recording the dissent in `VAL-09`; (B) **Missing Progress Property / Stalemate** — if substantiated dissent forces `Unresolved` under `VAL-I3`, voting is barred (`ADJ-I3`) and human approval cannot establish factual truth or logical validity (`EPI-01`, `ADJ-02`, `FRM-10`), leaving no non-voting termination rule for persistent empirical or logical dissent.
- **Cross-Examination Refinements & Preserved Dissent:** `C01-XE01` and `C02-XE01` qualified Branch B's wording-qualifier illustration (human wording revision can exit semantic-ambiguity dissent), confirming Branch B still holds robustly for irreconcilable empirical conflicts and non-ambiguous logical-derivation disputes. `C05-XE01` noted secondary `Intent Alignment: Goal displacement`.
- **Causal / Relationship Links:** `related-to` `CF01`, `CF03`, `CF05`, `CF09`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (unanimous). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-04`).

#### `CS-REV-001-CF05` — No Authority Boundary or Dispute Rule for Assigning or Downgrading Finding `Severity` Despite `Severity` Governing `VAL-05` Gate Blocking
- **Originals:** `C05-F002`. **Scrutineers:** ALL FOUR peers (`C01-XE01`, `C02-XE01`, `C03-XE01`, `C04-XE01`) — unanimous independent verification.
- **Verified Affected Units & Locators:** `FND-04` (`L203`–`L213`), `FND-07` (`L219`), `ADJ-01` (`L290`), `ADJ-02` (`L292`), `ADJ-03` (`L294`), `ADJ-04` (`L296`–`L306`), `VAL-05` (`L412`–`L422`), `missing_behavior`.
- **Consolidated Claim:** `VAL-05` hinges non-waivable `Critical` and default-blocking `High` rules on Finding `Severity`, and `FND-07` explicitly requires logging `"authority"` on material `severity` changes. Yet `ADJ-02` forbids agents from inventing authority over `priority` (non-blocking), `trade-offs`, and `material risk acceptance`, `ADJ-03` governs `Evidential State` transitions, and `ADJ-04` governs materiality `Dismiss`—while **completely omitting `Severity` authority and dispute governance** across `§7 ADJ` and `D06`/`D08`/`D10`. Even a non-author agent Adjudicator can convert a substantiated `Critical`/`High` blocker into a waivable `Medium` finding by unilaterally downgrading Severity with a written rationale.
- **Cross-Examination Refinements & Preserved Dissent:** Unanimous verification across all 5 critics with zero dissent.
- **Causal / Relationship Links:** `related-to` `CF01`, `CF04`, `CF09`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (unanimous 5/5). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-05`).

#### `CS-REV-001-CF06` — Missing Mode-Specific Evidential Standard for Establishing `Context Isolation` (`IND-02`/`POR-06`/`VAL-04`/`VAL-07`)
- **Originals:** `C04-F001`. **Scrutineers:** ALL FOUR peers (`C01-XE01`, `C02-XE01`, `C03-XE01`, `C05-XE01`) — unanimous verification on internal baseline texts.
- **Verified Affected Units & Locators:** `EPI-04` (`L85`), `IND-02` (`L143`, `L147`), `IND-06` (`L168`), `EVA-09` (`L371`, contrast), `VAL-04` (`L410`), `VAL-07` (`L426`), `POR-04` (`L535`), `POR-06` (`L549`), `POR-08` (`L553`), `POR-12` (`L582`), `POR-I5` (`L601`), `missing_behavior`.
- **Consolidated Claim:** `VAL-04` and `VAL-07` make established `Context Isolation` (`IND-02` #3) a non-waivable mandatory gate condition where insufficient evidence entails `Unresolved`, while `POR-06` enumerates eight leakage vectors and rejects declared capabilities and `EPI-04` states lack of evidence is not evidence of absence. Unlike `EVA-09` (`D09`: bounded observability of benchmark contamination), `SPECIFICATION.md` defines no positive mode-specific evidentiary standard (e.g., human custody attestation in `POR-04` manual mode vs auditable tool/workspace/log checks in native subagent adapters) establishing when `Context Isolation` crosses from `Unresolved` to `Satisfied`.
- **Cross-Examination Refinements & Preserved Dissent:**
  - **External Evidence Boundary Preserved:** `C01`, `C02`, `C03`, and `C05` explicitly did NOT re-fetch `C04` Evidence #7 (external `search_web` observations on default Codex/Claude Code subagent working-tree/`CLAUDE.md` behavior); all four independently verified the finding purely from the pinned baseline text (especially `POR-04` manual human-mediated mode).
  - `C02-XE01` noted conditional `Infeasibility`/`Vacuity` under strict negative-proof readings and rated severity `medium–high` (all others `high`).
- **Causal / Relationship Links:** `related-to` `CF08`, `CF15`, `CF23`.
- **Evidential State:** `substantiated` (internal baseline; external Evidence #7 single-critic observed `2026-12-28`). **Severity If Valid:** `high` (`medium–high` per C02). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-06`).

#### `CS-REV-001-CF07` — Default Validation Policy (`VAL-07`) Omits Any Minimum Scope-Coverage Adequacy Floor Over Declared `Review Scope`
- **Originals:** `C03-F003` (Part a — split per `FND-01` on `C02-XE01` & `C05-XE01` recommendation). **Scrutineers:** `C02-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `VAL-07` (`L426`), `PRO-04` (`L255`), `PRO-06` (`L264`), `GLOSSARY.md` (`Default Validation Policy`, `Validation Coverage Assessment`), `missing_behavior`.
- **Consolidated Claim:** `VAL-07` disclaims per-critic Cartesian coverage (`"Do not require each critic to examine every sentence against every class"`) and prescribes `Fail` for known violation of mandatory coverage, yet defines **no minimum scope-unit coverage adequacy floor** for CounterSpec's `Default Validation Policy`—literally permitting a review that examines 5% of a declared whole-spec `Review Scope` and truthfully discloses the 95% gap to satisfy `VAL-07` (forcing `VP-001` `VP-G04` to supply `"Every identified mandatory review unit must receive at least one substantive applicable examination, or a justified non-applicability determination"` ad hoc for Run 001).
- **Cross-Examination Refinements & Preserved Dissent:** Independently verified by `C02` and `C05` at `high` severity; cleanly separated from `CF09` (`VAL-05` blocking matrix) per `FND-01`.
- **Causal / Relationship Links:** `related-to` `CF09`, `CF17`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `high`. **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-07`).

#### `CS-REV-001-CF08` — Undefined `"non-author"` Critic Identity Boundary for AI-Drafted Specifications (`IND-02(2)` vs `IND-03`) & Adopted-Revision Critics (`ADJ-06`)
- **Originals:** `C01-F003`, `C02-F009` (2-critic independent pre-disclosure convergence). **Scrutineers:** `C01-XE01`, `C02-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `IND-02` #2 (`L146`), `IND-03` (`L152`), `PRO-02` (`L229`), `ADJ-06` (`L310`), `EVA-04` (`L351`), `VAL-07` (`L426`), `POR-04` (`L535`), `GLOSSARY.md` (`Self-Review`, `Independent Multi-Agent Review`).
- **Consolidated Claim & Distinct Manifestations:** (1) Neither `IND-02` nor `GLOSSARY.md` defines whether `"non-author critic"` for an AI-drafted spec requires *session/context separation* (with disclosed same-model dependency, as `PLAN.md` §3 had to supply outside `SPECIFICATION.md`) or *distinct underlying model identity* (which would overconstrain single-provider users into `VAL-07` `Fail`); (2) `C02-F009` adds the `ADJ-06` edge case (whether a critic whose `Proposed Specification Revision` is adopted into `S2` becomes an author barred from `IND-02(2)` on `S2`); (3) `C01-F003` adds manual human-author mediation of isolated AI critics (`POR-04`/`PRO-02`).
- **Cross-Examination Refinements & Preserved Dissent:** **Severity dissent preserved:** `C01` and `C03` rate **`high`** (sits directly on mandatory `VAL-07` `Pass`/`Fail` boundary and could disqualify homogeneous single-provider workflows); `C02`, `C04`, and `C05` rate **`medium`** (`IND-03`, `D05` §2, and `EVA-04` strongly point toward session/context separation).
- **Causal / Relationship Links:** `related-to` `CF01`, `CF02`, `CF06`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (`C01`, `C03`) / `medium` (`C02`, `C04`, `C05`). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-08`).

#### `CS-REV-001-CF09` — Incomplete and Ambiguous `VAL-05` Default Blocking Policy Matrix
- **Originals:** `C01-F008`, `C02-F003`, `C03-F003` (Part b) (3-critic independent pre-disclosure convergence). **Scrutineers:** All 5 critics.
- **Verified Affected Units & Locators:** `VAL-02` (`L398`), `VAL-05` (`L412`–`L422`), `VAL-06` (`L424`), `VAL-12` (`L436`), `FND-01` (`L176`), `FND-03` (`L192`), `FND-04` (`L203`–`L213`), `ADJ-04` (`L302`), `ADJ-07` (`L312`).
- **Consolidated Claim:** `VAL-05`'s 5-row table omits key decision-table rules inherited from `D10`: (1) no deterministic `Violated` (`Fail`) vs `Unresolved` mapping for unaddressed waivable substantiated defects (e.g., `Medium` with `Disposition = Seek decision`); (2) asymmetric omission of `"unresolved substantiated applicable"` qualifiers on `High`, `Medium`, and `Low` rows (forcing `VP-001` §3 to patch them manually); (3) default policy gives no risk-acceptance rule for `Critical` + `Insufficient` credible hypotheses (`VAL-06` defers to policy while `VAL-05` covers only substantiated Critical defects); (4) no terminal outcome when `Unknown` severity persists after assessment; (5) ambiguity on whether a deferred `Low` defect (`FND-04` `"Limited material consequences"`, `ADJ-04` `Defer`) requires an individual human `Risk Acceptance Record` (`ADJ-07`) or passes on documented `Defer`.
- **Cross-Examination Refinements & Preserved Dissent:** `C01-XE01` qualified secondary `Logical: Contradiction` label as unnecessary (`Semantic: Imprecision` / `Coverage: Omission` is exact); `C05-XE01` noted item (5) on `"policy-permitted"` circularity is mild since `VAL-05` pairs with run-specific policies. Severity: **`medium`** (`C01`, `C02`, `C04`, `C05`), with `C02`/`C03` noting `medium–high` due to gate-determinism impact.
- **Causal / Relationship Links:** `related-to` `CF03`, `CF05`, `CF07`, `CF18`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`medium–high` per C02/C03). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-09`).

#### `CS-REV-001-CF10` — Unspecified Storage and Publication Boundary Between Public Monorepo `evaluation/` (`POR-09`, `POR-13`) and Withheld Held-Out Corpus / Reference Assessments (`EVA-02`, `EVA-09`, `EVA-I1`)
- **Originals:** `C04-F003`. **Scrutineers:** `C02-XE01`, `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `Header` (`L5`, Apache 2.0 public repo), `EVA-02` (`L347`), `EVA-03` (`L349`), `EVA-09` (`L371`), `EVA-12` (`L377`), `EVA-I1` (`L385`), `POR-09` (`L555`–`L576`), `POR-13` (`L590`), `missing_behavior`.
- **Consolidated Claim:** `POR-09` places `evaluation/` inside the public Apache 2.0 monorepo and `POR-13` invites public/synthetic benchmark contributions without explicitly partitioning public evaluation assets (methodology, scripts, Development/Pilot or post-evaluation archived corpora) from active `Held-Out Evaluation Corpora` and unreleased `Reference Assessments` (which must live outside the public repo and evaluated agents' workspace to uphold `EVA-02`, `EVA-03`, `EVA-09`, and `EVA-I1`).
- **Cross-Examination Refinements & Preserved Dissent:** **Severity dissent preserved:** `C04` rates **`high`** (irreversible public contamination once committed); `C03` rates **`medium`** and `C02`/`C05` note **`medium–high`** (existing partial guards in `EVA-02` `"separately held"`, `EVA-03`, `POR-13` `"protect evaluation integrity"`, and `§13.1` corpus deferral).
- **Evidential State:** `substantiated`. **Severity If Valid:** `high` (`C04`) / `medium` (`C03`; `C02`/`C05` med–high). **Priority:** `medium`. **Proposed Action:** `Seek decision` (`DN-10`).

---

### Tier 2 — Medium-Severity Material Concerns (`CF11`–`CF29`)

#### `CS-REV-001-CF11` — Inconsistent Normative Modality (`§0.2` Uppercase `MUST`/`SHOULD`/`MAY` Convention vs ~84% Unmarked Requirements and All 52 Invariants)
- **Originals:** `C01-F001`, `C05-F004` (2-critic independent pre-disclosure convergence). **Scrutineers:** `C01-XE01`, `C03-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `§0.2` (`L22`–`L25`), 96/114 requirement groups (~84%, including all of `§3`, `§8`, `§11`, `§12`), all 52 invariants (`PRO-I1`–`FRM-I8`), `Appendix A` (`L712`).
- **Consolidated Claim:** `§0.2` defines uppercase `MUST / MUST NOT / SHOULD / MAY` without stating the normative force of unmarked imperatives, indicatives, `"Required property"` tables, or lowercase modals—yet only 18/114 requirement groups (~16%) and 0/52 invariants use uppercase `MUST`/`MUST NOT`, with intra-requirement mixing (`MOD-05`, `FND-07`) and lowercase modal drift (`§0.2` `L25`, `EVA-I1` `L385`, `INT-05` `L475`, `POR-12` `L582`).
- **Cross-Examination Refinements & Preserved Dissent:** Corrected two minor factual slips in `C05-F004` (title `"~87%"` → `~84%` [96/114]; only `EVA-I1` uses lowercase `must not`, while `EVA-I2`–`I6` use plain present tense). **Dual dissent preserved:** (1) Classification: `C01`/`C04` classify as `Semantic: Ambiguity & Imprecision`, dissenting from `C05`'s `Policy misapplication / Incorrect requirement`; (2) Severity: `C03`, `C04`, and `C05` calibrate **`medium`**, dissenting from `C01`'s **`high`** (human readers recognize `"Required property"` tables and `D02`–`D13` authority).
- **Causal / Relationship Links:** `related-to` `CF13` (concrete weakening in `POR-12`).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`C03`, `C04`, `C05`) / `high` (`C01`). **Priority:** `high`. **Proposed Action:** `Seek decision` (`DN-11`).

#### `CS-REV-001-CF12` — Ambiguity of `"cannot override non-waivable conditions"` (`VAL-I5`) Regarding `Proceed Authorization` (`VAL-03`) & Adapted-Policy `Critical` Defects (`VAL-05`)
- **Originals:** `C05-F003`, `C01-F009` (2-critic independent pre-disclosure convergence). **Scrutineers:** `C01-XE01`, `C02-XE01`, `C03-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `VAL-03` (`L408`), `VAL-04` (`L410`), `VAL-05` (`L412`, `L416`), `VAL-I5` (`L448`), `GLOSSARY.md` (`Proceed Authorization`, `Non-waivable Condition`).
- **Consolidated Claim:** `VAL-I5`'s terse verb `"override"` (`"Risk acceptance and proceed authorization cannot override non-waivable conditions"`), inherited from `D10` §5.5, leaves two plausible interpretations: (A) `Proceed Authorization` cannot mark a non-waivable condition satisfied, alter `Fail`/`Unresolved`, or violate binding external constraints beyond mandate, yet may still authorize downstream activity while preserving `Fail`; vs (B) `Proceed Authorization` is strictly prohibited whenever a `VAL-04` epistemic condition or `VAL-05` default-policy Critical blocker fails. Separately, `VAL-05` leaves implicit whether an explicitly authorized adapted policy may permit Critical residual-risk acceptance.
- **Cross-Examination Refinements & Preserved Dissent:** **Strong reasoned dissent preserved:** `C02` and `C04` challenge `C05-F003`'s `Policy misapplication` classification (`SPECIFICATION.md` faithfully reproduces `D10` → `Semantic: Ambiguity`) and challenge `high` severity: `C01`/`C04` favor **`medium`**, while `C02` favors **`low`–`medium`** because `VAL-03`/`VAL-04`/`GLOSSARY.md`/`D10` already establish Interpretation A cleanly; `C03` notes `VAL-05` `L416`'s bolding `"under the **default policy**"` largely signals that adapted policies may differ without waiving `VAL-04` foundational integrity.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`C01`, `C04`) / `low–med` (`C02`) / `high` (`C05`). **Priority:** `medium`–`high`. **Proposed Action:** `Seek decision` (`DN-12`).

#### `CS-REV-001-CF13` — `POR-12` Weakens Owner-Approved Mandatory Four-Category Adapter Conformance Requirement (`D12 Q17`)
- **Originals:** `C01-F012`, `C04-F006`, `C05-F005` (3-critic exact pre-disclosure convergence). **Scrutineers:** All 5 critics — unanimous verification.
- **Verified Affected Units & Locators:** `POR-12` (`L582`–`L586`) vs `BASELINE-SOURCES.json` `D12 Q17` (`L149`).
- **Consolidated Claim:** `D12 Q17` mandated `"Require evidence-bounded checks against documented harness versions before claiming first-class native compatibility, with the following categories: 1. Static... 2. Interoperability... 3. Protocol... 4. Failure paths..."`, whereas `POR-12` weakened this to `"Evidence should cover:"`, making core conformance categories appear optional without owner authorization.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous 5/5). **Priority:** `medium`. **Proposed Action:** `Revise specification` (direct fidelity restoration under existing `D12 Q17`, subject to owner authorization).

#### `CS-REV-001-CF14` — Missing Canonical Target Representations in `POR-03` for Required Portable Artifacts & Overstated `§13.1` Row 1 Claim
- **Originals:** `C01-F005`, `C03-F006` (Part a), `C04-F005` (3-critic independent pre-disclosure convergence). **Scrutineers:** All 5 critics — unanimous verification.
- **Verified Affected Units & Locators:** `MOD-05` (`L71`), `MOD-06` (`L73`), `POR-03` (`L533`), `POR-05` (`L544`), `POR-08` (`L553`), `POR-11` (`L580`), `POR-12` (`L582`), `FRM-08` (`L647`), `§13.1` row 1 (`L682`).
- **Consolidated Claim:** `§13.1` row 1 asserts `"Logical contract and target representations agreed; construction deferred. [D06] [D12]"` and `MOD-06` delegates interchange formats to `§11`, yet `POR-03` (`D12 Q4`) assigns formats to only 9 artifact types—omitting `Review Checkpoints`, `Review Baseline/Plan/Configuration`, `Sealed Review Records`, `Coverage Records`, `Review/Adjudication Packages`, `Validation Policies`, `Decision Requests/Referrals/Returns`, `Release Manifests`, `Harness Capability Profiles`, `Experiment Manifests`, `Specification Item` records, and `Formal Analysis Records` (plus missing `[D13]` citation in `§13.1` row 1).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous 5/5). **Priority:** `medium`–`high`. **Proposed Action:** `Seek decision` (`DN-13`).

#### `CS-REV-001-CF15` — Phase-3 Context-Isolation Custody Hazard for Cross-Harness `Review Checkpoints`
- **Originals:** `C03-F006` (Part b — split per `FND-01` on `C02-XE01`, `C03-XE01`, `C05-XE01` recommendation). **Scrutineers:** `C02-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `POR-06` (`L549`), `POR-08` (`L553`), `PRO-09` (`L270`), `PRO-I2` (`L279`), `POR-I5` (`L601`), `missing_behavior`.
- **Consolidated Claim:** `PRO-09` and `POR-08` bundle critic-needed baseline/mandate metadata together with peer-restricted `sealed records, findings/evidence` inside a transferable `Review Checkpoint`, yet `POR-06`'s leakage list omits `Review Checkpoints` and neither `POR-06` nor `POR-08` requires Phase-3 checkpoints to be coordinator-private (or split from critic inputs) during cross-harness resumption.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Revise specification` (add explicit Phase-3 coordinator-only custody / split rule for `Review Checkpoints` in `POR-06`/`POR-08`/`PRO-09`, under owner authorization).

#### `CS-REV-001-CF16` — Editorial / Non-Semantic Change Exemption (`MOD-06`, `VAL-10`) Lacks Authority/Independence Rules and Successor `Validation Record` Binding
- **Originals:** `C01-F011`, `C03-F005` (2-critic independent pre-disclosure convergence; partial overlap with `C02-F001` Horn C). **Scrutineers:** All 5 critics.
- **Verified Affected Units & Locators:** `MOD-06` (`L73`), `ADJ-09` (`L316`), `VAL-09` (`L430`), `VAL-10` (`L432`), `VAL-12` (`L436`), `VAL-I1` (`L444`), `VAL-I4` (`L447`), `VAL-I6` (`L449`), `VAL-I7` (`L450`).
- **Consolidated Claim:** `MOD-06` and `VAL-10` waive a full rerun on editorial edits when `"lack of material impact is established"`, without specifying (1) who holds authority/independence to certify non-materiality (preventing author self-certification of subtle semantic drift warned of in `D02`), or (2) whether a lightweight successor `Validation Record` bound explicitly to `S2` (referencing `S1`'s record + diff-immateriality evidence) is mandatory to satisfy `VAL-I1`/`VAL-12`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous 5/5). **Priority:** `medium`. **Proposed Action:** `Seek decision` (bundled with `DN-02`).

#### `CS-REV-001-CF17` — Vacuous `Pass` Condition in Validation Gate Aggregation (`VAL-02`, `VAL-I2`) & Missing `Not Applicable` Non-Excludability Guard on Non-Waivable Conditions (`VAL-04`, `VAL-I5`)
- **Originals:** `C02-F004`. **Scrutineers:** `C01-XE01` (overturned `C01` Phase 3 `Rejected #6`), `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `VAL-02` (`L398`–`L406`), `VAL-04` (`L410`), `VAL-I2` (`L445`), `VAL-I5` (`L448`), `GLOSSARY.md` (`Validation Result`, `Non-waivable Condition`).
- **Consolidated Claim:** `VAL-02` and `VAL-I2` evaluate `Pass` via pure universal quantification over applicable mandatory conditions (`all(Satisfied)` over $A$), which holds vacuously when $A = \emptyset$; simultaneously, `VAL-04` and `VAL-I5` block `Risk Acceptance` and `Proceed Authorization` but omit prohibiting `Not Applicable` exclusion of foundational non-waivable conditions (an exact guard `VP-001` §2 `L17` had to patch manually).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Revise specification` (require $|A| \ge 1$ for `Pass` and forbid `Not Applicable` on foundational non-waivable conditions, aligned with `D10`/`D13`).

#### `CS-REV-001-CF18` — Overloading of `"unresolved"` Across `§5`/`§7`/`§8`/`§9` and Direct Status Conflict in `ADJ-10`
- **Originals:** `C01-F007`. **Scrutineers:** `C02-XE01`, `C03-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `FND-03` (`L192`), `FND-07` (`L219`), `ADJ-08` (`L314`), `ADJ-10` (`L318`), `ADJ-I2` (`L327`), `EVA-06` (`L355`–`L363`), `VAL-02` (`L398`), `VAL-05` (`L416`), `VAL-06` (`L424`).
- **Consolidated Claim:** `"unresolved"` is overloaded across four distinct technical meanings (gate/condition state `Unresolved` = insufficient evidence in `VAL-02`; unaddressed/uncorrected defect in `VAL-05` triggering `Fail`; evidentially unestablished hypothesis in `VAL-06`; and non-verified finding in `EVA-06`), culminating in `ADJ-10` `L318` (`"even when unresolved, deferred, risk-accepted..."`), which places `"unresolved"` in direct contrast with `"deferred"` and `"risk-accepted"` against `FND-07`/`ADJ-08`/`ADJ-I2`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Revise specification` (use distinct terms such as `unaddressed` for finding resolution vs `Unresolved` for gate/condition state and `unestablished` for hypotheses, and fix `ADJ-10` `L318`).

#### `CS-REV-001-CF19` — Undefined Logical Semantics and State Space of `Acceptance Status` Across the Six `Specification Item` Types (`MOD-04`, `MOD-05`)
- **Originals:** `C01-F004`. **Scrutineers:** `C03-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `MOD-04` (`L58`–`L67`), `MOD-05` (`L71`), `§0.2` (`L23`), `GLOSSARY.md` (`Acceptance Status`).
- **Consolidated Claim:** Unlike `Evidential State`, `Severity`, `Disposition`/`Resolution`, `Gate Condition`, and `Formal Analysis Result`, `Acceptance Status` has a `MUST` separation obligation in `MOD-04` yet zero logical state definitions inside `SPECIFICATION.md` and undefined applicability to `Unknown` (`"not an adopted proposition"`) and `Assumption` items.
- **Cross-Examination Refinements:** `C03-XE01` notes the fix should specify logical conceptual states/applicability without prematurely hardcoding JSON syntax (`§13.1`).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Seek decision` (`DN-14`).

#### `CS-REV-001-CF20` — Versioned `Defect Taxonomy` (`TAX-02`) and Canonical `GLOSSARY.md` Omitted from `Release Manifest` (`POR-11`), Cross-Harness Provenance (`POR-07`/`POR-08`), `FND-02`, `POR-13`, and `EVA-06`
- **Originals:** `C03-F007`, `C04-F007` (2-critic independent pre-disclosure convergence). **Scrutineers:** `C02-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `TAX-02` (`L109`), `Header` (`L6`), `FND-02` (`L178`), `IND-06` (`L168`), `EVA-06` (`L355`–`L363`), `POR-03` (`L533`), `POR-07` (`L551`), `POR-08` (`L553`), `POR-09` (`L555`), `POR-11` (`L580`), `POR-13` (`L590`), `POR-I3` (`L599`), `GLOSSARY.md` (`Defect Taxonomy`, `Release Manifest`).
- **Consolidated Claim:** `TAX-02` mandates a versioned, extensible Defect Taxonomy and Header/`POR-03` treat `GLOSSARY.md` as a versioned canonical artifact, yet `POR-11` tightens `GLOSSARY.md`'s open `"including"` into a closed 7-item `Release Manifest` omitting both taxonomy and glossary versions; `FND-02`, `POR-07`, `POR-08`, and `POR-13` likewise omit taxonomy version/extension governance, and `EVA-06` omits how `provisional`/`unclassified` valid defects appear in `Defect-Class Coverage`.
- **Cross-Examination Refinements & Preserved Dissent:** `C02-XE01` and `C05-XE01` note severity sits at the `low`–`medium` boundary since taxonomy could be versioned inside `schemas/` or `protocols/`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`low–med` per C02/C05). **Priority:** `medium`. **Proposed Action:** `Revise specification` (add taxonomy & glossary versions to `POR-11`/`POR-07`/`POR-08`/`FND-02`, extension governance to `POR-13`, and provisional-class accounting to `EVA-06`, under owner authorization).

#### `CS-REV-001-CF21` — Evaluation `Conformance Assessment` (`EVA-08`) Omits Later Portability and Formalization Invariants (`POR-I1`–`I8`, `FRM-I1`–`I8`)
- **Originals:** `C04-F004`. **Scrutineers:** `C02-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `EVA-04` (`L351`), `EVA-08` (`L369`), `EVA-10` (`L373`), `POR-12` (`L582`), `FRM-12` (`L655`), `GLOSSARY.md` (`Conformance Assessment`).
- **Consolidated Claim:** Because `D09` was approved (`13:58:54Z`) before `D10`–`D13`, `EVA-08` and `GLOSSARY.md` restrict `Conformance Assessment` to `"independence contract and protocol/adjudication invariants"`, allowing evaluation runs exercising `§11` harnesses (`EVA-10`) or `§12` formal tools (`EVA-04`/`FRM-12`) to violate `POR-I1`–`I8` or `FRM-I1`–`I8` (e.g., `FRM-I1` fidelity, `FRM-I3` bounded-result integrity) while still scoring `Conformance: established` in `conforming-only subanalysis`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Revise specification` & synchronize `GLOSSARY.md` (`Conformance Assessment`) to cover all applicable CounterSpec invariants per `D12 Q19`/`D13 Q19`.

#### `CS-REV-001-CF22` — State-Machine Contradiction Between `PRO-09` Stopping Reasons, `GLOSSARY.md` `Review Completion`, and `PRO-I6`
- **Originals:** `C02-F006`. **Scrutineers:** `C01-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `PRO-09` (`L270`), `PRO-I6` (`L283`), `FRM-12` (`L655`), `GLOSSARY.md` (`Review Completion`, `Stopping Reason`).
- **Consolidated Claim:** `PRO-09` lists five stopping reasons in a flat unpartitioned set (`planned examination accounted for`, `no further justified authorized investigation`, `awaiting human decision`, `resource budget exhausted`, `external limitation`), while `GLOSSARY.md`'s `Review Completion` definition self-contradicts across two consecutive sentences (defining completion as reaching `"specified stopping conditions"` while declaring incomplete/exhausted runs distinct from completion), creating a state-machine hazard for `PRO-I6` and `FRM-12`.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Revise specification` & `GLOSSARY.md` to explicitly partition `PRO-09` stopping reasons into *Completed*, *Paused / Awaiting Input*, and *Stopped Incomplete*.

#### `CS-REV-001-CF23` — Ambiguity Between Run-Level vs Per-Critic `Disclosure Boundary` When Remediating Coverage Gaps in Further Review Rounds
- **Originals:** `C02-F008`. **Scrutineers:** `C01-XE01`, `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `IND-04` (`L154`), `PRO-03` Phase 4 (`L245`), `PRO-06` (`L264`), `PRO-08` (`L268`), `PRO-I2` (`L279`), `VAL-07` (`L426`), `FRM-12` (`L655`), `GLOSSARY.md` (`Independent Discovery`, `Disclosure Boundary`, `Review Round`).
- **Consolidated Claim:** `IND-04`, `PRO-03` Phase 4, and `PRO-06` phrase sealing/disclosure as a run-level barrier, whereas `PRO-08` (`"coverage gap"`), `PRO-I2`, and `GLOSSARY.md` (`Review Round`, `Independent Discovery`) imply per-critic exposure tracking. Under a strict run-level reading, spawning fresh isolated Round 2 critics after Round 1 disclosure cannot cure a mandatory `VAL-07` coverage gap—directly impacting `FRM-12`'s `"independent examination disclosure boundaries"` target.
- **Cross-Examination Refinements:** `C05-XE01` qualifies primary class as `Semantic: Ambiguity` / `Coverage: Omission` (contradiction is conditional on the run-level reading).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (unanimous). **Priority:** `medium`. **Proposed Action:** `Seek decision` (`DN-15`).

#### `CS-REV-001-CF24` — Unpinned External Normative Dependencies & Packaging Tension Between `agentskills.io` Skill-Root Paths and `POR-09`/`POR-10` Individual Skill Reuse
- **Originals:** `C04-F002`. **Scrutineers:** `C02-XE01`, `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `§0.2` (`L23`), `EPI-03` (`L83`), `§10` intro (`L455`), `POR-02` (`L531`), `POR-09` (`L555`–`L576`), `POR-10` (`L578`).
- **Consolidated Claim:** (1) `§10` uses a mutable `/blob/main/` URL for Wayfinder and `POR-02` binds canonical skills to unversioned/undated `agentskills.io/specification` despite `§0.2`/`EPI-03` provenance standards; (2) `POR-09` places `roles/`, `protocols/`, `schemas/`, and `policies/` as top-level siblings outside `skills/` while `POR-10` requires individual skill reuse without a mandatory build tool, and `POR-09`'s anti-drift rule covers only `"Adapter-specific instruction renderings"`, creating path breakage or unmanaged duplication under `agentskills.io` skill-root-relative path rules.
- **Cross-Examination Refinements & Preserved Dissent:** **External Evidence Boundary Preserved:** `C02`, `C03`, and `C05` independently verified Part 1 and the internal sibling-vs-individual-reuse structural tension in `POR-09`/`POR-10`, while explicitly noting they did NOT re-fetch external `agentskills.io/specification` (`C04` Evidence #6) and that `POR-09` marks its tree `"illustrative"`. Severity: **`medium`** for Part 2 (`low` for Part 1 alone); priority dissent: `C04` `high` vs `C03`/`C05` `medium`.
- **Evidential State:** `substantiated` (internal tension verified; external `agentskills.io` premise single-critic observed `2026-12-28`). **Severity If Valid:** `medium`. **Priority:** `medium` (`high` per C04). **Proposed Action:** `Revise specification` (pin reference dates/SHAs and clarify self-contained skill bundling vs sibling directories in `POR-09`/`POR-10`, under owner authorization).

#### `CS-REV-001-CF25` — Temporal Precondition Tension Between Pre-Review Policy Establishment (`VAL-01`, `VAL-05`) and Post-Review Policy Evolution (`VAL-11`)
- **Originals:** `C02-F005`. **Scrutineers:** `C01-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `VAL-01` (`L396`), `VAL-05` (`L417`), `VAL-11` (`L434`), `VAL-I1` (`L444`), `GLOSSARY.md` (`Validation Policy`).
- **Consolidated Claim:** `VAL-01` (`"Establish policy before review"`) and `VAL-05` (`"pre-established policy"`) lack an explicit cross-reference to `VAL-11`'s authorized post-review policy evolution workflow, leaving unspecified (a) when an evolved policy `P-v2` may reuse prior review evidence vs requiring a fresh review, and (b) whether post-review relaxation under an *unchanged* intended use/scope is categorically prohibited even when versioned.
- **Cross-Examination Refinements & Preserved Dissent:** **Class dissent preserved:** All three peer scrutineers (`C01`, `C04`, `C05`) qualified `C02`'s primary class from unconditional `Logical: Contradiction` to `Semantic: Imprecision / Ambiguity` / `Coverage: Omission` (as `VAL-11` naturally operates as an evolution exception to `VAL-01`). Severity: `medium` (`C01`, `C02`, `C04`) vs `low`–`medium` (`C05`).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`low–med` per C05). **Priority:** `medium`. **Proposed Action:** `Seek decision` (confirm unchanged-context relaxation boundary & evidence reuse rule under `VAL-11`).

#### `CS-REV-001-CF26` — Vacuity-Preservation Asymmetry in `§12 FRM`: Overapproximations Admit Spurious Reachability/Non-Vacuity Witnesses Without Symmetric `Witness Applicability Assessment`
- **Originals:** `C02-F007`. **Scrutineers:** `C01-XE01`, `C03-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `FRM-05` (`L641`), `FRM-06` (`L643`), `FRM-07` (`L645`), `FRM-I2` (`L664`), `FRM-I4` (`L666`), `FRM-I5` (`L667`).
- **Consolidated Claim:** In an overapproximation ($\mathcal{B}_{\text{spec}} \subseteq \mathcal{B}_M$), existential witnesses for `Reachability`, `Consistency`/`Satisfiability`, or `Non-vacuity` (`FRM-07`: `"check legitimate success reachability"`) can be spurious traces in $\mathcal{B}_M \setminus \mathcal{B}_{\text{spec}}$, symmetrically to safety `Model Counterexamples`—yet `FRM-06` and `FRM-I5` require applicability checking only for counterexamples, omitting symmetric `Witness Applicability Assessment`.
- **Cross-Examination Refinements & Preserved Dissent:** Mathematical proof unanimously verified. `C01-XE01` qualified primary class as `Coverage: Omission / Underconstraint` rather than `Logical: Vacuity`; `C03-XE01` and `C05-XE01` noted `FRM-05`/`FRM-I2` property-specific abstraction rules soften severity to `low`–`medium` (`C01`/`C02` `medium`).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`low–med` per C03/C05). **Priority:** `medium`. **Proposed Action:** `Revise specification` (add symmetric `Witness Applicability Assessment` to `FRM-06`/`FRM-07`/`FRM-I5`, aligned with `D13`).

#### `CS-REV-001-CF27` — Phase-Boundary & Identity Ambiguity Between Phase 6 `Finding Consolidation` (`PRO-03`), `Consolidate` Disposition (`ADJ-04`), & `Consolidated Finding` IDs (`FND-01`/`FND-06`)
- **Originals:** `C01-F006`. **Scrutineers:** `C02-XE01`, `C03-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `FND-01` (`L176`), `FND-05` (`L215`), `FND-06` (`L217`), `FND-07` (`L219`), `PRO-03` Phase 6 (`L247`), `PRO-07` (`L266`), `ADJ-04` (`L305`), `GLOSSARY.md` (`Consolidated Finding`, `Finding Consolidation`, `Finding Disposition`).
- **Consolidated Claim:** `PRO-03` Phase 6 forbids prematurely deciding disposition while `PRO-07` requires handing off `"consolidated findings"`, yet `FND-07` and `ADJ-04` list `Consolidate` as a `Finding Disposition`; additionally, `FND-01`/`FND-06` leave unstated whether consolidation mints a fresh `Consolidated Finding` ID or designates one original ID canonical.
- **Cross-Examination Refinements & Preserved Dissent:** Verified by `C04` (`medium`); **qualified dissent preserved from `C02` (`low–medium`) and `C03` (`low`)**, noting Part 1 admits a benign separation (Phase 6 structural grouping vs Adjudication disposition) and Part 2 (ID minting vs canonical ID) is largely legitimate `§13.1` concrete-schema freedom.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`C01`, `C04`) / `low–med` (`C02`) / `low` (`C03`). **Priority:** `low`–`medium`. **Proposed Action:** `Revise specification` (clarify Phase 6 structural grouping vs `ADJ-04` disposition; explicitly mark ID syntax as `§13.1` schema choice if desired).

#### `CS-REV-001-CF28` — Unspecified Link & Divergent Fields Between `Decision Request` (`§6`/`§7`) & `Decision Referral` (`§10`), Plus `INT-04` Pre-Adjudication Timing Overconstraint
- **Originals:** `C01-F010`, `C03-F008` (2-critic partial pre-disclosure convergence). **Scrutineers:** `C02-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Affected Units & Locators:** `PRO-03` Phase 1/7 (`L242`, `L249`), `PRO-06` (`L264`), `PRO-07` (`L266`), `PRO-08` (`L268`), `PRO-09` (`L270`), `ADJ-02` (`L292`), `INT-02` (`L459`), `INT-04` (`L463`), `INT-09` (`L487`), `GLOSSARY.md` (`Decision Request`, `Decision Need`, `Decision Referral`).
- **Consolidated Claim & Distinct Manifestations:** (1) `Decision Request` (`§6`/`§7`) and `Decision Referral` (`§10`) list mismatched fields with no explicit cross-reference (`C01-F010`); (2) `INT-04`'s unconditional `"Preserve records, cross-examine/consolidate and adjudicate before Decision Referral"` overconstrains Phase 1 intake blockers, `PRO-08`/`PRO-09` mid-review pauses, and runs where Phase 5 cross-examination was validly skipped under `PRO-06`'s `"where feasible"` (`C03-F008`, `C01-F010`).
- **Cross-Examination Refinements & Preserved Dissent:** `C02` and `C05` qualify Part (2) strictly as a **`low`** scoping overconstraint on `INT-04` (NOT a contradiction with `PRO-08` since direct human `Decision Requests` remain available, nor an intent divergence from `D11 Q7`). Severity range preserved: `medium` (`C01`, `C04`) vs `low` (`C03-F008`, `C02`, `C05`).
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`C01`, `C04`) / `low` (`C03`, `C02`, `C05`). **Priority:** `low`–`medium`. **Proposed Action:** `Revise specification` (link `Decision Request` ↔ `Decision Referral` and align `INT-04` with `PRO-06` `"where feasible"` and Phase 1 intake).

#### `CS-REV-001-CF29` — `INT-12` Replaces `D11 Q18`'s General Wayfinder Map-Completion Rule with a CounterSpec-Project-Specific `[MAP]` Statement
- **Originals:** `C05-F006`. **Scrutineers:** `C01-XE01`, `C04-XE01`.
- **Verified Affected Units & Locators:** `INT-12` (`L508`) vs `BASELINE-SOURCES.json` `D11 Q18` (`L138`).
- **Consolidated Claim:** `D11 Q18` stated general product rules (`"Neither closing a ticket nor an empty map establishes a passing gate. When the destination explicitly requires a validated specification, as this map does, both planning completion and applicable validation success are needed to reach it"`), whereas `INT-12` dropped the general conditional rule and empty-map prohibition, retaining only a CounterSpec-project-specific `[MAP]` statement.
- **Cross-Examination Refinements & Preserved Dissent:** Verbatim verified by `C01` and `C04`; `C01` favors **`low`** severity (and `C04` notes `low`/`medium` boundary) because `INT-12`'s `"This is not inherently validation"` and `INT-I6` mitigate practical misimplementation.
- **Evidential State:** `substantiated`. **Severity If Valid:** `medium` (`C05`, `C04`) / `low` (`C01`). **Priority:** `low`–`medium`. **Proposed Action:** `Revise specification` (restore general rule from `D11 Q18`).

---

### Tier 3 — Low-Severity Material Concerns & Fidelity/Terminology Fixes (`CF30`–`CF38`)

#### `CS-REV-001-CF30` — `ADJ-08` Misclassifies `"established not applicable"` (`Finding Resolution`) as `"disposition"`
- **Originals:** `C01-F016`, `C05-F007` (2-critic exact pre-disclosure convergence). **Scrutineers:** `C01-XE01`, `C03-XE01`, `C04-XE01`.
- **Verified Locators:** `ADJ-08` (`L314`) vs `FND-07` (`L219`), `ADJ-04` (`L296`–`L306`), `ADJ-I2` (`L327`).
- **Summary:** Consolidation-introduced phrase `"established not-applicable disposition"` misclassifies a `Finding Resolution` as a `Finding Disposition`, violating `FND-07` and `ADJ-I2`. Unanimous **`low`** severity; 1-word fix (`disposition` → `resolution`).

#### `CS-REV-001-CF31` — `§13` Heading Misuses Glossary-Defined Term `"Validation Handoff"` for an Unevaluated Pre-Review Handoff
- **Originals:** `C01-F017` (heading half), `C04-F009` (2-critic exact pre-disclosure convergence). **Scrutineers:** All 5 critics.
- **Verified Locators:** `§0.3` row 13 (`L45`), `§13` heading (`L672`), `§13.2` (`L690`), `VAL-12` (`L436`), `GLOSSARY.md` (`Validation Handoff`).
- **Summary:** Titling an unreviewed candidate section `"validation handoff"` collides with canonical post-gate term `Validation Handoff` (`VAL-12`, `GLOSSARY.md`). Unanimous **`low`** severity; rename to `"review handoff"`.

#### `CS-REV-001-CF32` — Source-Attribution & Decision-Crosswalk Omissions Across `§0.3` Row 13, `§13`, `MOD-06`, `§0.1`, and `§0`
- **Originals:** `C04-F008`, `C01-F017` (`§0.3` crosswalk half). **Scrutineers:** `C02-XE01`, `C03-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Locators:** `§0` (`L10`), `§0.1` (`L14`), `§0.3` row 13 (`L45`), `MOD-06` (`L73`), `§13` header (`L674`), `§13.1` (`L682`).
- **Summary:** Four factually verified attribution omissions/mismatches (`§0.3` row 13 omits `[D11]` present in `§13`; `MOD-06` imports `D10` editorial non-rerun rule without citing `[D10]`; `§0.1` mentions `"tracker"` without `[D11]`; `§0` intro omits `[D08]`/`[D10]`/`[D13]`). **Materiality dissent preserved (`C05-XE01`):** `C05` contends items 3–4 (`§0.1`, `§0`) fall below `TAX-01` defect materiality while supporting `low`-severity editorial cleanup on `§0.3`/`§13` and `MOD-06`.

#### `CS-REV-001-CF33` — `TAX-02` Narrows `Invalid external dependency` Criterion to `"third-party"` vs `GLOSSARY.md` (`"external"`)
- **Originals:** `C03-F009`. **Scrutineers:** `C01-XE01` (upgraded `C01` Phase 3 `Rejected #9`), `C02-XE01`, `C04-XE01`, `C05-XE01`.
- **Verified Locators:** `TAX-02` (`L126`), `GLOSSARY.md` (`Invalid External Dependency`), `BASELINE-SOURCES.json` `D04` (`L61`).
- **Summary:** `TAX-02` restricts `Invalid external dependency` to `"third-party"` (inherited from `D04`), conflicting with `GLOSSARY.md` (`"external"`) and causing per-class `EVA-06`/`TAX-05` divergence on broken first-party external dependencies. Class qualification (`C01`): `Semantic: Terminology inconsistency` over `Coverage: Overconstraint`. Unanimous **`low`** severity; request owner confirmation to harmonize `D04` with `GLOSSARY.md`.

#### `CS-REV-001-CF34` — `ADJ-07` Distorts `D08 §2` (`"admission to the gate depends on policy"` vs Qualification for Passing Gate Result)
- **Originals:** `C05-F008`. **Scrutineers:** `C01-XE01`, `C04-XE01`.
- **Verified Locators:** `ADJ-07` (`L312`), `ADJ-10` (`L318`), `ADJ-I7` (`L332`), `VAL-03` (`L408`) vs `D08 §2`.
- **Summary:** Paraphrasing `"which risks qualify for validation"` as `"admission to the gate depends on policy"` literally implies gate-input filtering in tension with `ADJ-10`/`ADJ-I7`/`VAL-03`. Unanimous **`low`** severity; restore `D08 §2` phrasing.

#### `CS-REV-001-CF35` — `INT-I8` Drops Owner-Approved Prohibition Against `"silently claiming synchronization or assurance"` (`D11 Q19.8`)
- **Originals:** `C05-F009`. **Scrutineers:** `C01-XE01`, `C04-XE01`.
- **Verified Locators:** `INT-I8` (`L523`) vs `D11 Q19.8`.
- **Summary:** Named invariant `INT-I8` drops the second half of `D11 Q19.8` (`"or silently claiming synchronization or assurance"`). Unanimous **`low`** severity; restore omitted clause.

#### `CS-REV-001-CF36` — `MOD-02` Conflates `Finding` with `Specification Defect` (`"supply ... cross-boundary findings"`)
- **Originals:** `C01-F013`. **Scrutineers:** `C03-XE01`, `C04-XE01`.
- **Verified Locators:** `MOD-02` (`L54`) vs `D02` and `GLOSSARY.md` (`Review Context`, `Finding`).
- **Summary:** Replacing `D02`/`GLOSSARY.md`'s `"reveal cross-boundary defects"` with `"supply ... cross-boundary findings"` violates `GLOSSARY.md`'s `_Avoid_` rule distinguishing `Finding` from `Specification Defect`. (`C03` qualifies cross-boundary scope anchor sub-claim as minor.) Unanimous **`low`** severity; restore `D02` wording.

#### `CS-REV-001-CF37` — Syntactic Attachment Ambiguity of `"until resolved"` in `MOD-03`
- **Originals:** `C01-F014`. **Scrutineers:** `C03-XE01`, `C04-XE01`.
- **Verified Locators:** `MOD-03` (`L56`) vs `D02`.
- **Summary:** Merging two `D02` sentences attaches `"until resolved"` to `"Preserve original Source Statements separately from proposed Interpretations"`. (`C03` flags as borderline editorial polish given `§0.2`/`MOD-05` protection.) Unanimous **`low`** severity; split back into `D02`'s two sentences.

#### `CS-REV-001-CF38` — `FND-06` Omits `"such as"` from `D06 §3` / `GLOSSARY.md`
- **Originals:** `C01-F015`. **Scrutineers:** `C03-XE01`, `C04-XE01`.
- **Verified Locators:** `FND-06` (`L217`) vs `D06 §3` and `GLOSSARY.md` (`Finding Relationship`).
- **Summary:** Omitting `"such as"` right above `FND-07`'s explicit `(e.g., ...)` makes the seven `Finding Relationship` types read as a closed enumeration against `D06 §3`. Unanimous **`low`** severity; restore `"such as"`.
