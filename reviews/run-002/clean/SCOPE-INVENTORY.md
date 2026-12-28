# Review Scope Inventory — CS-REV-002-B2 (Frozen Snapshot `CS-REV-001-B2`)

**Subject:** `reviews/run-002/clean/SPECIFICATION.md` (commit `2471eaaac411f104656e21d07ca716e5791a719a`, blob `eba0c957d7a0b4fc1aa5c96c0d0699c81c1810a8`, SHA-256 `9ac96ff86bb60bce591394cfdd5607efd658a136e63b5989899c2bf654d50557`, 972 lines)
**Vocabulary:** `reviews/run-002/clean/GLOSSARY.md` (blob `7be43fd5d47db03ef58fad35fe16ecbc8ccc60da`, SHA-256 `719f4caebca5ce85a5cb0395946cdf547a18f696d3080962a2f47f456216ae12`, 1,274 lines, 404 defined concepts)
**Authoritative Context:** `reviews/run-002/clean/AUTHORITATIVE-DECISIONS-EXCERPTS.md` (Wayfinder Map `#1` + `D02`–`D31`)
**Independently Re-enumerated Floor:** `130` requirement groups + `70` named invariants = **`200` numbered units**, plus structural sections (`Header`, `§0/0.1/0.2/0.3`, `§13/13.1/13.2`, `Appendix A`), `36` Markdown tables, `404` glossary concept definitions (correspondence check as relevant), `5` defect families / `17` defect classes, assumptions, qualifiers, source/decision links, missing obligations, and cross-section dependencies.

## 1. Structural Sections & Non-Numbered Obligations

| Unit | Lines | Primary Mandate | Description |
| --- | --- | --- | --- |
| Header & Document Metadata | L1–L9 | C01, C05 | Title, status, snapshot ID, license, planning authority, glossary pin, validation result |
| §0 Scope, status and how to read | L10–L13 | C01, C05 | Product identity and non-orchestration boundary |
| §0.1 Destination and scope | L14–L19 | C03, C05 | Planning destination, out-of-scope items, target status |
| §0.2 Authority, traceability & Normative Drafting Convention | L20–L33 | C01, C05 | D02–D31 authority rules, supersession, MUST/SHOULD/MAY, qualifiers, modality migration |
| §0.3 Reading map | L34–L54 | C01, C02 | Section-to-decision mapping and logical flow |
| §13 Remaining work, unknowns and review handoff | L875–L880 | C03, C05 | Remaining work framing |
| §13.1 Deliberate deferrals & unresolved applicability | L881–L894 | C03, C04 | Deferred concrete details vs unresolved obligations |
| §13.2 Proposed next use of the document | L895–L898 | C05 | Review handoff boundary, non-assurance claim |
| Appendix A Authoritative design decision traceability | L899–L972 | C04, C05 | D02–D31 index, supersession and URLs |
| Glossary correspondence (`GLOSSARY.md`) | L1–L1274 | C01, C05 | Correspondence of key 404 concepts used across B2 semantics |
| Normative tables (36 total) | see §4 below | All (primary per section) | Tables embedded across §0.3–Appendix A |

## 2. Primary Section Mandate Allocation (Accountability Floor, Not Exclusive Scope)

| Section | Requirements | Named Invariants | Total | Primary Lead Critic |
| --- | ---: | ---: | ---: | --- |
| §1 MOD | 7 | 7 | 14 | C01 (Semantic) |
| §2 EPI | 8 | 0 | 8 | C04 (Grounding) |
| §3 TAX | 6 | 4 | 10 | C03 (Coverage) |
| §4 IND | 10 | 0 | 10 | C02 (Logical) |
| §5 FND | 8 | 0 | 8 | C01 (Semantic) |
| §6 PRO | 10 | 8 | 18 | C03 (Coverage) |
| §7 ADJ | 14 | 7 | 21 | C05 (Intent Alignment) |
| §8 EVA | 13 | 7 | 20 | C03 (Coverage) |
| §9 VAL | 16 | 12 | 28 | C02 (Logical) |
| §10 INT | 12 | 8 | 20 | C05 (Intent Alignment) |
| §11 POR | 14 | 9 | 23 | C04 (Grounding) |
| §12 FRM | 12 | 8 | 20 | C02 (Logical) |
| **Total** | **130** | **70** | **200** | **All five read entire B2** |

