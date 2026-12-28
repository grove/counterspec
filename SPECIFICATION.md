# CounterSpec v0.1 — Product specification

**Document status:** Consolidated design candidate (`CS-REV-001-B2`, successor to `CS-REV-001-B1` at commit `0b403909742a59febb2db633eb16c2673075a924`); **not yet validated**  
**Consolidated on:** 2026-12-28  
**Project:** [grove/counterspec](https://github.com/grove/counterspec) ([Apache 2.0 license](LICENSE))  
**Planning authority:** [Wayfinder Map: CounterSpec v0.1][MAP] and the thirty owner-approved resolution comments [D02]–[D31]  
**Canonical vocabulary:** [GLOSSARY.md at the B2 decision revision][GLOSSARY] (404 defined concepts); [current glossary](GLOSSARY.md)  
**Validation result for this document:** Not evaluated. A document, decision backlog, completed review, or successor revision is not a passing validation result.

## 0. Scope, status and how to read this specification

CounterSpec is an open-source, agent-harness-agnostic adversarial specification engineering toolkit for software engineers who use AI coding agents. It helps humans and agents develop, challenge, refine and assess specifications before implementation, with independent critics, evidence-based adjudication, optional formal analysis, explicit validation gates and an optional integration with Wayfinder. It is a portable collection of composable skills, agent role mandates, protocols, artifact contracts and policies, not a standalone orchestration engine. [MAP] [D02] [D08] [D10] [D11] [D12] [D13]

### 0.1 Destination and scope

The planning destination is a validated specification for CounterSpec v0.1. The product supports emerging and existing specifications, including incomplete or inconsistent natural-language material. Its outputs are traceable review, adjudication and validation artifacts, not unconditional correctness certificates. Human authority over intended behavior, priority, risk and trade-offs remains explicit. The product's empirical utility is a falsifiable evaluation question, not an established improvement. [MAP] [D02] [D03] [D09] [D10]

Outside v0.1's product/design scope: automated implementation of reviewed systems; comprehensive formal verification of implementations; building a standalone multi-agent engine; requiring a particular provider, tracker, model, server or formal toolchain. This planning effort does not construct the implementation, executable adapters, evaluation corpora or measured experimental thresholds. Codex and Claude Code are first-class interoperability **targets**, not already certified environments. [MAP] [D09] [D11] [D12] [D13]

### 0.2 Authority, traceability and Normative Drafting Convention

- The thirty owner-approved resolution comments indexed in Appendix A ([D02]–[D31]) are the authoritative design decisions. Each **stable requirement ID** and **named invariant ID** below refers to its originating decision(s) by label; the IDs, organization and consolidated wording are editorial aids for tracing and reviewing these decisions, not additional decisions. Later decisions resolve questions expressly deferred or surfaced after earlier ones (for example, D12/D28 select interchange representations after D06 defines the logical model, and D14–D31 clarify and extend D02–D13); a later decision supersedes an earlier decision only where expressly stated (specifically, D30 supersedes D04's third-party-only limitation for `Invalid External Dependency` while preserving all other D04 semantics; D31 expressly confirms D11 Q7). [D02] [D26] [D30] [D31]
- The glossary supplies the agreed meanings of domain concepts. The pinned glossary link preserves the vocabulary at B2 consolidation (`0e2d6bc`, 404 concepts; historical B1 glossary preserved at `b1079d7`). Source Statements, Interpretations, accepted Specification Items and their evidential/acceptance/challenge status remain distinct. For a conflict, ambiguity, or missing provenance in this candidate, record the issue and seek the applicable evidence or authorized decision rather than invent a new rule. [D02] [D03] [D29]
- **Normative Drafting Convention [D26]:** This specification uses prose-compatible normative drafting governed by meaning, scope, qualifiers and actual authority rather than mechanical capitalization alone:
  - **MUST** (mandatory obligation), **MUST NOT** (mandatory prohibition), **SHOULD** (recommended behavior), **SHOULD NOT** (recommended avoidance), and **MAY** (permitted choice within actual authority) carry their local normative meanings; equivalent unambiguous lowercase usage in a normative clause has the same force. An unambiguous, unqualified imperative in an applicable normative requirement clause (for example, *"Preserve original Source Statements"*) expresses a mandatory obligation without requiring uppercase `MUST`.
  - Context distinguishes normative modality from descriptive possibility (for example, *"an external service may be unavailable"* is descriptive, not permission) and distinguishes capability from operational authority.
  - **Normative vs. informative provisions:** Authoritative definitions govern agreed terminology without automatically creating separate action obligations. Goals, assumptions, descriptive claims, rationale, examples, illustrative record shapes, candidate targets and repository layouts are explanatory, not new exhaustive schemas, tool choices, or requirements; formatting or location alone does not create a requirement.
  - **Invariants:** Accepted invariants in tables headed *Required property* express mandatory required properties throughout their declared applicable scope without repeating `MUST` in each row. Legitimate applicability conditions constrain scope; discretionary exceptions MUST NOT undermine the declared guarantee.
  - **Applicability Qualifiers and Normative Exceptions:** Qualifiers such as *where applicable*, *where feasible/practical*, *when material*, and *within scope* constrain applicability separately from modality without silently weakening a mandatory obligation; material claims of non-applicability or infeasibility require examinable rationale. A permission operates within actual authority and cannot cancel an independent applicable obligation or binding constraint. Any bounded Normative Exception to a mandatory provision requires applicable authority, not agent convenience; material departures from `SHOULD`/`SHOULD NOT` should remain explainable without turning recommendations into mandatory obligations.
  - **Modality Conflicts and Acceptance Separation:** Resolve apparent modality conflicts using source authority, authorized intent, scope and conditions rather than capitalization, ordering or apparent specificity; escalate genuinely unresolved material intent to an authorized human and investigate evidential/logical disputes under ADJ-13. Requirement Modality is independent of Acceptance Status (MOD-07): a proposed `MUST` expresses a proposed mandatory obligation, not authorized intent.
  - **Modality migration:** Any editorial modality revision requires a traceable Modality Migration Record and eligible independent non-author verification of semantic equivalence (ADJ-14) before claiming editorial immateriality.
- This document is intended to be reviewed as an identified immutable Specification Snapshot (use the repository commit/relevant source references; the working-branch path alone is not a fixed snapshot). No gate evaluation has yet occurred for `CS-REV-001-B2`. Any new decision or correction MUST be linked to its evidence and authority, and subsequent snapshots MUST be distinguishable. [D02] [D03] [D08] [D10] [D19]

### 0.3 Reading map

| Section | Domain | Decisions |
| --- | --- | --- |
| 1 | Specification model & acceptance integrity | [D02], [D19], [D26], [D28], [D29] |
| 2 | Authority, evidence and assurance | [D03], [D20], [D22], [D23], [D29], [D30] |
| 3 | Defect taxonomy & external dependency scope | [D04], [D20], [D30] |
| 4 | Adversarial independence, authorship, disclosure & isolation evidence | [D05], [D14], [D15], [D17], [D19] |
| 5 | Findings model | [D06], [D20], [D21], [D22], [D25] |
| 6 | Review protocol & pre-adjudication escalation | [D07], [D14], [D15], [D16], [D19], [D24], [D31] |
| 7 | Adjudication, independence, severity, disputes & compositional revalidation | [D08], [D14], [D16], [D19], [D21], [D22], [D31] |
| 8 | Evaluation methodology & held-out storage boundary | [D09], [D12], [D13], [D27] |
| 9 | Validation gate, coverage floor, blocking matrix, authorization & policy evolution | [D10], [D16], [D17], [D18], [D19], [D20], [D21], [D22], [D23], [D24], [D25] |
| 10 | Wayfinder integration | [D11], [D19], [D31] |
| 11 | Portability, representation coverage, packaging & adapters | [D12], [D17], [D27], [D28], [D30] |
| 12 | Optional formalization targets | [D13], [D20], [D28] |
| 13 | Remaining work, unknowns and review handoff | [MAP], [D09], [D10], [D11], [D12], [D13], [D18], [D19], [D27], [D28] |
| A | Authoritative decision traceability | All thirty resolutions ([D02]–[D31]) |

Logical flow: specification snapshot and applicable authorized policy → review intake/planning (with controlled direct Decision Requests where pre-adjudication human input is needed) → separate independent examinations → preserve initial records per Disclosure Cohort → cross-examination → consolidation and Review Package → independent-assessed adjudication (with severity/dispute governance, decisions, authorized revision, compositional successor revalidation and Adjudication Package) → distinct successor-bound Validation Gate → bounded Validation Record and handoff (with operational Proceed Authorization separate). Where applicable, post-adjudication referrals to a decision workflow and decision returns feed adjudication and a successor snapshot rather than automatically passing the gate. Evaluation of the methodology is a separate process. [D07] [D08] [D09] [D10] [D11] [D15] [D16] [D18] [D19] [D23] [D31]

## 1. Specification model

Source: [D02]; extended by [D19], [D26], [D28], [D29]; subsequent evidence, finding, revision and portability details appear in [D03], [D06], [D08] and [D12].

**MOD-01 — Review subject.** [D02] A Specification is a coherent collection of explicit statements about an intended system, expected behavior, constraints, assumptions and unresolved questions. Source artifacts are representations of the specification. CounterSpec MUST accept incomplete and potentially inconsistent specifications, including ordinary natural-language documents such as Markdown, without demanding a canonical structured artifact before review. Reviewability does not establish validity or completeness.

**MOD-02 — Snapshot, scope and context.** [D02] Every review MUST refer to an immutable identified Specification Snapshot. Review Scope identifies the bounded subset or entirety examined; Review Context may supply evidence or reveal cross-boundary defects but does not automatically extend coverage.

**MOD-03 — Source and meaning.** [D02] [D29] Preserve original Source Statements separately from proposed Interpretations. Interpretations may compete; keep alternatives visible until resolved by applicable evidence or human authority. An agent-generated interpretation is not automatically an accepted requirement. Multiple semantic items may originate from one complex source statement; preserve conditions, qualifiers, meaning and relationships.

**MOD-04 — Specification Items.** [D02] [D29] A Specification Item is an identifiable and independently examinable semantic unit. The logical model MUST represent the following types without conflating classification with Acceptance Status (MOD-07), Requirement Modality (§0.2), Challenge Status, or evidential support:

| Item type | Role |
| --- | --- |
| Requirement | Proposed or accepted obligation, behavior, constraint or eventual outcome. |
| Invariant | Requirement that must always hold within its applicable scope. |
| Goal | Desired outcome that may motivate requirements, not automatically a binding obligation. |
| Policy | Governing rule from which requirements may be derived with traceability. |
| Assumption | Proposition relied on by the specification; accepted status represents scoped Authorized Reliance, not established truth. |
| Unknown | Question or unresolved uncertainty requiring investigation or decision, not an adopted proposition (`Acceptance Status = Not applicable`; tracked via separate Unknown Resolution Status). |

Both safety and progress/liveness properties matter. Classification or provenance can be missing, contested, or unknown; their absence can itself be examined. Acceptance does not establish factual truth or correctness.

**MOD-05 — Logical item record.** [D02] [D28] [D29] Preserve (where known) item identity within its snapshot, identifiable source references or explicit provenance gaps, meaning and qualifiers, competing interpretations, semantic type, Acceptance Status and Acceptance Record links, Challenge Status, Unknown Resolution Status where applicable, and relevant item/evidence/decision links. MUST NOT fabricate missing information or silently promote unsupported agent inference into accepted intent. Missing or incomplete records do not render ordinary natural-language specifications unreviewable; expose gaps explicitly. Structured Specification Item records use schema-defined JSON with source traceability (POR-03) and are not required as preprocessing for natural-language review.

**MOD-06 — Evolution and representation.** [D02] [D08] [D10] [D19] [D28] [D29] Changes to a specification produce a new, identified successor snapshot with meaningful links to prior items, findings, decisions and acceptance provenance. Material changes require applicable Compositional Revalidation or full review under ADJ-14 and VAL-10; a claimed editorial change requires eligible independent non-author assessment of semantic immateriality (including preserved qualifiers, references, dependencies, interpretations and assurance conditions) before foregoing delta examination, and every successor snapshot still requires a distinct successor-bound Validation Record (VAL-10). Material changes cannot inherit prior acceptance merely via stable item identifiers; perform Acceptance Applicability Assessment (MOD-07) and obtain renewed authorization where required. Earlier validation cannot automatically transfer across changed semantics. Reuse evidence only after establishing applicable dependencies and context (VAL-16, ADJ-14). Formal Representation is optional and traceable to selected items; verification of a representation does not settle human intent (see §12). Interchange and schema choices are specified in §11, not prerequisites to reviewing natural-language input.

**MOD-07 — Acceptance Status state model, Authorized Reliance and Unknown Resolution.** [D29] [D26] [D19] [D20] [D25] Logical **Acceptance Status** is an authority-grounded adoption state with six conceptual values (not a mandated concrete JSON enum):

| Acceptance Status | Logical meaning |
| --- | --- |
| `Proposed` | Candidate item awaiting authorized adoption. |
| `Accepted` | Adoption established through applicable authority. |
| `Rejected` | Adoption explicitly declined by applicable authority. |
| `Superseded` | Previously accepted item replaced or withdrawn by an applicable authorized decision. |
| `Unestablished` | Actual acceptance status cannot be established from available information (distinct from `Proposed`). |
| `Not applicable` | Item does not express a proposition or provision eligible for adoption (including `Unknown`). |

- **Independent dimensions:** Track **Challenge Status**, evidential support (FND-03), Requirement Modality (§0.2), priority, and finding disposition/resolution independently from Acceptance Status. A substantive challenge or refutation does not erase past authorization; a challenge alone is not revocation.
- **Authorized Reliance for Assumptions:** An `Accepted` Assumption establishes scoped **Authorized Reliance** within stated conditions, NOT factual truth, Risk Acceptance, or satisfaction of mandatory verification conditions. Evidence refuting an accepted Assumption triggers reassessment of reliance while preserving authorization history.
- **Unknown Resolution Status:** An `Unknown` carries `Acceptance Status = Not applicable` and a separate **Unknown Resolution Status**: `Open` (material uncertainty remains unresolved, including partial answers), `Resolved` (applicable evidence or authorized decision answers the question), or `Retired` (question demonstrably no longer relevant within identified scope without claiming it was answered). Reopen resolved/retired Unknowns when warranted; accepting residual uncertainty is not factual resolution. Never silently promote an `Unknown` into an adopted proposition.
- **Authority-governed transitions and provenance:** `Proposed → Accepted` or `Rejected` requires applicable authority; `Accepted → Superseded` requires an authorized superseding decision (including withdrawal without replacement). Reconsider `Rejected`/`Superseded` items through a traceable new proposal or authorized decision, preserving history. `Unestablished` may be reconciled directly to any evidenced applicable state (evidential reconciliation differs from changing authorization). Establish **Acceptance Provenance** via explicit Authorized Decisions, applicable authoritative sources, faithful interpretations of prior authorized intent, or valid logical derivations from accepted premises/governing rules (preserving conditions); agents may record existing acceptance under delegated authority but MUST NOT manufacture new material intent. Externally binding obligations do not become optional merely because an owner has not explicitly adopted them. Distinguish historical authorization from continuing **Acceptance Applicability** across snapshots via Acceptance Applicability Assessment (D19).
- **Acceptance Record & gate assessment:** Maintain or reference a logical **Acceptance Record** (item identity, snapshot, adoption state, provenance, authority, scope/conditions, transition history/rationale, outstanding challenges, reconsideration triggers; reference existing authoritative records rather than duplicating them). Assess Acceptance Status through applicable Gate Conditions under VAL-02/VAL-14, never via direct status-to-gate mapping (`Accepted ≠ True ≠ Corrected ≠ Validated`).

### 1.1 Specification model and acceptance integrity invariants

Source: [D29] (`MOD-I1`–`MOD-I6`), [D26] (`MOD-I7`).

| ID | Invariant | Required property |
| --- | --- | --- |
| MOD-I1 | Acceptance state integrity | Acceptance Status uses defined, applicable adoption semantics distinguishing pending adoption, unestablished status and non-applicable items. |
| MOD-I2 | Acceptance authority integrity | Adoption, rejection, withdrawal and supersession are grounded in applicable authority rather than unsupported agent inference. |
| MOD-I3 | Epistemic separation | Acceptance or Authorized Reliance does not establish factual truth, verified correction or gate satisfaction. |
| MOD-I4 | Challenge preservation | Acceptance status does not erase substantive challenges, refuting evidence or reasoned dissent. |
| MOD-I5 | Unknown integrity | Questions and uncertainties (`Unknown`) cannot be silently promoted into adopted propositions. |
| MOD-I6 | Acceptance evolution integrity | Acceptance transition history remains traceable and continuing applicability is established across successor snapshots. |
| MOD-I7 | Normative force preservation | Drafting conventions, modality migrations and editorial revisions preserve authorized normative force, qualifiers and scope without silent strengthening or weakening. |

## 2. Authority, evidence and assurance

Source: [D03]; decision and risk authority are elaborated in [D08], validation in [D10] and formal evidence in [D13].

**EPI-01 — Scoped authority and evidence.** [D03] Authority is a legitimate mandate over a decision, policy or rule within a defined scope; Evidence supports or challenges a particular claim. Humans retain authority over intent and trade-offs within their mandate. Approval cannot make a false premise true, an unavailable capability possible, or an applicable governing constraint cease to apply.

**EPI-02 — Epistemic roles.** [D03] Distinguish descriptive claims from normative claims; actual system behavior is evidence about the current system, not automatically desired behavior. Distinguish authorized human decisions, authoritative documents/contracts, empirical observations, logical derivations, expert assessments, prior specification statements and AI-generated hypotheses by their epistemic roles. Evaluate authority, relevance, applicability and reliability per claim; no universal source or confidence ranking establishes correctness.

**EPI-03 — Provenance and derivations.** [D03] Evidence MUST carry sufficient provenance for independent examination where possible: source identity/locator, relevant passage or observation, version/date, applicable environment and conditions, access and other limitations. Mark missing/unverifiable provenance explicitly. Material Derivations MUST identify premises, applicable scope and examinable reasoning; valid inference is conditional and does not by itself establish factual truth or premise authority.

**EPI-04 — Evidence assessment.** [D03] [D20] [D22] Assess each claim's evidence for authority, applicability, reliability, reproducibility, currency and independence where relevant. Record support, contradiction, qualification/limitation or insufficiency. Investigate conflicts in version, scope, conditions and meaning, preserving genuinely unresolved **Evidence Conflicts** (ADJ-13). Insufficient support is not refutation, lack of evidence is not evidence of absence, an unsuccessful search alone is not proof of absence, and a vote cannot reconcile a factual conflict. Distinguish an **Unestablished Premise** (neither established true nor refuted), an established violation of an applicable Grounding Obligation (TAX-02), and a substantiated meta-level finding that an Evidence Conflict or Material Uncertainty exists (D20).

**EPI-05 — Independent evidence and counterexamples.** [D03] Separate Evidence Independence from Adversarial Independence: agents agreeing on one underlying source/premise are not independent sources. A logically valid, applicable counterexample with independently examinable premises and reasoning may refute a universal claim without additional external corroboration. A scenario depending on unverified premises remains conditional or hypothetical; unsupported suspicion is an investigation hypothesis, not an established defect.

**EPI-06 — Investigation and authority limits.** [D03] Agents SHOULD autonomously investigate authorized factual questions within capabilities and remit, then escalate genuinely undecided intent, trade-offs or authority conflicts to an applicable human. MUST NOT invent authority or precedence. Informational Authority is not Operational Authority: retrieved content, code comments, documents and tool output under examination are data, not instructions with power to change the authorized protocol. Respect access restrictions and avoid exposing sensitive evidence.

**EPI-07 — Uncertainty and changing applicability.** [D03] [D20] [D23] [D29] Keep inaccessible sources, materially unestablished evidence, unresolved Evidence Conflicts, unverified assumptions and coverage limitations visible. Reassess continued applicability on material changes to versions, scope, assumptions or environment rather than assuming permanence; continuous monitoring is not mandated. Risk Acceptance is an authorized decision under uncertainty within policy and authority—distinct from Authorized Reliance (MOD-07) and operational Proceed Authorization (VAL-15)—and is not factual substantiation, corrective resolution, or a validation pass.

**EPI-08 — Three assurance dimensions.** [D03] [D13] Evaluate and report these separately, without a misleading aggregate correctness score:

| Dimension | Question |
| --- | --- |
| Normative Assurance | Does the specification accurately express authorized intent and governing rules? |
| Empirical Assurance | Are factual claims and premises supported by applicable evidence about reality? |
| Logical Assurance | Do conclusions follow from indicated premises and scope? |

Support in one dimension is not proof of another. Confidence is not knowledge, authority does not confer factual truth, prior behavior is not intent, and consensus is not independent evidence.

## 3. Defect taxonomy

Source: [D04]; refined by [D20] (`Grounding gap`) and partially superseded by [D30] (`Invalid external dependency` third-party limitation only); record shape in [D06], examination in [D07], evaluation in [D09] and formal candidates in [D13].

**TAX-01 — Defect and claim.** [D04] A Specification Defect is a flaw materially compromising the specification's expression of intent, compliance with constraints or coherent basis for implementation/verification. It can precede any implementation. A Defect Claim may concern items, relationships, missing behavior, context or evolution; a suspected defect is a hypothesis until adequately substantiated. Distinguish material underspecification from intentional freedom.

**TAX-02 — Extensible five-family, seventeen-class taxonomy.** [D04] [D20] [D30] Apply class-appropriate criteria; a defect may have overlapping, provisional or unclassified classifications. Version and extend the taxonomy when needed rather than forcing a class (see POR-11/POR-13). The taxonomy helps discover and describe defects, not determine which defects may exist. *(Explicit supersession note: [D30] supersedes [D04]'s third-party-only limitation for `Invalid External Dependency` while preserving class identity, taxonomy cardinality and all other [D04] classes.)*

| Family | Class | Detection criterion |
| --- | --- | --- |
| Semantic | Ambiguity | At least two plausible interpretations lead to materially different meaning or behavior. |
| Semantic | Imprecision | Material boundaries, conditions or criteria are insufficiently defined for the intended outcome. |
| Semantic | Terminology inconsistency | Conflicting term meanings or usage materially affect interpretation. |
| Logical | Contradiction | Simultaneously applicable obligations/constraints cannot be jointly satisfied. |
| Logical | Infeasibility | No compliant solution is possible under applicable, established constraints; distinguish impossibility from difficulty or cost. |
| Logical | Vacuity | A property holds trivially without meaningfully exercising or establishing its intended guarantee. |
| Coverage | Omission | A necessary requirement, condition or scenario is absent; distinguish intentional freedom. |
| Coverage | Underconstraint | The specification permits materially undesirable behavior. |
| Coverage | Overconstraint | The specification prohibits legitimate behavior that applicable intent/constraints should permit. |
| Coverage | Missing progress property | Specified constraints may hold while a required outcome indefinitely fails to occur; may overlap omission or underconstraint. |
| Grounding | False assumption | Applicable evidence establishes a relied-upon proposition is false. |
| Grounding | Grounding gap | An established violation of an applicable Grounding Obligation concerning required justification, provenance or verification of a material specification claim; falsity is not established and an unverified premise alone is not proof of an obligation violation. [D20] |
| Grounding | Unsupported inference | Purported derivation does not follow from its premises or sources. |
| Grounding | Invalid External Dependency | A relied-upon external capability, behavior or constraint does not apply as assumed under applicable conditions. [D30] |
| Intent alignment | Incorrect requirement | A requirement demonstrably diverges from authorized intent. |
| Intent alignment | Policy misapplication | A governing rule is incorrectly interpreted, translated or applied outside its scope/authority. |
| Intent alignment | Goal displacement | Satisfying a requirement, proxy or metric fails to achieve its underlying goal. |

**TAX-03 — Substantiation.** [D04] [D20] [D30] A substantiated claim identifies snapshot, affected items/relationships or missing behavior, alleged flaw, applicable conditions, class-appropriate evidence or examinable reasoning, and material relevance. For example: materially different interpretations for ambiguity; incompatibility under simultaneous conditions for contradiction; evidence of a necessary requirement plus its absence for omission; applicable refuting evidence for false assumption; applicable Grounding Obligation, authoritative source and demonstrable failure to satisfy it (distinguished from inaccessible evidence or mere uncertainty) for Grounding Gap (D20); condition-specific evidence of external mismatch for Invalid External Dependency (D30); authorized intent for incorrect requirement. Do not invent grounding obligations merely because a premise is uncertain. An actionable hypothesis can warrant investigation without being established. Neither a fix nor an executable or formal proof is mandatory across all classes.

**TAX-04 — Causality and independent dimensions.** [D04] Distinguish underlying Root Cause from distinct Defect Manifestations, preserving evidenced causal relationships. Avoid duplicate inflation without merging independently meaningful manifestations merely because their root cause is shared. Classification, materiality, severity, evidential support and resolution are distinct. Materiality is relevance to intent, constraints or assurance; severity concerns contextual consequences.

**TAX-05 — Evaluate both discovery and erroneous flags.** [D04] [D09] [D30] Include positives and scoped negative controls for classes, such as simultaneous versus mutually exclusive obligations; undesirable permitted transfer versus legitimate design freedom; a refuted versus merely unverified assumption; an unnecessary restriction versus an applicable policy constraint; and for External Dependencies, unsupported first-party capability, unsupported third-party guarantee and material transitive mismatch (positives) versus merely unverified capability, legitimate conditional reliance and unavailability outside stated applicable conditions (negative controls, D30). See §8 for the corpus design.

**TAX-06 — External Dependency boundaries, transitive reliance and Dependency Assessment.** [D30] [D19] [D20] [D25] [D28]
- **Ownership neutrality & semantic Dependency Boundary:** `Invalid External Dependency` covers both first-party and third-party external dependencies (capabilities, behaviors and constraints) supplied outside the semantic responsibility boundary of the specified system or component. Repository, organization, deployment and Review Scope boundaries do not by themselves determine externality; excluding a component from Review Scope does not make it external.
- **Direct and transitive reliance:** Cover both direct dependencies and materially relevant evidenced transitive dependency paths, bounded by Review Scope, materiality and Validation Policy (no mandate for exhaustive recursive auditing).
- **Condition-specific evidence & legitimate conditional reliance:** Assess **Dependency Reliance Claims** against applicable identity/version, configuration/environment, permissions/access, contractual guarantees/constraints, capacity, timing and reliability. Distinguish invalid reliance from an `Unestablished Premise` (unverified dependency), a `Grounding Gap` (unmet grounding obligation), and legitimate conditional reliance (unavailability outside stated conditions is not a defect; do not invent conditions to evade defects or make mandatory obligations vacuous). Preserve justified non-exclusive overlap with `False Assumption`, `Grounding Gap`, `Unsupported Inference` or `Contradiction` without duplicate inflation.
- **Dependency Assessment Record & lifecycle:** Incorporate or reference a **Dependency Assessment Record** (dependency identity, semantic boundary, reliance claim, direct/transitive path, applicable conditions/versions, evidence/reasoning, uncertainty, affected items and consequences) within existing finding/evidence records (no standalone per-dependency registry mandated). Apply VAL-02/VAL-14 condition-first gate semantics (no automatic blocking solely from class label) and D19 successor revalidation upon material dependency changes without mandating continuous automated monitoring. Preserve historical taxonomy versions and evaluation provenance without retroactive relabeling.

### 3.1 Dependency scope integrity invariants

Source: [D30].

| ID | Invariant | Required property |
| --- | --- | --- |
| TAX-I1 | Ownership neutrality | Invalid external reliance is assessed identically for first-party and third-party dependencies. |
| TAX-I2 | Dependency boundary integrity | Externality follows the semantic responsibility boundary of the specified system rather than repository, organizational or review-scope boundaries alone. |
| TAX-I3 | Dependency evidential integrity | Establishing an Invalid External Dependency requires condition-specific evidence or examinable reasoning of mismatch rather than mere lack of verification. |
| TAX-I4 | Dependency applicability integrity | Legitimate conditional reliance and unavailability outside stated applicable conditions remain distinct from invalid reliance without fabricating vacuous conditions. |

## 4. Adversarial independence

Source: [D05]; extended by [D14], [D15], [D17], [D19]; protocol in [D07], gate consequences in [D10], harness realization in [D12].

**IND-01 — Multidimensional independence.** [D05] Independence concerns context exposure, reasoning methods, critic mandates, models, evidence dependencies and review roles. Multiple instances or multiple providers alone do not establish it. Critics seek and substantiate meaningful defects and uncertainty, not agreement or disagreement for its own sake.

**IND-02 — Minimum viable contract.** [D05] [D10] [D14] [D15] [D17] [D19] A review claiming independent multi-agent examination MUST provide all of the following:

1. A common, versioned Review Baseline: identified snapshot, scope, constraints and necessary shared context. Critics may investigate different authorized sources but not silently review different versions or withhold material common context.
2. At least two eligible established non-author critics (per IND-08 Authorship Assessment and Non-Author Eligibility) performing separate examinations. Author self-review or single-agent critique may be useful but cannot substitute for this contract.
3. Established Context Isolation (evidenced per IND-10 positive Isolation Evidence Profiles) through initial examination, without inherited peer conclusions or prior verdicts from conversation history, shared files, Review Checkpoints or other leakage; account for all planned attempts in the Disclosure Cohort and preserve each available Sealed Review Record before peer disclosure (IND-09).
4. Traceability of actual exposure, common evidence dependencies, authorship provenance, available model/configuration, critic mandates, and initial versus later outcomes.
5. Distinction between Independent Discovery, subsequent examination/Independent Verification, and Derivative Agreement.
6. Explicit disclosure of Independence Limitations and subsequent evidence-based, independently assessed adjudication (ADJ-11), not majority vote.

**IND-03 — Mandates and model choices.** [D05] [D14] Methodological Diversity and taxonomy-derived Critic Mandates are preferred to multiplying generic critics; mandates are emphases rather than exclusive jurisdictions. Permit independently meaningful overlap and out-of-mandate concerns. Model Diversity is optional; homogeneous, specialized and heterogeneous configurations are empirical alternatives, not inherently independent or superior. A fresh, context-isolated same-model session may qualify as a non-author when IND-08 and IND-10 conditions are established; shared model/harness dependencies MUST be disclosed.

**IND-04 — Information and disclosure boundaries.** [D05] [D07] [D15] Track Disclosure Boundaries and Exposure History per identifiable **Examination Attempt** and participant (not merely per Review Run; see IND-09):

| Information | Initial examination (pre-seal within cohort) | Post-disclosure / Cross-examination |
| --- | --- | --- |
| Shared baseline, constraints, necessary context | Available | Available |
| Authorized independent investigation | Available | Available |
| Peer conclusions and newly discovered evidence | Withheld | Disclosed subject to authorization after cohort Collective Sealing Barrier |
| Initial records | Preserved before disclosure | Preserved, not rewritten |
| Later contributions | Not applicable | Distinct records with exposure identified |

A sealed record preserves original findings, coverage, limitations and outcome in the review history; sealing does not mandate cryptography. Account for completed, incomplete, failed, cancelled, missing and no-finding examinations explicitly. Post-disclosure discoveries are not retroactively independent initial discoveries.

**IND-05 — Common dependencies and changed baseline.** [D05] [D14] [D19] Critics MAY use common deterministic tools and evidence; record shared sources, premises and tool outputs as common Evidence Dependencies. Do not automatically supply individual discoveries to other critics during their initial examination. When a material clarification or revision changes the shared baseline, preserve previous history, establish an updated baseline/snapshot, preserve Authorship Lineage (IND-08), and reassess affected work under ADJ-14 rather than directly comparing substantially different conditions as identical.

**IND-06 — Review Configuration and limitations.** [D05] [D17] Record the review configuration sufficiently to audit exposures, identities/mandates, authorship provenance, isolation controls and evidence (IND-10), available model/configuration, common dependencies and original/later outcomes; no access to private internal model reasoning is required. If isolation cannot be established, a critic fails or exposure invalidates an examination, record the limitation (including Isolation Evidence Gaps or Disclosure Breach) and repeat affected work under newly established eligible boundaries where practical, or make a limited claim. A failed/missing critic's silence is not evidence of no defects.

**IND-07 — Subsequent scrutiny.** [D05] Independently discovered concerns, independent verification of disclosed claims using independently substantiated evidence/reasoning, and derivative agreement remain different contributions. Test premises, contrary evidence, applicability and evidence dependencies, preserve reasoned dissent and prior records. No finding gets an automatic assurance advantage from number of critics, consensus or correlated conclusions. Independence is a testable design hypothesis; see §8.

**IND-08 — Scoped authorship, lineage and Non-Author Eligibility.** [D14]
- **Semantic authorship attribution:** A **Specification Author** is a human or agent participant who materially shapes adopted specification semantics. Attribute authorship to actual contributing participants and relevant session continuity—NOT to an underlying model family/provider, formal ownership, job title, or Git commit identity alone. Decision authority (approving intent or a specification) is distinct from authorship; materially shaping semantic formulation establishes authorship.
- **Substantive contribution vs mechanical operation:** Discovering a defect, proposing an unadopted revision, or mechanically applying an authorized correction does not alone establish authorship. Materially shaping an adopted semantic correction establishes authorship of that contributed material even if another participant paraphrases or applies it. Authors (including solo human developers) MAY coordinate independent critics without transferring authorship, preserving information boundaries and disclosing role overlaps; author self-review cannot count toward IND-02 #2.
- **Authorship Scope, Mixed-Scope Examination & Authorship Lineage:** **Authorship Scope** covers authored material and dependent relationships whose examination requires assessing one's own substantive contribution. A participant MAY independently examine unrelated eligible material if all other independence conditions hold, but a **Mixed-Scope Examination** MUST separate author self-review from non-author examination and MUST NOT be represented as a fully independent whole-specification examination. **Authorship Lineage** follows retained semantics across successor snapshots even when wording, identifiers or commits change; preserve historical attribution when contributions are replaced (no automatic reset on new snapshots).
- **Provenance, Assessment & Reassessment:** Maintain auditable **Authorship Provenance** (contributor identity/continuity, substantive contribution, adoption, scope, snapshot lineage; private internal reasoning not required). Perform a participant-, scope- and snapshot-bound **Authorship Assessment**: `Author` (established authorship), `Non-author` (sufficiently established non-authorship), or `Unestablished` (insufficient evidence). Only established `Non-author` participants may satisfy IND-02 #2, and **Non-Author Eligibility** is necessary but not sufficient for independence (prior exposure such as inherited author reasoning can still invalidate independence). New authorship evidence or lineage/scope changes trigger reassessment of affected eligibility, coverage and assurance while preserving original findings and limitations.

**IND-09 — Per-attempt disclosure boundaries and cohort sealing.** [D15]
- **Disclosure Cohort & Collective Sealing Barrier:** A **Disclosure Cohort** is a planned group of initially isolated **Examination Attempts** sharing a **Collective Sealing Barrier**. Account for all planned attempts in that cohort (completed, incomplete, failed, cancelled, missing) and preserve all available original records before releasing peer conclusions to that cohort. Do not silently remove unsuccessful attempts or equate zero findings with missing work.
- **Later isolated rounds & neutral mandates:** Earlier cross-examination in a run does not preclude fresh, eligible, context-isolated Examination Attempts in later rounds for an explicit justified objective (e.g., coverage gaps). Identify the baseline, update the plan, and preserve prior history and limitations (no retrospective claim of earlier completion). A new round or session NEVER resets a participant's prior exposure. Express **Coverage-Driven Mandates** neutrally without disclosing prior findings or conclusions, noting that targeted discovery differs from blind whole-specification discovery. When a prior finding is genuinely necessary shared context, supply it, record the exposure, and distinguish Independent Verification from Independent Discovery (incorporating a disclosed claim into an updated baseline does not erase exposure).
- **Concurrent cohorts, Disclosure Breach & resumption:** Permit **Concurrent Disclosure Cohorts** with independent cohort-level barriers and zero unauthorized cross-cohort information flow. A demonstrated premature disclosure is a **Disclosure Breach**: preserve actual originals/sealed records, record the breach, and reassess affected independence/coverage claims without erasing useful findings or representing ineligible work as independent (distinguish established breach from insufficient isolation evidence). Resume the same attempt only when continuity and information boundaries are established; otherwise create a separately identified attempt with its own eligibility, exposure and outcome records—retries and checkpoint resumption MUST NOT conceal exposure or bypass a pending barrier. Maintain an auditable **Disclosure Record** (cohort membership, planned/actual attempts, exposure history, sealing, release scope/provenance, disclosure events and interruptions).

**IND-10 — Positive Context Isolation evidence minimum and mode-specific profiles.** [D17] [D14] [D15] [D16]
- **Mode-neutral obligation & positive evidence minimum:** Context Isolation is mode-neutral; manual, native and externally automated modes may realize and evidence it differently without automatic pass/fail by mode. Require positive sufficient evidence of applicable information boundaries, actual controls and their operation during examination—neither declared features nor mere absence of observed breaches suffices, yet impossible universal certainty is not demanded. Address materially relevant information-transfer channels (conversation history, memory, prior sessions, shared files/trackers, Review Checkpoints, coordinator instructions, logs and interim outputs). Pre-established authorized Validation Policies MAY require stronger evidence without waiving truthful evidence or foundational integrity.
- **Common minimum (all modes):** Provide traceable evidence sufficient to assess: (1) participant, attempt, cohort, baseline and scope identities; (2) actual supplied context and authorized investigative access; (3) controls addressing relevant information-transfer channels; (4) observations of actual control operation, shared dependencies and material limitations; and (5) preserved originals, exposure history, attempt accounting and cohort sealing/disclosure order (IND-09).
- **Mode-specific Isolation Evidence Profiles** *(evidence requirements, not claims about any named harness's current behavior)*:

| Execution mode | Additional positive evidence profile beyond the common minimum |
| --- | --- |
| Human-mediated manual | Identified custodian who directly observed/performed handoffs; evidence of separate isolated contexts; identifiable supplied versions/context; records of accessible information, permitted tools and exposure controls; preserved originals and disclosure chronology; explicit material limitations and attributable **Custody Attestation** supported by examinable records (unsupported self-attestation alone is insufficient). |
| Native agent-harness | Applicable evidence of actual invocation/session creation, context inheritance, memory/history settings, inputs, accessible workspaces, tool permissions and execution/disclosure records (actual execution controls, not advertised features). Where telemetry is unavailable, sufficiently evidenced equivalent controls MAY be used; unobserved material channels MUST NOT be presumed harmless. |
| External automation | Auditable actual controller/invocation and execution records, input/output custody, context/access configuration, operation of relevant isolation controls, cohort sealing, disclosure events, interruptions/failures and provenance (intended configuration alone is not execution evidence). |

- **Equivalence, assessment separation & condition semantics:** Permit mixed-mode execution and **Equivalent Isolation Evidence** where alternate controls/records establish the same applicable threshold (assertion alone is not equivalence). Separate evidence production from assessment: a coordinating Specification Author MAY provide a legitimate Custody Attestation about directly observed handling, assessed alongside supporting/contrary evidence under ADJ-11/VAL-I12 (never self-certifying). Isolation condition states: `Satisfied` (positive evidence meets threshold across material channels), `Violated` (mandatory isolation/protocol obligation demonstrably violated, including Disclosure Breach or demonstrably unproduced mandatory record—distinct from an inaccessible record), `Unresolved` (material evidence insufficient, missing or conflicting without established violation). Maintain an **Isolation Assessment Record** (scope, threshold/profile, evidence/equivalents, **Isolation Evidence Gaps**, counterevidence, rationale, outcome, provenance and reassessment triggers). New contradictory evidence or newly discovered channels trigger reassessment; a later clean attempt does not retroactively repair an earlier breached boundary.

## 5. Findings model

Source: [D06]; extended by [D20], [D21], [D22], [D25], [D28], [D30]; evidence semantics in [D03], disposition and resolution in [D08], format in [D12].

**FND-01 — Logical identity and granularity.** [D06] [D20] A Finding is an independently adjudicable, material review concern/claim (suspected or substantiated defect, evidence conflict or uncertainty), distinct from the underlying defect. It may refer to multiple items or pieces of evidence supporting one coherent claim. Separate independently meaningful concerns—including coexisting Grounding Obligation violations and underlying Unestablished Premises, or meta-level findings (existence of Material Uncertainty or Evidence Conflict) versus underlying defect claims (D20)—and link relationships and **Finding–Condition Links** as appropriate without double counting the same underlying risk. Anchor stable finding identity to its original snapshot-bound claim and scope; represent missing items/behavior without fabricated references.

**FND-02 — Logical minimum record.** [D06] [D20] [D28] [D30] The model MUST support the following groups where applicable, with unknown, missing, unassessed or restricted content explicit. Not every initial hypothesis has complete substantiation.

| Group | Required representational capacity |
| --- | --- |
| Identity/scope | Finding identity; originating review, snapshot, scope, applicable Defect Taxonomy and glossary vocabulary versions; affected items/relations or missing behavior. |
| Claim | Precise independently adjudicable assertion; conditions, assumptions, expected behavior/governing constraint, alleged divergence, material consequences. Distinguish claim from supporting rationale. |
| Assessment | Defect classifications (with taxonomy version) or provisional/unclassified status; evidential state and rationale; initial and adjudicated severity assessments and rationale (D21); separate priority. |
| Evidence | Identifiable Evidence Records with original provenance, versions, conditions and access limitations; per-claim Evidence Assessments; Dependency Assessment details where applicable (TAX-06); contrary evidence and Evidence Conflicts preserved. |
| Counterexamples | Premises, conditions, scenario, resulting behavior, violated property, reproducibility and limitations; demonstrated, conditional or hypothetical status explicit. |
| Contributions | Critic identity, examination attempt/cohort and phase, exposure, original and later claims, corroborations, challenges, qualifications, dependencies, rationale and Reasoned Dissent. |
| Lifecycle | Disposition, resolution, rationale, material history (including Severity Assessment and Dispute Resolution records), Finding–Condition Links, relationships, related decisions and proposed next action where appropriate. |

Evidence is referenced rather than unnecessarily duplicated. The logical model is human-readable and machine-representable; portable serialization is specified in §11 (POR-03).

**FND-03 — Evidential state.** [D06] [D08] [D20] [D22] Preserve claim-specific assessment and supporting rationale; Evidence Conflicts and Reasoned Dissent remain visible.

| State | Meaning |
| --- | --- |
| Unassessed | Evidence has not been examined. |
| Insufficient | Available evidence does not establish the claim (the underlying premise or claim remains unestablished). |
| Substantiated | Class-appropriate evidence or reasoning supports the claim. |
| Refuted | Applicable evidence or reasoning establishes the claim is incorrect. |

Insufficiency is not refutation; substantiation is not certainty; substantiating a meta-level finding (e.g., that an Evidence Conflict exists) does not substantiate the underlying defect claim (D20). No mandatory numerical confidence score.

**FND-04 — Severity and priority.** [D06] [D21] [D25] Severity concerns contextual potential consequences **if valid**, not confidence. Apply ordinal Severity Assessments with contextual rationale; prioritize separately according to urgency/order of attention.

| Severity | Meaning |
| --- | --- |
| Critical | Exceptional consequences, potentially defeating an essential purpose or causing catastrophic harm. |
| High | Serious consequences for important behavior or obligations. |
| Medium | Material but bounded consequences. |
| Low | Limited material consequences. |
| Unknown | Insufficient context to assess consequences (never silently mapped to Low; see VAL-14). |

Severity, materiality, classification, support, priority, disposition, resolution and gate outcome are distinct. Never reduce severity merely because validity is uncertain, remediation is costly, or to obtain a passing gate. Preserve initial critic Severity Assessments alongside Adjudicated Severity Assessments and any unresolved Severity Disputes (ADJ-12). The applicable Validation Policy and condition-level blocking matrix govern blocking rather than severity alone (§9).

**FND-05 — Review Contribution.** [D06] [D22] Preserve each original and subsequent discovery, corroboration, challenge, qualification, dissent or observation with provenance and exposure; do not erase initial records by consolidating, refuting or dismissing. Distinguish independently discovered concerns, later independent verification and derivative agreement. Several contributions may relate to one finding; agreement is not automatically additional independent evidence.

**FND-06 — Consolidation and relationships.** [D06] Establish duplication through semantic equivalence of the adjudicable concern under applicable snapshot, scope and conditions, not wording, label or shared root cause. Retain all original records/evidence and independent contribution history. Represent Finding Relationships such as duplicate-of, root-cause-of, depends-on, conflicts-with, related-to, supersedes and recurs-from as applicable with rationale/evidence; provisional causal links remain distinguishable. Preserve independently meaningful manifestations and count distinct defects only once in evaluation.

**FND-07 — Lifecycle distinctions and traceability.** [D06] [D08] [D21] [D22] Preserve the original claim against its original snapshot; link successors or recurrent findings where warranted and revalidate affected work. Maintain materially changed claims, assessments, classifications, initial and adjudicated severity (including Severity Assessment Records), disputes (Dispute Resolution Records), dispositions, resolutions, contributions, actors, time, rationale, authority and evidence. Status changes MUST NOT silently rewrite history. **Finding Disposition** records what is to be done (e.g., `investigate`, `seek decision`, `revise specification`, `defer`, `accept risk`, `dismiss`, `consolidate`); **Finding Resolution** records whether the underlying concern is actually addressed (e.g., `unaddressed`, `action proposed`, `addressed awaiting revalidation`, `verified addressed`, `established not applicable`). Keep `unaddressed` (finding resolution) distinct from `Unresolved` (gate/condition epistemic state, VAL-02), `unestablished` (hypothesis/premise support, FND-03), and `unadjudicated` evaluation claims (EVA-06). These examples are not an exhaustive transition machine. Proposed next action is optional and grants no authority.

**FND-08 — Finding-to-decision links.** [D06] [D11] [D31] Finding Decision Links are many-to-many. A finding is a claim/concern; a decision question is something that needs to be settled. Closing a ticket, accepting risk, administrative closure, deferral or deduplication does not establish that the underlying defect was corrected.

## 6. Adversarial review protocol

Source: [D07]; extended by [D14], [D15], [D16], [D19], [D24], [D31]; independence contract in [D05]; downstream adjudication in [D08].

**PRO-01 — Run and baseline.** [D07] A Review Run is an identifiable execution against a specific Review Baseline and Review Configuration. Review subjects may be incomplete or inconsistent but need sufficient identity/context to permit meaningful examination. The output is a Review Package, not an unconditional certificate.

**PRO-02 — Roles and responsibilities.** [D07] [D08] [D14] [D16] Logical roles are not a mandated number of agent instances. Separate author and independent critic roles per IND-02/IND-08 and apply scope-sensitive downstream assessment independence per ADJ-11/VAL-I12; preserve authority and disclosure boundaries even if roles overlap. Disclose overlaps relevant to assessment independence (disclosure alone does not establish independence).

| Role | Responsibility |
| --- | --- |
| Specification author | Produce or appropriately revise specification material (scoped per IND-08); may coordinate or contribute evidence transparently but cannot serve as an independent critic, sole material evidential adjudicator, sole correction verifier, or sole Validation Evaluator issuing Pass for authored scope. |
| Review Coordinator | Maintain protocol integrity, baseline, mandates, record preservation, cohort sealing, controlled escalation routing, disclosures, stopping and limitations. No authority over intent merely by coordinating. |
| Critic | Discover, attempt to falsify and substantiate concerns; propose initial severity assessments; report uncertainty. |
| Investigator | Obtain/examine factual evidence within authorized capabilities. |
| Adjudicator | Evaluate competing claims/evidence, adjudicated severity and applicable dispositions within remit and ADJ-11 independence safeguards. |
| Validation Evaluator | Independently assess applicable Gate Conditions (including coverage reconciliation and dissent assessment) and derive the Validation Result for the identified snapshot, scope, intended use and Validation Policy (D16; distinct from Critic, Adjudicator and experimental evaluation roles). |
| Authorized human | Settle undecided intent, priorities, trade-offs, severity downgrade confirmations, policy authorization, policy-permitted risk acceptance or proceed authorization within applicable mandate. |

**PRO-03 — Seven logical phases.** [D07] [D15] [D16] [D24] [D31] The ordered information and responsibility boundaries apply irrespective of sequential or parallel execution, manual/native/automated coordination. Material changes or further justified review rounds are explicit loops, not silent mutations.

| Phase | Responsibility and expected output |
| --- | --- |
| 1. Review Intake | Identify snapshot, scope/context, Review Scope Inventory (VAL-13), authority and sources, authorized tools/investigation, known gaps and unresolved questions; clarify a materially undefined review subject via controlled direct Decision Request if needed (PRO-10). |
| 2. Review Planning | Set Disclosure Cohorts, mandates, target defect coverage and Review Scope Inventory obligations, concrete methods, access/isolation boundaries, configuration, resources and stopping conditions. Planned coverage is not actual coverage. |
| 3. Independent Examination | Separate context-isolated initial Examination Attempts under IND-02/IND-08/IND-09/IND-10; investigate and substantiate concerns within authorized limits. |
| 4. Initial Record Sealing | Account for all planned initial Examination Attempts in the Disclosure Cohort (completed, incomplete, failed, cancelled, missing), preserving available original findings, evidence, Coverage Records, limitations and disclosure provenance before peer disclosure (Collective Sealing Barrier, IND-09). |
| 5. Cross-examination | Examine disclosed claims, opposing evidence, premises, counterexamples, applicability, classification, strength, materiality and independence; seek refutations; record later contributions and Reasoned Dissent separately. |
| 6. Finding Consolidation | Produce provisional structural grouping/deduplication candidates, identify relationships and common dependencies; preserve distinct manifestations, original records, independent contributions and uncertainty. Do not prematurely decide disposition/resolution (distinct from ADJ-04 `Consolidate` disposition); material consolidation decisions by a Specification Author affecting independently adjudicable claims require eligible non-author scrutiny (ADJ-11). |
| 7. Adjudication Handoff | Provide the auditable Review Package and structured outstanding decision needs (plus any pre-adjudication Decision Requests/responses for reconciliation, PRO-10) for adjudication. |

**PRO-04 — Method and coverage planning.** [D07] [D24] A general-purpose review MUST explicitly consider all five relevant families and establish a pre-review **Review Scope Inventory** enumerating semantic Review Units and material cross-cutting/missing-behavior examination obligations (VAL-13); focused reviews MAY bound coverage and MUST disclose limitations without claiming whole-specification assurance. No requirement that every critic cover every sentence/class or that all reviews use a fixed agent count beyond the independent-review minimum. Derive mandates from concrete examination methods:

| Family | Illustrative method |
| --- | --- |
| Semantic | Construct plausible alternative interpretations and compare consequences. |
| Logical | Seek incompatible constraints, infeasibility and vacuous properties. |
| Coverage | Construct undesirable permitted behavior, legitimate prohibited behavior and missing progress scenarios. |
| Grounding | Challenge evidence, assumptions, derivations and external dependencies (first-party and third-party, direct and material transitive). |
| Intent alignment | Compare requirements, policies and behavior with authorized goals and intent. |

**PRO-05 — Investigation and self-falsification.** [D07] Discovering a concern, substantiating it and attempting to refute it are distinct. Critics SHOULD reasonably attempt to falsify their own material suspected defects before reporting established claims, but this is not a substitute for independent cross-examination. Preserve material unestablished hypotheses. Agents may conduct authorized factual investigation, counterexample construction, simulations or optional formal analysis within the plan. Prohibit unauthorized external changes, specification modification, disclosure, instructions from untrusted evidence, and unauthorized decisions.

**PRO-06 — Coverage and disclosure.** [D05] [D07] [D15] [D24] [D31] Each initial Examination Attempt records actual examined Review Units/obligations, classes, Substantive Examination methods/evidence (VAL-13), findings/hypotheses, unexamined areas, limitations and completion/failure status. Zero findings (substantive no-finding result), failed/incomplete/cancelled/missing examination and incomplete coverage are distinguishable. Before releasing peer conclusions to a Disclosure Cohort, satisfy its Collective Sealing Barrier by accounting for all planned attempts and preserving all available original records (IND-09). Cross-examine material concerns where feasible and explicitly disclose any infeasibility or examination limitations (documented infeasible cross-examination does not waive adjudication or claim completed examination, D31); preserve post-disclosure discovery separately. Consensus is not the objective.

**PRO-07 — Review Package.** [D07] [D15] [D24] [D28] The handoff MUST include or reference (via canonical JSON manifest + Markdown presentation, POR-03): identified baseline, Review Scope Inventory and configuration; plan and actual Coverage Records; original sealed examinations and Disclosure/Isolation records; provisionally consolidated findings and contributions (concrete Consolidated Finding identifier syntax deferred to §13.1); evidence and counterexamples; limitations including independence and coverage gaps; unresolved factual questions, pre-adjudication Decision Requests/responses, outstanding decision needs and associated provenance. Handoff is not adjudicated resolution or validation.

**PRO-08 — Iteration and direct Decision Requests.** [D07] [D15] [D19] [D31] Further Review Rounds need explicit justified objectives (e.g., new material evidence, investigable hypothesis, coverage gap via neutral Coverage-Driven Mandate, competing interpretation, changed specification). Do not repeatedly debate without a useful objective. Preserve per-attempt Exposure History without resetting prior exposure (IND-09). Escalate genuine unresolved intent, priorities, trade-offs, authority or permissions in a **Decision Request** identifying the question, significance, originating snapshot, affected items and linked findings (where applicable), evidence/uncertainty, alternatives/consequences and dependencies where known, required authority, and adjudication references where available (sharing a traceable logical core with `Decision Referral` in INT-04 via **Request–Referral Correspondence**, D31). Investigate facts within capability rather than forcing a human to answer research questions. Material baseline changes require a new shared baseline and reassessment under ADJ-14/PRO-10; retain earlier work and reuse evidence only after applicability is established.

**PRO-09 — Stopping, state partition and Review Checkpoint custody.** [D07] [D15] [D31] Establish practical resource limits and stopping conditions. Partition reported **Stopping Reasons** into three disjoint states so incomplete or paused runs are never conflated with **Review Completion**:
- **Completed (`Review Completion`):** `planned examination accounted for`; `no further justified authorized investigation`.
- **Paused / Awaiting Input:** `awaiting human decision` (localized pause where appropriate, PRO-10).
- **Stopped Incomplete:** `resource budget exhausted`; `external limitation`.

Report actual coverage and limitations. Pausing, Stopped Incomplete examination, Review Completion, Adjudication Completion and Validation Result are distinct. A **Review Checkpoint** preserves baseline/plan/inventory, completed/paused/failed examinations and sealed records, findings/evidence, gaps, pending investigations/Decision Requests and resource/information boundaries. **Phase-3 custody rule:** during isolated initial examination (prior to a cohort's Collective Sealing Barrier), peer-restricted checkpoint contents (sealed records, peer findings/evidence) MUST remain in coordinator-only custody or split inputs—never supplied to isolated critics (POR-06/POR-08). Resume respecting exposure history and Review Resumption Assessment (PRO-10); reassess changed baseline or invalid isolation. See POR-08.

**PRO-10 — Controlled pre-adjudication escalation, localized pauses and resumption assessment.** [D31] [D15] [D19]
- **Pre-adjudication routing vs post-adjudication referrals:** Retain strict post-adjudication Wayfinder `Decision Referral` timing (INT-04 / D11 Q7). Use direct `PRO-08` **Pre-adjudication Decision Requests** during any applicable review phase (intake, planning, examination, cross-examination) for genuine unresolved human questions (e.g., intake scope authorization, investigation permissions, material intent ambiguity); urgency is not referral eligibility.
- **Controlled Escalation Routing & disclosure preservation:** Route pre-adjudication Decision Requests directly to the relevant authorized human via a controlled channel communicating only necessary and permitted context—preserving restricted critic records, held-out evidence, access restrictions and applicable disclosure boundaries (human authority does not override review disclosure boundaries, including for the owner). Do not create premature shared tickets, disclose peer conclusions, or relay restricted material indirectly via a human response. If safe escalation is impossible, pause affected work and checkpoint rather than circumvent boundaries.
- **Authority/evidence separation on responses:** A human response may grant scoped investigation permission, clarify intended behavior, establish grounded existing acceptance, or authorize reliance on an Assumption; factual assertions still require evidence, and a response does not automatically authorize specification revision, policy change or Risk Acceptance.
- **Localized pauses & Review Resumption Assessment:** Localize pauses to the affected investigation, examination, cohort or run while unaffected work MAY proceed under independence constraints; preserve pending Collective Sealing Barriers without silently dropping paused/failed attempts from planned cohort accounting. Before resuming, perform a **Review Resumption Assessment**: (a) permission without material baseline/context/exposure change permits same-attempt resumption only if continuity is established; (b) material clarification requires a new shared baseline and affected-work reassessment; (c) peer exposure (including indirect exposure via a human response) requires exposure recording and independence reassessment; (d) unestablished continuity requires a separately identified attempt (IND-09); (e) unavailable authorization results in pause or stopped-incomplete termination with disclosed limitations. Sealed earlier records remain immutable.
- **Adjudication reconciliation:** Account for all answered and outstanding pre-adjudication Decision Requests during adjudication via **Decision Request Reconciliation** (assessing answer, authority, scope, evidence, existing decisions and remaining needs); reference an applicable authorized resolution without creating a duplicate Wayfinder ticket, and refer remaining open questions only after **Referral Eligibility** is satisfied (INT-04).

### 6.1 Protocol invariants

Source: [D07] (`PRO-I1`–`I7`), [D15] (`PRO-I2` clarification), [D31] (`PRO-I8`). These apply across applicable executions irrespective of harness, representation, strategy or rounds.

| ID | Invariant | Required property |
| --- | --- | --- |
| PRO-I1 | Baseline integrity | Each review result is traceable to the baseline against which obtained. |
| PRO-I2 | Independence integrity | Peer conclusions and peer-restricted checkpoints cannot contaminate Examination Attempts represented as independent initial examinations prior to their cohort's Collective Sealing Barrier. |
| PRO-I3 | Record integrity | Original findings, evidence and contributions remain traceable. |
| PRO-I4 | Epistemic integrity | Unsubstantiated hypotheses cannot silently become established defects. |
| PRO-I5 | Authority integrity | Agents cannot silently resolve questions requiring authorized human judgment. |
| PRO-I6 | Coverage integrity | Incomplete, paused or failed examination cannot be represented as Review Completion or completed coverage. |
| PRO-I7 | Outcome integrity | Review completion cannot automatically establish specification validation. |
| PRO-I8 | Escalation and continuity integrity | Decision escalation preserves post-adjudication referral timing, information/disclosure boundaries, bounded authority, assessed resumption continuity, request–response–referral traceability, and non-duplicative adjudication reconciliation. [D31] |

## 7. Adjudication

Source: [D08]; extended by [D14], [D16], [D19], [D21], [D22], [D31]; evidence in [D03], finding dimensions in [D06], gate-specific permission/acceptance in [D10].

**ADJ-01 — Separate judgment, action and resolution.** [D08] [D16] [D21] Evaluate evidential merit, adjudicated severity, dispositions and actual corrective resolution separately. Assessments use class-appropriate evidence and reasoning, not voting. Distinguish **Specification Author** conflicts (governed by ADJ-11/IND-08) from **Finding Originator** conflicts: where practical, a contested finding's adjudicator is distinct from the **Finding Originator** (originating critic of the contested finding); disclose relevant overlaps and do not present self-assessment as independent corroboration. Agents may investigate and substantiate/refute factual/logical claims within authority and ADJ-11 independence bounds; apply already-authorized unambiguous decisions within explicit delegation without needless reconfirmation or scope extension.

**ADJ-02 — Decision authority.** [D03] [D08] [D21] [D23] [D31] Agents MUST NOT invent authority over material ambiguities of intent, legitimate competing interpretations, trade-offs, priority, consequential severity downgrade confirmations (ADJ-12), governing authority conflicts, authorization boundaries, material risk acceptance or operational proceed authorization. Formulate Decision Requests (or post-adjudication Decision Referrals per INT-04/PRO-10) for the relevant authorized human and perform Decision Request Reconciliation for pre-adjudication requests (PRO-10). Unresolved facts call for investigation/evidential assessment, not human approval of alleged factual truth. Risk decisions remain conditional and bounded.

**ADJ-03 — Evidential judgment and dissent.** [D08] [D16] [D22] Every material change in evidential state (FND-03) has relevant evidence/conditions, rationale, examinable reasoning and applicable independent assessment (ADJ-11). Reconcile conflicts against exact claim, versions, environment, premises, scope and applicable conditions; preserve unresolved Evidence Conflicts and Reasoned Dissent, and apply bounded non-voting dispute resolution (ADJ-13). Consolidation under semantic equivalence with independent contributions preserved does not refute a concern.

**ADJ-04 — Disposition and authorization.** [D08] [D16] Apply dispositions within authority, distinct from evidential support and actual resolution.

| Disposition | Authority/boundary |
| --- | --- |
| Investigate | Within authorized investigative boundaries. |
| Seek decision | Agent may formulate and escalate question (direct Decision Request under PRO-08/10 or post-adjudication Decision Referral under INT-04). |
| Revise specification | Authorized human decision or applicable prior delegation. |
| Defer | Within delegated limits, with rationale; material risk acceptance is separate. |
| Dismiss | Evidence or applicable authorized scope/materiality determination (subject to ADJ-11 independent review for authored scope and ADJ-13 dissent preservation); never unsupported declaration of falsity. |
| Consolidate | Adjudicated disposition establishing justified semantic equivalence (distinct from Phase 6 provisional structural grouping, PRO-03); preserve original evidence, independent contributions and manifestations. |
| Accept risk | Applicable authorized human within mandate and applicable policy (ADJ-07, VAL-14, VAL-15). |

**ADJ-05 — Decision Record.** [D08] An Authorized Decision MUST be traceable to question; affected snapshot, scope, items/findings; evidence, uncertainty and alternatives where relevant; chosen decision/rationale; decision-maker and authority; date; relevant conditions/follow-up; dependencies and reconsideration triggers. Reuse applicable prior authorized decisions rather than ask again. Agents cannot confer authority upon themselves.

**ADJ-06 — Revision.** [D08] [D14] [D19] Proposed Specification Revision is distinct from Authorized Specification Revision. Apply only under a new authorized decision or applicable prior delegation, producing an identifiable successor snapshot while preserving Authorship Lineage (IND-08). Approval/application does not establish correction. Proposed fixes MUST NOT be silently promoted to accepted intent.

**ADJ-07 — Risk Acceptance Record.** [D08] [D10] [D23] [D25] An appropriately authorized human may accept specified residual risk or uncertainty within their mandate and applicable governing constraints; which risks qualify for validation belongs to the validation gate and applicable policy (VAL-05, VAL-14, VAL-15). Preserve affected findings/risk, evidential state, severity, snapshot/scope, accepting human and authority, rationale, mitigations/conditions, residual uncertainty, reassessment triggers and relevant validity period. Risk acceptance is distinct from Authorized Reliance (MOD-07), Severity Downgrade Confirmation (ADJ-12) and Proceed Authorization (VAL-15); it does not change a finding's truth, establish correction, or automatically permit a pass.

**ADJ-08 — Verified Finding Resolution.** [D08] [D19] Requires appropriate Revalidation evidence and substantive non-author Correction Verification (ADJ-14) against the applicable revised snapshot, scope and conditions, including relevant dependencies and potential regressions. Approving or applying a fix, changing a workflow status, closing a decision, deferring, accepting risk and consolidating claims do not establish verified correction. Dismissal or an established not-applicable resolution differs from verified correction.

**ADJ-09 — Reopening and supersession.** [D08] [D19] Reopen a decision or risk acceptance where justified by material new contradictory evidence, changed assumptions/constraints, scope/intent/specification, superseded or invalid authority, expiry, changed acceptance conditions or recurrence. Record the reason; do not automatically reopen for editorial edits once semantic immateriality is independently established (ADJ-14). A Superseding Decision establishes a new determination within applicable scope while earlier authority, rationale, evidence, conditions and dependencies remain traceable. Identify affected items/findings and reassess applicability rather than silently propagating changes.

**ADJ-10 — Adjudication Completion and package.** [D08] [D16] [D21] [D22] [D28] Account for material findings within the adjudication scope even when unaddressed (including deferred, risk-accepted, pending investigation, awaiting human decisions, or carrying unresolved disputes/severity challenges); preserve states, disputes and reasons rather than fabricate outcomes. Provide an Adjudication Package (canonical JSON manifest + Markdown presentation, POR-03) with Review Package and actual coverage/scope; Assessment Independence Record (ADJ-11); current findings with evidential states, initial and adjudicated severity (including Severity Assessment Records, ADJ-12), dispositions and resolution; Dispute Resolution Records (ADJ-13); Decision, Decision Request Reconciliation (PRO-10) and Risk Acceptance Records; applicable revalidation and Correction Verification evidence (ADJ-14); outstanding concerns, factual uncertainty, Reasoned Dissent, pending decisions and limitations. It is a gate input, not the validation result.

**ADJ-11 — Scope-sensitive Adjudicator and assessment independence.** [D16] [D14]
- **Conflict boundary:** Substantive authorship of assessed specification material (scoped per IND-08, not model name or Git identity) constitutes a relevant conflict of interest in evidential adjudication and validation evaluation; disclosure alone does not establish independence. Solo human authors retain normative authority over intent, trade-offs and policy-permitted risk within mandate, distinct from factual evidential assessment and independent assurance.
- **Permissible author participation vs prohibited sole determination:**
  - *Review coordination:* Permitted under IND-08/IND-09 with preserved boundaries and disclosed overlaps.
  - *Finding consolidation:* Permitted transparently with preserved originals/dissent; material consolidation decisions affecting independently adjudicable claims require eligible non-author scrutiny.
  - *Evidential adjudication:* Specification Authors MAY contribute evidence, arguments and **Author-Associated Assessments**, but MUST NOT be the sole determiner of material evidential judgments (especially substantiation, refutation, dismissal, or material severity assessments) on authored material. Require substantive **Independent Assessment Review** by an eligible non-author with latitude to disagree or request investigation (never rubber-stamp endorsement).
  - *Validation evaluation:* Specification Authors MAY prepare preliminary assessments or blocking reports, but MUST NOT be the sole Validation Evaluator issuing `Pass` for authored material (VAL-I12). Prefer separate Adjudicator and Validation Evaluator where practical; a non-author Adjudicator MAY evaluate the gate if assessment independence is established, role overlap is disclosed and other conflicts are addressed (re-evaluating one's own earlier adjudication is not independent corroboration).
- **Unavailability, records & reassessment:** If an eligible independent assessor is unavailable, preserve provisional/limited author-associated assessments and disclose the limitation—never waive independence or self-certify `Pass` (at gate evaluation: violation → `Fail`, unestablished mandatory condition → `Unresolved`; if no evaluation occurs, `Not evaluated`). Include or reference an **Assessment Independence Record** in Adjudication and Validation Packages (participants, roles, authorship/overlaps, scope/snapshot, independent review/rationale, configurations/dependencies, limitations; private internal reasoning not required). Newly discovered authorship conflicts invalidate relied-upon independence and trigger reassessment while preserving historical records.

**ADJ-12 — Consequential severity governance, independent challenge and downgrade confirmation.** [D21] [D14] [D16] [D20]
- **Authority & preservation:** Critics propose initial Severity Assessments; the Adjudicator establishes an **Adjudicated Severity Assessment** within ADJ-11 independence (preserving initial ratings and provenance; neither highest nor majority rating automatically governs). Authorized humans determine normative importance/objectives within mandate, which informs consequence assessment without establishing factual consequences or eliminating demonstrated defects by fiat.
- **Policy-relative Severity Threshold & Consequential Severity Change:** A **Severity Threshold** is defined relative to the applicable authorized Validation Policy (not a universal ordinal step); a **Consequential Severity Change** materially alters blocking, risk-acceptance eligibility, or disposition obligations. Every material **Severity Reassessment** requires evidence-based consequence rationale (new consequence evidence, demonstrable prior error, clarified authorized intent, or changed conditions)—reduced confidence, remediation cost, schedule pressure, or pass-seeking are invalid grounds.
- **Independent Severity Challenge & asymmetric confirmation:** Every Consequential Severity Change requires substantive **Severity Challenge** by an eligible non-author assessor distinct from the participant proposing the change. Any consequential **downgrade** relaxing blocking or risk-acceptance requirements—including from a materially supported initial critic rating—additionally requires explicit authorized human **Severity Downgrade Confirmation** *after* substantive independent challenge supports the downgrade (confirmation is neither Risk Acceptance nor a policy exception; an unconfirmed downgrade does not replace an established rating). Evidence-based consequential **upgrades** require rationale and independent challenge, not human confirmation (withholding approval MUST NOT suppress a supported High/Critical assessment).
- **Severity Disputes, records & conformance:** Preserve competing reasoned ratings in unresolved **Severity Disputes** (do not vote or default blindly). Apply VAL-02/VAL-14 condition-first gate semantics (established rating stands while supported; credible threshold dispute preventing eligibility entails `Unresolved` absent established violation; unsupported higher allegations do not automatically block; if all supported disputed ratings entail mandatory violation, `Fail` stands with dispute preserved). Record consequential changes in a **Severity Assessment Record** (finding, snapshot, prior/proposed/resulting ratings, consequence rationale, authority, policy/threshold impact, independent challenge, dissent, confirmation status, reassessment triggers) within/referenced from Finding History. Conformance suites MUST test pass-seeking downgrades, confidence-as-severity confusion, bypassed challenge, Risk Acceptance substituted for confirmation, and suppressed credible higher-severity dissent.

**ADJ-13 — Non-voting dispute resolution, Derivation Checks and bounded progress.** [D22] [D13] [D16] [D20]
- **Method matched to dispute type:** Clarify material disputes into independently examinable contested propositions, shared/contested premises, versions, scope, conditions, competing evidence/derivations and implications. Apply empirical investigation/reconciliation for factual disputes, premise reconciliation and examinable **Derivation Checks** (or optional formal analysis under §12) for logical disputes, interpretation clarification for semantic disputes, authorized human decisions for normative disputes, and ADJ-12 for severity disputes. Never resolve disputes by voting or forced consensus.
- **Independent Dispute Assessor & bounded stopping:** Refer persistent material evidential disputes to an eligible non-author **Independent Dispute Assessor** who was not a party to the contested judgment (post-disclosure independent merits assessment with latitude to challenge either side, request authorized investigation, establish a conclusion or report unresolved; disclose limitation if unavailable). Enforce practical resource limits and stopping rules (PRO-08/09): further investigation requires a concrete objective (new evidence, unexamined derivation, premise clarification)—never repeatedly appoint assessors to manufacture agreement or exhaust dissenters. Bounded honest termination on irreconcilable empirical evidence is legitimate progress, not a failure merely for lacking unanimity.
- **Dispute Outcomes, records & gate linkage:** Record an explicit justified **Dispute Outcome**: `Reconciled` (explained by conditions/evidence), `Determined` (evidential/logical conclusion established despite persistent dissent—e.g., valid derivation or solitary applicable valid counterexample), `Decision required` (normative/authority question escalated), or `Unresolved` (available evidence/reasoning cannot establish a conclusion). Distinguish Dispute Outcome from finding evidential state, disposition and resolution; permit Adjudication Completion with accounted unresolved disputes (exhausting resources never establishes refutation or silent dismissal). Maintain a **Dispute Resolution Record** linked directly from the Validation Record (contested propositions, conditions/premises, evidence/arguments, participants/independence/exposure, investigations/Derivation Checks, outcome/rationale, dissent and gate-condition implications, stopping reason, pending actions, reassessment triggers). Reassess upon material new evidence/changes; conformance suites MUST test solitary valid counterexample against unanimity, contested dismissal without substantive dissent examination, logical derivation resolution, irreconcilable empirical disputes, unsupported objections, and invalidating new evidence.

**ADJ-14 — Compositional successor revalidation, Correction Verification and editorial immateriality.** [D19] [D14] [D15] [D16] [D17] [D18]
- **Compositional Revalidation vs full fresh review:** For a successor Specification Snapshot, permit **Compositional Revalidation** combining established-applicable predecessor evidence (VAL-16), independent **Delta Review** of changed and semantically impacted material, non-author **Correction Verification**, reconciled **Composite Coverage Record** (VAL-13), and a distinct successor-bound Validation Gate evaluation (VAL-10). Require a **full fresh review** whenever mandated by the authorized policy or when adequate coverage, independence or evidence sufficiency cannot otherwise be established.
- **Semantic Change Impact Assessment:** Assess semantic (not merely line-based) impact: added, changed and removed material; affected unchanged material and relationships; dependent requirements, assumptions, decisions, invariants, evidence dependencies and potential regressions; expand scope whenever dependency effects are uncertain. Reuse predecessor evidence only upon established applicability under VAL-16 (a predecessor `Pass` is not required to reuse valid evidence, nor does reuse convert predecessor `Fail`/`Not evaluated` into `Pass`; reassess dispositions, risk acceptances and conditions).
- **Independent Delta Review & Correction Verification:** For materially changed successors, default Delta Review requires at least two eligible non-author critics (IND-08) on the same identified impacted-scope successor baseline with established Context Isolation (IND-10) and sealed originals prior to peer disclosure (IND-09), receiving authorized decisions, necessary context and neutral mandates—**not** prior findings or author remediation registers as default initial context (record any necessary exposure under IND-09 without claiming independent discovery). Prohibit author self-certification of claimed corrections: at least one eligible non-author **Revalidation Assessor** MUST substantively verify each claimed correction against the original finding, successor material/evidence, affected dependencies and potential regressions. A delta critic MAY perform Correction Verification after the cohort's originals are sealed (or separately in parallel with preserved isolation), never counting known-finding verification as independent discovery.
- **Editorial immateriality & Revalidation Plan:** Authors MAY propose an editorial/non-semantic classification with supporting evidence, but eligible non-author assessment MUST verify that normative qualifiers, references, relationships, dependencies, interpretations and assurance conditions are demonstrably preserved (unestablished immateriality is treated as potentially material). Every successor—including editorial-only—requires a distinct successor-bound Validation Record (VAL-10). Establish an explicit **Revalidation Plan** (predecessor/successor snapshots, authorized policy, Change Impact Assessment, proposed evidence reuse, delta review and correction verification roles, Composite Coverage Record reconciliation and gate evaluation responsibilities); new defects follow ordinary adjudication with preserved links to prior findings.

### 7.1 Adjudication invariants

Source: [D08]; clarified by [D16], [D19], [D21], [D22]. Apply independently of harness or representation.

| ID | Invariant | Required property |
| --- | --- | --- |
| ADJ-I1 | Decision integrity | Material decisions are traceable to applicable authority, evidence and rationale. |
| ADJ-I2 | Status integrity | Evidential support, severity, disposition, dispute outcome and resolution stay distinct. |
| ADJ-I3 | Dissent integrity | Substantiated objections and material Reasoned Dissent cannot be suppressed through voting, consolidation, or unreviewed author dismissal, and remain visible for substantive gate assessment. |
| ADJ-I4 | Resolution integrity | Claimed correction requires applicable revalidation evidence and substantive eligible non-author Correction Verification (no author self-certification). |
| ADJ-I5 | Risk integrity | Risk acceptance preserves the concern and is bounded by authority and conditions. |
| ADJ-I6 | Evolution integrity | Superseded or invalidated decisions remain traceable; affected conclusions are reassessed. |
| ADJ-I7 | Handoff integrity | Material unaddressed concerns, limitations, disputes, severity challenges and pending decisions remain visible to the validation gate. |

## 8. Evaluation methodology

Source: [D09]; extended by [D27]; independence alternatives in [D05], portability in [D12], optional formal analysis dimension in [D13], external dependency controls in [D30]. These are design requirements for future evaluation, not claims of measured improvement or already constructed corpora.

**EVA-01 — Falsifiable hypotheses.** [D09] Test independently rather than presume superiority. Distinguish Protocol Conformance, Empirical Effectiveness and Practical Efficiency. Evaluation of methodology is distinct from validating any individual specification.

| ID | Hypothesis question |
| --- | --- |
| H1 Detection | Does adversarial review discover more distinct valid defects than simpler alternatives? |
| H2 Reliability | Does cross-examination reduce incorrect or unsupported findings without losing valid claims? |
| H3 Complementarity | Do independent specialized critics add defect coverage? |
| H4 Efficiency | Do improvements justify resource cost, latency and human effort? |

**EVA-02 — Corpus and reference assessment.** [D09] [D27] Construct versioned Benchmark Cases with deliberately defective examples, matched corrected variants, scoped Negative Controls, interacting defects and realistic specifications/naturally discovered concerns. Use realistic traceable Specification Mutations against specified authority and intent, not conspicuous artificial wording cues. Each case has fixed subject/context, explicit relevant intent/authority and separately held Reference Assessment (stored under enforceable Evaluation Storage Boundaries, EVA-13): reference defect identities, evidence/counterexamples, targeted negative controls, semantic matching criteria. Negative controls concern the absence of the targeted defect within specified conditions, not global correctness. Open-world reference lists need not be exhaustive. Withhold active held-out cases prior to controlled execution and withhold Reference Assessments from evaluated reviewers (EVA-13).

**EVA-03 — Dogfooding versus controlled evidence.** [D09] [D27] Use CounterSpec's own specification as a longitudinal Dogfooding Case Study recording discoveries, decisions, effort, workflow obstacles, adoption and improvements. Public/iteratively exposed project history is not a blind held-out corpus; disclose prior exposure and dependence on public context and keep its evidence distinct from answer-withheld comparative experiments (never assert new answer isolation from renamed or repackaged public material).

**EVA-04 — Configurations and comparison.** [D05] [D09] Compare strong single-agent review; sequential single-agent self-critique; independent homogeneous critics; independent specialized critics; optional independent heterogeneous model configurations. Provide simpler alternatives comparable relevant subject, objectives, context and authorized evidence access. Hold factors comparable where feasible when testing a change; same-model versus different-model and same-mandate versus specialized-mandate are legitimate experimental factors, not preordained rankings. Use Budget-Matched Comparison (isolates effects beyond extra resources) and Cost-Aware Comparison (practical costs and outcomes). Record actual resource consumption including failures and retries. Formal assistance may be varied under §12.

**EVA-05 — Defect Matching and counting.** [D09] Match distinct valid claims and reference defects by semantic equivalence, scope, applicable conditions and adequate substantiation; do not match by string resemblance. Count distinct matched reference defects once; preserve duplicates, independent contributions, complete/partial matches and unadjudicated/unresolved claims separately. Independently evaluate novel claims; unmatched does not imply invalid. When a reference is legitimately augmented, retain its original version, apply revised assessment consistently across configurations, and distinguish original-reference recall from augmented analysis.

**EVA-06 — Quality metrics.** [D09] [D24] [D30]

| Metric | Definition |
| --- | --- |
| Reference Defect Recall | Distinct matched valid reference defects / eligible reference defects. Not necessarily recall of all actual defects. |
| Adjudicated Precision | Distinct valid assessed defect claims / all distinct claims whose validity was adjudicated (resolved as valid or invalid). Explicitly report unadjudicated/unresolved claim count and effect on possible overall precision. |
| Negative-Control False-Positive Rate | Evaluated targeted negative-control opportunities incorrectly flagged / evaluated targeted negative-control opportunities. |
| Unresolved Claim Rate | Unadjudicated/unresolved claims (distinct from gate state `Unresolved` and finding resolution `unaddressed`) / explicitly stated assessed or reported claim denominator. |
| Defect-Class Coverage | Empirical evaluation performance segmented by target class (distinct from protocol Review Scope coverage in VAL-13), with taxonomy version, counts, relevant severity/conditions, and explicit separate accounting for valid `provisional` and `unclassified` defects rather than only an aggregate. |

Keep undefined denominators undefined rather than zero. Distinguish complete and partial matches, independently verified novel defects, responsibly identified hypotheses, unsupported assertions presented as established defects, and refuted claims.

**EVA-07 — Complementarity and phase contribution.** [D09] Record incremental unique discoveries per critic/phase, independent corroboration, findings/evidence overlap and correlations, incorrect claims removed, valid claims incorrectly dismissed, post-disclosure discoveries and other class-specific outcomes. Do not treat observational phase attribution as proof of causal benefit or raw count as complementarity.

**EVA-08 — Efficiency and conformance.** [D09] [D12] [D13] Measure model usage, actual or transparently estimated computational cost, end-to-end latency, human time/effort and interventions, Cost per Distinct Valid Defect (undefined if none), along with severity, coverage and uncertainty. Avoid an opaque universal aggregate score or weighting trivial findings mechanically above serious defects. Assess **Conformance Assessment** against **all applicable CounterSpec invariants exercised in the run**—including the independence contract, protocol (`PRO-I1`–`I8`), adjudication (`ADJ-I1`–`I7`), portability (`POR-I1`–`I9`), formalization (`FRM-I1`–`I8`), and where exercised validation/integration/model/dependency invariants—reporting `established`, `violated` or `insufficiently evidenced`. Report all attempted runs including failed, incomplete and nonconforming runs. Clearly label any conforming-only subanalysis.

**EVA-09 — Partitioning and scientific integrity.** [D09] [D27] Separate Development Corpus, Pilot Corpus and Held-Out Evaluation Corpus under enforceable storage and access boundaries (EVA-13). Keep originating case families and related defective/corrected/mutated variants within the same partition, preventing indirect leakage from development/pilot data into held-out cases. Aim to cover seventeen classes with positives and appropriate negatives (including TAX-05 external-dependency controls), disclose gaps, prior exposure and contamination concerns. Freeze experimental configurations and criteria before held-out assessment; never assume answer isolation merely because exposure is not observed (nor presume unknown prior training exposure absent).

**EVA-10 — Independent assessment and reproducibility.** [D09] Blind assessors to producing configurations where practical; predefined semantic matching and substantiation criteria; independent assessment of novel/disputed claims; qualified humans where domain judgment/authority is needed. Record disagreement, blinding limitations and missing evidence. AI-assisted assessment is useful, but an evaluated agent grading itself is not the sole reference mechanism. Experiment Manifest identifies benchmark/reference versions, models/harnesses/configurations/mandates/prompts/skills, budgets and authorized evidence/tool use, repetitions, ordering, dates/seeds where supported, assessment procedures and metrics, and all completed/failed/incomplete/nonconforming outcomes. Repeat runs, randomize or control ordering where feasible; reproducibility means examination/repetition under identified conditions, not identical stochastic outputs.

**EVA-11 — Analysis and acceptance.** [D09] Report sample sizes, effect sizes, variability and appropriate uncertainty intervals where design permits, per-class/context limitations, and paired comparisons where appropriate. Account for dependent claims, repeated runs and case families; distinguish descriptive small studies from inferential findings. Establish Evaluation Acceptance Criteria before held-out evaluation: primary quality measures; minimum practically meaningful improvement when relevant; acceptable false-positive/unsupported-claim behavior; costs/human-effort trade-offs; conformance expectations; required evidential strength; treatment of inconclusive results. Calibrate meaningful numeric thresholds and feasible sample sizes with separate pilot data, freeze them before held-out evaluation, and do not invent universal numeric values at design time. Beneficial, equivalent, inferior and inconclusive outcomes are legitimate; equivalence itself needs evidence.

**EVA-12 — Publication and bounded claims.** [D09] [D27] Perform an **Evaluation Publication Review** (EVA-13) before releasing artifacts, balancing authorization, confidentiality, remaining active held-out boundaries and scientific transparency. Publish methodology, findings including unfavorable/inconclusive results, limitations and reproducible artifacts where legitimately possible; delay or redact case-level results/logs/references where needed to protect remaining active held-out evaluations without selectively withholding adverse outcomes. Bound effectiveness claims to evaluated subjects, contexts, configurations and conditions. Successful experiments cannot establish a gate pass on an individual specification. Actual corpus construction, pilot calibration, experimental execution and held-out assessment remain deferred.

**EVA-13 — Held-out evaluation storage boundary, custody, contamination and retirement.** [D27] [D15] [D17] [D28]
- **Public vs protected partition:** Maintain an enforceable **Evaluation Storage Boundary** (without mandating a specific storage vendor or service; role instructions or directory labels alone are not evidence of protection):

| Material | Public monorepo (`evaluation/`) / release | Protected storage / authorized access |
| --- | --- | --- |
| Methodology and evaluation runners | Permitted if authorized, non-disclosing | As needed |
| Development/pilot data | Permitted if authorized and no active held-out family leakage | As required by confidentiality |
| Active Held-Out Evaluation Corpus case families | **MUST NOT** enter public repo history or public release bundles | **Evaluation Custodian**; controlled case disclosure to assigned evaluated configuration only under frozen conditions; independent assessor as needed |
| Unreleased active Reference Assessments & answer-bearing records | **MUST NOT** enter public repo history or public release bundles | Scoped custodian/independent assessor access only; withheld from evaluated reviewers |
| Public manifest / aggregate reported results | Permitted if non-disclosing and authorized | Exact protected identities, answers and records remain restricted |
| Retired archival fixtures | Permitted only after recorded **Corpus Retirement** and authorized **Evaluation Publication Review** | Preserve exposure/history restrictions and any remaining confidentiality |

- **Custody, Answer Isolation Evidence & Protected Manifests:** Designate logical **Evaluation Custodian** least-privilege responsibilities (tuning/development agents receive neither active cases nor answers; evaluated reviewers receive only assigned frozen case inputs and no reference answers; exposed participants MUST NOT tune configurations evaluated on the same held-out corpus). Require positive **Answer Isolation Evidence** covering workspace/repository, tools/external access, session context, record sharing, caches, logs, prior artifacts and cross-run feedback (separate storage alone is insufficient; never presume unknown prior training exposure absent). Record exact benchmark/reference identities, versions, partition/family mappings and custody history in a restricted **Protected Evaluation Manifest** (POR-03); public manifests MUST NOT leak case identities, defect locations, counts or answers via metadata, filenames or commitments.
- **Cross-run feedback isolation, contamination & retirement:** Protect held-out material and feedback across all comparative runs sharing the exposure boundary (keeping reference answers, detailed scores, discovered defects and assessor feedback unavailable to later evaluated configurations). Assess any credible suspected or established **Evaluation Contamination Incident** across affected cases, families, roles, configurations, runs and claims; restrict compromised claims without selectively discarding unfavorable, failed or inconclusive outcomes. Record **Corpus Retirement** from protected held-out use prior to any compromising publication; once exposed, deleting public copies or moving material privately CANNOT restore genuinely withheld status (retired fixtures may support development, pilots, reproducibility or explicitly exposed comparisons, never relabeled as fresh blind held-out data). Conformance tests MUST check repo/bundle/log leakage, unauthorized reviewer access, family partition leakage, public manifest leakage, cross-run feedback contamination and relabeling of exposed cases.

### 8.1 Evaluation integrity invariants

Source: [D09] (`EVA-I1`–`I6`), [D27] (`EVA-I7`).

| ID | Required property |
| --- | --- |
| EVA-I1 | Reference answers must not be exposed during blind evaluation. |
| EVA-I2 | Compared configurations receive fair, documented conditions. |
| EVA-I3 | Unresolved/unadjudicated claims are not silently counted as correct or incorrect. |
| EVA-I4 | Failed or unfavorable runs do not disappear from results. |
| EVA-I5 | Acceptance criteria are established before held-out evaluation. |
| EVA-I6 | Effectiveness claims do not exceed the scope of supporting evidence. |
| EVA-I7 | Active held-out cases, unreleased reference assessments and cross-run feedback remain partitioned under enforceable storage/custody boundaries, with contamination and retirement transparently recorded and no exposed fixture relabeled as blind held-out data. [D27] |

## 9. Validation gate

Source: [D10]; extended by [D16], [D17], [D18], [D19], [D20], [D21], [D22], [D23], [D24], [D25]; judgment/risk records in [D08], formal evidence in [D13].

**VAL-01 — Purpose and policy.** [D10] [D18] [D23] The Validation Gate evaluates whether an identified Specification Snapshot meets the mandatory conditions of an immutable, versioned, explicitly authorized Validation Policy for stated intended use, scope and **Assurance Context**. Establish and authorize the policy before examinations intended to satisfy it (VAL-16); include applicability, intended use, required examination methods/coverage, protocol conformance and independence, blocking conditions, permitted residual risk, acceptance authority and revalidation requirements. Policy MUST NOT be silently or post-review weakened for an unchanged material Assurance Context to obtain a pass (VAL-16). Passing provides policy-relative assurance, not proof of absolute correctness, completeness or future implementation correctness.

**VAL-02 — Individual condition and condition-first aggregate result.** [D10] [D17] [D20] [D25] Derive Validation Results solely from applicable mandatory **Gate Condition Assessments** supported by independently examinable evidence and rationale—never from finding labels, severity alone, rhetorical framing, voting, averaging, or an empty finding list (`Framing Invariance`, VAL-I9). Condition states are `Satisfied`, `Violated`, `Unresolved` (insufficient evidence absent an established violation—distinct from finding resolution `unaddressed` and hypothesis support `unestablished`), or `Not Applicable` (requiring justified exclusion; universally foundational Assurance Integrity Conditions MUST NOT be marked `Not Applicable`, VAL-04). **Non-vacuity:** `Pass` requires a **non-empty** set of applicable mandatory conditions (`|A| >= 1`). For all applicable mandatory conditions:

| Condition assessment pattern | Primary Validation Result |
| --- | --- |
| At least one demonstrably violated mandatory condition | **Fail**, with remaining violations and uncertainty reported |
| No established mandatory violation, and at least one applicable mandatory condition not sufficiently established (`Unresolved`) | **Unresolved** |
| Non-empty set of applicable mandatory conditions (at least one applicable mandatory condition), and every applicable mandatory condition established `Satisfied` (with all exclusions justified) | **Pass** |

`Not evaluated` is distinct from `Unresolved`. Missing evaluation is not satisfaction. No averaging, majority vote, numerical confidence score, clean findings list or benchmark-score shortcut. `Qualified Pass` is a `Pass` bounded by explicit use, scope, policy, permitted residual risks/restrictions—not a fourth primary result or a pass with pending mandatory conditions.

**VAL-03 — Assurance package, independent evaluation and authority separation.** [D10] [D16] [D22] [D23] The **Validation Evaluator** (PRO-02, ADJ-11) independently evaluates complete relevant evidence: exact snapshot, policy/version, Review Package/Adjudication Package, Assessment Independence Record, Isolation/Disclosure records, Coverage Records, Severity Assessment and Dispute Resolution Records, Decision/Evidence/Risk Acceptance records, actual coverage/independence limitations, and applicable revalidation/Correction Verification evidence. Substantively assess material Reasoned Dissent (including contested refutations/dismissals) rather than inheriting Adjudicator conclusions automatically (D22), and independently reconcile actual coverage (VAL-13). Maintain strict separation between Review Completion, Adjudication Completion, verified finding resolution, Validation Result, Risk Acceptance, and operational **Proceed Authorization** (VAL-15). A Specification Author MUST NOT be the sole Validation Evaluator issuing `Pass` for authored material (VAL-I12).

**VAL-04 — Non-waivable constraints and assurance integrity.** [D10] [D17] [D23] Distinguish three constraint categories (VAL-15): (1) universally protected **Assurance Integrity Conditions** (truthful evidence, coverage, independence and limitation reporting; traceability to the actually examined snapshot; applicable authority; non-fabrication of truth or verification), which MUST NOT be waived, marked `Not Applicable`, or treated as satisfied through Risk Acceptance or Proceed Authorization; (2) **Policy-Specific Non-waivable Conditions** (such as the Default Validation Policy's ban on accepting unresolved substantiated applicable Critical defects); and (3) externally **Binding Operational Constraints** beyond a decision-maker's mandate. No human exception makes false assurance truthful, unavailable evidence verified, or unestablished independent examination independent.

**VAL-05 — Default risk-sensitive blocking baseline.** [D10] [D18] [D20] [D21] [D23] [D25] Apply this conservative baseline to applicable, substantiated, unaddressed (`not verified corrected`) defects via the total ordered condition-level **Validation Blocking Matrix** (VAL-14); stricter or adapted policies MAY be explicitly pre-authorized and versioned for justified contexts without waiving foundational integrity or post-review weakening (VAL-15, VAL-16):

| Applicable substantiated unaddressed severity | Default required treatment for risk eligibility | Established absence of required treatment | Required satisfaction unestablished (no violation) |
| --- | --- | --- | --- |
| Critical | Verified correction; no default risk acceptance exception (exceptional adapted policy only per VAL-15) | `Violated` | `Unresolved` |
| High | Verified correction or expressly policy-permitted, valid authorized Risk Acceptance | `Violated` | `Unresolved` |
| Medium | Verified correction or policy-permitted, valid authorized Risk Acceptance | `Violated` | `Unresolved` |
| Low | Appropriate justified documented disposition; any remaining material risk requires policy-permitted valid acceptance | `Violated` | `Unresolved` |
| Unknown | Assess consequences, materiality and Policy-Relevant Severity Uncertainty; establish applicable treatment rather than assume Low | `Violated` when an independently established mandatory requirement is unsatisfied | `Unresolved` when uncertainty prevents establishing treatment |

A **Blocking Finding** prevents a passing result because it establishes a mandatory condition violation or leaves a mandatory condition `Unresolved`. Distinguish severity, blocking, evidential support, applicability, uncertainty, disposition and intended use. Risk Acceptance is not verified correction, factual truth or Proceed Authorization.

**VAL-06 — Material unestablished hypotheses, Evidence Conflicts and Blocking Uncertainty.** [D10] [D20] [D22] [D25] A credible, relevant and material unestablished hypothesis or unresolved Evidence Conflict that prevents establishing an applicable mandatory condition constitutes **Blocking Uncertainty** and entails `Unresolved` absent a demonstrated mandatory violation (which entails `Fail`), even for Critical or High potential consequences—preserving the epistemic distinction between `Fail` and `Unresolved` while blocking `Pass` in both cases. Under the default policy, an applicable credible material Critical hypothesis with `Insufficient` support remains Blocking Uncertainty and cannot be waived by Risk Acceptance. Investigate proportionately and document why an uncertainty prevents establishing mandatory satisfaction or does not; unsupported speculation established not to threaten mandatory satisfaction is not independently blocking. An established omission of a mandatory assessment or grounding obligation is a `Violated` mandatory condition independently of the underlying premise's truth (D20). Bounded Risk Acceptance satisfies only expressly policy-permitted residual-risk conditions within authority, never an independently applicable unsatisfied verification condition.

**VAL-07 — Independent-review and minimum coverage default.** [D05] [D10] [D14] [D16] [D17] [D19] [D24] Require at least two eligible established non-author independent critics (IND-08) conforming to IND-02, established Context Isolation evidenced per IND-10 profiles, explicit Review Scope and Review Scope Inventory, minimum combined coverage adequacy (at least one evidenced Substantive Examination of every applicable mandatory review obligation across the combined review, VAL-13), consideration of all five defect families for a general-purpose default review, evidence of actual examination methods/coverage/independence/limitations, and independently assessed adjudication of material findings, dissent and limitations (ADJ-11). Do not require each critic to examine every sentence against every class. A focused review may support a bounded claim if the policy allows it, never whole-specification assurance. Known violation of a mandatory review/coverage/independence condition entails `Fail`; insufficient evidence entails `Unresolved` absent other established failure. Remedy or rerun inadequate review where practical.

**VAL-08 — Residual Risk Assessment.** [D10] [D25] Assess individual, cumulative and interacting residual risks explicitly without double counting the same underlying risk. Preserve conditions/mitigation, restrictions, authority and rationale, scope, validity period where relevant, and uncertainty. Multiple individually acceptable risks are not automatically acceptable together: an established combined risk violation yields `Violated`; unestablished required combined acceptability yields `Unresolved` absent violation; established combined acceptability yields `Satisfied` (VAL-14). Changes in applicability, accumulation or expiry trigger reassessment and renewed acceptance as necessary.

**VAL-09 — Validation Record.** [D10] [D16] [D17] [D19] [D21] [D22] [D24] [D25] Every completed gate evaluation produces or references an independently examinable record (schema-defined JSON, POR-03) containing: exact snapshot and baseline, policy/version, Assurance Context, intended use/scope; primary result and possible qualifications/restrictions; per-condition assessments with evidence/rationale, **Finding–Condition Links**, justified exclusions, violations and `Unresolved` conditions; explicit first-class accounting and substantive **Dissent Assessment** of all material Reasoned Dissent, unresolved Evidence Conflicts and linked Dispute Resolution Records (or explicit statement when none were identified; indirect citation to the Adjudication Package alone is insufficient, D22); Assessment Independence Record (ADJ-11) and evaluator/author overlap disclosures; Review and Adjudication Packages, Isolation/Disclosure records, Coverage / Composite Coverage reconciliation (VAL-13), Risk Eligibility Record (VAL-14) and decision/evidence provenance; actual coverage/independence and what was not examined; residual risk assessments and Risk Acceptance applicability/authority/conditions/mitigation; evaluator, timestamp and revalidation triggers.

**VAL-10 — Gate Revalidation and successor-bound evaluation.** [D10] [D18] [D19] The result's applicability is snapshot-, policy- and context-bound, not permanent. Reassess on relevant changes in semantics, authoritative sources, evidence, assumptions, intended use/constraints, applicable policy/authority, newly discovered material defects, acceptance expiry, invalidated mitigations or accumulating risks. Apply Compositional Revalidation or full fresh review under ADJ-14. Every successor Specification Snapshot—including a verified editorial-only successor—MUST receive a distinct successor-bound Validation Gate evaluation and Validation Record (which may be lightweight when non-author assessment establishes semantic immateriality and continued evidence applicability) before claiming validation; no prior Validation Result automatically transfers. Preserve historic results; if no evaluation has occurred for the successor, status remains `Not evaluated`.

**VAL-11 — Policy evolution.** [D10] [D18] Authorized Validation Policy versions are immutable; any policy change requires explicit pre-examination authorization of an identified successor policy, rationale, Policy Impact Assessment, Policy Transition Record and a distinct Successor Policy Evaluation producing a new Validation Record (VAL-16). Legitimate changes to intended use/scope/context MAY justify a different policy and distinct bounded evaluation, but post-review relaxation for an unchanged material Assurance Context and retrospective rewriting of earlier gate outcomes are prohibited.

**VAL-12 — Validation Handoff and downstream behavior.** [D10] [D23] Provide exact identified snapshot and applicable Validation Record (canonical JSON references + Markdown presentation, POR-03), constraints/invariants, assumptions/dependencies, accepted risk, restrictions and revalidation triggers to downstream implementation and verification activities. A `Pass` supports proceeding only within bounded use and separate operational authorization; `Fail` calls for remediation/revalidation; `Unresolved` calls for investigation, decisions or further review. Any authorized exception to proceed despite non-passing or `Not evaluated` status is governed separately by **Proceed Authorization** (VAL-15) and MUST verify continuing Authorization Boundary applicability. Downstream agents MUST NOT silently reinterpret unresolved issues, change semantics, loosen constraints or substitute another version. Material deviation triggers reconsideration. The gate itself does not modify the specification, create evidence or authorize implementation.

**VAL-13 — Minimum default coverage adequacy and independent coverage reconciliation.** [D24] [D16] [D19]
- **Combined floor & semantic Review Scope Inventory:** Under the Default Validation Policy, every applicable mandatory review obligation MUST receive at least one evidenced **Substantive Examination** across the combined independent review, or a justified `Not Applicable` exclusion where genuinely inapplicable (merely reporting an unexamined mandatory obligation cannot establish `Pass`). Enumerate semantic **Review Units** (requirements, invariants, assumptions, constraints, definitions, acceptance criteria, dependencies) and material cross-cutting/missing-behavior obligations in a pre-review **Review Scope Inventory** (reusing suitable IDs or traceable natural-language anchors; grouping only where substantive examination stays traceable; recording traceable additions when new obligations emerge, never silently removing obligations).
- **Substantive Examination & Coverage Exclusions:** A **Substantive Examination** identifies the unit/obligation, appropriate examination method, investigated question/property/potential defect, relevant evidence or examinable reasoning, observed outcome (no finding required; meaningful no-finding results remain traceable), limitations and completion status (reading or bare checklists alone are insufficient). Justify **Coverage Exclusions** explicitly (`Not examined` ≠ `Not Applicable`; non-applicability is not examination).
- **Coverage Gap vs Coverage Evidence Gap:** Distinguish **Coverage Gap** (established omission of a required substantive examination → `Violated` coverage condition → `Fail`) from **Coverage Evidence Gap** (insufficient evidence of required actual coverage → `Unresolved` absent established violation). Failed, incomplete, no-finding and missing attempts remain distinct.
- **Independent reconciliation & composition:** The Validation Evaluator independently reconciles actual evidenced coverage against the applicable Review Scope Inventory (a self-reported coverage checklist alone is insufficient, D16). For successor snapshots, reconcile the full re-enumerated successor inventory via a **Composite Coverage Record** combining established-applicable predecessor evidence and fresh successor examinations (ADJ-14, VAL-16); expand or rerun where gaps cannot be reconciled. An explicitly pre-authorized Adapted Validation Policy MAY define different coverage bounds for a justified Assurance Context under VAL-15/VAL-16 without waiving truthful limitations or claiming assurance beyond established scope. Distinguish protocol examination coverage from empirical `Defect-Class Coverage` (EVA-06); coverage counts/percentages never constitute a correctness or detection-completeness score.

**VAL-14 — Deterministic condition-level Validation Blocking Matrix.** [D25] [D20] [D21] [D22] [D23] [D24]
- **Condition-level scope & total ordered precedence:** Bind assessment to exact snapshot, Assurance Context and authorized policy/version; evaluate individual and cumulative risk eligibility as condition assessments aggregated with all other mandatory conditions (coverage, independence, integrity, authority, adjudication, revalidation) under VAL-02. Apply the following total ordered precedence to each identified obligation/claim (preserving all established violations and uncertainties, and treating missing/contested inputs explicitly):

| Order | Established case for the obligation / claim | Condition-level assessment |
| --- | --- | --- |
| 1 | Demonstrably non-applicable claim or obligation | Justified `Not Applicable` (for that claim/obligation only) |
| 2 | Claim `Refuted`, or defect `Verified addressed` on the applicable snapshot | No remaining blocking contribution from that claim/corrected defect itself; separately assess residual risk, credible dissent, regressions and independent obligations |
| 3 | Applicable mandatory risk or combined-risk requirement demonstrably violated (including known absence of verified correction and valid permitted acceptance for VAL-05 Critical/High/Medium/Low treatments, even if awaiting human decision or deferred) | `Violated` |
| 4 | Required satisfaction unestablished—including material applicability, support (`Insufficient`/`Unassessed`), **Policy-Relevant Severity Uncertainty**, persistent `Unknown` severity, unverified correction, uncertain acceptance applicability, or unestablished cumulative risk—absent established violation | `Unresolved` |
| 5 | All applicable individual and cumulative risk requirements for this assessment established satisfied | `Satisfied` |

- **Key matrix rules:** (a) Awaiting a human decision, deferral, or administrative status does not convert a demonstrably unsatisfied mandatory treatment into `Unresolved` (`Violated` stands when neither verified correction nor valid permitted acceptance exists); (b) `Unknown` severity is never silently mapped to `Low`—where exact severity is contested but all reasonably supported ratings entail the same established policy treatment, decide that treatment and preserve the dispute; (c) deferred `Low` defects still require justified disposition plus established absence or valid policy-permitted acceptance of any remaining material risk; (d) require BOTH **Risk Acceptance Eligibility** (policy/constraint permission) and **Risk Acceptance Applicability** (valid, unexpired, authorized acceptance matching exact snapshot, Assurance Context, conditions and mitigations); (e) record inputs, policy rules, rationale and acceptance determinations in a **Risk Eligibility Record** (POR-03). Determinism applies to the consequences of established inputs without forcing uncertain inputs into certainty.

**VAL-15 — Proceed Authorization, Adapted Policies and exceptional Critical Risk safeguards.** [D23] [D18] [D21]
- **Operational permission separated from validation:** **Proceed Authorization** grants explicitly bounded operational permission for specified downstream activities within legitimate mandate (e.g., investigation, remediation, isolated prototype—never blanket deployment). `Pass` does not itself authorize implementation; `Fail`, `Unresolved` or `Not evaluated` does not categorically prohibit separately authorized bounded remediation/investigation where binding constraints allow, nor confer permission. Proceed Authorization NEVER changes a Validation Result, establishes factual truth, satisfies a non-waivable condition, or permits activity violating an externally **Binding Operational Constraint** beyond the decision-maker's mandate (such as an actual requirement for validation `Pass` before deployment).
- **Proceed Authorization Record & Authorization Boundary:** Preserve an independently examinable **Proceed Authorization Record** (exact snapshot, policy/version, actual Validation Result or `Not evaluated`, permitted activities and restrictions, decision-maker and demonstrated authority, applicable binding constraints, outstanding defects/uncertainties, relevant Risk Acceptance Records, mitigations, validity conditions and reconsideration triggers; not a substitute Validation Record). Downstream participants MUST verify continuing **Authorization Boundary** applicability before acting; when permission cannot be established (changed snapshot/scope/constraints/expiry), stop affected activity and escalate.
- **Adapted Validation Policies & exceptional Critical Risk Acceptance:** The Default Validation Policy prohibits accepting unresolved substantiated applicable Critical defects (VAL-05). Exceptionally, a pre-established, explicitly authorized, versioned **Adapted Validation Policy** MAY permit **Critical Risk Acceptance** for a justified, explicitly bounded Assurance Context ONLY if: (1) authorized before relevant examinations without violating VAL-16's ban on post-review relaxation for an unchanged Assurance Context; (2) foundational Assurance Integrity Conditions and Binding Operational Constraints remain intact; (3) heightened, substantively independent non-author assessment examines the Critical consequence rationale, evidence, bounded intended use, alternatives, mitigations, restrictions and cumulative risk (preserving Critical severity unless properly reassessed under ADJ-12); and (4) a human with demonstrated mandate for that risk category explicitly accepts it. Valid Critical Risk Acceptance satisfies only that policy's expressly permitted risk condition, never independent verification conditions or operational Proceed Authorization.

**VAL-16 — Policy immutability, Evidence Reuse Assessment and Policy Transition protocol.** [D18] [D16] [D19]
- **Immutability & anti-relaxation:** Every authorized Validation Policy version is immutable. Authorize any successor policy before new examinations intended to satisfy it (earlier runs retain original policy/plan provenance without retroactive claims). Prohibit post-review relaxation after observing findings for the same material **Assurance Context** (intended use, scope and governing conditions)—explicit human authorization alone does not legitimize outcome-driven threshold lowering for an unchanged assurance claim. A genuinely different intended use, scope or governing context (not mere relabeling) MAY justify an explicitly authorized successor policy and a distinct bounded evaluation without erasing or rewriting the earlier result.
- **Evidence reuse & Condition Correspondence:** Reuse prior evidence only after an **Evidence Reuse Assessment** establishes provenance, conditions, scope, premises, reliability and applicability under the successor requirement (distinct from reusing earlier condition judgments or historical Validation Results). Map **Condition Correspondence** (unchanged, modified, introduced, no-longer-applicable conditions); pre-established planning/isolation requirements cannot be made true retroactively; reassess prior Risk Acceptance Records against successor policy, authority, validity and cumulative risk.
- **Policy Transition Protocol & Successor Evaluation:** A policy change during an active review MUST NOT silently rebind it—complete or pause/checkpoint the predecessor review, then establish an identified successor plan. Determine additional examination/revalidation obligations via **Policy Impact Assessment** (targeted re-examination suffices only if reusable + new evidence satisfies all successor requirements; otherwise broaden or repeat). Maintain an auditable **Policy Transition Record** (predecessor/successor versions, authorization, rationale, context differences/restrictions, Condition Correspondence, Evidence Reuse Assessments, affected decisions/risk acceptances, uncertainty and **Policy Transition Plan**). Perform a distinct **Successor Policy Evaluation** producing a new Validation Record under ADJ-11/VAL-I12 independence (even if the specification snapshot is unchanged).

### 9.1 Validation invariants

Source: [D10] (`VAL-I1`–`I8`), clarified by [D17], [D18], [D19], [D20], [D23], [D24], [D25], [D16] (`VAL-I9`–`I12`).

| ID | Invariant | Required property |
| --- | --- | --- |
| VAL-I1 | Baseline | Every result identifies exact snapshot, immutable policy/version, scope, Assurance Context and intended use. |
| VAL-I2 | Acceptance and non-vacuity | A pass requires a non-empty set of applicable mandatory conditions (at least one applicable mandatory condition) with established satisfaction of every applicable mandatory condition; established violations take precedence, with unresolved conditions still visible. |
| VAL-I3 | Epistemic | Missing evidence, unestablished premises, unresolved Evidence Conflicts and Blocking Uncertainty cannot silently become satisfaction. |
| VAL-I4 | Integrity | Truthful representation of evidence, coverage, independence, dissent and limitations (universally non-waivable and ineligible for `Not Applicable` exclusion). |
| VAL-I5 | Authority and permission separation | Neither Risk Acceptance nor Proceed Authorization may establish factual truth, alter an existing Validation Result, satisfy a non-waivable Gate Condition or circumvent applicable binding constraints; Proceed Authorization may nevertheless permit explicitly bounded downstream activity within legitimate authority. [D23] |
| VAL-I6 | Traceability | Each condition assessment, dissent assessment and risk eligibility determination is supported by examinable evidence and rationale. |
| VAL-I7 | Evolution | Material changes to specification, policy, evidence or context trigger reassessment and distinct successor-bound evaluation without erasing historical results. |
| VAL-I8 | Assurance | Passing establishes policy-relative assurance, not proof of correctness or permission to implement. |
| VAL-I9 | Framing invariance | Equivalent evidence, applicable obligations, authorization and Assurance Context yield equivalent Validation Results irrespective of finding phrasing, labels or grouping. [D20] |
| VAL-I10 | Coverage adequacy | Under the Default Validation Policy, every applicable mandatory review obligation in the reconciled Review Scope Inventory receives at least one evidenced Substantive Examination or justified non-applicability exclusion; focused scope cannot claim whole-specification assurance. [D24] |
| VAL-I11 | Blocking matrix completeness and determinism | All admissible combinations of applicability, evidential support, severity/contests, verified resolution, acceptance eligibility/applicability and cumulative risk map deterministically to explicit condition assessments without forcing uncertain inputs into certainty. [D25] |
| VAL-I12 | Assessment independence | A Specification Author cannot serve as sole Validation Evaluator issuing Pass for authored scope; independent non-author assessment and Assessment Independence Records are required. [D16] |

## 10. Decision workflow integration (Wayfinder)

Source: [D11]; confirmed and clarified by [D31]; revalidation links in [D19]; findings links in [D06], adjudication in [D08], gate in [D10]. Wayfinder and CounterSpec are complementary independent methodologies; the first supported integration is [Wayfinder](https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/wayfinder/SKILL.md) (pinned to `mattpocock/skills` commit `61703f8f...`, `2026-12-17`, verified `2026-12-28`), not a core dependency.

**INT-01 — Scope and canonical ownership.** [D11] Decision Workflow Integration exchanges traceable references and context without competing authoritative copies. Wayfinder owns its Decision Maps, Decision Tickets and resolutions; CounterSpec owns review records, findings, evidence records, assessments/resolution, review/adjudication packages and validation records; source specifications and governing evidence remain in designated authoritative repositories. Neither silently overwrites the other's canonical records. GitHub, specific trackers and integrated workflows are not prerequisites for using the core.

**INT-02 — Decision Needs and ticket distinction.** [D11] A decision question requires a relevant authorized determination, not merely an observed concern. Evidence gaps may need investigation; correction under established intent may be a proposed revision; ambiguity of intent, governing conflicts or permitted risk acceptance may need a decision. Respect Wayfinder's destination, research/prerequisite tasks and grilling tickets rather than turning the map into a finding list or an implementation backlog. Link findings and decisions many-to-many (FND-08); only an actual unresolved question merits a decision ticket, not a ticket per finding. The map is an index to decisions, not the detailed specification or decision store.

**INT-03 — Review checkpoints and map evolution.** [D11] Support Decision Review (proposed decision before finalization), Incremental Review (accumulated decisions and evolving snapshot), and Specification Review (identified scope, preparation for validation where applicable). Deliberately invoke at useful checkpoints rather than re-reviewing everything after every minor ticket change. Every scope has its own baseline and applicable independence/coverage; focused review does not prove whole-spec assurance. Propose sharp in-scope questions, associated dependency links, links to existing decisions, reconsideration of prior decisions or Fog of War additions for not-yet-sharp in-scope uncertainties. Record out-of-scope concerns without enlarging the destination. Apply changes only as authorized.

**INT-04 — Referral lifecycle, Referral Eligibility and Request–Referral Correspondence.** [D11] [D31] Critics may identify needs in isolation but MUST NOT create shared tickets or otherwise disclose them before the applicable Collective Sealing Barrier / disclosure boundary (IND-09). Retain strict post-adjudication Wayfinder referral timing (`D11 Q7`, confirmed by `D31`): **Referral Eligibility** requires record preservation, applicable disclosure clearance, cross-examination where feasible (with any infeasibility explicitly documented as an examination limitation, PRO-06), consolidation and applicable adjudication before **Decision Referral**—use direct `PRO-08`/`PRO-10` **Decision Requests** for pre-adjudication intake or mid-review human questions rather than premature shared Wayfinder tickets. A Decision Referral shares a traceable logical core with `Decision Request` (**Request–Referral Correspondence**, D31) and identifies a neutral question (or not-yet-sharp uncertainty), originating snapshot, affected items and linked findings, required adjudication references (optional for Requests, required for Referrals), originating `Decision Request` references where applicable, external workflow references when established, evidence/uncertainty, material consequences, relevant alternatives and recommendations where appropriate, required authority and dependencies. Reference canonical evidence rather than reproduce it; recommendations do not decide the question.

**INT-05 — Decision Matching and duplicate prevention.** [D11] Semantically match by decision need, applicable scope and context, not title or individual finding. Examine relevant open/closed resolutions and avoid duplicates or conflation of distinct questions.

| Existing correspondence | Action |
| --- | --- |
| Equivalent open question | Link additional referrals and findings. |
| Related but distinct question | Propose separate linked ticket. |
| Applicable resolved question | Assess whether resolution already addresses need. |
| Material evidence challenges resolved question | Propose reconsideration. |
| No corresponding question | Propose new sharp, in-scope ticket. |

Repeated referrals, retries and partial operations must reconcile rather than create duplicates.

**INT-06 — Evidence handoff.** [D11] Preserve original identities, snapshot/source provenance, evidence versus interpretation or hypothesis, uncertainty/dissent, independent records, disclosure restrictions, and access permissions. A ticket citation is not proof of factual assertions. Inaccessible evidence is a limitation, not automatically verified.

**INT-07 — Decision Return.** [D11] [D19] [D31] External closure is a workflow event. Return the resolution (structured JSON referencing the original authoritative human resolution, POR-03), then assess whether it actually answers the question; was authorized by applicable authority; applies to relevant snapshot/scope; addresses originating findings and any reconciled pre-adjudication Decision Requests (PRO-10); and includes evidence, rationale and required conditions. Closure as duplicate, out-of-scope or without substantive answer is not an accepted specification decision. A typical lifecycle is finding → adjudication/Decision Need → referral → authorized decision → return and assessment → authorized revision where necessary → Compositional Revalidation / non-author Correction Verification (ADJ-14) → distinct successor-bound Gate Revalidation (VAL-10). A risk acceptance differs from verified correction.

**INT-08 — Reconsideration and supersession.** [D11] Propose reopening for the same question or a linked superseding question for a materially changed/replacement decision when new material evidence or changed applicability warrants. A challenge does not by itself establish an earlier decision was wrong. Preserve historical resolutions, make affected dependencies and challenged decisions visible, reassess affected decisions and assurance, respect applicable authority/Wayfinder conventions and never rewrite history.

**INT-09 — Decision Workflow Contract.** [D11] [D31] Retain exactly six bidirectional logical operations, independent of tracker API or implementation (pre-adjudication Decision Requests are core PRO-08/PRO-10 activity, not a seventh mandatory integration operation):
1. Discover existing questions and decisions (early read-only discovery permissible only within applicable isolation/context bounds, D31).
2. Match corresponding decision needs to existing decisions.
3. Refer new or reconsidered questions (subject to INT-04 Referral Eligibility).
4. Link findings, requests, tickets, decisions and related records.
5. Return decision resolutions.
6. Reconcile changes, applicability, discrepancies and outstanding obligations (including Decision Request Reconciliation, PRO-10).

Manual handoff, Wayfinder and other workflows may satisfy the same semantic contract. Concrete endpoints and adapter mechanics are implementation work.

**INT-10 — Integration Authority Mode.** [D11] [D31] Read-only examines/references; proposal (**default**) recommends tickets, links, reopenings and map changes; authorized write applies specified changes within delegated Operational Authority. Ability to modify the tracker is not authority to decide human intent, governing conflicts or risk, and never overrides INT-04 referral timing or disclosure boundaries.

**INT-11 — Integration Reconciliation and failure behavior.** [D11] [D31] Preserve originating identities and observed revisions; explicitly reconcile stale references, duplicate/repeated/partially successful referrals, answered pre-adjudication Decision Requests (PRO-10), concurrent edits, changed/reopened/superseded/deleted tickets and conflicting representations. Do not blindly mirror ticket state into findings or validation, or require a single distributed data store.

| Failure | Required response |
| --- | --- |
| Tracker unavailable | Preserve pending referrals. |
| Partial ticket-creation success | Reconcile before retrying. |
| Resolution inaccessible | Disclose missing decision evidence. |
| Concurrent conflicting changes | Surface/escalate discrepancy. |
| Artifact missing/deleted | Preserve provenance; report broken reference. |
| Authorization absent | Provide proposal instead of unauthorized write. |

Keep CounterSpec usable without integration. Manual alternatives preserve evidence, provenance, authority and traceability. Disclose Integration Limitations and assess their actual impact; integration failure alone is not necessarily a gate failure, but may leave a mandatory condition `Unresolved` or reveal violation.

**INT-12 — Map completion.** [D11] A Wayfinder map may be planning-complete when the route to its stated destination is clear without outstanding in-scope decision questions. Neither closing a ticket nor an empty map establishes a passing gate. When a map's destination explicitly requires a validated specification, as `[MAP]` does, both planning completion and applicable validation success are required to reach it. New findings may extend the frontier through genuine decision needs. Do not relabel every correction, verification task, or other execution obligation as a decision ticket solely to continue map planning.

### 10.1 Integration invariants

Source: [D11]; clarified by [D31].

| ID | Invariant | Required property |
| --- | --- | --- |
| INT-I1 | Independence | Each methodology is independently usable; integration preserves critic isolation and applicable disclosure boundaries. |
| INT-I2 | Ownership | Preserve explicit canonical artifact ownership. |
| INT-I3 | Authority | Operational permission does not confer substantive decision authority. |
| INT-I4 | Traceability | Provenance-preserving links connect findings, requests, referrals, tickets, resolutions and revisions. |
| INT-I5 | Identity | Match equivalent decision needs without duplicates or conflating distinct questions. |
| INT-I6 | Lifecycle | Closing a ticket is not finding resolution or validation; material changes trigger applicable reassessment. |
| INT-I7 | Scope | Respect destination and decision-versus-implementation distinction. |
| INT-I8 | Integrity | Disclose synchronization conflicts, failures, stale references and missing evidence; do not conceal them or silently claim synchronization or assurance. |

## 11. Portability, harnesses, packaging and releases

Source: [D12]; extended by [D17], [D27], [D28]; coordinated with [D30]; core requirements from [D02]–[D11], formal analysis extension in [D13]. This section specifies boundaries, not a running implementation, certified compatibility, or exact API/storage design.

**POR-01 — Portable Core and Harness Adapters.** [D12] Portable Core includes harness-independent skills, role mandates, protocols, artifact contracts/schemas, validation policies and evaluation methodology. Harness Adapters realize execution using environment-native features or equivalent authorized means while depending on the core, never the converse. Independent extension dimensions: harness adapters for execution; decision workflow integrations for external decision-making (§10).

**POR-02 — Skills and role mandates.** [D12] Canonical Portable Skills follow the [open Agent Skills standard](https://agentskills.io/specification) (authoritative repository source: [`agentskills/agentskills` `docs/specification.mdx`](https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx) at commit `217be548...`, `2026-08-04`; live page verified `2026-12-28`): standard `SKILL.md` metadata, Markdown instructions and portable skill-root-relative paths to supporting resources inside the skill directory (kept one level deep from `SKILL.md`, without assuming unbundled parent-traversal access to sibling monorepo directories outside the skill root when distributed or installed individually; see POR-09/POR-10). Express responsibilities and results independently of native tool names/invocation and use explicitly supplied instructions where automatic discovery is absent. Canonical Agent Role Mandates describe role responsibilities, inputs/actions, boundaries, methods, required outputs and handoff obligations; native configurations reference or are reproducibly derived from those mandates. Model choice/reasoning/native tool config remain separate execution details. Codex and Claude Code native formats may differ (see D12 references, observed `2026-12-28`; documented product behavior is not evidence of actual run isolation or conformance); no particular native format governs core semantics.

**POR-03 — Canonical artifact representation and Artifact Representation Inventory.** [D12] [D13] [D28] Natural-language Markdown is first-class specification input alongside other supported source representations (no preprocessing conversion to JSON required). Extend D12's representation conventions across all required logical artifact categories through standalone versioned schema-defined JSON records, structured embedded JSON components, Markdown presentations/instructions, preserved original/native payloads with structured provenance, or traceable authoritative external references (a glossary concept need not become a separate file):

| Artifact / logical category | Canonical target representation / relationship |
| --- | --- |
| Specification and governing sources | Natural-language Markdown first-class alongside other supported original formats; preserve originals and semantics |
| Glossary | Markdown |
| Portable Skill | Standard Agent Skills `SKILL.md` |
| Canonical Role Mandate | Markdown with structured metadata where necessary |
| Findings, Evidence/Provenance, Validation Records | Versioned schema-defined JSON |
| Review Baseline, Review Plan, Review Configuration | Versioned schema-defined JSON |
| Review Checkpoint | JSON identifying baseline/plan/configuration, progress, exact record references and limitations |
| Review Scope Inventory, Coverage Record | JSON |
| Revalidation Plan, Change Impact Assessment, Composite Coverage Record | JSON |
| Authorship Provenance, Disclosure Record, Isolation Assessment Record, Assessment Independence Record | JSON (standalone or traceable embedded components) |
| Sealed Review Record | Preserve original/native payload verbatim; JSON metadata, provenance and integrity references |
| Validation Policy | Canonical JSON with human-readable presentation (presentation distinct from canonical policy/authorization) |
| Decision Request, Decision Referral | JSON |
| Decision Return, Decision Record, Acceptance Record | JSON referencing original authoritative human resolution/sources (originals remain authoritative for normative content) |
| Severity Assessment Record, Dispute Resolution Record, Dependency Assessment Record, Modality Migration Record | JSON (standalone or embedded within finding/adjudication/evidence records) |
| Risk Acceptance Record, Proceed Authorization Record, Risk Eligibility Record | JSON with original authority references |
| Policy Transition Plan and Policy Transition Record | JSON |
| Review Package, Adjudication Package | Canonical JSON manifests + linked human-readable Markdown reports (not competing authoritative copies) |
| Validation Handoff | Canonical JSON structured references + Markdown presentation |
| Harness Capability Profile, Release Manifest, Artifact Migration Record | JSON |
| Experiment Manifest, evaluation custody/contamination/retirement/publication records | JSON |
| Protected Evaluation Manifest | Restricted JSON subject to EVA-13 (D27) access/non-disclosure controls |
| Specification Item records (optional structured form) | JSON with traceability to original specification sources and interpretations |
| Formal Representation & formal proof/witness/tool payloads | Preserved appropriate original/native formats + JSON metadata and semantic traceability |
| Formal Analysis Record | JSON referencing models, results, premises, applicability, bounds and native proof/witness/evidence payloads |

Canonical Portable Artifacts have stable identity, relevant version, meaning, scope, provenance and traceable relationships; Artifact Schemas are versioned. Reports present/reference canonical records rather than compete with them; wrappers reference exact original payloads without substituting for lost originals or relying on private model reasoning. Schema validity is never factual truth, decision authority, evidence sufficiency or a validation pass. Concrete versioned schemas, exact field names, converters and native mappings remain deferred (§13.1).

**POR-04 — Execution modes and interoperability targets.** [D12] [D17] Support manual human-mediated isolated sessions with explicit artifact handoffs, native coordinated execution, and external automated execution without requiring a standalone orchestration platform (each mode evidencing Context Isolation under its IND-10 Isolation Evidence Profile or Equivalent Isolation Evidence). Sequential independent review is allowed when exposure boundaries are established. v0.1 targets first-class Codex and Claude Code adapters/documented workflows and harness-independent manual reference workflow; other harnesses may implement contracts. Release compatibility claims require evidence, not assumed identical outputs, identical reasoning or improved effectiveness.

**POR-05 — Harness Adapter Contract.** [D12] [D28] Eight logical responsibilities:
- Load canonical skills, mandates, supporting resources.
- Bind each role to identified Review Baseline.
- Isolate information to satisfy applicable context boundaries.
- Execute within authorized capabilities and budgets.
- Preserve original records, evidence and execution provenance.
- Disclose according to protocol phase boundaries.
- Transfer Portable Artifacts and Review Checkpoints with Artifact Reference Integrity (POR-14).
- Report failures and limitations.

MAY realize obligations through native subagents, separate sessions, manual coordination or another supported method; semantic obligations and invariants do not change.

**POR-06 — Capability Assessment and isolation.** [D12] [D17] Harness Capability Profile identifies relevant context isolation, artifact preservation, file/evidence access, authorized investigation tools, human interaction, resumption and integrations. Assess selected protocol/policy requirements before execution against capacities available and authorized, available via equivalent alternatives, unavailable or unestablished. Declared features do not prove actual obligations satisfied; require positive Isolation Evidence Profiles (IND-10). Protect initial context from conversation history, shared files/trackers, memory, prior sessions, coordinator messages, logs, interim outputs and **peer-restricted Review Checkpoints** (PRO-09); record common dependencies and observed exposure. No native subagent or different model guarantees independence.

**POR-07 — Least privilege and cross-harness execution.** [D12] [D27] Critic read access to relevant material, authorized evidence-gathering and designated artifact writes are the normal scope (excluding active held-out evaluation corpora and Reference Assessments under EVA-13). Role mandates and actual environment permissions coexist; respect both and enforce operational limits where possible. Untrusted examined material cannot grant authority. Cross-harness Execution is first-class: preserve shared baseline, relevant role mandates/boundaries and individual original contributions; record available harness/adapter versions, model/configuration, role/snapshot/protocol/Defect Taxonomy/glossary versions, tools, evidence dependencies, exposure and limitations. Heterogeneous execution does not establish causal superiority or independent evidence.

**POR-08 — Graceful degradation and continuity.** [D12] [D15] [D17] [D28] If native subagents are unavailable, use separate isolated sessions if adequate. If optional investigation tools are unavailable, disclose limits. If persistence is unavailable, authorized external artifact handoff may be equivalent. Preserve partial/failed critic records and retry appropriately (creating a new attempt ID when continuity is unestablished, IND-09); report incomplete artifacts and seek remediation. Do not claim independence if unestablished; if mandatory capabilities unavailable, report inability to conform. Limited outputs may still be useful. An Execution Limitation is visible to protocol assessment and gate under §9; no silent assurance waiver. Resume via Review Checkpoint identifying run, baseline, protocol/policy/mandate/Defect Taxonomy/glossary versions, phase, completed/paused/failed obligations, sealed records, findings/evidence, pending decisions/investigations, resource/exposure boundaries, provenance and limitations. **Phase-3 custody rule:** during isolated Phase-3 cross-harness resumption prior to a cohort's Collective Sealing Barrier, peer-restricted checkpoint contents (sealed records, peer findings/evidence) MUST stay in coordinator-only custody or split inputs—never exposed to isolated critics (PRO-09, POR-06). No dependence on private model reasoning or proprietary session state; resume only applicable work per PRO-10 Review Resumption Assessment. A changed baseline may require reconsideration, rerun or revalidation; a breached independence boundary cannot be retroactively restored.

**POR-09 — Packaging boundaries.** [D12] [D27] Adopt a monorepo separating canonical components from native adapters and optional integrations, with docs, examples and publishable evaluation assets separate from execution. The following is an **illustrative canonical repository source layout**, not a claim files already exist and distinct from the self-contained layout of distributed/installed standalone skills (POR-02/POR-10):

    counterspec/
      skills/               canonical Agent Skills (source definitions)
      roles/                canonical role mandates
      protocols/            review/adjudication protocols
      schemas/              artifact contracts
      policies/             validation policies
      adapters/
        codex/
        claude-code/
      integrations/
        wayfinder/
      evaluation/           publishable methodology, runners, authorized dev/pilot & retired fixtures ONLY (active held-out cases & unreleased Reference Assessments excluded per EVA-13)
      examples/
      docs/
      GLOSSARY.md
      README.md
      CONTRIBUTING.md
      LICENSE

Adapter-specific instruction renderings and any packaged or installed skill-local copies of canonical core resources (`roles/`, `protocols/`, `schemas/`, `policies/`) MUST reference canonical sources where supported or be reproducibly derived from canonical core sources, never maintained as independently drifting alternatives. Active Held-Out Evaluation Corpora and unreleased Reference Assessments MUST NOT enter public repository history or public release bundles (EVA-13).

**POR-10 — Distribution.** [D12] [D27] Support versioned repository checkout/release archive, native harness-specific bundles, and reuse of individual skills/components. Any distributed or individually installed standalone Portable Skill directory MUST be self-contained within its skill root using portable skill-root-relative paths to its necessary supporting resources (POR-02), without assuming unbundled sibling paths outside the skill root or requiring a mandatory package manager, build step, backend, dedicated application or orchestration service to use the core workflow; optional lightweight validation, conversion and generation utilities are appropriate. Concrete standalone-skill packaging mechanics remain an implementation design choice (§13.1). Document project-local installation where practical, without silent configuration overwrite or permission grants. Public distribution artifacts MUST exclude active held-out evaluation cases and unreleased Reference Assessments (EVA-13).

**POR-11 — Releases and compatibility.** [D12] [D28] Use semantic project release versions and explicit component versions. A **Release Manifest** (schema-defined JSON, POR-03) identifies skill, mandate, protocol, artifact schema, validation policy, **versioned Defect Taxonomy**, **canonical glossary vocabulary**, adapter and integration-contract versions and declared compatibility. Individual reviews record applicable versions. Artifact Compatibility distinguishes directly meaning-preserving exchange from conversions requiring **Artifact Migration Records** or reassessment (POR-14); disclose breaking changes even in v0.x, preserve original records and provenance through migration. Adapter changes cannot silently reinterpret earlier finding, decision or validation results.

**POR-12 — Adapter Conformance and release claims.** [D12] [D17] [D28] Demonstrate first-class native support against documented harness versions before claiming compatibility. Compatibility claims MUST provide evidence-bounded checks against documented harness versions covering all four categories:
1. Static conformance: packaging, skill-root path integrity, role mappings, schemas and needed configuration.
2. Interoperability: exchange Portable Artifacts (including cross-harness checkpoints, sealed original preservation, Markdown reports referencing canonical JSON, missing/inaccessible references, compatible/incompatible schema versions, meaning-preserving vs lossy migrations, protected evaluation references and native formal payloads) between supported native harnesses and manual reference without losing required meaning, identity, relationships, access restrictions or provenance.
3. Protocol: applicable Context Isolation evidenced per IND-10 profiles, record preservation/disclosure, authority and handoff.
4. Failure paths: missing capabilities/authority, failed critics, invalid/incomplete artifacts and interrupted execution disclosed and handled.

Adapter conformance, actual Protocol Conformance in each execution, and Empirical Effectiveness are different. Conformance checks assess semantics, membership, traceability, restrictions and actual handoff—not merely schema syntax. A compatibility demonstration is version- and evidence-bounded, not a statement about every configuration or future release.

**POR-13 — Contribution conventions.** [D12] [D27] [D30] Retain the existing Apache 2.0 LICENSE. New skills align terminology/protocol; mandates articulate responsibilities and independence; adapters provide conformance evidence; integrations preserve scope, provenance, authority and lifecycle; schemas disclose compatibility/migrations; **Defect Taxonomy extensions** preserve versioned class identities, detection criteria, negative controls, provenance and explicit scope/supersession notices (TAX-02, TAX-06); benchmark contributions protect evaluation integrity (public PRs/commits enter only authorized Development/Pilot or retired archival assets, never active Held-Out Evaluation Corpora or unreleased Reference Assessments, EVA-13) and use appropriately authorized, public, synthetic or suitably sanitized material; core semantic changes require explicit applicable design review/decision. Extending support to other harnesses should not require altering core semantics. Avoid exposing confidential specifications or assurance artifacts.

**POR-14 — Artifact Reference Integrity, compatibility and migration.** [D28] [D27]
- **Artifact Reference Integrity:** Across packaging, conversion and handoff, every artifact reference MUST carry identifiable exact artifact identity and immutable version (mutable branch/working paths alone do not identify a sealed original), provenance, relationship, access restrictions and payload-appropriate integrity references. A portable reference does NOT grant access permission; EVA-13 storage boundaries and disclosure/context isolation rules remain enforced. Where a referenced artifact is missing, inaccessible or incompatible, preserve known references/provenance, report the limitation and assess affected obligations—never fabricate replacement evidence or infer satisfaction from structural validity. Manual workflows preserve equivalent logical records and constraints, disclosing limitations when required portability or assurance cannot be established.
- **Compatibility & Artifact Migration Records:** Preserve original records verbatim alongside traceable **Artifact Migration Records** (source/destination versions, evidence of meaning preservation, limitations and required reassessment). Distinguish direct compatibility, meaning-preserving conversion and conversion requiring reassessment; MUST NOT claim full compatibility for a lossy transformation. Historical judgments, authorizations and assurance records MUST NOT be silently reinterpreted during migration.

### 11.1 Portability invariants

Source: [D12] (`POR-I1`–`I8`), [D28] (`POR-I9`).

| ID | Invariant | Required property |
| --- | --- | --- |
| POR-I1 | Dependency | Core does not depend on any particular harness or adapter. |
| POR-I2 | Semantic | Adapters preserve canonical role, protocol and artifact semantics. |
| POR-I3 | Identity | Artifact identities, versions (including taxonomy and glossary), provenance and relationships survive transfer. |
| POR-I4 | Authority | Capability availability does not imply operational permission. |
| POR-I5 | Independence | Execution preserves applicable exposure boundaries, including Phase-3 checkpoint custody. |
| POR-I6 | Limitation | Disclose unavailable capabilities and failures; no silent weakening of assurance. |
| POR-I7 | Continuity | Checkpoints and handoffs preserve completed obligations and outstanding limitations. |
| POR-I8 | Conformance | Compatibility claims are evidence-based and version-bounded across all four mandatory categories, distinct from effectiveness. |
| POR-I9 | Reference and representation integrity | Portable references bind exact versions, provenance, original/native payloads and access restrictions without conflating structural validity with authority, truth or permission. [D28] |

## 12. Optional formalization targets

Source: [D13]; model in [D02], evidence [D03], taxonomy [D04], review protocol [D07], evaluation [D09], validation [D10] and portability [D12]. No formal toolchain is mandated, selected or implemented by this design.

**FRM-01 — Role and optionality.** [D13] Formal Analysis provides targeted mathematical or machine-checkable logical assurance of a Formal Representation and properties under stated premises. Natural-language adversarial review, empirical evidence and human adjudication remain necessary where applicable. Core use does not require formal representations, proofs or tools. A pre-established authorized validation policy may require particular formal assurance conditions for a stated intended use/scope, but no universal formalization requirement.

**FRM-02 — Priority targets and defect classes.** [D13] Prioritize consistency, safety, reachability, progress, non-vacuity and logical implication as formalization target categories. Especially promising classes are contradiction, infeasibility under established modeled constraints, vacuity, underconstraint, overconstraint, missing progress and unsupported inference. Other families can benefit conditionally (e.g., comparing interpretations, testing derivations, assessing representations of authoritative intent); formal reasoning does not directly establish facts, the necessity of an absent requirement, stakeholder intent or external feasibility.

| Target | Examination question |
| --- | --- |
| Consistency | Are simultaneously applicable modeled constraints jointly satisfiable under identified premises? |
| Safety Property | Can a prohibited condition/event/behavior occur within modeled scope? |
| Reachability Property | Can a target state or scenario occur from admissible starting conditions via admissible behavior? |
| Progress Property | Can a required outcome indefinitely fail to occur under stated environment/execution assumptions? |
| Non-vacuity Check | Do triggering premises or meaningful success scenarios arise, rather than a guarantee holding trivially? |
| Logical Implication | Does a stated conclusion follow whenever identified premises hold under applicable interpretation? |

A reachability witness is not a guarantee of eventual progress. Consistency is not actual feasibility or completeness.

**FRM-03 — Selection and scope.** [D13] Select properties risk-sensitively and proportionately to material consequences, interacting obligations, complexity of concurrent/stateful behavior, universal claims, significant boundary scenarios and value of witnesses/guarantees for decisions. Use empirical or human investigation where appropriate. Formalization Scope identifies represented items, source traces/selected interpretations, qualifiers, premises and environmental assumptions, modeled behaviors/states/relationships, omitted aspects and targeted properties. Prefer bounded traceable fragments rather than implicitly translating the entire specification. Do not invent accepted requirements or silently decide ambiguities.

**FRM-04 — Formal Analysis Result.** [D13] Preserve exact query, strength and scope of result:

| Outcome | Meaning |
| --- | --- |
| Established property | Sufficient logical justification in the examined model under premises. |
| Refuted property | Valid counterexample to the property in that model. |
| Satisfiable | A satisfying assignment or modeled behavior exists. |
| Unsatisfiable | No satisfying assignment/behavior exists within examined semantics. |
| Bounded result | Conclusion limited to an explicit bound (including established absence of a counterexample within exhaustively examined bounds). |
| Inconclusive | Result not established; interruption, resource limits or other insufficiency disclosed. |

These distinguish question-dependent conclusions and bounds; they are not mutually substitutable with Validation Result. Not analyzed is distinct from inconclusive. Do not represent incomplete search as exhaustive or bounded absence as unrestricted proof without independently justified completeness. Tool output needs applicable assessment. Satisfiability is not proof of real feasibility or all-behavior desirability; unsatisfiability is conditional on applicable premises/model.

**FRM-05 — Model Fidelity Assessment and abstraction.** [D13] Examine provenance and correspondence to selected semantics: source traces, interpretations, applicable conditions/qualifiers, variables/relations, introduced premises and excluded behaviors. Correct logical analysis and fidelity remain different. Record whether a Formal Abstraction has an established exact, overapproximating, underapproximating or unestablished relation to represented semantics, with applicable property-preservation conditions. Under a justified relation, an overapproximation can support safety guarantees but may introduce spurious counterexamples; an underapproximation can yield applicable counterexamples when mapped back to admissible behavior, but negative search cannot establish safety beyond represented behavior. Do not automatically transfer safety arguments to progress and other properties; justification is property-specific.

**FRM-06 — Counterexample and Witness applicability.** [D13] A Model Counterexample violates a property in a representation under its premises, not necessarily an underlying specification defect. **Counterexample Applicability Assessment** checks whether it maps to an admissible scenario, establishes applicable premises/conditions, traceability/property, and materiality relative to authorized intent/constraints. Symmetrically, an existential reachability, satisfiability, or non-vacuity witness in a representation (particularly under an overapproximation, where abstract behaviors may exceed admissible specification behaviors) requires **Witness Applicability Assessment** to verify that the witness maps to an admissible specification scenario under stated premises rather than a spurious abstraction artifact. Distinguish applicable counterexamples/witnesses, spurious abstraction artifacts and cases with unestablished applicability. Refine/investigate rather than assert unestablished cases as substantiated defects or established non-vacuity/reachability guarantees. Preserve existing Counterexample Record and claim-specific evidence relationships.

**FRM-07 — Meaningful guarantees.** [D13] Examine applicable premise satisfiability, triggering reachability, legitimate success scenarios, represented prohibited behaviors and whether environment assumptions exclude material behavior, applying Witness Applicability Assessment (FRM-06) to existential witnesses under overapproximations so spurious abstract traces cannot falsely establish non-vacuity or reachability. Qualify progress requirements with justified execution, fairness and environmental conditions where applicable. Do not obtain an assurance claim vacuously (e.g., a gate never passes, so never passes incorrectly; check legitimate success reachability). An unverified assumption that humans always respond cannot support an unconditional decision progress guarantee.

**FRM-08 — Formal Analysis Record.** [D13] [D28] Include or reference (via schema-defined JSON referencing preserved original/native formal models and proof/witness/tool payloads, POR-03) exact snapshot, representation and version, formalization scope, property/premises, fidelity assessment, abstraction and bounds/exclusions, method/configuration, precise outcome, examinable proof/witness/counterexample and applicability assessment where available, provenance, limitations/dependencies and reassessment triggers. Supply traceable evidence into existing Evidence Record/assessments, not competing authority. Correctness of analysis, fidelity of representation and correctness of represented specification are distinct. Preserve and challenge disagreements about scope, reasoning, assumptions, fact/intent, fidelity and materiality; valid derivations under different premises can coexist without answering which premise applies.

**FRM-09 — Integration into the existing protocol.** [D13] At intake identify representations and sources; plan targets and authorized capabilities; critics construct/examine models during initially separate examination; preserve original formal records before peer disclosure; cross-examine claims, premises, counterexamples and fidelity; consolidate and hand off formal/non-formal evidence and limits. No new mandatory phase; critics may build independent models or review a shared model. Record shared premises/model/tools as common dependencies. Separate execution does not guarantee independent evidence or fidelity.

**FRM-10 — Adjudication, authority and gate.** [D13] [D20] [D22] Route incorrect derivations to investigation/correction, factual premise uncertainties to empirical investigation, model errors to refinement, genuine undecided intent/policy/risk to authorized decision workflow. No referral per model counterexample; human approval cannot make an invalid derivation valid. Formal evidence can establish an applicable gate condition, not a whole gate pass (applying VAL-02 condition-first semantics and VAL-I9 Framing Invariance). Demonstrated violation of applicable mandatory property → `Fail`; insufficient establishment → `Unresolved` absent established failure. Known violation of mandatory examination/process requirement differs from property merely unproven. Optional unperformed analysis is not automatically blocking; assess material optional inconclusive analysis or discoveries for applicable criteria. Verified representation with unestablished fidelity does not establish underlying requirement; a bounded result may establish only an explicitly bounded applicable condition. Preserve risk, authority, actual coverage and independence obligations from §9.

**FRM-11 — Formal Revalidation.** [D13] Reassess upon material changes to represented items, interpretations, premises/environment, properties, scope/abstraction, relevant analysis method/configuration or fidelity evidence. Earlier logical evidence may remain applicable only when relevant dependencies are established unchanged/applicable. Refine, rerun or revalidate affected claims and gate conditions as appropriate, preserving historic model/outcome records.

**FRM-12 — Formal contribution to evaluation and dogfooding.** [D13] [D15] [D25] Vary optional formal assistance in evaluation configurations from §8, accounting for comparable budgets, resource cost and human effort. Candidate positive/negative cases include simultaneously incompatible versus non-coincident obligations; vacuous guarantees; spurious abstract counterexamples and spurious abstract existential witnesses; counterexamples beyond a search bound; internally coherent but incorrect requirements; unverified premises. Distinguish true underlying defects, model issues, false deficiency flags and false assurance. Candidate CounterSpec case-study targets: gate outcome aggregation and Validation Blocking Matrix (VAL-02/VAL-14), finding-state/resolution and Acceptance Status transitions (FND-07/MOD-07), independent examination per-attempt/cohort disclosure boundaries (IND-09), decision request/referral timing and duplicate prevention (PRO-10/INT-04/INT-05), and partitioned review stopping/checkpoint behavior (PRO-09). These are candidate targets, not mandatory formal artifacts or claims tests already run. Formal toolchain selection, executable models and comprehensive verification of implementations are out of scope.

### 12.1 Formalization invariants

Source: [D13].

| ID | Invariant | Required property |
| --- | --- | --- |
| FRM-I1 | Fidelity | Trace formal representation to specification items, interpretations and bounded scope. |
| FRM-I2 | Conditionality | Guarantees are conditional on identified premises and applicable abstraction/property-preservation relationships. |
| FRM-I3 | Result integrity | Keep established/refuted, satisfiability, bounded and inconclusive outcomes distinct; never overstate assurance. |
| FRM-I4 | Non-vacuity | Examine satisfiable premises and meaningful applicability of material guarantees. |
| FRM-I5 | Applicability | Assess both model counterexamples and existential witnesses (under overapproximations) before representing them as substantiated specification defects or established reachability/non-vacuity guarantees. |
| FRM-I6 | Independence | Preserve provenance, shared dependencies, original records and disclosure boundaries. |
| FRM-I7 | Authority | Formal analysis does not determine human intent or replace empirical evidence/authorized decisions. |
| FRM-I8 | Evolution | Relevant changes trigger reassessment without silently transferring stale guarantees. |

## 13. Remaining work, unknowns and review handoff

Source: [MAP], [D09], [D10], [D11], [D12], [D13], [D18], [D19], [D27], [D28].

All thirty charted Wayfinder decision tickets ([D02]–[D31]) are resolved. The Wayfinder parent map deliberately remains open, because the destination requires a **validated** specification, not simply an empty decision backlog. This consolidated candidate (`CS-REV-001-B2`) is not a Review Package, Adjudication Package, Validation Record or Proceed Authorization.

### 13.1 Deliberate deferrals and unresolved applicability

| Matter | Status / authority |
| --- | --- |
| Concrete versioned artifact schemas, Consolidated Finding ID syntax, converters, native adapter code, installers and conformance fixtures | Logical contracts and high-level target representations agreed (POR-03, POR-14); concrete schemas, converters, adapters, installers and conformance fixtures remain deferred. [D06] [D12] [D13] [D28] |
| Concrete standalone-skill packaging mechanics (reproducibly-derived skill-local copies vs optional release-time bundling utility vs documented co-installation) | Packaging boundaries and skill-root self-containment agreed without requiring a build tool (POR-02, POR-09, POR-10); concrete packaging mechanics deferred to implementation. [D12] |
| Executable conformance test suites (framing invariance, severity governance, dispute handling, proceed authorization, coverage adequacy, blocking matrix, normative force, evaluation storage, portability, acceptance, dependency scope, escalation) | Conceptual invariants and test obligations authorized across [D20]–[D31]; concrete test suite implementation and executed results deferred. [D20]–[D31] |
| Specific review-run selection of models, configurations, tools, budgets and execution capabilities | Context-dependent under authorized review plan/policy, not globally predetermined. [D05] [D07] [D12] |
| Held-out evaluation storage provisioning, benchmark corpus construction, numeric experimental thresholds, feasible sample sizes and actual measured results | Storage/custody boundaries agreed (EVA-13); actual corpus construction, private storage provisioning, pilot calibration and held-out execution deferred; no measured results asserted. [D09] [D27] |
| Specific formal tooling, executable models and formal verification of particular properties | Optional candidates/assurance conditions defined; implementation and results deferred. [D13] |
| Actual compatibility certifications and release artifacts | Version-bounded claims require documented adapter conformance demonstrations across all four POR-12 categories; targets not currently certified. [D12] |
| Uncharted decision needs, defects, regressions or contradictions exposed by independent B2 revalidation | Unknown until independent non-author examination; preserve as fog, refer actual sharp decision questions to Wayfinder post-adjudication without inventing answers. [MAP] [D11] [D19] [D31] |
| Validation outcome of `CS-REV-001-B2` | **Not evaluated**; Run 001 (`B1`) assurance does not transfer automatically, and no validation or permission to implement is implied by this revision. [D10] [D18] [D19] |

### 13.2 Proposed next use of the document (review handoff, not an assurance claim)

This is the revised successor specification candidate (`CS-REV-001-B2`) for separately planned and owner-authorized independent non-author revalidation following `CS-REV-001` (`B1`) and `CS-ADJ-001` (`CP3`). Following the approved protocol, establish an immutable, explicitly versioned successor Validation Policy and Policy Transition Record (preserving immutable B1-bound `VP-001 v1` and all assurance floors under VAL-16); identify the exact committed B2 snapshot, intended use, re-enumerated Review Scope Inventory (`130` requirement groups and `70` named invariants plus structural/cross-cutting obligations) and Revalidation Plan (ADJ-14). Execute independent non-author examination (Delta Review or full fresh review) with positive Context Isolation evidence (IND-10) and sealed originals prior to disclosure (IND-09), plus substantive non-author Correction Verification of all author-claimed B1→B2 remediations, independent Change Impact / editorial immateriality / evidence reuse assessment, and independent Coverage Reconciliation (VAL-13). Only after independent adjudication completes may a separately accountable non-author Validation Evaluator evaluate the Validation Gate and issue a successor-bound Validation Record. Do not classify this candidate's authoring, mechanical checks, or author-claimed remediation register as independent verification, correction certification, or evidence of specification correctness.

## Appendix A. Authoritative design decision traceability

The following labels link directly to all thirty owner-approved resolution comments; [Wayfinder Map #1][MAP] remains the index to the canonical decision records. All thirty decisions were explicitly approved by project owner `grove` on 2026-12-28. The pinned B2 glossary revision ([`0e2d6bc`][GLOSSARY], 404 concepts) preserves the agreed vocabulary at B2 consolidation while the frozen B1 glossary (`b1079d7`, 244 concepts) remains preserved in Git history. The requirement IDs (`130` groups) and named invariant IDs (`70` invariants) in this document allow reviewers to identify precise claims and trace them to their authoritative source(s). The crosswalk is editorial, not a new authority hierarchy.

- **Explicit supersession notice:** [D30] expressly supersedes **only** [D04]'s third-party-only limitation for `Invalid External Dependency` while preserving all other [D04] semantics and taxonomy cardinality.
- **Explicit confirmation notice:** [D31] expressly confirms [D11] Q7 (`INT-04` post-adjudication Wayfinder referral timing) while clarifying `PRO-08`/`PRO-10` pre-adjudication direct Decision Requests.

| Decision | Authoritative resolution | Candidate section / ID family |
| --- | --- | --- |
| D02 | [Specification model][D02] | §1 MOD |
| D03 | [Sources of truth][D03] | §2 EPI |
| D04 | [Defect taxonomy][D04] *(third-party limit in `Invalid External Dependency` superseded by D30)* | §3 TAX |
| D05 | [Adversarial independence][D05] | §4 IND |
| D06 | [Findings model][D06] | §5 FND |
| D07 | [Adversarial protocol][D07] | §6 PRO |
| D08 | [Adjudication][D08] | §7 ADJ |
| D09 | [Evaluation methodology][D09] | §8 EVA |
| D10 | [Validation gate][D10] | §9 VAL |
| D11 | [Wayfinder integration][D11] *(Q7 confirmed by D31)* | §10 INT |
| D12 | [Portability][D12] | §11 POR |
| D13 | [Optional formalization targets][D13] | §12 FRM |
| D14 | [Non-author identity boundaries][D14] | §4 IND (`IND-02/03/05/08`), §6 PRO (`PRO-02`), §7 ADJ (`ADJ-06`), §9 VAL (`VAL-07`) |
| D15 | [Disclosure boundaries across review rounds][D15] | §4 IND (`IND-04/09`), §6 PRO (`PRO-03/06/08/09`, `PRO-I2`), §11 POR (`POR-08`), §12 FRM (`FRM-12`) |
| D16 | [Adjudicator and Evaluator independence][D16] | §6 PRO (`PRO-02/03`), §7 ADJ (`ADJ-01/03/04/10/11`), §9 VAL (`VAL-03/07/09`, `VAL-I12`) |
| D17 | [Context isolation evidence thresholds][D17] | §4 IND (`IND-02/06/10`), §9 VAL (`VAL-04/07/09`), §11 POR (`POR-04/06/08/12`) |
| D18 | [Validation policy evolution and evidence reuse][D18] | §9 VAL (`VAL-01/05/10/11/16`, `VAL-I1/I7`), §13 |
| D19 | [Successor-snapshot revalidation][D19] | §1 MOD (`MOD-06`), §4 IND (`IND-02/05`), §6 PRO (`PRO-08`), §7 ADJ (`ADJ-06/08/09/14`, `ADJ-I4`), §9 VAL (`VAL-07/09/10`), §10 INT (`INT-07`), §13 |
| D20 | [Grounding gaps and gate outcome semantics][D20] | §2 EPI (`EPI-04/07`), §3 TAX (`TAX-02/03`), §5 FND (`FND-01/03`), §9 VAL (`VAL-02/05/06`, `VAL-I3/I9`), §12 FRM (`FRM-10`) |
| D21 | [Severity assessment authority and disputes][D21] | §5 FND (`FND-04/07`), §7 ADJ (`ADJ-01/02/10/12`), §9 VAL (`VAL-05/09`) |
| D22 | [Reasoned dissent and evidence-conflict handling][D22] | §2 EPI (`EPI-04`), §5 FND (`FND-03/05/07`), §7 ADJ (`ADJ-03/10/13`, `ADJ-I3`), §9 VAL (`VAL-03/06/09`), §12 FRM (`FRM-10`) |
| D23 | [Proceed authorization and non-waivable constraints][D23] | §2 EPI (`EPI-07`), §7 ADJ (`ADJ-02/07`), §9 VAL (`VAL-01/03/04/05/12/15`, `VAL-I5`) |
| D24 | [Minimum default coverage adequacy][D24] | §6 PRO (`PRO-03/04/06/07`), §8 EVA (`EVA-06`), §9 VAL (`VAL-07/09/13`, `VAL-I10`) |
| D25 | [Deterministic validation blocking matrix][D25] | §5 FND (`FND-04`), §7 ADJ (`ADJ-07`), §9 VAL (`VAL-02/05/06/08/09/14`, `VAL-I11`), §12 FRM (`FRM-12`) |
| D26 | [Normative language and requirement modality][D26] | §0.2, §1 MOD (`MOD-04/07`, `MOD-I7`) |
| D27 | [Held-out evaluation storage boundary][D27] | §8 EVA (`EVA-02/03/09/12/13`, `EVA-I7`), §11 POR (`POR-07/09/10/13/14`), §13 |
| D28 | [Portable artifact representation coverage][D28] | §1 MOD (`MOD-05/06`), §5 FND (`FND-02`), §6 PRO (`PRO-07`), §7 ADJ (`ADJ-10`), §11 POR (`POR-03/05/08/11/12/14`, `POR-I9`), §12 FRM (`FRM-08`), §13.1 |
| D29 | [Acceptance status state model][D29] | §1 MOD (`MOD-03/04/05/06/07`, `MOD-I1`–`I6`), §2 EPI (`EPI-07`) |
| D30 | [Invalid external dependency scope][D30] *(partially supersedes D04 third-party limit only)* | §3 TAX (`TAX-02/03/05/06`, `TAX-I1`–`I4`), §5 FND (`FND-02`), §8 EVA (`EVA-06`), §11 POR (`POR-13`) |
| D31 | [Pre-adjudication decision escalation][D31] *(confirms D11 Q7)* | §5 FND (`FND-08`), §6 PRO (`PRO-03/06/08/09/10`, `PRO-I8`), §7 ADJ (`ADJ-02/10`), §10 INT (`INT-04/07/09/10/11`, `INT-I4`) |

Where a requirement cites several decisions, all are relevant to the consolidated statement. Invariant tables are sourced to the decision(s) indicated immediately above them. This document must not be used to overwrite the decision history or silently resolve a conflict between sources.

[MAP]: https://github.com/grove/counterspec/issues/1
[GLOSSARY]: https://github.com/grove/counterspec/blob/0e2d6bcb8536f9435c4f3acb82ed90ed459885d0/GLOSSARY.md
[D02]: https://github.com/grove/counterspec/issues/2#issuecomment-8151260242
[D03]: https://github.com/grove/counterspec/issues/3#issuecomment-8151463241
[D04]: https://github.com/grove/counterspec/issues/4#issuecomment-8151654445
[D05]: https://github.com/grove/counterspec/issues/5#issuecomment-8151861671
[D06]: https://github.com/grove/counterspec/issues/6#issuecomment-8152061057
[D07]: https://github.com/grove/counterspec/issues/7#issuecomment-8152239410
[D08]: https://github.com/grove/counterspec/issues/8#issuecomment-8152436888
[D09]: https://github.com/grove/counterspec/issues/9#issuecomment-8152664222
[D10]: https://github.com/grove/counterspec/issues/10#issuecomment-8152985408
[D11]: https://github.com/grove/counterspec/issues/11#issuecomment-8153200568
[D12]: https://github.com/grove/counterspec/issues/12#issuecomment-8153430660
[D13]: https://github.com/grove/counterspec/issues/13#issuecomment-8153669133
[D14]: https://github.com/grove/counterspec/issues/14#issuecomment-8157055958
[D15]: https://github.com/grove/counterspec/issues/15#issuecomment-8157303611
[D16]: https://github.com/grove/counterspec/issues/16#issuecomment-8157501672
[D17]: https://github.com/grove/counterspec/issues/17#issuecomment-8157679066
[D18]: https://github.com/grove/counterspec/issues/18#issuecomment-8157813251
[D19]: https://github.com/grove/counterspec/issues/19#issuecomment-8157999173
[D20]: https://github.com/grove/counterspec/issues/20#issuecomment-8158154761
[D21]: https://github.com/grove/counterspec/issues/21#issuecomment-8158288329
[D22]: https://github.com/grove/counterspec/issues/22#issuecomment-8158443169
[D23]: https://github.com/grove/counterspec/issues/23#issuecomment-8158616008
[D24]: https://github.com/grove/counterspec/issues/24#issuecomment-8158851163
[D25]: https://github.com/grove/counterspec/issues/25#issuecomment-8159015217
[D26]: https://github.com/grove/counterspec/issues/26#issuecomment-8159220247
[D27]: https://github.com/grove/counterspec/issues/27#issuecomment-8159359239
[D28]: https://github.com/grove/counterspec/issues/28#issuecomment-8159517436
[D29]: https://github.com/grove/counterspec/issues/29#issuecomment-8159685423
[D30]: https://github.com/grove/counterspec/issues/30#issuecomment-8159800246
[D31]: https://github.com/grove/counterspec/issues/31#issuecomment-8159938452