## 3. Complete 200-Unit Numbered Inventory

| ID | Type | Line | Title | Primary Lead |
| --- | --- | ---: | --- | --- |
| `MOD-01` | Requirement group | L59 | Review subject | C01 |
| `MOD-02` | Requirement group | L61 | Snapshot, scope and context | C01 |
| `MOD-03` | Requirement group | L63 | Source and meaning | C01 |
| `MOD-04` | Requirement group | L65 | Specification Items | C01 |
| `MOD-05` | Requirement group | L78 | Logical item record | C01 |
| `MOD-06` | Requirement group | L80 | Evolution and representation | C01 |
| `MOD-07` | Requirement group | L82 | Acceptance Status state model, Authorized Reliance and Unknown Resolution | C01 |
| `EPI-01` | Requirement group | L117 | Scoped authority and evidence | C04 |
| `EPI-02` | Requirement group | L119 | Epistemic roles | C04 |
| `EPI-03` | Requirement group | L121 | Provenance and derivations | C04 |
| `EPI-04` | Requirement group | L123 | Evidence assessment | C04 |
| `EPI-05` | Requirement group | L125 | Independent evidence and counterexamples | C04 |
| `EPI-06` | Requirement group | L127 | Investigation and authority limits | C04 |
| `EPI-07` | Requirement group | L129 | Uncertainty and changing applicability | C04 |
| `EPI-08` | Requirement group | L131 | Three assurance dimensions | C04 |
| `TAX-01` | Requirement group | L145 | Defect and claim | C03 |
| `TAX-02` | Requirement group | L147 | Extensible five-family, seventeen-class taxonomy | C03 |
| `TAX-03` | Requirement group | L169 | Substantiation | C03 |
| `TAX-04` | Requirement group | L171 | Causality and independent dimensions | C03 |
| `TAX-05` | Requirement group | L173 | Evaluate both discovery and erroneous flags | C03 |
| `TAX-06` | Requirement group | L175 | External Dependency boundaries, transitive reliance and Dependency Assessment | C03 |
| `IND-01` | Requirement group | L196 | Multidimensional independence | C02 |
| `IND-02` | Requirement group | L198 | Minimum viable contract | C02 |
| `IND-03` | Requirement group | L207 | Mandates and model choices | C02 |
| `IND-04` | Requirement group | L209 | Information and disclosure boundaries | C02 |
| `IND-05` | Requirement group | L221 | Common dependencies and changed baseline | C02 |
| `IND-06` | Requirement group | L223 | Review Configuration and limitations | C02 |
| `IND-07` | Requirement group | L225 | Subsequent scrutiny | C02 |
| `IND-08` | Requirement group | L227 | Scoped authorship, lineage and Non-Author Eligibility | C02 |
| `IND-09` | Requirement group | L233 | Per-attempt disclosure boundaries and cohort sealing | C02 |
| `IND-10` | Requirement group | L238 | Positive Context Isolation evidence minimum and mode-specific profiles | C02 |
| `FND-01` | Requirement group | L255 | Logical identity and granularity | C01 |
| `FND-02` | Requirement group | L257 | Logical minimum record | C01 |
| `FND-03` | Requirement group | L271 | Evidential state | C01 |
| `FND-04` | Requirement group | L282 | Severity and priority | C01 |
| `FND-05` | Requirement group | L294 | Review Contribution | C01 |
| `FND-06` | Requirement group | L296 | Consolidation and relationships | C01 |
| `FND-07` | Requirement group | L298 | Lifecycle distinctions and traceability | C01 |
| `FND-08` | Requirement group | L300 | Finding-to-decision links | C01 |
| `PRO-01` | Requirement group | L306 | Run and baseline | C03 |
| `PRO-02` | Requirement group | L308 | Roles and responsibilities | C03 |
| `PRO-03` | Requirement group | L320 | Seven logical phases | C03 |
| `PRO-04` | Requirement group | L332 | Method and coverage planning | C03 |
| `PRO-05` | Requirement group | L342 | Investigation and self-falsification | C03 |
| `PRO-06` | Requirement group | L344 | Coverage and disclosure | C03 |
| `PRO-07` | Requirement group | L346 | Review Package | C03 |
| `PRO-08` | Requirement group | L348 | Iteration and direct Decision Requests | C03 |
| `PRO-09` | Requirement group | L350 | Stopping, state partition and Review Checkpoint custody | C03 |
| `PRO-10` | Requirement group | L357 | Controlled pre-adjudication escalation, localized pauses and resumption assessment | C03 |
| `ADJ-01` | Requirement group | L383 | Separate judgment, action and resolution | C05 |
| `ADJ-02` | Requirement group | L385 | Decision authority | C05 |
| `ADJ-03` | Requirement group | L387 | Evidential judgment and dissent | C05 |
| `ADJ-04` | Requirement group | L389 | Disposition and authorization | C05 |
| `ADJ-05` | Requirement group | L401 | Decision Record | C05 |
| `ADJ-06` | Requirement group | L403 | Revision | C05 |
| `ADJ-07` | Requirement group | L405 | Risk Acceptance Record | C05 |
| `ADJ-08` | Requirement group | L407 | Verified Finding Resolution | C05 |
| `ADJ-09` | Requirement group | L409 | Reopening and supersession | C05 |
| `ADJ-10` | Requirement group | L411 | Adjudication Completion and package | C05 |
| `ADJ-11` | Requirement group | L413 | Scope-sensitive Adjudicator and assessment independence | C05 |
| `ADJ-12` | Requirement group | L422 | Consequential severity governance, independent challenge and downgrade confirmation | C05 |
| `ADJ-13` | Requirement group | L428 | Non-voting dispute resolution, Derivation Checks and bounded progress | C05 |
| `ADJ-14` | Requirement group | L433 | Compositional successor revalidation, Correction Verification and editorial immateriality | C05 |
| `EVA-01` | Requirement group | L457 | Falsifiable hypotheses | C03 |
| `EVA-02` | Requirement group | L466 | Corpus and reference assessment | C03 |
| `EVA-03` | Requirement group | L468 | Dogfooding versus controlled evidence | C03 |
| `EVA-04` | Requirement group | L470 | Configurations and comparison | C03 |
| `EVA-05` | Requirement group | L472 | Defect Matching and counting | C03 |
| `EVA-06` | Requirement group | L474 | Quality metrics | C03 |
| `EVA-07` | Requirement group | L486 | Complementarity and phase contribution | C03 |
| `EVA-08` | Requirement group | L488 | Efficiency and conformance | C03 |
| `EVA-09` | Requirement group | L490 | Partitioning and scientific integrity | C03 |
| `EVA-10` | Requirement group | L492 | Independent assessment and reproducibility | C03 |
| `EVA-11` | Requirement group | L494 | Analysis and acceptance | C03 |
| `EVA-12` | Requirement group | L496 | Publication and bounded claims | C03 |
| `EVA-13` | Requirement group | L498 | Held-out evaluation storage boundary, custody, contamination and retirement | C03 |
| `VAL-01` | Requirement group | L531 | Purpose and policy | C02 |
| `VAL-02` | Requirement group | L533 | Individual condition and condition-first aggregate result | C02 |
| `VAL-03` | Requirement group | L543 | Assurance package, independent evaluation and authority separation | C02 |
| `VAL-04` | Requirement group | L545 | Non-waivable constraints and assurance integrity | C02 |
| `VAL-05` | Requirement group | L547 | Default risk-sensitive blocking baseline | C02 |
| `VAL-06` | Requirement group | L559 | Material unestablished hypotheses, Evidence Conflicts and Blocking Uncertainty | C02 |
| `VAL-07` | Requirement group | L561 | Independent-review and minimum coverage default | C02 |
| `VAL-08` | Requirement group | L563 | Residual Risk Assessment | C02 |
| `VAL-09` | Requirement group | L565 | Validation Record | C02 |
| `VAL-10` | Requirement group | L567 | Gate Revalidation and successor-bound evaluation | C02 |
| `VAL-11` | Requirement group | L569 | Policy evolution | C02 |
| `VAL-12` | Requirement group | L571 | Validation Handoff and downstream behavior | C02 |
| `VAL-13` | Requirement group | L573 | Minimum default coverage adequacy and independent coverage reconciliation | C02 |
| `VAL-14` | Requirement group | L579 | Deterministic condition-level Validation Blocking Matrix | C02 |
| `VAL-15` | Requirement group | L592 | Proceed Authorization, Adapted Policies and exceptional Critical Risk safeguards | C02 |
| `VAL-16` | Requirement group | L597 | Policy immutability, Evidence Reuse Assessment and Policy Transition protocol | C02 |
| `INT-01` | Requirement group | L625 | Scope and canonical ownership | C05 |
| `INT-02` | Requirement group | L627 | Decision Needs and ticket distinction | C05 |
| `INT-03` | Requirement group | L629 | Review checkpoints and map evolution | C05 |
| `INT-04` | Requirement group | L631 | Referral lifecycle, Referral Eligibility and Request–Referral Correspondence | C05 |
| `INT-05` | Requirement group | L633 | Decision Matching and duplicate prevention | C05 |
| `INT-06` | Requirement group | L645 | Evidence handoff | C05 |
| `INT-07` | Requirement group | L647 | Decision Return | C05 |
| `INT-08` | Requirement group | L649 | Reconsideration and supersession | C05 |
| `INT-09` | Requirement group | L651 | Decision Workflow Contract | C05 |
| `INT-10` | Requirement group | L661 | Integration Authority Mode | C05 |
| `INT-11` | Requirement group | L663 | Integration Reconciliation and failure behavior | C05 |
| `INT-12` | Requirement group | L676 | Map completion | C05 |
| `POR-01` | Requirement group | L697 | Portable Core and Harness Adapters | C04 |
| `POR-02` | Requirement group | L699 | Skills and role mandates | C04 |
| `POR-03` | Requirement group | L701 | Canonical artifact representation and Artifact Representation Inventory | C04 |
| `POR-04` | Requirement group | L733 | Execution modes and interoperability targets | C04 |
| `POR-05` | Requirement group | L735 | Harness Adapter Contract | C04 |
| `POR-06` | Requirement group | L747 | Capability Assessment and isolation | C04 |
| `POR-07` | Requirement group | L749 | Least privilege and cross-harness execution | C04 |
| `POR-08` | Requirement group | L751 | Graceful degradation and continuity | C04 |
| `POR-09` | Requirement group | L753 | Packaging boundaries | C04 |
| `POR-10` | Requirement group | L776 | Distribution | C04 |
| `POR-11` | Requirement group | L778 | Releases and compatibility | C04 |
| `POR-12` | Requirement group | L780 | Adapter Conformance and release claims | C04 |
| `POR-13` | Requirement group | L788 | Contribution conventions | C04 |
| `POR-14` | Requirement group | L790 | Artifact Reference Integrity, compatibility and migration | C04 |
| `FRM-01` | Requirement group | L814 | Role and optionality | C02 |
| `FRM-02` | Requirement group | L816 | Priority targets and defect classes | C02 |
| `FRM-03` | Requirement group | L829 | Selection and scope | C02 |
| `FRM-04` | Requirement group | L831 | Formal Analysis Result | C02 |
| `FRM-05` | Requirement group | L844 | Model Fidelity Assessment and abstraction | C02 |
| `FRM-06` | Requirement group | L846 | Counterexample and Witness applicability | C02 |
| `FRM-07` | Requirement group | L848 | Meaningful guarantees | C02 |
| `FRM-08` | Requirement group | L850 | Formal Analysis Record | C02 |
| `FRM-09` | Requirement group | L852 | Integration into the existing protocol | C02 |
| `FRM-10` | Requirement group | L854 | Adjudication, authority and gate | C02 |
| `FRM-11` | Requirement group | L856 | Formal Revalidation | C02 |
| `FRM-12` | Requirement group | L858 | Formal contribution to evaluation and dogfooding | C02 |
| `MOD-I1` | Named invariant | L105 | Acceptance state integrity | C01 |
| `MOD-I2` | Named invariant | L106 | Acceptance authority integrity | C01 |
| `MOD-I3` | Named invariant | L107 | Epistemic separation | C01 |
| `MOD-I4` | Named invariant | L108 | Challenge preservation | C01 |
| `MOD-I5` | Named invariant | L109 | Unknown integrity | C01 |
| `MOD-I6` | Named invariant | L110 | Acceptance evolution integrity | C01 |
| `MOD-I7` | Named invariant | L111 | Normative force preservation | C01 |
| `TAX-I1` | Named invariant | L187 | Ownership neutrality | C03 |
| `TAX-I2` | Named invariant | L188 | Dependency boundary integrity | C03 |
| `TAX-I3` | Named invariant | L189 | Dependency evidential integrity | C03 |
| `TAX-I4` | Named invariant | L190 | Dependency applicability integrity | C03 |
| `PRO-I1` | Named invariant | L370 | Baseline integrity | C03 |
| `PRO-I2` | Named invariant | L371 | Independence integrity | C03 |
| `PRO-I3` | Named invariant | L372 | Record integrity | C03 |
| `PRO-I4` | Named invariant | L373 | Epistemic integrity | C03 |
| `PRO-I5` | Named invariant | L374 | Authority integrity | C03 |
| `PRO-I6` | Named invariant | L375 | Coverage integrity | C03 |
| `PRO-I7` | Named invariant | L376 | Outcome integrity | C03 |
| `PRO-I8` | Named invariant | L377 | Escalation and continuity integrity | C03 |
| `ADJ-I1` | Named invariant | L445 | Decision integrity | C05 |
| `ADJ-I2` | Named invariant | L446 | Status integrity | C05 |
| `ADJ-I3` | Named invariant | L447 | Dissent integrity | C05 |
| `ADJ-I4` | Named invariant | L448 | Resolution integrity | C05 |
| `ADJ-I5` | Named invariant | L449 | Risk integrity | C05 |
| `ADJ-I6` | Named invariant | L450 | Evolution integrity | C05 |
| `ADJ-I7` | Named invariant | L451 | Handoff integrity | C05 |
| `EVA-I1` | Named invariant | L519 | Reference answers must not be exposed during blind evaluation. | C03 |
| `EVA-I2` | Named invariant | L520 | Compared configurations receive fair, documented conditions. | C03 |
| `EVA-I3` | Named invariant | L521 | Unresolved/unadjudicated claims are not silently counted as correct or incorrect. | C03 |
| `EVA-I4` | Named invariant | L522 | Failed or unfavorable runs do not disappear from results. | C03 |
| `EVA-I5` | Named invariant | L523 | Acceptance criteria are established before held-out evaluation. | C03 |
| `EVA-I6` | Named invariant | L524 | Effectiveness claims do not exceed the scope of supporting evidence. | C03 |
| `EVA-I7` | Named invariant | L525 | Active held-out cases, unreleased reference assessments and cross-run feedback remain partitioned under enforceable storage/custody boundaries, with contamination and retirement transparently recorded and no exposed fixture relabeled as blind held-out data. [D27] | C03 |
| `VAL-I1` | Named invariant | L608 | Baseline | C02 |
| `VAL-I2` | Named invariant | L609 | Acceptance and non-vacuity | C02 |
| `VAL-I3` | Named invariant | L610 | Epistemic | C02 |
| `VAL-I4` | Named invariant | L611 | Integrity | C02 |
| `VAL-I5` | Named invariant | L612 | Authority and permission separation | C02 |
| `VAL-I6` | Named invariant | L613 | Traceability | C02 |
| `VAL-I7` | Named invariant | L614 | Evolution | C02 |
| `VAL-I8` | Named invariant | L615 | Assurance | C02 |
| `VAL-I9` | Named invariant | L616 | Framing invariance | C02 |
| `VAL-I10` | Named invariant | L617 | Coverage adequacy | C02 |
| `VAL-I11` | Named invariant | L618 | Blocking matrix completeness and determinism | C02 |
| `VAL-I12` | Named invariant | L619 | Assessment independence | C02 |
| `INT-I1` | Named invariant | L684 | Independence | C05 |
| `INT-I2` | Named invariant | L685 | Ownership | C05 |
| `INT-I3` | Named invariant | L686 | Authority | C05 |
| `INT-I4` | Named invariant | L687 | Traceability | C05 |
| `INT-I5` | Named invariant | L688 | Identity | C05 |
| `INT-I6` | Named invariant | L689 | Lifecycle | C05 |
| `INT-I7` | Named invariant | L690 | Scope | C05 |
| `INT-I8` | Named invariant | L691 | Integrity | C05 |
| `POR-I1` | Named invariant | L800 | Dependency | C04 |
| `POR-I2` | Named invariant | L801 | Semantic | C04 |
| `POR-I3` | Named invariant | L802 | Identity | C04 |
| `POR-I4` | Named invariant | L803 | Authority | C04 |
| `POR-I5` | Named invariant | L804 | Independence | C04 |
| `POR-I6` | Named invariant | L805 | Limitation | C04 |
| `POR-I7` | Named invariant | L806 | Continuity | C04 |
| `POR-I8` | Named invariant | L807 | Conformance | C04 |
| `POR-I9` | Named invariant | L808 | Reference and representation integrity | C04 |
| `FRM-I1` | Named invariant | L866 | Fidelity | C02 |
| `FRM-I2` | Named invariant | L867 | Conditionality | C02 |
| `FRM-I3` | Named invariant | L868 | Result integrity | C02 |
| `FRM-I4` | Named invariant | L869 | Non-vacuity | C02 |
| `FRM-I5` | Named invariant | L870 | Applicability | C02 |
| `FRM-I6` | Named invariant | L871 | Independence | C02 |
| `FRM-I7` | Named invariant | L872 | Authority | C02 |
| `FRM-I8` | Named invariant | L873 | Evolution | C02 |

## 4. Markdown Tables Inventory (36 Tables)

| # | Start Line | Header Preview |
| ---: | ---: | --- |
| 1 | L36 | `/ Section / Domain / Decisions /` |
| 2 | L67 | `/ Item type / Role /` |
| 3 | L84 | `/ Acceptance Status / Logical meaning /` |
| 4 | L103 | `/ ID / Invariant / Required property /` |
| 5 | L133 | `/ Dimension / Question /` |
| 6 | L149 | `/ Family / Class / Detection criterion /` |
| 7 | L185 | `/ ID / Invariant / Required property /` |
| 8 | L211 | `/ Information / Initial examination (pre-seal within cohort) / Post-disclosure / Cross-exa` |
| 9 | L243 | `/ Execution mode / Additional positive evidence profile beyond the common minimum /` |
| 10 | L259 | `/ Group / Required representational capacity /` |
| 11 | L273 | `/ State / Meaning /` |
| 12 | L284 | `/ Severity / Meaning /` |
| 13 | L310 | `/ Role / Responsibility /` |
| 14 | L322 | `/ Phase / Responsibility and expected output /` |
| 15 | L334 | `/ Family / Illustrative method /` |
| 16 | L368 | `/ ID / Invariant / Required property /` |
| 17 | L391 | `/ Disposition / Authority/boundary /` |
| 18 | L443 | `/ ID / Invariant / Required property /` |
| 19 | L459 | `/ ID / Hypothesis question /` |
| 20 | L476 | `/ Metric / Definition /` |
| 21 | L501 | `/ Material / Public monorepo (`evaluation/`) / release / Protected storage / authorized ac` |
| 22 | L517 | `/ ID / Required property /` |
| 23 | L535 | `/ Condition assessment pattern / Primary Validation Result /` |
| 24 | L549 | `/ Applicable substantiated unaddressed severity / Default required treatment for risk elig` |
| 25 | L582 | `/ Order / Established case for the obligation / claim / Condition-level assessment /` |
| 26 | L606 | `/ ID / Invariant / Required property /` |
| 27 | L635 | `/ Existing correspondence / Action /` |
| 28 | L665 | `/ Failure / Required response /` |
| 29 | L682 | `/ ID / Invariant / Required property /` |
| 30 | L703 | `/ Artifact / logical category / Canonical target representation / relationship /` |
| 31 | L798 | `/ ID / Invariant / Required property /` |
| 32 | L818 | `/ Target / Examination question /` |
| 33 | L833 | `/ Outcome / Meaning /` |
| 34 | L864 | `/ ID / Invariant / Required property /` |
| 35 | L883 | `/ Matter / Status / authority /` |
| 36 | L906 | `/ Decision / Authoritative resolution / Candidate section / ID family /` |

## 5. Defect Families & 17 Defect Classes

| Family | Classes | Primary Critic |
| --- | --- | --- |
| Semantic | Ambiguity, Imprecision, Terminology Inconsistency | C01 |
| Logical | Contradiction, Infeasibility, Vacuity | C02 |
| Coverage | Omission, Underconstraint, Overconstraint, Missing Progress Property | C03 |
| Grounding | False Assumption, Grounding Gap, Unsupported Inference, Invalid External Dependency | C04 |
| Intent Alignment | Incorrect Requirement, Policy Misapplication, Goal Displacement | C05 |
