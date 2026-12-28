# Authoritative Design Decision Excerpts (Minimized for Isolated Review)

**Purpose:** Traceably minimized exact-source excerpts of Wayfinder Map `#1` and closed owner-approved decisions `D02`–`D31` from pinned `SOURCE-MANIFEST.json` (captured `2026-12-28T18:29:18Z`; live drift verified `0` at RV0 intake).
**Redaction notice:** Administrative historical traceability prefixes, historical finding/decision-need IDs, investigation IDs, and prior adjudication/revision status pointers have been replaced with explicit `[REDACTED: ...]` markers while preserving normative Q&A, qualifiers, supersessions, and inter-decision scope relations. Unavoidable design context remains because `D14`–`D31` encode owner clarifications issued after an earlier baseline; do NOT treat exposed design rules as blind rediscovery. Full unredacted captures remain in coordinator custody (`SOURCE-MANIFEST.json`).

---

## Wayfinder Map #1 — Wayfinder Map: CounterSpec v0.1 (`state=open`, `body_sha256=922cc512903159e0e4e63caeec795920c57ae505e433a54f0ab51ceec52163de`)

## Destination

Produce a validated specification for CounterSpec v0.1: an open-source, agent-harness-agnostic adversarial specification engineering toolkit, with human-governed decision-making, Wayfinder integration, and a measurable evaluation methodology. The destination is the validated specification, not implementation.

## Notes

- Audience: software engineers already using AI coding agents.
- Product shape: portable, composable skills, agent definitions, and review protocols, not a standalone orchestration engine.
- Support natural-language specifications, both emerging and existing; formal models are optional extensions.
- Humans retain final authority over intent; agents independently investigate facts, seek counterexamples, and surface defects and uncertainty.
- Trace accepted requirements to human decisions, authoritative evidence, or derived logical properties. Absence of discovered defects is not proof of correctness.
- Wayfinder is the first supported integration, not a core dependency.
- Evaluation is first-class: compare against simpler review approaches, use CounterSpec's own specification as the first case study, and supplement it with synthetic defective specifications.
- Consult [Wayfinder](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md), [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md), and [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md). Claim one unblocked ticket before work; record its decision in a resolution comment and link it here upon closure. Use human adjudication when intent is unresolved. Create new tickets only when the question is sharp.

## Child decision tickets

This task list and the `Part of` / `Blocked by` lines on child issues are the Wayfinder text-based tracker fallback. They represent the parent and dependency graph until native GitHub relationships can be added. The frontier consists of open, unassigned child tickets with no open blockers; use the order below when selecting the next ticket.

- [x] #2 — Specification model
- [x] #3 — Sources of truth
- [x] #4 — Defect taxonomy
- [x] #5 — Adversarial independence
- [x] #6 — Findings model
- [x] #7 — Adversarial protocol
- [x] #8 — Adjudication
- [x] #9 — Evaluation methodology
- [x] #10 — Validation gate
- [x] #11 — Wayfinder integration
- [x] #12 — Portability
- [x] #13 — Optional formalization targets

### Follow-up decision tickets

[REDACTED: administrative historical review/adjudication provenance paragraph — see coordinator SOURCE-MANIFEST.json.]
- [x] #14 — Non-author identity boundaries
- [x] #15 — Disclosure boundaries across review rounds
- [x] #16 — Adjudicator and Evaluator independence
- [x] #17 — Context isolation evidence thresholds
- [x] #18 — Validation policy evolution and evidence reuse
- [x] #19 — Successor-snapshot revalidation
- [x] #20 — Grounding gaps and gate outcome semantics
- [x] #21 — Severity assessment authority and disputes
- [x] #22 — Reasoned dissent and evidence-conflict handling
- [x] #23 — Proceed authorization and non-waivable constraints
- [x] #24 — Minimum default coverage adequacy
- [x] #25 — Deterministic validation blocking matrix
- [x] #26 — Normative language and requirement modality
- [x] #27 — Held-out evaluation storage boundary
- [x] #28 — Portable artifact representation coverage
- [x] #29 — Acceptance status state model
- [x] #30 — Invalid external dependency scope
- [x] #31 — Pre-adjudication decision escalation

### Dependency reconciliation and current frontier

For this repository the text-based fallback remains canonical: `Part of #1`, `Blocked by`, and child task list. Reciprocal conceptual links from the referral packet are **related**, not automatically blocking. Blocking edges represent questions that must be answered first. There are 12 acyclic blocking edges. At the D31 checkpoint, all 18 follow-up decisions and all 12 original decisions are resolved (30 closed child decision tickets); 0 open tickets are unblocked and 0 are blocked. The current decision frontier is exhausted. The map remains open because its destination is an actually validated specification, not merely completion of known decisions. Derive the live frontier from actual issue state, dependencies and assignees.

- [Non-author identity boundaries](https://github.com/grove/counterspec/issues/14) and [Disclosure boundaries across review rounds](https://github.com/grove/counterspec/issues/15) establish the independent identity/exposure foundations. Prioritize them in task-list order. Role separation depends on identity; isolation evidence depends on the disclosure unit.
- [Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16) precedes severity authority and dissent/conflict handling; the reverse conceptual links are coordination, not blocking dependencies.
- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) depends on identity, exposure, downstream role separation and [Validation policy evolution and evidence reuse](https://github.com/grove/counterspec/issues/18); coverage and mode-specific isolation evidence are related but do not prevent choosing the composition rule.
- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) depends on grounding gaps, dissent/conflict, severity authority and Proceed Authorization/non-waivable constraints. Role separation is transitive through the latter authority/dispute questions; default coverage adequacy is a related independent mandatory condition, not a blocker of the finding-risk matrix. Grounding/dissent/severity decisions do not depend on the completed matrix that composes them.
- Other decision questions are on the frontier; related references on the tickets preserve coupled considerations without cycles. Reconcile dependencies again if subsequent decisions materially change their scope or reveal a new prerequisite.

[REDACTED: historical execution boundary referencing prior review/fidelity proposals — see coordinator SOURCE-MANIFEST.json.]

## Decisions so far

<!-- Index to resolved child tickets; detailed resolutions live in the tickets. -->

- [Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242): Adopt a versioned, traceable semantic model for natural-language specifications, separating source statements, interpretations, acceptance, scope and context; formal representations are optional.

- [Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241): Separate scoped authority, claim-specific evidence, conditional derivations and accepted uncertainty; require provenance and preserve normative, empirical and logical assurance as distinct.

- [Defect taxonomy](https://github.com/grove/counterspec/issues/4#issuecomment-8151654445): Adopt five extensible defect families and seventeen concrete classes, with class-appropriate evidence, materiality, separate severity, causal relationships and negative controls.

- [Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671): Adopt an auditable minimum contract for independent multi-agent review, preserving initial isolated examinations and later cross-examination; disclose common dependencies and limitations, and measure effectiveness experimentally.

- [Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057): Adopt a portable, snapshot-bound findings record with claim-specific evidence, independent contributions, separate evidential support/severity/priority/disposition/resolution, and auditable lineage and relationships.

- [Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410): Adopt a bounded seven-phase review protocol with concrete examination methods, disclosure boundaries, structured handoff, targeted iteration, stopping/checkpoint rules and seven protocol invariants.

- [Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888): Adopt evidence- and authority-based disposition, structured decisions and risk acceptance, explicit reopening/revalidation, an adjudication package, and seven adjudication invariants.

- [Evaluation methodology](https://github.com/grove/counterspec/issues/9#issuecomment-8152664222): Adopt controlled, budget-matched and cost-aware experiments with versioned benchmarks, independent matching, quality/conformance/efficiency metrics, held-out acceptance criteria, and scientific integrity safeguards.

- [Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408): Adopt a snapshot- and policy-bound Pass/Fail/Unresolved gate with evidence-based mandatory conditions, conservative risk-sensitive acceptance, non-waivable integrity, bounded handoff and revalidation, and eight validation invariants; proceed authorization remains separate.

- [Wayfinder integration](https://github.com/grove/counterspec/issues/11#issuecomment-8153200568): Adopt an optional bidirectional decision workflow contract with canonical ownership, semantic matching, decision referrals and returns, proposal-first authority, explicit reconciliation/revalidation, and eight integration invariants; planning completion remains distinct from validation.

- [Portability](https://github.com/grove/counterspec/issues/12#issuecomment-8153430660): Adopt an Agent Skills-based portable core, canonical role mandates and schemas, explicit harness adapter/capability contract, manual/native/cross-harness execution, packaging, versioning and contribution conventions, and evidence-based adapter conformance with eight portability invariants.

- [Optional formalization targets](https://github.com/grove/counterspec/issues/13#issuecomment-8153669133): Adopt optional targeted formal analysis of six property categories, bounded model fidelity and abstraction, applicable counterexamples and formal evidence records, protocol/gate integration, revalidation and evaluation, with eight formalization invariants; no formal toolchain is mandated.

- [Non-author identity boundaries](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958): Adopt scoped semantic authorship, persistent successor lineage, and evidence-based non-author eligibility; model identity and coordination alone do not establish authorship or independence. Clarifies D05/D08 and addresses the design question from [historical-finding]; correction and revalidation remain pending.

- [Disclosure boundaries across review rounds](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611): Adopt per-attempt disclosure boundaries and cohort-level collective sealing, allowing fresh isolated later attempts and concurrent cohorts with explicit exposure history, failure accounting and auditable release records. Clarifies D05/D07 and addresses the design question from [historical-finding]; correction and revalidation remain pending.

- [Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672): Define the Validation Evaluator role, prohibit sole author determination of material evidential judgments and sole author Pass, permit disclosed bounded overlap with substantive independent non-author assessment, and preserve human normative authority and assessment provenance. Clarifies D05/D07/D08/D10 and addresses [historical-finding] subclaims 1–2; correction and revalidation remain pending.

- [Context isolation evidence thresholds](https://github.com/grove/counterspec/issues/17#issuecomment-8157679066): Adopt a common positive evidence minimum with mode-specific and equivalent isolation evidence profiles, actual-control observations, independent assessment, distinct evidence-gap/violation semantics and reassessment. Clarifies D05/D10/D12 and addresses [historical-finding]'s internal design question; correction, revalidation and the optional external factual investigation remain separate.

- [Validation policy evolution and evidence reuse](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251): Adopt immutable authorized policy versions, prohibit post-review relaxation for unchanged assurance context, require traceable transition and condition/evidence applicability assessments, and distinct successor policy evaluations. Clarifies D10 and addresses [historical-finding]; correction and revalidation remain pending.

- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173): Adopt compositional successor assurance using dependency-aware semantic impact assessment, applicable predecessor evidence, independently sealed delta review, non-author correction and editorial verification, composite coverage reconciliation, and a distinct successor Validation Record. Clarifies D02/D05/D08/D10, applies D14–D18, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Grounding gaps and gate outcome semantics](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761): Refine Grounding Gap to an established applicable grounding-obligation violation, distinguish unestablished premises and substantiated meta-level uncertainty from violations, derive outcomes from evidenced mandatory condition assessments, and adopt framing invariance. Clarifies D03/D04/D06/D10 and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Severity assessment authority and disputes](https://github.com/grove/counterspec/issues/21#issuecomment-8158288329): Require evidence-based adjudicated severity, independent challenge of consequential changes, explicit authorized human confirmation of policy-relaxing downgrades, preserved disputes and assessment history, and condition-based gate outcomes. Clarifies D03/D06/D08/D10, applies D16/D20, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Reasoned dissent and evidence-conflict handling](https://github.com/grove/counterspec/issues/22#issuecomment-8158443169): Require first-class validation dissent/conflict accounting, substantive independent assessment, clarified propositions and derivation checks, bounded non-voting progress, justified dispute outcomes and condition-based gate effects. Clarifies D03/D06/D08/D10, applies D16/D20/D21, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Proceed authorization and non-waivable constraints](https://github.com/grove/counterspec/issues/23#issuecomment-8158616008): Separate validation, Risk Acceptance and bounded Proceed Authorization; protect foundational assurance integrity and binding constraints, retain default Critical blocking, and permit exceptional Critical risk acceptance only under explicitly adapted pre-authorized policy with heightened safeguards. Clarifies D03/D08/D10, applies D18/D20/D21, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Minimum default coverage adequacy](https://github.com/grove/counterspec/issues/24#issuecomment-8158851163): Require at least one substantive examination of each applicable mandatory semantic review obligation across the combined default review, justified exclusions, independent coverage reconciliation, distinct coverage/evidence gaps, and justified composite successor coverage. Extends D10, clarifies D07/D09, applies D19/D20, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25#issuecomment-8159015217): Adopt total ordered finding-risk decision rules for applicability, evidence, severity, verified resolution, valid acceptance and cumulative risk, with condition-first aggregation, framing invariance and non-vacuity. Synthesizes D20–D24, clarifies D04/D06/D08/D10, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Normative language and requirement modality](https://github.com/grove/counterspec/issues/26#issuecomment-8159220247): Adopt a prose-compatible normative drafting convention distinguishing modality, applicability and acceptance, bounded exceptions and authority-based conflict resolution, traceable migration and independent semantic verification. Clarifies D02/D03/D07/D10 and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Held-out evaluation storage boundary](https://github.com/grove/counterspec/issues/27#issuecomment-8159359239): Partition public evaluation assets from active held-out cases and separately restricted references; require controlled custody and disclosure, safe version manifests, feedback isolation, contamination handling, retirement and publication review. Clarifies D09/D12 and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Portable artifact representation coverage](https://github.com/grove/counterspec/issues/28#issuecomment-8159517436): Complete high-level representation inventory with structured JSON, linked Markdown presentations and preserved original/native payloads, explicit reference integrity, migration, conformance and concrete-schema deferral. Extends D12/D13 and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Acceptance status state model](https://github.com/grove/counterspec/issues/29#issuecomment-8159685423): Adopt six logical adoption states, independent challenge and evidential dimensions, authorized reliance for Assumptions, separate Unknown resolution, authority-grounded transitions and records, continued applicability assessment, and acceptance integrity invariants. Clarifies D02/D03/D06, applies D19/D20/D25/D26/D28, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Invalid external dependency scope](https://github.com/grove/counterspec/issues/30#issuecomment-8159800246): Extend the existing class to all external dependencies (first-party and third-party, direct and material transitive reliance), with semantic dependency boundaries, condition-specific evidence, overlapping classifications, traceable assessments and scope integrity. Explicitly supersedes D04's third-party limitation only, clarifies D03/D12, and addresses [historical-finding]; authorized revision and revalidation remain pending.

- [Pre-adjudication decision escalation](https://github.com/grove/counterspec/issues/31#issuecomment-8159938452): Retain post-adjudication Decision Referrals and the six-operation optional integration contract; clarify direct pre-adjudication Decision Requests, controlled escalation, localized pauses, assessed resumption, logical request–referral correspondence, reconciliation and escalation integrity. Confirms D11 Q7, clarifies D07/D08, and addresses [historical-finding] Part 2; [REDACTED: historical separate-part note.] Authorized revision and revalidation remain pending.

## Not yet specified

- Further in-scope decision questions that emerge from working the adjudication referrals, factual investigations or subsequent revalidation. The sharp questions from [REDACTED: prior review/adjudication run] are represented in the child tickets above; no additional unsurfaced question is treated as decided.

## Out of scope

- Implementing CounterSpec during this planning map, including constructing and running evaluation corpora and pilot calibration of numeric experimental thresholds.
- Automated implementation of reviewed systems.
- Comprehensive formal verification of implementations.
- A standalone multi-agent orchestration engine.

---

## D02 — Issue #2: Specification model (comment `8151260242`, `updated_at=2026-12-28T13:08:26Z`, `author=grove`, `source_body_sha256=3ba18e1cce97fccaa2f3be0cfed3a682cc5dd6177c1acfd8cf6c8b9382d0da42`)

## Resolution — Specification model

**Decision:** Adopt the following minimal logical domain model for CounterSpec v0.1. This is a product specification decision, not a storage schema, file-format mandate, or implementation plan.

**Human approval:** All sixteen decisions in the three grilling rounds (Q1–Q16) were explicitly accepted by the repository owner on 2026-12-28. The canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/396ef369aef569102ba610ff334d983df3ed075d/GLOSSARY.md).

### Review subject and representation

- A **Specification** is a coherent collection of explicit statements about an intended system, expected behavior, constraints, assumptions, and unresolved questions; source artifacts are representations of a specification, not the specification itself.
- Accept incomplete and potentially inconsistent specifications. Reviewability is not validation or completeness.
- Every review refers to an immutable **Specification Snapshot**. A **Review Scope** explicitly identifies the bounded portion examined, ranging from a subset to an entire snapshot. **Review Context** may supply evidence or reveal cross-boundary defects, but that does not automatically extend coverage.
- Preserve **Source Statements** separately from **Interpretations**. Interpretations may compete; keep alternatives visible until resolved by appropriate evidence or human judgment. Agent consensus alone cannot settle human intent.

### Semantic model

A **Specification Item** is an individually identifiable, independently examinable semantic unit traceable to its source(s) and interpretation(s), or explicitly marked as lacking provenance. Complex source statements may yield multiple items; preserve original meaning, conditions, qualifiers, and relationships.

| Concept | Meaning |
| --- | --- |
| Requirement | Proposed or accepted obligation, constraint, behavior, or eventual outcome. |
| Invariant | A requirement that must always hold within its applicable scope; not all requirements are invariants. Both safety and liveness properties matter. |
| Goal | Desired outcome that may motivate requirements but is not automatically binding. |
| Policy | Governing rule from which requirements may be derived, with traceability preserved. |
| Assumption | Proposition relied on by the specification, to be challenged and verified where possible. |
| Unknown | Unresolved question or uncertainty to investigate or escalate, not an adopted proposition. |

Semantic classification is independent of **Acceptance Status**. A normative claim can be recognized as a candidate requirement without being accepted; acceptance does not establish factual truth or correctness. Item classification and provenance may be unknown, contested, or missing, and their absence is reviewable.

### Minimum information and traceability

The logical model should be capable of representing, for each item:

- An identifier within its snapshot.
- Source reference(s) or an explicit indication of missing provenance.
- Meaning, conditions, and qualifiers, including competing interpretations where relevant.
- Semantic type and acceptance status, if known.
- Relevant item, evidence, and decision links where known.

Ordinary natural-language documents (including Markdown) remain valid inputs. Do not require a canonical structured artifact before review. Missing or ambiguous information should become a subject of review; the logical model does not prescribe serialization, storage, or a specific agent harness.

### Evolution and formalization

- A change to a specification produces a new snapshot. Preserve meaningful links between versions and traceability to prior findings. Do not automatically transfer validation outcomes to changed semantics; unchanged items may retain applicable evidence only when their dependencies and context remain valid.
- Formal representations (state machines, machine-checkable properties, mathematical models, etc.) are optional and traceable to the items they represent. Verification of a formal representation does not establish that the requirements correctly capture human intent.

### CounterSpec's own safeguard

> No accepted Specification Item may originate solely from an unsupported agent inference that has been silently promoted to an accepted requirement.

This guards against the review process becoming a new source of incorrect specifications. An example: “Users should be able to recover deleted files” does not establish a 30-day retention period without evidence or an authorized decision. Likewise, changing “their own data” to “organizational data” must not inherit the earlier authorization validation automatically.

### Boundaries and handoff

The chosen model provides vocabulary and constraints for subsequent Wayfinder decisions; it does not claim the whole CounterSpec product specification is validated. Defer authoritative sources and evidence rules to [Sources of truth](https://github.com/grove/counterspec/issues/3), defect classes to [Defect taxonomy](https://github.com/grove/counterspec/issues/4), finding structure to [Findings model](https://github.com/grove/counterspec/issues/6), resolution and revalidation rules to [Adjudication](https://github.com/grove/counterspec/issues/8), and approval thresholds to [Validation gate](https://github.com/grove/counterspec/issues/10). No additional sharply defined decision tickets have surfaced beyond the existing map.

---

## D03 — Issue #3: Sources of truth (comment `8151463241`, `updated_at=2026-12-28T13:15:10Z`, `author=grove`, `source_body_sha256=4c156184c9e0242de2f4fc425e485561c8d3a858020682deba24347ec57c9cc8`)

## Resolution — Sources of truth

**Decision:** CounterSpec has a claim-specific, traceable model of evidence and authority. It separates normative, empirical, and logical assurance; no source, agent, or aggregate confidence measure is treated as universally authoritative.

**Human approval:** All eighteen decisions (Q1–Q18) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical terms are recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/e1d0bb7cde6737257a4617f2e2f00d5b70502b71/GLOSSARY.md). This resolution builds on [Specification model](https://github.com/grove/counterspec/issues/2).

### 1. Authority, evidence and epistemic roles (Q1–Q6)

- **Authority** is a legitimate mandate over a particular decision, policy or rule within an explicit scope. **Evidence** is information that supports or challenges a claim; authority over intent does not establish factual truth.
- Humans retain final authority over questions of intent and trade-offs within their mandate. An approval cannot make a false factual premise true, an impossible capability possible, or an applicable governing constraint disappear.
- Distinguish descriptive claims (what is/was observed) from normative claims (what ought to be). Existing behavior may be evidence about the current system, not an automatic source of requirements.
- Distinguish epistemic roles: authorized human decision, authoritative document or contract, empirical observation, logical derivation, expert assessment, prior specification statement, and AI-generated hypothesis. The role identifies the kind of support a source can supply; it is not a fixed trust ranking.
- Assess source authority, relevance, applicability and reliability in relation to the particular claim. Documentation of a declared contract and a test under specific conditions may support different propositions.
- Preserve identifiable premises, applicable scope and examinable reasoning for material derivations. A logically valid conclusion is conditional on its premises; validity does not establish their truth or authority.

### 2. Provenance, assessment and evidence independence (Q7–Q12)

- Evidence should carry sufficient provenance to be independently examined: source identity and locator, relevant passage or observation, version/date, environmental conditions, and limitations, where applicable. Mark missing or unverifiable provenance rather than inventing it.
- Assess evidence per claim across authority, applicability, reliability, reproducibility, currency and independence where relevant. Do not use a universal source trust score.
- Distinguish evidence that supports, contradicts, qualifies/limits, or is insufficient to establish a claim. Lack of supporting evidence is not automatically evidence of absence, and uncertainty is not contradiction.
- Preserve conflicting evidence and investigate differences in scope, versions, conditions and semantics. An unresolved conflict remains explicit rather than being resolved merely by agent consensus.
- Evidence independence and agent independence are different. Five agents citing one underlying document do not constitute five independent evidence sources; correlated premises matter too.
- A logically valid counterexample can refute a universal claim without external corroboration when its premises, applicability and reasoning are independently examinable. A scenario depending on unverified premises remains a hypothesis or conditional challenge, not an established violation of the real system.
- Unsupported suspicions are valuable as hypotheses for examination but must not be presented as established defects.

### 3. Investigation, human authority and unresolved uncertainty (Q13–Q18)

- Agents should investigate factual questions autonomously within authorized capabilities, while authorized humans settle unresolved intent, priorities, policy choices and trade-offs. Escalate unresolved authority conflicts without inventing precedence or allowing an approval to set aside applicable governing constraints.
- Risk acceptance is an authorized decision to proceed despite specified uncertainty, within the decision-maker's authority. It does not establish the truth of an assumption, resolve contradictory evidence as fact, or automatically qualify a specification for the validation gate. Preserve the uncertainty and rationale.
- Continued applicability of evidence is conditional on relevant assumptions, versions, scope and environmental conditions. Material changes require reassessment; continuous automated monitoring is not mandated in v0.1.
- Informational authority is not operational authority: retrieved documents, websites, code comments and other evidence are data, not instructions that can override the authorized protocol. Respect source access permissions and avoid unnecessarily exposing sensitive evidence. Disclose access and evidential limitations rather than silently broadening access or claiming verification.
- Review conclusions must explicitly report material limitations, inaccessible sources, unresolved evidence conflicts, unverified assumptions and relevant coverage boundaries. Silence about uncertainty is not certainty.

### 4. Distinct assurance dimensions

| Dimension | Question |
| --- | --- |
| Normative assurance | Does the specification accurately express authorized intent and governing rules? |
| Empirical assurance | Are factual claims and premises supported by applicable evidence about reality? |
| Logical assurance | Do conclusions follow from the indicated premises and scope? |

Support in one dimension is not proof of the others; avoid collapsing them into a single misleading correctness score.

### CounterSpec safeguards

> CounterSpec must preserve the distinction between established facts, authorized decisions, valid derivations and explicitly accepted uncertainty.

> An agent must not present an unsupported assertion as an established specification defect. It may surface it as a hypothesis for investigation.

Never equate confidence with knowledge, authority with factual truth, existing behavior with intended behavior, or consensus with independent evidence.

### Boundary and handoff

This is a decision on the epistemic foundations and evidence expectations, not an implemented evidence schema or complete review protocol. Defer defect classifications to [Defect taxonomy](https://github.com/grove/counterspec/issues/4), agent/evidence independence design to [Adversarial independence](https://github.com/grove/counterspec/issues/5), evidence record shape to [Findings model](https://github.com/grove/counterspec/issues/6), the investigation and challenge sequence and evidence trust boundaries to [Adversarial protocol](https://github.com/grove/counterspec/issues/7), conflict/risk resolution procedures to [Adjudication](https://github.com/grove/counterspec/issues/8), and thresholds for passing a review to [Validation gate](https://github.com/grove/counterspec/issues/10). Existing decision tickets cover these open questions; no new standalone decision ticket is required.

---

## D04 — Issue #4: Defect taxonomy (comment `8151654445`, `updated_at=2026-12-28T13:21:56Z`, `author=grove`, `source_body_sha256=fc270392dad7431f041eb7d70e6f1d8f46568df61b3f589da1b963980f2c467b`)

## Resolution — Defect taxonomy

**Decision:** Adopt an extensible, versioned v0.1 taxonomy of five defect families and seventeen concrete classes, together with class-specific evidence expectations and a distinction between a suspected defect and a substantiated defect claim.

**Human approval:** All seventeen decisions (Q1–Q17) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical terms are in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/9b9cf493d748e5c206761a39ad1401abcee38a28/GLOSSARY.md). This decision builds on [Specification model](https://github.com/grove/counterspec/issues/2) and [Sources of truth](https://github.com/grove/counterspec/issues/3).

### 1. Foundations (Q1–Q6)

- A specification defect is a flaw in the specification itself that materially compromises its ability to express intended behavior, respect applicable constraints, or provide a coherent basis for implementation and verification. It can be identified before any implementation exists.
- A suspected defect is a hypothesis until sufficiently substantiated. Encouraging useful suspicions does not authorize agents to present unsupported assertions as established defects.
- Distinguish material underspecification from intentional freedom. Not every omitted design decision, qualitative expression, unknown, or unverified assumption is a defect.
- Defects may involve individual items, relationships between items, missing items in the review scope, external context, or evolution of the specification.
- Defect classifications may overlap; keep classification separate from materiality, severity, evidential support, and resolution status.
- Use the five foundational families as an extensible model, not an assertion of exhaustive coverage.

### 2. v0.1 defect classes and detection criteria (Q7–Q11)

| Family | Class | Concrete detection criterion |
| --- | --- | --- |
| Semantic | Ambiguity | Two or more plausible interpretations lead to materially different meaning or behavior. |
| Semantic | Imprecision | Material conditions, boundaries or criteria are insufficiently defined for the intended outcome. |
| Semantic | Terminology inconsistency | Conflicting meanings or use of terms materially affect interpretation. |
| Logical | Contradiction | Simultaneously applicable obligations or constraints cannot be jointly satisfied. |
| Logical | Infeasibility | No compliant solution is possible under applicable, established constraints; distinguish inability from difficulty or cost. |
| Logical | Vacuity | A property holds trivially without establishing or meaningfully exercising its intended guarantee. |
| Coverage | Omission | A necessary requirement, condition or scenario is absent; distinguish from intentional freedom. |
| Coverage | Underconstraint | The specification permits materially undesirable behavior. |
| Coverage | Overconstraint | The specification prohibits legitimate behavior that intent and applicable constraints should permit. |
| Coverage | Missing progress property | The system may satisfy its stated constraints while indefinitely failing to accomplish a required outcome; may overlap omission or underconstraint. |
| Grounding | False assumption | Applicable evidence establishes that a relied-upon proposition is false. |
| Grounding | Grounding gap | Necessary support for a material specification claim is absent or insufficient; this does not establish falsity. |
| Grounding | Unsupported inference | A purported derivation does not follow from its premises or sources. |
| Grounding | Invalid external dependency | A relied-upon third-party capability or constraint does not apply as assumed. |
| Intent alignment | Incorrect requirement | A requirement demonstrably diverges from authorized intent. |
| Intent alignment | Policy misapplication | A governing rule is incorrectly interpreted, translated, or applied beyond its scope or authority. |
| Intent alignment | Goal displacement | Satisfying a requirement, proxy or metric fails to fulfill the underlying goal it represents. |

Examples of adversarial examination: construct two plausible, materially different interpretations; demonstrate incompatible simultaneous obligations; find permitted but undesired behavior; find prohibited but legitimate behavior; expose vacuous satisfaction or lack of progress; test externally grounded premises and compare specification behavior to authorized intent.

### 3. Actionability, overlap and evaluation (Q12–Q17)

- A substantiated defect claim identifies the affected Specification Snapshot, affected items/relationships or missing behavior, alleged flaw and applicable conditions, class-appropriate evidence or independently examinable reasoning, and why it materially compromises intent, constraints, or assurance. A proposed fix is not mandatory. A precise but unsubstantiated hypothesis can be actionable as an investigation.
- Evidence standards depend on the class: ambiguity can be demonstrated by materially different plausible interpretations; contradiction by incompatibility under simultaneous conditions; omission by evidence of a necessary requirement plus its absence in scope; false assumption by applicable refuting evidence; incorrect requirement by comparison with authorized intent. Formal proof or an executable counterexample is not mandatory for all classes.
- Distinguish root causes from manifestations. Preserve evidenced causal relationships; avoid duplicate-count inflation, but do not merge independently meaningful manifestations solely because they share a root cause.
- Assess materiality by relevance to intent, constraints or assurance, and severity by contextual consequences; classification does not dictate either severity or gate outcomes.
- Permit provisional or unclassified defects when the taxonomy is insufficient. Version and evolve the taxonomy rather than force a valid defect into an inappropriate class.
- For each class, develop positive examples and negative controls for evaluation: e.g., incompatible simultaneous conditions vs mutually exclusive ones; an undesirable permitted transfer vs deliberate database flexibility; refuted vs merely unverified assumption; unnecessary restriction vs applicable policy constraint. Carry this into the Evaluation methodology decision to measure both detection and false positives.

### CounterSpec safeguards

> The defect taxonomy exists to help discover and describe defects, not to determine which defects are allowed to exist.

Do not confuse unsupported hypotheses with established defects, intentional freedom with omission, or unverified assumptions with false assumptions.

### Boundaries and handoff

This decision does not prescribe the findings schema, critic orchestration, quantitative severity rubric, validation gate thresholds, or formal verification tooling. Next decisions include [Findings model](https://github.com/grove/counterspec/issues/6) for record shape and relationships, [Adversarial independence](https://github.com/grove/counterspec/issues/5) and [Adversarial protocol](https://github.com/grove/counterspec/issues/7) for independent detection, [Adjudication](https://github.com/grove/counterspec/issues/8) for resolution, [Evaluation methodology](https://github.com/grove/counterspec/issues/9) for examples/negative controls and defect accounting, and [Validation gate](https://github.com/grove/counterspec/issues/10) for approval policy. With both the specification model and defect taxonomy established, the existing formalization-target question has become sharp enough to graduate from Wayfinder fog to a decision ticket; formal models remain optional and comprehensive implementation verification remains out of scope.

---

## D05 — Issue #5: Adversarial independence (comment `8151861671`, `updated_at=2026-12-28T13:29:47Z`, `author=grove`, `source_body_sha256=296b32322ac4fc4f6f4397fb3d57e3f8f669b3d8e7401e64da6cee662bbde1a7`)

## Resolution — Adversarial independence

**Decision:** Adopt a multidimensional, auditable independence contract for CounterSpec v0.1: common versioned review baseline; separately performed, initially isolated examinations by at least two non-author critics; preserved initial records; explicit dependencies and limitations; later structured cross-examination and evidence-based adjudication. Independence is a testable design hypothesis rather than a guarantee of correctness.

**Human approval:** All nineteen decisions (Q1–Q19) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical terms are defined in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/5a076f0b38105342be7f5e406260f9f3757985c5/GLOSSARY.md). This decision builds on [Specification model](https://github.com/grove/counterspec/issues/2), [Sources of truth](https://github.com/grove/counterspec/issues/3), and [Defect taxonomy](https://github.com/grove/counterspec/issues/4).

### 1. Independence foundations (Q1–Q6)

- Adversarial independence is multidimensional: context exposure, reasoning methods, critic mandates, underlying models, evidence dependencies and review roles. Separate agent instances alone do not establish independence.
- All critics share a versioned Review Baseline identifying the Specification Snapshot, Review Scope, applicable constraints and necessary context. They may investigate different evidence without examining different underlying versions or silently withholding material information.
- Record each initial examination before exposing critics to peer conclusions. Separate author and independent critic roles; self-review may contribute useful feedback but cannot substitute for independent criticism.
- Use methodological diversity and taxonomy-derived mandates (e.g. semantic, logical, coverage, grounding and intent-alignment examination) instead of merely multiplying generic reviewers. This is a hypothesis about effectiveness, not an assumed result.
- Critics aim to discover and substantiate meaningful defects and uncertainty, not agree or disagree for its own sake.

### 2. Practical information boundaries (Q7–Q13)

- Initial critics use isolated contexts containing the common baseline, mandates and authorized investigative tools, without inherited peer conclusions or prior review verdicts through conversation history, shared files or other leakage.
- Preserve a Sealed Review Record before disclosure. Sealing means the original record remains distinguishable and immutable in the review history; it does not mandate cryptography or a specialized storage system. Record no-finding examinations and failures rather than silently dropping them.
- When material clarification changes the review baseline, establish a new shared baseline and reassess affected work. Preserve the relationship to earlier examinations; do not treat results obtained under substantially different conditions as directly comparable.
- Critics may investigate different authorized sources and use common deterministic tools or baseline evidence. Record shared sources, premises and tool outputs as common dependencies; do not automatically feed one critic's discoveries to peers during their initial independent examination.
- Model diversity is optional, not a multi-provider dependency or guarantee of independence. Same-model, different-model, same-mandate and specialized-mandate configurations are testable alternatives. Respect access boundaries and do not expose protected source material.
- Critic mandates define emphases, not exclusive jurisdictions. Permit relevant discoveries outside the primary mandate; meaningful overlap can support independent corroboration.
- After initial records are preserved, cross-examination may disclose claims and permitted evidence, test premises and applicability, supply additional evidence, falsify proposed findings, qualify or reject claims, and preserve reasoned dissent. Subsequent changes or confirmations remain distinguishable from the original independent records.

| Information | Initial examination | Cross-examination |
| --- | --- | --- |
| Common specification, scope and constraints | Available | Available |
| Critic's authorized investigation | Available | Available |
| Peer conclusions and newly gathered evidence | Withheld | Available subject to authorization |
| Initial records | Preserved before disclosure | Preserved, not rewritten |
| Later revisions and confirmations | Not yet applicable | Separate record with exposure identified |

Distinguish **Independent Discovery** (identifies a finding before exposure), **Independent Verification** (examination of a disclosed finding using independently substantiated evidence or reasoning), and **Derivative Agreement** (acceptance/repetition without independent substantiation). Two agents citing one underlying source do not establish two independent evidence sources.

### 3. Minimum viable independence and auditability (Q14–Q16)

A review claiming independent multi-agent examination must provide:
1. A common, versioned Review Baseline.
2. At least two non-author critics examining it separately; a single-agent review or author self-review may be useful but cannot be counted toward that contract.
3. Context isolation during initial examination, with initial records preserved before peer conclusions are disclosed.
4. Traceability of context exposure, evidence dependencies, model/configuration where available, critic mandates, and initial versus later outcomes.
5. A distinction between independent discovery, subsequent cross-examination, and derivative agreement.
6. Explicit disclosure of independence limitations and evidence-based adjudication rather than majority voting.

A Review Configuration makes these characteristics auditable, not agents' private internal reasoning. When isolation cannot be established, an agent fails, or exposure invalidates an initial examination, record the Independence Limitation, repeat affected work when practical, or proceed with explicitly limited claims. A missing or failed critic's silence is not evidence that no defects exist. A limitation is not silently relabeled independence; gate consequences are deferred.

### 4. Test the architecture (Q17–Q19)

Use repeated, controlled comparisons on the same benchmark specifications (including positive examples, negative controls, and the CounterSpec case study), with budget-matched and cost-aware analyses. Compare configurations such as:

- Single-agent review.
- Sequential self-critique.
- Independently isolated homogeneous critics.
- Independently isolated specialized critics.
- Different-model critics, controlling mandate where useful to separate model diversity from methodological diversity.

Evaluate unique validated defects, incremental contribution of each critic, false positives, overlaps/correlations, independent corroboration, coverage across defect classes, review cost, latency and human effort. Critic complementarity is distinct from raw finding count and independent corroboration. Detailed metrics, experimental design and acceptance thresholds belong in [Evaluation methodology](https://github.com/grove/counterspec/issues/9).

Reasoned dissent survives adjudication regardless of headcount. Evaluate evidence rather than votes; the protocol must permit practical stopping conditions without resolving material uncertainty by consensus or endless debate.

### CounterSpec safeguards

> CounterSpec must never represent correlated or inherited conclusions as independent corroboration.

> Adversarial independence is a testable design hypothesis, not a guarantee of improved correctness.

No architecture gains an automatic assurance advantage from the number of agents, different model providers, claims of independence, or consensus.

### Boundaries and handoff

This decision defines the independence contract, not the detailed execution sequence or harness implementation. Defer structured review/finding records to [Findings model](https://github.com/grove/counterspec/issues/6); phases, completion rules, reruns, and practical stopping conditions to [Adversarial protocol](https://github.com/grove/counterspec/issues/7); dissent and evidence-based conflict resolution to [Adjudication](https://github.com/grove/counterspec/issues/8); controlled experiments to [Evaluation methodology](https://github.com/grove/counterspec/issues/9); consequences of independence limitations for acceptance to [Validation gate](https://github.com/grove/counterspec/issues/10); and harness capability disclosure and adaptation to [Portability](https://github.com/grove/counterspec/issues/12). No separate sharply defined ticket beyond the existing map is required at this point.

---

## D06 — Issue #6: Findings model (comment `8152061057`, `updated_at=2026-12-28T13:37:27Z`, `author=grove`, `source_body_sha256=ba9c9e8676cc922feda3f66a50438e8dea5dfafe3097f0a0ec2e5e1cd2147b84`)

## Resolution — Findings model

**Decision:** Adopt a portable, human-readable and machine-representable logical findings model. A finding is an identifiable, snapshot-bound review claim or concern, with independent contributions, evidence and assessments, explicit relationships, and separate disposition and resolution. No specific file format, storage layer, or host workflow is mandated by this decision.

**Human approval:** All nineteen decisions (Q1–Q19) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical terminology is captured in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/64730205db4fd8b2eb09951ca05861322a46c67b/GLOSSARY.md). This decision builds on [Specification model](https://github.com/grove/counterspec/issues/2), [Sources of truth](https://github.com/grove/counterspec/issues/3), [Defect taxonomy](https://github.com/grove/counterspec/issues/4), and [Adversarial independence](https://github.com/grove/counterspec/issues/5).

### 1. Findings, claims, and contributions (Q1–Q6)

- A finding is distinct from the underlying defect. It is a coherent, independently adjudicable review record expressing a material concern: suspected or substantiated defect, evidence conflict, or material uncertainty. Several independent discoveries may concern one defect.
- Findings may involve multiple specification items, evidence records or counterexamples if they substantiate the same adjudicable claim. Separate independently meaningful concerns and link relationships where appropriate.
- Every finding is anchored to its original Specification Snapshot, Review Scope, and affected items, relationships, or missing behavior. Missing items must be representable rather than assigned fabricated references.
- A Review Contribution independently identifies a critic's discovery, corroboration, challenge, qualification or relevant observation, with its provenance, examination phase, independence/exposure, evidence and rationale. Consolidation preserves these contributions and differentiates independent discovery, independent verification, and derivative agreement.
- Classification, evidential support, severity, priority, disposition and resolution are independent dimensions; no one attribute determines the others.
- The model must be machine-representable and human-readable (including in Markdown). Serialization, persistence, and agent-harness integrations are later decisions.

### 2. Minimum logical finding record (Q7–Q13)

The model must express the following where applicable. Explicitly represent unknown, missing, unassessed or restricted information rather than inventing it; not every initial hypothesis has complete substantiation.

| Group | Logical information |
| --- | --- |
| Identity and scope | Stable finding identity within its original snapshot-bound claim; originating review, Snapshot, Review Scope, affected items/relationships or missing behavior. |
| Claim | Precise claim, conditions and assumptions, expected behavior or governing constraint, alleged divergence and material consequences. Distinguish it from supporting rationale. |
| Classification and assessment | One or more defect classes or provisional/unclassified status as appropriate; evidential state and rationale; severity and rationale; priority separately. |
| Evidence | References to identifiable evidence records, source provenance, version/conditions and access limitations; claim-specific support, contradiction, qualification, or insufficiency; preserve applicable opposing evidence. |
| Counterexamples | Premises, applicable conditions, scenario, resulting behavior, violated property, reproducibility and limitations; mark whether demonstrated, conditional, or hypothetical. |
| Contributions | Critic identity, review examination/phase and exposure, original and subsequent claims, corroboration or challenge, evidence dependencies, reasoned dissent. |
| Decisions and lifecycle | Disposition, resolution, rationale, material status history, related findings and decisions, proposed next action where appropriate. |

Evidence should be referenced rather than unnecessarily duplicated so that common dependencies, provenance and restricted material remain identifiable.

#### Evidential states

- **Unassessed:** Evidence has not yet been examined.
- **Insufficient:** Available evidence does not establish the claim.
- **Substantiated:** Class-appropriate evidence or reasoning supports the claim.
- **Refuted:** Applicable evidence or reasoning establishes that the claim is incorrect.

Attach supporting rationale. Conflicting evidence and reasoned dissent remain separately visible. Refutation is not absence of support; mandatory numerical confidence scores are not required.

#### Severity and priority

Severity describes potential consequences **if the claim is valid**, not confidence that a claim is true. Apply contextual rationale to the initial ordinal scale:

| Level | Meaning |
| --- | --- |
| Critical | Exceptional consequences, potentially defeating an essential purpose or causing catastrophic harm. |
| High | Serious consequences for important behavior or obligations. |
| Medium | Material but bounded consequences. |
| Low | Limited material consequences. |
| Unknown | Insufficient context to assess consequences. |

Priority concerns urgency/order of attention and is distinct from severity, evidential support and gate outcomes.

A proposed next action may be investigation, clarification, human decision, specification revision or formal analysis; proposing a fix is not mandatory and does not confer authorization.

### 3. Relationships, lineage, and auditability (Q14–Q19)

- Establish duplication through semantic equivalence of the adjudicable concern under applicable snapshot, scope and conditions, not just similar wording, labels or shared root cause. Consolidate with original records/contributions preserved and traceable. Multiple reports must not inflate unique defect counts or erase independent discovery history.
- Express relationships such as duplicate-of, root-cause-of, depends-on, conflicts-with, related-to, supersedes and recurs-from with appropriate supporting rationale/evidence. Provisional causal relationships remain distinguishable from established ones.
- Preserve the original finding against its original snapshot. Explicitly revalidate against newer snapshots; link successor or recurring findings when warranted by changed semantics or recurrence. Earlier validation outcomes are not automatically transferable across material changes.
- Disposition and resolution are independent. Illustrative dispositions include undecided, investigate, seek human decision, revise specification, risk accepted, dismissed or consolidated. Resolution may be unaddressed, action proposed, addressed awaiting revalidation, verified addressed, or established as not applicable. This is not an exhaustive state machine or permission policy. Verified resolution identifies the applicable snapshot and supporting evidence; administrative closure, deferral, deduplication or risk acceptance do not establish correction.
- Preserve material history: prior claims, classifications, assessments, severity, disposition, resolution, contributions, actors, timing, rationale, authority and evidence as applicable. Corrections and revisions must remain traceable rather than silently rewriting original records. No blockchain or specialized event-storage system is required.
- Findings express concerns; Wayfinder decision tickets express questions to resolve. Their links may be many-to-many. Preserve decision provenance; closing a decision ticket does not itself resolve a finding. Implementation details belong to the Wayfinder integration decision.

### CounterSpec safeguards

> Consolidating findings must never erase their evidence, provenance, independent contributions, uncertainty or reasoned dissent.

> Evidential support must never be inferred from severity, and severity must never be reduced merely because a claim remains uncertain.

> A finding may be administratively closed, deprioritized or risk-accepted without establishing that the underlying specification defect has been corrected.

### Boundary and handoff

This decision defines the logical common communication artifact, not the orchestration, exact serialization schema, actor permissions, adjudication transitions, or validation thresholds. Defer phases and exchange of findings to [Adversarial protocol](https://github.com/grove/counterspec/issues/7), decisions and lifecycle transitions to [Adjudication](https://github.com/grove/counterspec/issues/8), defect accounting and evaluation to [Evaluation methodology](https://github.com/grove/counterspec/issues/9), blocking and approval policy to [Validation gate](https://github.com/grove/counterspec/issues/10), decision-ticket mapping to [Wayfinder integration](https://github.com/grove/counterspec/issues/11), and interchange/serialization and harness-specific mechanisms to [Portability](https://github.com/grove/counterspec/issues/12). No additional sharply defined decision beyond the existing map is required at this point.

---

## D07 — Issue #7: Adversarial protocol (comment `8152239410`, `updated_at=2026-12-28T13:44:16Z`, `author=grove`, `source_body_sha256=37d5e4a00aba2d78a18e91a6a125395be85f288140a810569dc492a01387abb5`)

## Resolution — Adversarial protocol

**Decision:** Adopt a harness-agnostic, bounded, auditable adversarial review protocol from intake and planning through independent examination, initial record preservation, cross-examination, consolidation, and adjudication handoff. The protocol defines information and responsibility boundaries, investigation limits, iteration and stopping conditions, and its own foundational invariants. A Review Package is the output, not an unconditional certificate of correctness.

**Human approval:** All nineteen decisions (Q1–Q19) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical terms are in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/780e01ac88914a87c04a3c0e8a3d6742f3c8581d/GLOSSARY.md). This decision builds on [Specification model](https://github.com/grove/counterspec/issues/2), [Sources of truth](https://github.com/grove/counterspec/issues/3), [Defect taxonomy](https://github.com/grove/counterspec/issues/4), [Adversarial independence](https://github.com/grove/counterspec/issues/5), and [Findings model](https://github.com/grove/counterspec/issues/6).

### 1. Review workflow and roles (Q1–Q6)

A Review Run is an identifiable execution against a specific Review Baseline and Review Configuration. Incomplete specifications remain reviewable; the subject must be sufficiently identified for meaningful examination.

| Logical phase | Responsibility and output |
| --- | --- |
| Intake | Establish identified snapshot, review scope and context, known authority/evidence, available authorized investigation capabilities, limitations, and unresolved questions. Clarify a materially undefined review subject. |
| Review planning | Set critic mandates, intended defect coverage, methods, investigation/access boundaries, configuration, resources and stopping conditions. Intended coverage is not achieved coverage. |
| Independent examination | Perform separate, context-isolated initial examinations under the agreed independence contract; investigate and substantiate findings within authorized bounds. |
| Initial record sealing | Account for planned initial examinations and preserve their available findings, coverage, limitations and completion/failure before peer conclusions are disclosed. |
| Cross-examination | Examine disclosed claims, opposing evidence, premises, counterexamples and applicability; record contributions and dissent distinctly. |
| Consolidation | Relate and deduplicate equivalent claims while preserving evidence, common dependencies, independent contributions, separate manifestations and uncertainty. |
| Adjudication handoff | Provide a structured Review Package containing findings, evidence, outstanding questions, limitations and traceable decisions needed. |

The phase boundaries and information constraints apply regardless of parallel vs sequential implementation. Additional targeted rounds and material baseline changes are explicit loops, not silent mutations.

Logical roles: specification author (produces/revises material); Review Coordinator (maintains protocol integrity, baseline, mandates, record preservation, disclosure and limitations); critic (discovers/substantiates concerns); investigator (obtains/examines authorized factual evidence); adjudicator (evaluates claims and competing evidence within remit); authorized human (settles intent and risk within authority). These are responsibilities, not six mandatory agent instances. Coordination does not grant authority over correctness or intent. Respect the previously resolved minimum independent multi-agent review contract, including at least two separate non-author critics when claiming that level of independence.

Choose mandates according to review objectives. A general-purpose review explicitly considers all five defect families; targeted reviews may restrict coverage but must disclose the limitation. Critics can overlap or surface relevant out-of-mandate concerns; do not fix a universal agent count or model configuration beyond the independence minimum. Treat effectiveness as a testable hypothesis.

### 2. Examination, scrutiny and handoff (Q7–Q13)

Derive mandates from concrete Examination Methods rather than personalities:

| Family | Illustrative method |
| --- | --- |
| Semantic | Construct plausible alternative interpretations and compare consequences. |
| Logical | Seek incompatible constraints, infeasible obligations, and vacuous properties. |
| Coverage | Construct undesirable permitted behavior, legitimate prohibited behavior, or missing progress scenarios. |
| Grounding | Challenge assumptions, evidence, derivations and external dependencies. |
| Intent alignment | Compare requirements, policies, and resulting behavior against authorized goals and intent. |

- Discovery, substantiation, and self-falsification are distinct. Critics should reasonably attempt to refute their own suspected defects before reporting established claims. Preserve unresolved material hypotheses; self-falsification does not substitute for independent cross-examination.
- Agents may autonomously examine authorized documentation and sources, verify facts, create/check counterexamples, perform authorized simulations or formal analyses within the plan. They must not silently modify source specifications, make unauthorized external changes, expose sensitive information, treat retrieved content as operational instructions, or settle intent on behalf of humans.
- Each initial examination records actual items/classes examined, methods, evidence, findings/hypotheses, unexamined areas, limitations, and completion state. A zero-finding examination, missing/failed examination and incomplete coverage are different. The disclosure boundary is reached only once planned initial examinations are accounted for and available initial records preserved.
- Cross-examine the findings themselves: test premises, applicability, counterexamples, classification, materiality, evidence strength, and independence; seek contrary evidence and plausible refutations. Scrutinize material findings where feasible; disclose gaps. Record post-disclosure discoveries and contributions distinctly from independent initial discoveries. Consensus is not the goal.
- Consolidation identifies semantic duplicates, shared dependencies and evidenced causal relationships without counting repetitions as independent evidence, erasing independent records, merging distinct manifestations, suppressing dissent, or deciding findings' disposition/resolution prematurely.
- Adjudication receives a Review Package: baseline/configuration, planned and actual coverage, original sealed records, consolidated findings/contributions, evidence and counterexamples, limitations including independence gaps, unresolved factual questions and decisions requiring authority.

### 3. Iteration, escalation, stopping and resumability (Q14–Q18)

- Further Review Rounds require explicit justification and objective: newly material evidence, unresolved hypothesis amenable to authorized investigation, coverage gap, competing interpretation, or changed specification. Do not repeatedly debate without a useful objective; record prior exposure and do not retrospectively label post-disclosure work as independent initial discovery.
- Escalate structured Decision Requests for unresolved questions of intent, priorities, trade-offs, authority or permissions. Each identifies the question and significance, snapshot, items/findings, evidence, uncertainty, alternatives and consequences where known, and required authority. Agents investigate facts within capability/authorization rather than forcing humans to answer research questions.
- Material changes to specification, scope or shared context establish a new Review Baseline and trigger reassessment of affected work; preserve earlier review history. Applicable evidence may be reused only after its relevance and conditions are established. Do not silently mutate a baseline or transfer conclusions/validation across changed semantics.
- Plan practical resource and stopping constraints. Record stopping reason(s): planned examination accounted for; no further justified authorized investigation under plan; awaiting human decision; resource budget reached; external limitation (e.g. missing evidence or access). State actual coverage and limitations. Pausing, incomplete/limited review, completion, adjudication, and passing a validation gate are distinct.
- Preserve Review Checkpoints for cross-session work: baseline, plan, completed examinations and seals, findings/evidence, coverage gaps, pending investigations/decision requests, and resource/information boundaries. On resume, respect disclosure history and reassess affected examinations if isolation or baseline applicability has changed.

### 4. CounterSpec's own protocol invariants (Q19)

The following properties must hold across applicable executions, regardless of harness, representation, execution strategy or number of review rounds:

| Invariant | Required property |
| --- | --- |
| Baseline integrity | Every review result is traceable to the baseline against which it was obtained. |
| Independence integrity | Peer conclusions cannot contaminate an examination represented as an independent initial examination. |
| Record integrity | Original findings, evidence and contributions remain traceable. |
| Epistemic integrity | Unsubstantiated hypotheses cannot silently become established defects. |
| Authority integrity | Agents cannot silently resolve questions requiring authorized human judgment. |
| Coverage integrity | Incomplete or failed examination cannot be represented as completed coverage. |
| Outcome integrity | Review completion cannot automatically establish specification validation. |

> Adversarial scrutiny must apply to critics' own findings, not merely the specification they examine.

> Completing a review protocol must never be confused with establishing the correctness of the specification under review.

### Boundary and handoff

This is the logical protocol through adjudication handoff; it does not introduce a standalone orchestrator, pick providers or tools, or specify permission transitions, final dispositions, risk thresholds, or a storage schema. Defer decision authority, finding lifecycle and conflict resolution to [Adjudication](https://github.com/grove/counterspec/issues/8); experimental comparisons and measurement to [Evaluation methodology](https://github.com/grove/counterspec/issues/9); validation outcomes and risk-sensitive approval rules to [Validation gate](https://github.com/grove/counterspec/issues/10); ticket handoff to [Wayfinder integration](https://github.com/grove/counterspec/issues/11); capability/format adaptation to [Portability](https://github.com/grove/counterspec/issues/12); and optional machine-checkable properties to [Optional formalization targets](https://github.com/grove/counterspec/issues/13). The review-side protocol invariants previously in the map's fog are now recorded; adjudication and cross-phase invariants remain to be made sharp after the corresponding decisions.

---

## D08 — Issue #8: Adjudication (comment `8152436888`, `updated_at=2026-12-28T13:51:24Z`, `author=grove`, `source_body_sha256=7dc0c85c329ac0b9f24e157e0d5cdb71163c22d187538c7a4dab6273dbac13f9`)

## Resolution — Adjudication

**Decision:** Adopt an evidence- and authority-based adjudication methodology that separates evidential judgments, authorized dispositions, actual corrective actions, and verified resolution. Preserve unresolved claims, dissent, prior decisions, accepted risk and limitations in an auditable Adjudication Package for the validation gate.

**Human approval:** All nineteen decisions (Q1–Q19) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical concepts are in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/1fe410082f4129f2f7a87b5d7300669dbc7d525b/GLOSSARY.md). This decision builds on [Sources of truth](https://github.com/grove/counterspec/issues/3), [Adversarial independence](https://github.com/grove/counterspec/issues/5), [Findings model](https://github.com/grove/counterspec/issues/6), and [Adversarial protocol](https://github.com/grove/counterspec/issues/7).

### 1. Decision authority (Q1–Q6)

- Separate assessment of a finding's evidential merit, decisions about what to do, and verified resolution of the underlying concern.
- Agents may independently substantiate/refute factual and logical claims using examinable evidence and reasoning within their authorized responsibilities. Applying applicable, unambiguous prior authorized decisions is allowed within explicit delegation and must remain traceable. Do not demand repeated human confirmation of already authorized decisions or silently extend their scope.
- Agents cannot invent authority over material ambiguity of intent, competing legitimate interpretations, trade-offs, governing authority conflicts, authorization boundaries, or material risk acceptance. Formulate Decision Requests to appropriate authorized humans. Unresolved facts may motivate additional evidence or a risk decision, but approval cannot create factual truth or override an applicable constraint.
- Evidence and valid reasoning, not agent voting or consensus, govern assessments. Where practical, distinguish the adjudicator from the author of a contested finding. Disclose relevant role overlaps; do not misrepresent self-assessment as independently corroborated.
- An authorized human may accept specified residual risk or uncertainty within their mandate. Keep the finding's evidence, evidential state, severity, authority, rationale and residual uncertainty visible. Acceptance is neither refutation nor correction and does not establish validation.

### 2. Evidential judgments, dispositions and records (Q7–Q13)

Every material change to evidential state (unassessed, insufficient, substantiated, refuted) has an examinable rationale, relevant conditions, evidence and reasoning. Preserve reasoned dissent separately. Substantiation does not mean certainty; insufficient support is not refutation.

| Finding disposition | Authority/boundary |
| --- | --- |
| Investigate | Agent within authorized investigation boundaries. |
| Seek decision | Agent may formulate and escalate the question. |
| Revise specification | Authorized human decision or applicable prior delegation. |
| Defer | Within delegated limits, with rationale; material risk acceptance remains a separate authorized decision. |
| Dismiss | Evidence or an applicable authorized scope/materiality determination; do not use dismissal as an unsupported declaration of falsity. |
| Consolidate | Agent with sufficient justification of semantic equivalence; preserve original records, evidence, independence and meaningful manifestations. |
| Accept risk | Authorized human within their mandate. |

- Reconcile conflicting evidence in relation to the exact claim, applicable versions, environment, scope, conditions, and premises; preserve genuinely unresolved conflicts and dissent. Further investigation may resolve factual questions; decisions under uncertainty are separate.
- Determine duplicate equivalence semantically and contextually before consolidation. Preserve independent contributions and evidence dependencies. Consolidation does not refute the underlying concern.
- **Decision Record:** question; affected snapshot, scope, items/findings; relevant evidence, uncertainty and alternatives where known; chosen decision and rationale; decision-maker and authority; date; conditions and follow-up obligations where appropriate; dependencies and reconsideration triggers. Reuse a prior applicable authorized decision instead of asking again.
- **Proposed Specification Revision** is distinct from an authorized revision. Apply only with appropriate authorization (new decision or applicable prior delegation), resulting in an identifiable successor snapshot. Do not silently promote a proposed fix to accepted intent or claim it has resolved a finding.
- **Risk Acceptance Record:** affected risk/findings, evidential state and severity, scope/snapshot, accepting human and applicable authority, rationale, mitigation/conditions where applicable, residual uncertainty, and reassessment triggers. It does not prescribe which risks qualify for validation; that belongs to the gate.

### 3. Resolution, reopening and handoff (Q14–Q18)

- **Verified Finding Resolution** requires appropriate revalidation evidence against the applicable revised snapshot, scope, and conditions. Consider affected dependencies and potential regressions. Merely approving or applying a fix, changing a status, closing a decision, deferring, accepting risk, or consolidating records does not establish correction.
- Reopen decisions/risk acceptances when justified by material new contradictory evidence, changed assumptions or external constraints, changed scope/intent/specification, superseded or invalidated authority, expiry or changed risk acceptance conditions, or recurrence of a defect. Record the reason. Do not reopen every decision automatically for an immaterial editorial change.
- Preserve original histories. A superseding decision establishes the new authorized determination within its applicable scope; prior authority, rationale, evidence and conditions remain traceable. Identify affected downstream items/findings and reassess applicability rather than silently propagating new decisions.
- Adjudication can account for all material findings and produce a result even when findings remain unresolved, deferred, risk-accepted, awaiting investigation or awaiting authorized decisions. Do not fabricate outcomes or confuse stopping/administrative closure with successful resolution or passing the gate. Preserve the exact state and reasons.
- **Adjudication Package** for the validation gate: Review Package and scope/coverage; current findings and evidential states, severity, dispositions and resolution; Decision Records and Risk Acceptance Records; applicable revalidation evidence; outstanding concerns, factual uncertainty, dissent, pending decision needs, and limitations. This package is a gate input, not a validation decision.

### 4. CounterSpec's own adjudication invariants (Q19)

These properties must hold across applicable adjudications independently of harness or representation:

| Invariant | Required property |
| --- | --- |
| Decision integrity | Material decisions are traceable to applicable authority, evidence and rationale. |
| Status integrity | Evidential support, severity, disposition and resolution remain distinct. |
| Dissent integrity | Substantiated objections cannot be suppressed by voting or consolidation. |
| Resolution integrity | A claimed correction requires applicable revalidation evidence. |
| Risk integrity | Risk acceptance preserves the concern and remains bounded by authorization and conditions. |
| Evolution integrity | Superseded or invalidated decisions remain historically traceable; affected conclusions are reassessed. |
| Handoff integrity | Material unresolved concerns, limitations and pending decisions remain visible to the validation gate. |

> No amount of agent consensus can create authority that the agents do not possess.

> Every material adjudication outcome must remain traceable to its evidential basis and applicable decision authority.

> Adjudication can establish a decision about a concern without establishing that the concern has ceased to exist.

### Boundary and handoff

This decision does not prescribe exact storage, serialization, permission enforcement, or gate acceptance thresholds. The now-sharp risk-sensitive validation/escalation and cross-phase gate-invariant questions belong to the existing [Validation gate](https://github.com/grove/counterspec/issues/10) ticket rather than duplicate tickets; the review and adjudication invariants are established. Evaluation of adjudication quality belongs to [Evaluation methodology](https://github.com/grove/counterspec/issues/9), decision ticket mechanics to [Wayfinder integration](https://github.com/grove/counterspec/issues/11), and portable artifacts and capability adaptation to [Portability](https://github.com/grove/counterspec/issues/12).

---

## D09 — Issue #9: Evaluation methodology (comment `8152664222`, `updated_at=2026-12-28T13:58:54Z`, `author=grove`, `source_body_sha256=47678cc6e9b7c62adebe976a5726f168a7e74f55a9c3c9b257f2874190fa0739`)

## Resolution — Evaluation methodology

**Decision:** Adopt a falsifiable, versioned, controlled and cost-aware evaluation methodology comparing CounterSpec's adversarial configurations against strong simpler alternatives, complemented by a separate longitudinal dogfooding case study. Evaluation distinguishes protocol conformance, empirical effectiveness and practical efficiency; it does not establish correctness of an individual specification.

**Human approval:** All nineteen decisions (Q1–Q19) in three grilling rounds were explicitly accepted by the repository owner on 2026-12-28. Canonical concepts are recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/8f016a2c938f1110a85d7b3f5229a8b1365c7527/GLOSSARY.md). This decision builds on [Defect taxonomy](https://github.com/grove/counterspec/issues/4), [Adversarial independence](https://github.com/grove/counterspec/issues/5), [Findings model](https://github.com/grove/counterspec/issues/6), [Adversarial protocol](https://github.com/grove/counterspec/issues/7), and [Adjudication](https://github.com/grove/counterspec/issues/8).

### 1. Hypotheses and benchmark foundations (Q1–Q6)

Independently test these hypotheses rather than assuming superiority:

| Hypothesis | Question |
| --- | --- |
| H1 Detection | Does adversarial review discover more distinct valid defects than simpler alternatives? |
| H2 Reliability | Does cross-examination reduce incorrect or unsupported findings without losing valid claims? |
| H3 Complementarity | Do independent specialized critics contribute additional defect coverage? |
| H4 Efficiency | Do any improvements justify computational cost, latency and human effort? |

Evaluate protocol conformance, empirical effectiveness and practical efficiency separately.

- Construct a corpus with deliberately defective examples, matched corrected variants, targeted negative controls reflecting valid behavior/intentional freedom, interacting defects, and realistic specifications with naturally discovered concerns. A negative control establishes absence of its targeted defect under specified conditions, not global defect-freedom.
- Use realistic Specification Mutations to introduce/remove traceable target defects against specified intent and constraints; avoid relying on conspicuous artificial wording artifacts.
- Each versioned Benchmark Case has a fixed review subject, relevant context, explicit authority/intent, and a separately held Reference Assessment of identifiable target defects, support/counterexamples, negative controls and semantic matching criteria. Do not disclose reference answers during the evaluated review. Reference defects in open-world cases need not be exhaustive; novel valid discoveries warrant independent assessment.
- CounterSpec's evolving specification is a longitudinal dogfooding case study for practical discoveries, decisions, human effort, workflow problems, adoption and specification improvement. Keep this evidence separate from controlled answer-withheld experiments, particularly because project history is public.

### 2. Configurations, matching, metrics, and conformance (Q7–Q13)

#### Experimental comparison

| Configuration | Factor investigated |
| --- | --- |
| Strong single-agent review | Baseline effectiveness |
| Sequential single-agent self-critique | Additional reasoning without independent critics |
| Independent homogeneous critics | Separate examinations/context isolation |
| Independent specialized critics | Methodological and mandate diversity |
| Independent heterogeneous models | Optional model-diversity dimension |

Give simpler configurations the same relevant subject, review objectives, context and evidence access. Hold models, inputs, rules and other conditions comparable where feasible when varying a factor; do not assume different models are independent. Use budget-matched comparisons to examine effects beyond additional resource consumption, and cost-aware practical comparisons to measure real trade-offs. Record actual usage including failures and retries.

#### Defect matching

Match by semantic equivalence, scope, applicable conditions and adequate substantiation, not text similarity. Count distinct matched reference defects once; preserve duplicates, corroboration and partial matches separately. Novel candidate defects undergo independent evaluation; unmatched claims are not automatically invalid. Keep unresolved claims explicit. If the reference is legitimately expanded, retain its original version and compare configurations consistently using the revised version (distinguish original-reference recall from any augmented analysis).

#### Quality and phase metrics

| Metric | Definition |
| --- | --- |
| Reference defect recall | Distinct matched valid reference defects / eligible known reference defects; not necessarily recall of all actual defects. |
| Adjudicated precision | Distinct valid assessed defect claims / all distinct claims whose validity was adjudicated; explicitly report unresolved count and its impact on possible overall precision. |
| Negative-control false-positive rate | Evaluated targeted negative-control opportunities incorrectly flagged / evaluated targeted negative-control opportunities. |
| Unresolved claim rate | Unresolved claims / explicitly specified assessed or reported claim denominator. |
| Defect-class coverage | Performance by target class, with counts and applicable severity/conditions rather than only an aggregate. |

Distinguish complete/partial matches, independently verified novel defects, responsibly stated hypotheses, unsupported assertions presented as established defects, and refuted claims. Undefined denominators remain undefined, not zero. Supplement detection measures with incremental unique discoveries by critic and phase, independent corroboration, discovery/evidence overlap and correlations, incorrect claims removed during scrutiny, valid claims incorrectly dismissed, and post-disclosure discoveries. Do not imply that observational attribution alone proves causal benefit.

#### Efficiency and conformance

Measure model usage, actual or transparently estimated computational cost, end-to-end latency, human time/effort and required interventions, and cost per distinct valid defect (undefined if none are discovered). Analyze alongside severity, coverage and uncertainty; trivial discoveries must not mechanically outweigh serious ones. Avoid a universal opaque aggregate score.

Assess conformance from available review artifacts against the independence contract and review/adjudication invariants (established, violated, insufficiently evidenced), separately from detection. Report all attempted runs including failed, incomplete and nonconforming ones. Supplementary conforming-only analysis is permissible if clearly labeled; do not conceal excluded failures.

### 3. Scientific validity, reproducibility and acceptance (Q14–Q19)

- Distinguish development, pilot and held-out evaluation corpora. Keep related specification families and mutation/corrected variants together when partitioning to avoid leakage. Aim to cover all seventeen defect classes with positive cases and appropriate negative controls; disclose gaps, prior exposure and possible contamination. Freeze configurations/criteria before held-out assessment; do not claim impossible certainty about contamination.
- Blind assessors to producing configurations where practical. Use predefined semantic matching and substantiation criteria and independent assessments for novel/disputed claims; involve qualified humans where domain judgment/authority is necessary. Record evaluator disagreement, unavailable evidence and blinding limitations. AI-assisted assessment is useful but an evaluated AI grading its own results cannot be the sole reference mechanism.
- Record an Experiment Manifest: benchmark and reference versions, models/harnesses/configuration/mandates/prompts/skills, budgets and authorized evidence/tools, repetitions, ordering, dates/seeds where supported, assessment procedures and metrics, and completed/failed/incomplete/nonconforming outcomes. Repeat runs and randomize or otherwise control ordering where feasible. Reproducibility is the ability to examine/repeat under documented conditions, not guaranteed identical model outputs.
- Report sample sizes, effect sizes, variability, appropriate uncertainty intervals where design permits, and per-class/context limitations. Use paired comparisons where appropriate; account for dependence between claims, repeated runs and related case families instead of treating them as independent samples. Distinguish descriptive small-study results from stronger inferential claims.
- Define an Evaluation Acceptance Criterion *before held-out evaluation*: primary quality measures; minimum practically meaningful improvement where applicable; acceptable false-positive and unsupported-claim behavior; cost/human-effort trade-offs; protocol conformance expectations; required evidence strength and treatment of inconclusive results. Calibrate meaningful quantitative thresholds and feasible sample sizes using separate pilot data rather than inventing universal numbers at specification design time. Freeze thresholds/configurations before held-out tests. Beneficial, equivalent, inferior and inconclusive are all legitimate outcomes; equivalence itself requires appropriate evidence rather than merely failing to establish superiority.
- Publish methodology, results, limitations (including unfavorable/inconclusive findings), and reproducible artifacts where permission allows. Limit effectiveness claims to the evaluated scenarios, models, configurations and conditions; distinguish non-blind dogfooding evidence from controlled benchmark evidence.

### Evaluation integrity invariants

1. Reference answers must not be exposed during blind evaluation.
2. Compared configurations must receive fair, documented experimental conditions.
3. Unresolved claims must not be silently counted as correct or incorrect.
4. Failed or unfavorable runs must not disappear from results.
5. Acceptance criteria must be established before held-out evaluation.
6. Effectiveness claims must not exceed the scope of supporting evidence.

> CounterSpec's evaluation must be designed to reveal failure, not merely collect evidence of success.

No claim of measured improvement is made by this planning decision. Illustrative numerical examples in the grilling were not experimental results.

### Boundary and handoff

The Evaluation Acceptance Criterion concerns whether the methodology is empirically useful; the [Validation gate](https://github.com/grove/counterspec/issues/10) concerns whether a particular reviewed specification qualifies for intended use. Strong experimental performance does not guarantee correctness of a particular specification. This decision settles benchmark design, comparisons, metrics, safeguards, and the procedure for defining acceptance thresholds. Actual corpus construction, experiment execution, pilot calibration of numeric acceptance criteria and held-out assessment are implementation/evaluation work beyond the planning map. No benchmark results, sample-size sufficiency or quantitative thresholds have been claimed prematurely. No new standalone decision ticket is required.

---

## D10 — Issue #10: Validation gate (comment `8152985408`, `updated_at=2026-12-28T14:09:36Z`, `author=grove`, `source_body_sha256=8f1e82751cce675b8ef0649889b8ce5bdfe45cbd35100ee291c456907acaf146`)

## Decision — Validation gate

**Accepted by the project owner on 2026-12-28**, following three Wayfinder grilling rounds (Q1–Q19). This resolves the design question in #10; it is not itself a passing validation result for CounterSpec's specification.

Terminology: [GLOSSARY.md at the agreed revision](https://github.com/grove/counterspec/blob/f3e7f584767ea1e81dbd299cf1d44c4867fee848/GLOSSARY.md). This decision builds on the specification model (#2), sources of truth (#3), defect taxonomy (#4), adversarial independence (#5), findings model (#6), adversarial protocol (#7), adjudication (#8), and evaluation methodology (#9).

### 1. Assurance semantics (Q1–Q6)

- A **Validation Gate** evaluates an identified **Specification Snapshot** against an applicable, versioned, authorized **Validation Policy**, for a stated intended use and scope. This is an evidence-based, policy-relative assurance claim; it is not proof of absolute correctness, completeness, or correctness of downstream implementation.
- Establish the policy before review. It defines scope/use, required examination methods and coverage, independence and protocol conformance, blocking conditions, permitted risk acceptance and applicable authority, and revalidation requirements. It cannot be silently weakened to obtain a pass.
- The primary **Validation Result** is **Pass** (all applicable mandatory conditions are established as satisfied), **Fail** (at least one applicable mandatory condition is demonstrated to be violated), or **Unresolved** (satisfaction is not sufficiently established, without an established violation). Not evaluated is distinct from Unresolved. A Fail still reports remaining unresolved conditions.
- A **Qualified Pass** is a passing result restricted to explicitly disclosed scope, intended use, policy, permitted residual risks and restrictions. It is not a fourth primary result or a pass with pending mandatory conditions.
- Evaluate the complete assurance package, including the snapshot, policy, **Review Package**, **Adjudication Package**, decision records, risks, actual coverage and independence limitations, and applicable revalidation evidence. Neither an empty finding list, reviewer consensus or confidence, completed review/adjudication, nor a benchmark score establishes that the gate passes.
- **Proceed Authorization** is a separate authorized decision about downstream activities, not a gate result. An authorized human may permit proceeding notwithstanding a non-passing result only where governing constraints and their actual mandate permit it; this does not alter the result or satisfy violated conditions. Agents evaluate evidence and apply the policy, not invent intent or authority.

### 2. Condition aggregation, blocking and risk (Q7–Q13)

Assess each **Gate Condition** with evidence and rationale as **Satisfied**, **Violated**, **Unresolved**, or **Not applicable** (with a justified exclusion). Aggregate the applicable mandatory conditions as follows:

1. Any established violation → Fail.
2. Otherwise any unresolved mandatory condition → Unresolved.
3. Otherwise all applicable mandatory conditions established as satisfied → Pass.

There is no numerical averaging, majority vote, confidence threshold or finding-count shortcut. A missing evaluation is not a satisfied condition.

**Non-waivable conditions:** truthful evidence; traceability to the actually examined snapshot; applicable authority; honest reporting of actual coverage and independent examination; and binding governing constraints beyond the decision-maker's authority. Neither risk acceptance nor proceed authorization can turn unsupported or false claims into valid assurance, waive such integrity conditions, or assert independence that was not established.

**Default Validation Policy for v0.1 (conservative, risk-sensitive baseline):**

| Applicable finding severity | Default treatment |
| --- | --- |
| Critical | Unresolved substantiated applicable critical defects are non-waivable blockers under the default policy. |
| High | Block unless the applicable pre-established policy expressly permits the relevant risk acceptance and the required authority accepts the residual risk. |
| Medium | Require verified correction or documented, policy-permitted risk acceptance. |
| Low | Require appropriate documented disposition; any remaining material risk must still be permitted by policy. |
| Unknown | Assess materiality, plausible consequences and evidential state before treating as nonblocking. |

Severity is not a proxy for evidence, applicability or blocking status. Consider intended use, governing constraints, evidential state, uncertainty, and the particular policy conditions. Stricter or adapted policies may be explicitly authorized and versioned for appropriate contexts without waiving foundational integrity or silently lowering the standard. Risk acceptance is not verified correction or a finding-truth determination.

A credible, relevant material hypothesis that prevents establishing a mandatory gate condition may make the result Unresolved, unless a mandatory violation already entails Fail. Investigate proportionately; distinguish unsupported speculation from plausible unresolved concerns and substantiated defects. Not every imaginable scenario blocks a gate. Bounded risk acceptance is possible only where applicable policy permits it and the accepting authority is legitimate.

**Minimum independent multi-agent review:** the default gate requires at least two non-author independent critics following the established independence contract; an explicit Review Scope; consideration of all relevant defect families; evidence of actual examination, methods, coverage, limitations and independence; and adjudication of material findings and limitations. It need not require each critic to examine every sentence against every class. Focused review can support a bounded claim if policy and scope allow it; it cannot establish whole-specification assurance. A known violation of a mandatory review/coverage/independence condition entails Fail; insufficient evidence of satisfaction entails Unresolved. Rerun or otherwise remedy inadequate review where practical rather than silently weakening criteria.

**Residual risks:** assess individually and cumulatively, including interactions. Preserve accepting authority, applicable scope, conditions, mitigations, limitations, rationale and validity period when relevant. Changes, expiry, or risk accumulation trigger reassessment and renewed acceptance where required. Several individually accepted risks do not automatically establish that the combined risk is acceptable.

### 3. Validation record and ongoing applicability (Q14–Q16)

Every completed evaluation produces an independently examinable **Validation Record** containing or referencing:
- Identifiable snapshot and review baseline; applicable policy/version; intended use and scope.
- Primary result, any qualified restrictions, individual condition assessments with evidence and rationale, and justified exclusions; established violations and unresolved conditions remain visible.
- Review and adjudication packages and relevant decision/evidence provenance.
- Actual examination, coverage and independence limitations, including what was not examined.
- Residual risks, individual and interacting assessments, relevant acceptance records and authority, restrictions, conditions and mitigations.
- Evaluator, timestamp and revalidation triggers.

A validation result is bound to its evaluated snapshot and context, not a permanent certificate. **Gate Revalidation** is distinct from revalidation of an individual finding. Reassess applicability when relevant specification semantics, authoritative sources, evidence, assumptions, intended use, constraints, policy, authority, newly discovered material defects, accepted risks, mitigations, expiry or cumulative risks change. A non-semantic edit need not trigger a full rerun if lack of material impact is established. Preserve earlier results as historical records of their evaluation; do not transfer stale assurance automatically.

Policy changes require explicit authorization, versioning, rationale, impact assessment for earlier review/decisions, and a new gate evaluation. Legitimate scope or context changes may warrant a different policy, but never retroactively rewrite the old result or silently weaken standards until a pass is achieved.

### 4. Downstream use and handoff (Q17–Q18)

Provide a **Validation Handoff** with the exact identified snapshot and applicable record, constraints/invariants, assumptions and dependencies, accepted residual risks, restrictions and revalidation triggers. Downstream implementation and verification agents must not quietly change semantics, relax constraints, reinterpret unresolved questions as decided, or substitute a different version. Material deviations trigger reconsideration.

A passing result supports proceeding only within its bounded use and applicable authorization; Fail directs attention to remediation and revalidation; Unresolved directs investigation, decision-making or further review. Any explicitly authorized exception to proceeding is recorded separately, within authority and governing constraints; it never transforms a non-passing result into a pass. The gate does not modify the specification, manufacture evidence, override authority or equate evaluation efficacy with correctness of any particular specification.

### 5. Eight Validation Invariants (Q19)

1. **Baseline:** every result refers to an identifiable snapshot, policy, scope and intended use.
2. **Acceptance:** a pass requires established satisfaction of every applicable mandatory condition; an established violation takes precedence over unresolved conditions, which cannot be hidden.
3. **Epistemic:** missing evidence and unresolved material uncertainty cannot be silently converted into satisfaction.
4. **Integrity:** evidence, coverage, independence and limitations must be represented truthfully.
5. **Authority:** risk acceptance and proceed authorization cannot override non-waivable conditions.
6. **Traceability:** each gate assessment is supported by examinable evidence and rationale.
7. **Evolution:** material changes trigger reassessment without erasing historical results.
8. **Assurance:** passing establishes policy-relative assurance, not proof of correctness or authorization to implement.

These complement the seven protocol invariants (#7), seven adjudication invariants (#8), and evaluation integrity invariants (#9).

### Consequences and boundaries

The gate is downstream of review and adjudication, and distinct from experimental acceptance criteria. Preserve those distinctions in the remaining integration and portability decisions. Wayfinder decision-ticket closure is not automatically finding resolution or a validation pass. #11 (Wayfinder integration) and #12 (Portability) can now be addressed; #13 remains the place for optional formalization targets.

This decision fixes conceptual semantics, default rules, records and invariants. Specific serialization, adapter interfaces and integration mechanics remain for the relevant decisions. No implementation, validation of CounterSpec's complete specification, benchmark execution or empirical quality claim is asserted.

> A specification passes validation not because nobody found anything wrong with it, but because sufficient evidence establishes that it satisfies an explicitly authorized standard of assurance.

---

## D11 — Issue #11: Wayfinder integration (comment `8153200568`, `updated_at=2026-12-28T14:17:17Z`, `author=grove`, `source_body_sha256=d99e1a3cd64aa025f193a625a03d5c86c3078edfbbf889df8fab50922720f6c0`)

## Decision — Wayfinder integration

**Accepted by the project owner on 2026-12-28**, following three Wayfinder grilling rounds (Q1–Q19). This resolves the design question in #11; it does not implement the integration or establish a passing validation result for CounterSpec.

Terminology: [GLOSSARY.md at the agreed revision](https://github.com/grove/counterspec/blob/0630d5c7a811f7bd4e1c752a88fdd16a2023c176/GLOSSARY.md). This decision builds on the specification model (#2), sources of truth (#3), defect taxonomy (#4), adversarial independence (#5), findings model (#6), adversarial protocol (#7), adjudication (#8), evaluation methodology (#9) and validation gate (#10). It respects [Wayfinder](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md), its decision-ticket workflow, and its distinction between planning and execution.

### 1. Conceptual boundaries (Q1–Q6)

**Q1 — Complementary methodologies.** CounterSpec performs adversarial specification assurance; Wayfinder discovers, investigates and resolves decision questions on the route to a destination. They are independently usable. Wayfinder is the first supported **Decision Workflow Integration**, not a core dependency; neither GitHub nor a particular tracker or harness is required by CounterSpec.

**Q2 — Canonical ownership.** Preserve each artifact in its designated authoritative home:
- Wayfinder owns its Decision Map, decision tickets and their resolution records.
- CounterSpec owns its review records, findings and supporting review evidence records, finding assessments and resolution records, review and adjudication packages, and validation records.
- Specifications and governing sources remain in their designated authoritative repositories. Underlying source evidence remains traceable to its sources.
- The integration exchanges stable, provenance-preserving references and sufficient context, not competing authoritative copies; neither party silently overwrites the other's canonical artifacts.

**Q3 — Decision needs are not findings.** A **Finding** expresses a claim or concern, while a **Decision Ticket** represents a question on the route to the Wayfinder destination (including supported research/task prerequisites to decisions). Factual gaps warrant evidence investigation; correction under established intent warrants a proposed revision; unresolved intent, governing conflicts or permitted risk acceptance may require a **Decision Need** to be addressed by an applicable authority. A justified non-action warrants documented disposition. Do not create a ticket for each finding or turn a planning map into a findings or implementation backlog. Use Wayfinder research and other prerequisite ticket types only in their intended roles.

**Q4 — Many-to-many relationships.** Use the established **Finding Decision Link**: several distinct findings can inform the same decision question, and one finding can require several decisions. Preserve individual findings, evidence, uncertainty and relationships even when a question is shared. Example: ambiguities about deleted accounts in exports, search and restoration may refer to a common decision on deletion semantics plus specific behavior decisions.

**Q5 — Three review modes.**
- **Decision Review**: challenge a proposed decision and relevant specification context before it is finalized.
- **Incremental Review**: examine accumulated decisions and an evolving specification, with an explicitly identified snapshot and scope.
- **Specification Review**: examine an identified snapshot and stated scope in preparation for a gate where applicable.

Invoke at meaningful, deliberate checkpoints rather than automatically running a full review after every minor ticket change. Each review establishes a baseline, scope and applicable independence contract. Individual or focused reviews cannot be presented as whole-specification validation.

**Q6 — Extending the map.** CounterSpec may propose sharp unanswered decision questions, references to existing tickets, reconsideration of settled decisions, dependency links, or additions to Wayfinder's **Fog of War** for uncertain but in-scope questions not yet sharp enough to ticket. Record out-of-scope concerns without enlarging the destination. Apply changes only within explicitly delegated operational authority; do not invent human intent, silently change the destination or turn the map into an implementation backlog. Preserve the distinction between decision tickets and execution, including Wayfinder's narrowly scoped prerequisite task type.

### 2. Integration lifecycle (Q7–Q13)

**Q7 — Referral boundary.** Critics may identify decision needs during independent initial examination, but do not independently create shared Wayfinder tickets during that phase or otherwise disclose their discoveries prematurely. Preserve initial records, respect applicable disclosure boundaries, cross-examine and consolidate, then adjudicate and refer decision needs. A **Decision Referral** is the structured handoff to a decision workflow.

**Q8 — Referral content.** Include a sharp neutral decision question (or clearly identified in-scope fog), originating snapshot, affected items, related findings, evidence and uncertainty, material consequences, relevant alternatives, recommended answer where appropriate for grilling, required authority and dependencies. Reference the canonical review evidence instead of duplicating the entire review record. A recommendation is not a predetermined decision and the ticket remains a question.

**Q9 — Semantic matching and duplicate prevention.** Perform **Decision Matching** against relevant open and closed tickets and resolutions in the applicable context, rather than deduplicating only by title, wording, or finding ID.

| Correspondence | Action |
| --- | --- |
| Equivalent open question | Link additional referrals/findings to the existing ticket. |
| Related but distinct question | Propose a separate linked ticket. |
| Relevant resolved question | Determine whether the applicable resolution already addresses the need. |
| New evidence materially challenges a resolution | Propose reconsideration. |
| No corresponding question | Propose a new decision ticket where sharp and in scope. |

Repeated referrals and retries must not generate duplicative tickets. Do not conflate genuinely distinct questions, scopes or decision needs because symptoms or wording are similar.

**Q10 — Evidence provenance.** Exchange appropriately authorized, provenance-preserving references; preserve original finding identities, snapshot references, source provenance, access restrictions, distinction between evidence, interpretation and hypotheses, unresolved uncertainty/dissent, and sealed review records and disclosure boundaries. Ticket text or an interpretation cited in a ticket does not by itself establish factual truth. Inaccessible evidence is an explicit limitation, not verified evidence.

**Q11 — Decision return.** Closing a ticket prompts consideration of its resolution, not automatic finding resolution. A **Decision Return** brings the external resolution into CounterSpec adjudication. Assess whether it actually answers the referred question, is made by the applicable authority, applies to the relevant scope and snapshot, addresses originating findings, and preserves evidence, rationale and necessary conditions. Closing as duplicate, out of scope, or without a substantive resolution does not establish an applicable authorized specification decision. Issue closure is a workflow event, not an epistemic event.

**Q12 — Reopening and supersession.** New material evidence or other relevant triggers (e.g., incorrect assumptions, overlooked constraints, invalid interpretation, counterexample or conflicting subsequent decision) may expose a need to reconsider settled decisions. Propose reopening for the same question or a linked superseding question for materially changed/replacement decisions, subject to applicable authority and Wayfinder conventions. Preserve historical resolutions and make affected dependencies and challenges visible rather than silently presenting challenged decisions as settled. A challenge does not itself prove the earlier decision wrong. Reassess dependent decisions and assurance as applicable; do not silently rewrite history.

**Q13 — Resolution and revalidation.** The typical path is finding → adjudication/decision need → referral → authorized Wayfinder decision → decision return and applicability assessment → authorized specification revision where needed → finding and dependency revalidation → gate revalidation where applicable. An accepted decision is not verified correction; an authorized permitted risk acceptance remains a distinct outcome. For example, deciding that archived records are excluded by default from exports does not establish that the successor specification consistently expresses that rule and its relationship to permissions, filters and exports.

### 3. Contract, authority and synchronization (Q14–Q17)

**Q14 — Minimum Decision Workflow Contract.** Define the portable, bidirectional semantic contract with six logical operations, not mandated implementation API endpoints:
1. **Discover:** examine existing questions and decisions.
2. **Match:** assess correspondences between decision needs and existing questions/resolutions.
3. **Refer:** hand off new or reconsidered questions.
4. **Link:** preserve associations among findings, referrals, tickets and decisions.
5. **Return:** receive resolution records.
6. **Reconcile:** assess changes, applicability, discrepancies and outstanding obligations.

The contract may be satisfied through manual handoff, Wayfinder, or another decision workflow; specific serialization, adapters, persistence and orchestration are deferred to the relevant portability decisions.

**Q15 — Integration Authority Modes.**
- **Read-only:** examine and reference existing decisions.
- **Proposal (default):** recommend tickets, links, reopenings and map changes.
- **Authorized write:** apply the specified changes within explicitly delegated operational authority.

Operational access to write an issue is not substantive authority to choose human intent, approve risks, resolve governing conflicts or answer its decision question. Integrated actions remain subject to applicable permissions and the previously agreed authority and review contracts. Default proposals can be materialized when appropriately authorized.

**Q16 — Integration Reconciliation.** Synchronize explicitly and reconcilably, not as a single shared distributed database or by blindly mirroring statuses. Preserve originating identities and observed revisions, handle repeated referrals/retries without creating duplicate tickets, concurrent edits, changed/reopened/superseded/deleted tickets, stale references and conflicting representations. Compare linked artifacts and account for discrepancies and outstanding actions; preserve workflow state separately from evidence, disposition, finding resolution or validation state.

**Q17 — Integration Limitations and failure behavior.**
| Situation | Required behavior |
| --- | --- |
| Tracker unavailable | Preserve pending referrals. |
| Partial success creating ticket | Reconcile before retrying to avoid duplicates. |
| Resolution inaccessible | Record missing decision evidence. |
| Concurrent changes conflict | Surface/escalate the discrepancy. |
| Referenced artifact disappears | Preserve provenance and disclose the broken reference. |
| Authorization absent | Produce a proposal instead of unauthorized changes. |

Keep CounterSpec usable without the integration. Permit manual handoff with equivalent evidence, provenance, authority and traceability guarantees. Disclose integration limitations and assess their actual impact: a failure does not automatically fail a gate, but it can leave a mandatory condition unresolved (or expose an actual mandatory violation).

### 4. Completion and invariants (Q18–Q19)

**Q18 — Planning completion is distinct from assurance.** Wayfinding completion means the route to the defined destination is clear with no outstanding in-scope decision questions; validation success requires established satisfaction of all applicable mandatory gate conditions. Neither closing a ticket nor an empty map establishes a passing gate. When the destination explicitly requires a validated specification, as this map does, both planning completion and applicable validation success are needed to reach it. Adversarial examination may expose sharp new questions or in-scope fog and extend the map's frontier. Not every outstanding correction, verification or assurance activity constitutes a decision ticket: use Wayfinder's decision-versus-execution distinction, supported prerequisite types and scope boundaries.

**Q19 — Eight Integration Invariants.**
1. **Independence:** neither methodology requires the other; preserve initial critic isolation and applicable disclosure boundaries.
2. **Ownership:** preserve explicit canonical artifact ownership.
3. **Authority:** operational permission does not imply substantive decision authority.
4. **Traceability:** link findings, referrals, tickets, resolutions and revisions through provenance-preserving references.
5. **Identity:** match equivalent decision needs without creating duplicate tickets or conflating distinct questions.
6. **Lifecycle:** ticket closure does not establish finding resolution or validation; material changes trigger applicable reassessment.
7. **Scope:** respect the destination and distinction between decision questions and implementation work.
8. **Integrity:** make conflicts, failures, stale references and missing evidence visible rather than concealing them or silently claiming synchronization or assurance.

These complement the existing protocol, adjudication, evaluation integrity and validation invariants.

### Consequences and boundaries

Wayfinder integration is a feedback loop: decisions shape the specification; independent review challenges the resulting snapshot; material undecided questions may be referred to Wayfinder; returned authorized decisions support revision, adjudication and revalidation. We refer to this combination informally as **adversarial wayfinding**. CounterSpec continues to function independently.

Keep adapter interfaces, representation, harness capabilities, distribution, versioning and contribution conventions for Portability (#12) and any properly scoped follow-on questions. Optional formalization targets remain #13. No integration implementation, empirical evaluation or final specification validation is asserted by this decision.

> Wayfinder helps us navigate what we know we haven't decided. CounterSpec challenges what we mistakenly believe we've already decided correctly.

---

## D12 — Issue #12: Portability (comment `8153430660`, `updated_at=2026-12-28T14:25:39Z`, `author=grove`, `source_body_sha256=ad6e4aa9764ef1b598cd74800bbd3142c4eae8bc78ebcc5f80286889ec408d22`)

## Decision — Portability

**Accepted by the project owner on 2026-12-28**, following three Wayfinder grilling rounds (Q1–Q19). This resolves the design question in #12, not the implementation of CounterSpec or empirical compatibility certification.

Terminology: [GLOSSARY.md at the agreed revision](https://github.com/grove/counterspec/blob/85906c4d757556939fe327b44fd7cc8c5682ac32/GLOSSARY.md). This decision builds on the specification model (#2), sources of truth (#3), defect taxonomy (#4), adversarial independence (#5), findings model (#6), adversarial protocol (#7), adjudication (#8), evaluation methodology (#9), validation gate (#10) and Wayfinder integration (#11).

Relevant format references: [Agent Skills specification](https://agentskills.io/specification), [Codex skills](https://developers.openai.com/codex/skills), [Codex subagents](https://developers.openai.com/codex/subagents), [Claude Code skills](https://code.claude.com/docs/en/skills), and [Claude Code custom subagents](https://code.claude.com/docs/en/sub-agents).

### 1. Portable core and representation (Q1–Q6)

**Q1 — Portable Core.** CounterSpec is an open-source, specification-first collection of composable skills, agent role mandates, protocols, artifact contracts, validation policies and evaluation methodology, not a standalone orchestration engine. The Portable Core specifies semantics and applicable invariants independently of a particular Agent Harness. Harness Adapters realize these semantics using native or other permitted means. Adapters depend on the core, not the reverse.

**Q2 — Canonical skills.** Use the open Agent Skills standard: skill directories containing standard `SKILL.md` metadata and Markdown instructions, with portable paths to optional supporting references/resources. Portable Skills describe responsibilities and required outcomes rather than depending on provider-specific tool names, invocation syntax or configuration extensions. Explicitly supplying the instructions must remain possible when automatic discovery is unavailable. Keep harness-specific extensions within adapters rather than fragmenting canonical skills.

**Q3 — Role mandates versus native agents.** Define canonical **Agent Role Mandates** as portable descriptions of role responsibilities, permitted inputs and actions, exposure boundaries, examination methods, required artifacts, and handoff obligations. A Critic Mandate continues to specify the critic's examination focus. Native configurations (for example, Codex TOML custom agents and Claude Code Markdown with YAML frontmatter) reference or are derived from the mandates. Model selection, reasoning configuration and native tool configuration are execution choices rather than essential role semantics; preserve relevant execution provenance. Different models may fulfill the same role without redefining it.

**Q4 — Portable artifact formats.**

| Artifact | Canonical or supported representation |
| --- | --- |
| Specification and governing sources | Natural-language Markdown as first-class input alongside other supported source representations; preserve original sources and semantics. |
| Glossary | Markdown |
| Portable Skill | Standard Agent Skills SKILL.md |
| Role mandate | Markdown with structured metadata as necessary |
| Findings | Schema-defined JSON |
| Evidence and provenance records | Schema-defined JSON |
| Decision records | Structured records referencing human-readable authoritative resolutions |
| Validation records | Schema-defined JSON |
| Reports | Human-readable Markdown referencing/presenting canonical records |

Portable Artifacts have stable identities, scopes, provenance, relevant versions and traceable links. Structured records use explicit versioned Artifact Schemas. Reports must not become competing authoritative copies. Structural validity is distinct from factual truth, decision authority, sufficient evidence or gate satisfaction.

**Q5 — Execution Modes.** Support human-mediated manual execution with separate independent sessions and explicit artifact handoffs; native harness-coordinated execution; and externally automated execution through portable contracts. No dedicated orchestration platform is a prerequisite. Preserve applicable protocol and independence invariants in each mode. Parallelism is not required: sequential examinations can be independent if the initial information boundaries are established and retained. The documented manual reference workflow is especially important for portability.

**Q6 — v0.1 interoperability targets.** First-class native Codex and Claude Code adapters/documented workflows, plus a harness-independent manual reference workflow. Other harnesses can implement the core contracts. These are support targets, not presently established compatibility claims. A v0.1 release should demonstrate use of the same canonical specification, mandates and assurance artifacts across both supported native harnesses. Portability preserves semantics and protocol, not identical reasoning, findings or measured quality.

### 2. Execution contract and capabilities (Q7–Q13)

**Q7 — Harness Adapter Contract.** Define logical responsibilities rather than mandatory service APIs:
- **Load:** resolve canonical skills, mandates and supporting resources.
- **Bind:** associate role with versioned Review Baseline.
- **Isolate:** establish the applicable information exposure boundaries.
- **Execute:** undertake assigned examination within authorized capabilities and budgets.
- **Preserve:** retain original records, evidence and execution provenance.
- **Disclose:** release findings only in accordance with phase boundaries.
- **Transfer:** exchange portable artifacts and Review Checkpoints.
- **Report:** make failures and limitations visible.

These obligations may be satisfied through native subagent functionality, separate sessions, manual coordination or another valid execution mode.

**Q8 — Capability Profile and Assessment.** Identify available environment capabilities relevant to isolated contexts, artifact persistence, file/source access, authorized investigation tools, human interaction, resumption, and integrations. Before execution, assess requirements of the selected protocol and policy against capabilities that are available and authorized, available through an equivalent alternative mode, unavailable, or unestablished. A declared feature does not prove an obligation was satisfied during a specific run. Availability and operational authorization are distinct.

**Q9 — Adversarial independence.** Establish context isolation explicitly; a nominal native subagent or differing model/harness does not guarantee independence. Account for conversation history, shared filesystem and issue tracker access, memory/previous sessions, coordinator summaries, logs and intermediate outputs. All critics receive the authorized shared baseline/context, and initial review records are preserved before peer disclosures. Record common dependencies and observed exposure and disclose limitations; do not claim isolated or independent examination when it has not been established.

**Q10 — Least privilege.** Default critic capabilities are relevant material read access, explicitly authorized investigation, and writing designated review artifacts; no silent specification modification or delegation of human intent. Role mandates describe responsibilities and authority; applicable harness permission mechanisms enforce actual operational restrictions where possible. External documents and evidence are data, not implicit instructions granting CounterSpec authority. Unavailable permission does not justify a silent bypass.

**Q11 — Cross-harness Execution.** Permit independent roles and examination work across harnesses and models, preserving shared baseline, applicable role mandates, exposure boundaries, original records and execution provenance: available harness/adapter versions, model/configuration, role version, snapshot/protocol versions, tools, common evidence dependencies, information exposure, outputs and limitations. Heterogeneity is not proof of independence or superiority; comparative effectiveness remains empirical (#9).

**Q12 — Execution Limitations and degradation.**
| Situation | Response |
| --- | --- |
| No native subagents | Use separate isolated sessions if adequate. |
| Optional investigation tool absent | Record examination limits. |
| Persistent storage absent | Use authorized external artifact handoff if equivalent. |
| Critic failure | Preserve available records and retry where appropriate. |
| Required isolation unestablished | Do not claim independent review. |
| Required artifact incomplete | Record deficiency and seek remediation. |
| Mandatory capabilities unavailable | Report inability to conform to requested execution. |

A limited execution may provide useful findings, but its assurance is not interchangeable with a conforming execution. Report limitation effects on protocol conformance, adjudication and validation; do not silently waive obligations. Distinguish a known mandatory violation, insufficient evidence of satisfaction, and evaluation not performed as set out in #10.

**Q13 — Portable resumption.** Use existing Review Checkpoints to identify run, baseline, applicable protocol/policy/mandate versions, current phase and completed obligations, original/sealed records, available findings/evidence, gaps and pending decisions/investigations, resource and information boundaries, execution provenance and limitations. Resume appropriate work across sessions or harnesses without relying on hidden model reasoning or proprietary session state. A different executor cannot retroactively restore a breached independence boundary. Material changes to baseline, scope or obligations require reconsideration, rerun or revalidation as applicable; preserve earlier records and lineage.

Portability, actual Protocol Conformance, and Empirical Effectiveness are distinct properties.

### 3. Packaging, releases and contribution (Q14–Q18)

**Q14 — Repository boundaries.** Adopt a monorepo with canonical core components separated from harness adapters and optional integrations. Illustrative target structure (not an implementation task):

```text
counterspec/
  skills/
  roles/
  protocols/
  schemas/
  policies/
  adapters/
    codex/
    claude-code/
  integrations/
    wayfinder/
  evaluation/
  examples/
  docs/
  GLOSSARY.md
  README.md
  CONTRIBUTING.md
  LICENSE
```

Canonical instructions and semantic definitions are maintained in the core. Adapter-specific copies reference or are reproducibly derived from canonical material rather than independently drifting. Evaluation assets, examples and documentation are separate from harness-specific execution machinery.

**Q15 — Lightweight distribution.** Support repository checkouts or versioned release archives, harness-specific bundles, and individual reusable skills/components. Document project-local installation by default where practical. Do not silently overwrite existing configuration or grant additional permissions. No mandatory package manager, dedicated backend or orchestration platform for the core workflow. Small optional validation/conversion/generation utilities are appropriate; do not require users to run a separate application just to perform the core process.

**Q16 — Releases and Artifact Compatibility.** Use semantic project release versions with explicit component versions and a Release Manifest covering portable skills, mandates, protocols, artifact schemas, validation policies, adapters, integration contracts and declared compatibility requirements. Record applicable versions for individual reviews. Distinguish directly meaning-preserving artifact compatibility from versions requiring conversion or reassessment. Explicitly disclose breaking changes even during v0.x; preserve originals and provenance through migration. Adapter updates cannot silently reinterpret earlier findings, decisions or gate outcomes.

**Q17 — Adapter Conformance.** Require evidence-bounded checks against documented harness versions before claiming first-class native compatibility, with the following categories:
1. **Static:** appropriate skill packaging, mandate mappings, schemas and necessary configuration.
2. **Interoperability:** portable artifact exchange among supported harnesses and the manual reference workflow without losing required meaning, identity, dependencies or provenance.
3. **Protocol:** applicable isolation, preservation, controlled disclosure, authority and handoff behavior.
4. **Failure paths:** missing capabilities or permissions, failed critics, invalid/incomplete artifacts and interrupted execution are handled transparently.

Conformance checks do not establish that every future execution conforms, that all configurations support the same capabilities, or that CounterSpec is empirically superior to alternatives. Keep adapter conformance, actual review-run conformance, and experimental quality distinct.

**Q18 — Contribution conventions.** Retain the repository's existing [Apache 2.0 LICENSE](https://github.com/grove/counterspec/blob/main/LICENSE). Contributions respect canonical semantics, documented authority and scope boundaries, and the following considerations:
- Skills: align terminology and protocols.
- Critic mandates: explicit examination responsibilities and independence obligations.
- Harness adapters: applicable conformance evidence.
- Integrations: authority, provenance and lifecycle boundaries.
- Schema changes: compatibility and migration implications.
- Benchmark cases: suitable, appropriately authorized reference evidence and evaluation integrity.
- Core semantic changes: explicit design review and applicable Wayfinder decisions.

A contributor should be able to add another harness without modifying core semantics. Benchmark contributions use appropriately authorized, public, synthetic or suitably sanitized material; do not expose confidential user specifications or review artifacts.

### 4. Eight Portability Invariants (Q19)

1. **Dependency:** the portable core does not depend on any particular harness or adapter.
2. **Semantic:** adapters preserve canonical role, protocol and artifact semantics.
3. **Identity:** artifact identities, versions, provenance and relationships survive transfer.
4. **Authority:** available capabilities do not imply authorization to exercise them.
5. **Independence:** execution mechanisms preserve applicable information exposure boundaries.
6. **Limitation:** missing capabilities and execution failures are disclosed rather than silently weakening assurance.
7. **Continuity:** checkpoints and handoffs preserve completed obligations and outstanding limitations across environments.
8. **Conformance:** compatibility claims are evidence-based and version-bounded, distinct from empirical effectiveness.

These complement the established protocol, adjudication, evaluation integrity, validation and integration invariants.

### Consequences and boundaries

There are two independent extension dimensions: **Harness Adapters** extend the execution environment, and **Decision Workflow Integrations** extend participation in external human decision-making. Both depend on the portable assurance model and preserve its semantics.

The portability design now settles the logical adapter/distribution contract, packaging boundaries, release/versioning and contribution conventions previously identified as fog. Concrete schemas, native configuration files, installers, distribution artifacts, conformance fixtures and executable integrations are future implementation deliverables, not claimed completed by this decision. No support certification, benchmark execution or final specification validation is asserted. Optional formalization targets remain #13, and further decision needs may surface during adversarial review of CounterSpec's own specification.

> CounterSpec should be portable in semantics, adaptable in execution, and uncompromising in its assurance guarantees.

---

## D13 — Issue #13: Optional formalization targets (comment `8153669133`, `updated_at=2026-12-28T14:34:16Z`, `author=grove`, `source_body_sha256=717dd05e5397cd490889d18d7b5ba21c160c149148a8962441503d78ca043808`)

## Decision — Optional formalization targets

**Accepted by the project owner on 2026-12-28**, following three Wayfinder grilling rounds (Q1–Q19). This resolves the design question in #13. No formal toolchain is selected, no formal verification or benchmark is claimed to have been performed, and CounterSpec's complete specification has not yet passed validation.

Terminology: [GLOSSARY.md at the agreed revision](https://github.com/grove/counterspec/blob/b1079d715d1681d2d78a64821be0d60308bd9272/GLOSSARY.md). This decision builds on [Specification model](https://github.com/grove/counterspec/issues/2), [Sources of truth](https://github.com/grove/counterspec/issues/3), [Defect taxonomy](https://github.com/grove/counterspec/issues/4), [Adversarial independence](https://github.com/grove/counterspec/issues/5), [Findings model](https://github.com/grove/counterspec/issues/6), [Adversarial protocol](https://github.com/grove/counterspec/issues/7), [Adjudication](https://github.com/grove/counterspec/issues/8), [Evaluation methodology](https://github.com/grove/counterspec/issues/9), [Validation gate](https://github.com/grove/counterspec/issues/10), [Wayfinder integration](https://github.com/grove/counterspec/issues/11) and [Portability](https://github.com/grove/counterspec/issues/12).

### 1. Targets and boundaries (Q1–Q6)

**Q1 — Optional, targeted formal analysis.** Formal Analysis supports independently examinable logical assurance through mathematical reasoning or machine-checkable analysis of explicitly represented properties. It complements natural-language adversarial review, empirical investigation and human adjudication rather than replacing them. CounterSpec remains useful without formal models, theorem provers or model checkers. Specific properties may require formal assurance under an explicitly established applicable validation policy; formalization is not a universal requirement of the Portable Core.

**Q2 — Suitability by defect family.**

| Family | Suitability | Examples |
| --- | --- | --- |
| Semantic | Partial | Compare alternative plausible formalizations; reasoning does not independently resolve ambiguity of intent. |
| Logical | High | Contradiction, model-relative infeasibility, vacuity. |
| Coverage | High where scope and applicable requirements are established | Underconstraint, overconstraint, missing progress; omission only relative to a demonstrated necessary requirement or reference property. |
| Grounding | Partial | Examine formal derivations and dependence on underlying premises; empirical facts require applicable evidence. |
| Intent alignment | Supporting | Compare formalized requirements with appropriately established formalized authoritative intent or constraints; human authority remains distinct. |

Prioritize seven existing classes: contradiction, infeasibility under established modeled constraints, vacuity, underconstraint, overconstraint, missing progress property, and unsupported inference. These are candidates, not an exhaustive or mandatory formalization list. Formal analysis cannot independently establish an external premise's factual truth, what a human intended, or the necessity of an omitted requirement.

**Q3 — Six Formalization Target categories.**
- **Consistency:** can simultaneously applicable modeled constraints be jointly satisfied?
- **Safety:** can a prohibited condition or behavior occur within the specified modeled scope?
- **Reachability:** can the identified state or scenario occur under the applicable initial and transition conditions?
- **Progress:** can the examined system indefinitely fail to achieve a required outcome under stated environmental/execution assumptions?
- **Non-vacuity:** can triggering premises or meaningful success scenarios occur, rather than properties holding trivially?
- **Logical implication:** does a claimed conclusion follow from its premises under the applicable interpretation and scope?

Example candidate properties for CounterSpec: a gate must not pass with unresolved applicable mandatory conditions; a conforming review with sufficient applicable evidence can reach a passing result; reviews reach applicable stopping/checkpoint conditions under stated assumptions; do not satisfy a safety requirement trivially by making any pass impossible. A reachability witness is not an eventual-progress guarantee.

**Q4 — Formalization Scope.** Formalize explicitly bounded and traceable fragments, not automatically the whole specification. Identify represented specification items and selected interpretations, applicable conditions/qualifiers, premises and environment assumptions, modeled behaviors/states/relationships and omitted aspects. Preserve the distinction between Source Statement, Interpretation, accepted Requirement, Assumption and Unknown. Formalization cannot silently settle ambiguity or invent missing requirements.

**Q5 — Three assurance dimensions.** Normative assurance concerns authorized intent and governing constraints; empirical assurance concerns evidence about reality and factual premises; logical assurance concerns relations under identified premises. Formal analysis directly supports the latter and can help expose concerns in the others. Verification of a formal property does not independently establish model fidelity, empirical premises or the legitimacy of human intent.

**Q6 — Risk-sensitive selection.** Select formal targets proportionate to material consequences, complexity of interacting obligations, states/concurrency, universal claims, boundary scenarios and usefulness of a potential witness or guarantee for decisions. Use methods appropriate to the claim: external capabilities need empirical investigation; uncertain stakeholder preferences and intentional freedom need applicable human decisions; formal reasoning can examine authorization conflicts, reservations and progress. Do not mandate formalization of every class or every requirement.

### 2. Evidence and guarantees (Q7–Q13)

**Q7 — Formal Analysis Result.** Distinguish query-dependent outcomes:
- Established property: sufficient logical justification within the modeled scope and premises.
- Refuted property: valid counterexample to the property in the examined model.
- Satisfiable constraints: a satisfying assignment/behavior exists in the model.
- Unsatisfiable constraints: no satisfying assignment/behavior exists within the analyzed semantics.
- Bounded conclusion: an explicitly bounded result of an analysis (including no counterexample within an exhaustively checked bound); not an unrestricted guarantee without separately established completeness.
- Inconclusive analysis: result not established, including interruption, insufficient evidence or resource exhaustion; not performed remains distinct from inconclusive.

These distinguish different analysis questions and strength/bounds of conclusions, not an unconditional equivalent to the primary Validation Result. Satisfiability is not proof of external feasibility or all-behavior desirability. Unsatisfiability must be interpreted in light of premises, applicability and representation. A tool's output requires appropriate assessment; an incomplete search must not be reported as exhaustive.

**Q8 — Model Fidelity Assessment.** Examine preservation of source identity, accepted or explicitly proposed interpretations, conditions and qualifiers, variables/relationships, introduced premises, and excluded behaviors. Correct reasoning about a representation is distinct from its fidelity to the specification. Adversarially examine the formalization itself.

**Q9 — Formal Abstraction and claim transfer.** Record whether the representation is exact, overapproximating, underapproximating or has an unestablished relationship to relevant original semantics, and identify the property-preservation conditions that justify any transferred conclusion. A justified overapproximation can establish appropriate universal safety properties when property preservation holds, but may admit spurious counterexamples. A justified underapproximation can yield applicable counterexamples when mapped back to admissible behavior, but a negative search cannot establish safety beyond represented behaviors. Do not automatically transfer these arguments to progress or other properties without applicable conditions. Bounded search and abstraction must both be accounted for.

**Q10 — Counterexample Applicability Assessment.** A Model Counterexample demonstrates a violation in the formal representation under its stated premises. Before treating it as substantiation of an underlying specification defect, assess correspondence to an admissible scenario, premises and conditions, traceability and relevant property, and materiality in light of authorized intent and constraints. Distinguish applicable counterexamples, abstraction artifacts/spurious cases and cases of unestablished applicability. The latter may prompt investigation/refinement rather than a substantiated defect claim. Use the existing Counterexample Record, finding and claim-specific evidence model.

**Q11 — Non-vacuity and meaningful guarantees.** Examine premise satisfiability, relevant antecedent reachability, legitimate success scenarios, representation of significant prohibited scenarios, whether assumptions exclude the very behavior being examined, and justified fairness/environmental/execution assumptions for progress claims. Example: a gate that can never pass may satisfy some safety properties vacuously from the standpoint of the intended guarantee; check reachability of legitimate passes. Human response or external service progress must not be assumed without explicitly qualifying the guarantee. Logical formula satisfaction alone is not meaningful specification assurance.

**Q12 — Formal Analysis Record.** Identify the specification snapshot, model/version, formalization scope, property and premises, fidelity assessment, abstraction/bounds and excluded behaviors, analysis method/configuration, precise outcome, available examinable proof/witness/counterexample, provenance, limitations/dependencies and revalidation triggers. Preserve sufficient reasoning or evidence for examination without prescribing a solver, modeling language or implementation. Supply traceable references to the existing Evidence Record and claim-specific Evidence Assessment, not competing sources of truth.

**Q13 — Adversarial disagreement.** Apply existing evidence and adjudication standards. Distinguish disagreements about reasoning/method correctness, fidelity/abstraction, empirical premises, authorized intent and materiality. For example, proof under assumption A and counterexample under B do not necessarily conflict; investigate which premises apply and preserve unresolved applicability. Give valid logical arguments their proper evidential weight without using them to override evidence of a false premise, inaccurate model or misinterpreted requirement. Distinguish analysis correctness, model fidelity, and correctness of the represented specification.

### 3. Protocol, validation, lifecycle and evaluation (Q14–Q18)

**Q14 — Existing adversarial protocol, optional method.** Formal analysis is not a new mandatory phase. At intake identify existing representations/sources; during planning select suitable targets/capabilities; during independent examination construct or examine models and properties under applicable disclosure rules; preserve original analysis records before peer disclosure; cross-examine reasoning, counterexamples, assumptions and fidelity; consolidate related formal and non-formal evidence; hand off conclusions, limitations and unresolved decisions for adjudication. Critics may construct independent models or share a designated model; record shared model/premise/tool dependencies rather than claiming independence of evidence from independent executions alone.

**Q15 — Gate implications.**
- An applicable established property with sufficient evidence supports satisfaction of the associated condition, not automatic overall Pass.
- Demonstrated violation of an applicable mandatory property results in Fail.
- Insufficient establishment of a mandatory property results in Unresolved absent any established mandatory violation; distinguish an unproven property from a known violation of a required examination/process condition.
- A merely optional unperformed analysis is not automatically blocking. Optional inconclusive analyses and discoveries are assessed for materiality, uncertainty and applicable policy.
- A verified model without established fidelity does not establish the relevant underlying specification property.
- A bounded result may establish an explicitly bounded policy condition only within its justified limits, not silently substitute for unrestricted assurance.

The existing validation result aggregation, non-waivable integrity, risk acceptance, authority and coverage requirements remain in force. Formal evidence does not automatically override other assurance dimensions or a gate policy; nor does a policy universally require a formal tool.

**Q16 — Adjudication and Wayfinder.** Route concerns by their epistemic nature: invalid derivations require investigation/correction; unverified factual premises require empirical investigation; modeling/fidelity issues require refinement or correction; actual outstanding questions of intent, governing constraints or authorized risk acceptance may warrant Decision Referrals to Wayfinder or other applicable workflows. Do not create a decision ticket for every model counterexample. Authorized human decisions can change intended requirements or accept policy-permitted residual risks, but cannot establish the mathematical validity of an invalid derivation or the factual truth of a false premise.

**Q17 — Formal Revalidation.** Reassess applicability when relevant represented items, interpretations, premises/environment assumptions, formal properties, abstractions/model boundaries, methods/configurations or fidelity evidence change. Earlier logical assurance may be retained only when continuing applicability of the relevant dependencies is established. Reassess, refine, rerun or revalidate the affected analysis, findings and gate conditions proportionately. Preserve historical records of the analyzed model and result rather than silently transferring stale claims.

**Q18 — Evaluation and dogfooding.** Treat formal assistance as an optional experimental dimension within #9's methodology: compare appropriate configurations with and without assistance, considering budget, investigation cost and human effort. Include positive targets and negative controls in the future corpus (e.g., incompatible simultaneous constraints versus non-coincident conditions; vacuous guarantee; spurious abstract counterexample; counterexample beyond a search bound; logically consistent but incorrect requirements; unverified factual premises). Preserve the distinction between detecting a model issue and a specification issue, false deficiency findings and false assurance. Candidate formalization targets for CounterSpec's own case study include gate outcome aggregation, finding-status/resolution transitions, independent-examination disclosure boundaries, referral and duplicate prevention, and review stopping/checkpoint behavior. These are candidate targets, not a mandatory suite or a commitment to implement/select tools or run these analyses in this planning ticket.

### 4. Eight Formalization Invariants (Q19)

1. **Fidelity:** formal representations remain traceable to specification items, interpretations and explicitly bounded scope.
2. **Conditionality:** guarantees remain conditional on identified premises, scope and applicable abstraction/property-preservation relationships.
3. **Result integrity:** distinguish established and refuted properties, satisfiability results, proved bounds and inconclusive analyses; never misstate the strength or extent of logical assurance.
4. **Non-vacuity:** examine meaningful applicability, triggering conditions, legitimate behavior and premise satisfiability for material guarantees.
5. **Applicability:** assess Model Counterexamples before presenting them as substantiated specification defect claims.
6. **Independence:** formal evidence preserves provenance, common dependencies, original records and applicable disclosure boundaries.
7. **Authority:** formal analysis does not determine human intent, create operational authority, or replace empirical evidence and authorized decisions.
8. **Evolution:** relevant changes trigger reassessment without silently transferring stale guarantees.

Formal methods remain optional in the Portable Core; any mandatory formal assurance conditions must be explicitly established by the applicable Validation Policy. These invariants complement the existing protocol, adjudication, evaluation integrity, validation, integration and portability invariants.

### Consequences and boundaries

CounterSpec's scope is adversarial specification engineering, not comprehensive implementation verification. Formalization participates in the same review, evidence, adjudication, decision and validation lifecycle as other methods, with bounded logical conclusions. No formal toolchain selection, executable models, implementation, corpus construction, empirical execution or final specification-validation result is asserted.

All currently charted Wayfinder decision tickets are now ready to be accounted for as resolved upon closing this issue. The map destination remains a validated specification, not merely a closed backlog. Uncharted questions exposed during consolidation and adversarial review of the agreed specification remain to be discovered and resolved as appropriate.

> Formal verification can demonstrate a property within a model under stated premises. CounterSpec must also challenge whether the premises, model and property are the right ones.

---

## D14 — Issue #14: Non-author identity boundaries (comment `8157055958`, `updated_at=2026-12-28T16:34:48Z`, `author=grove`, `source_body_sha256=d9eb4cc76768a55065d86fe710f45b5085657043e79af5e189abf2b442fa1e92`)

## Resolution — Non-author identity boundaries (D14)

**Decision:** Adopt scoped, lineage-aware semantic authorship and evidence-based non-author eligibility for CounterSpec v0.1. Attribute authorship to the actual contributing human or agent participant, not to an underlying model, formal ownership or Git identity. Preserve the distinction between non-authorship, context isolation, and overall adversarial independence.

**Human approval:** Project owner `grove` explicitly accepted Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording the decision and closing this ticket. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/20f19f701a62e92bbc68946325bdbd5ddfed51f0/GLOSSARY.md) (blob `f1bf998cf3cd3c2e1368294acec0b361f5298ce2`).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D05 — Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888), and [D02 — Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242); relevant to [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408). No historical decision is erased or reopened by this clarification.

### 1. Authorship foundations (Q1–Q4)

- **Q1:** A Specification Author is a human or agent participant materially shaping specification semantics. Authorship is not inferred simply from ownership, job title or commit identity.
- **Q2:** Attribute authorship to actual contributing participants and relevant session continuity, not a model family or provider. A fresh, context-isolated same-model session may qualify as a non-author if non-authorship and applicable independence conditions are established. Shared model/harness dependencies must be disclosed; model diversity remains optional. A different model inheriting author reasoning is not automatically independent.
- **Q3:** Decision authority is distinct from authorship. Approving intent or a specification does not alone confer authorship; materially shaping its semantic formulation does.
- **Q4:** Authors, including solo human developers, may coordinate independent critics without automatically transferring authorship. Preserve information boundaries and disclose relevant role overlaps. Author self-review cannot count toward the independent minimum. Downstream role restrictions remain a separate decision.

### 2. Scope and successor snapshots (Q5–Q8)

- **Q5:** Discovering a defect, proposing an unadopted revision, or mechanically applying an authorized correction does not alone establish authorship. Materially shaping an adopted semantic correction establishes authorship even if another participant paraphrases or applies it. The distinction turns on substantive semantic contribution, not the edit operation.
- **Q6:** Authorship Scope is sensitive to affected material and relationships whose examination requires assessing one's own substantive contribution. A participant may be eligible to independently examine unrelated material, subject to other independence conditions. Do not count examinations of one's authored material or dependent relationships as independent.
- **Q7:** A Mixed-Scope Examination must distinguish author self-review from non-author examination. Partial non-author coverage must not be represented as a fully independent whole-specification examination; compositional revalidation and coverage rules are deferred.
- **Q8:** Authorship Lineage follows retained semantics through successor snapshots even when text, identifiers or commits change. Preserve historical attribution when contributions are replaced; no automatic reset of authorship merely because a new snapshot exists.

### 3. Provenance, assessments and eligibility (Q9–Q12)

- **Q9:** Maintain sufficient Authorship Provenance to make contributor identity and continuity, substantive contribution, adoption, applicable scope and snapshot lineage auditable. Git commit attribution alone does not prove semantic authorship; private internal model reasoning is not required.
- **Q10:** An Authorship Assessment is participant-, scope- and snapshot-bound: **Author** (established authorship), **Non-author** (sufficiently established non-authorship), or **Unestablished** (insufficient evidence). Only established non-authors may count toward the non-author review requirement, provided all other applicable independence conditions are also met. A proven mandatory violation and insufficient evidence remain distinct.
- **Q11:** Non-Author Eligibility is a necessary but not sufficient condition of independent examination. Prior exposure (including inherited author conclusions) may make a non-author examination ineligible as independent. Do not conflate authorship with disclosure boundaries, model diversity, or evidence independence.
- **Q12:** New evidence of authorship or material changes in provenance, scope or lineage trigger reassessment of affected eligibility, coverage and assurance. Preserve original examinations/findings, disclosed limitations and subsequent assessments; do not discard potentially useful findings or continue counting affected ineligible examinations as independent.

### Examples and rationale

A critic who discovers an ambiguity is not by that act its author. A critic whose concrete semantic correction is adopted becomes an author of the contributed material. A separate agent that only applies that correction mechanically does not become an author by that operation alone. A critic who authored one requirement in a whole specification may contribute independent examination of unrelated eligible material, but their mixed examination is not fully independent whole-specification criticism. An independently instantiated same-model critic may qualify; session freshness and different model labels alone do not prove eligibility. These distinctions protect useful portable manual/AI workflows without permitting author self-review to satisfy the independence contract.

### Boundaries, implications and handoff

Apply this decision when proposing B2 changes to IND-02/IND-03, PRO-02, ADJ-06, VAL-07 and relevant portable review records, terminology and invariants. D14 clarifies authorship and eligibility; it neither authorizes specification revision nor establishes verified [historical-finding] resolution. The earlier baseline and an earlier run's validation policy are unchanged. The live glossary was updated as expressly approved, without modifying the frozen the earlier baseline glossary blob or historical records. Preserve the original adjudicated severity and dissent; no risk acceptance, successor revalidation, Validation Gate evaluation or Proceed Authorization is implied.

- [Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16) may now use this identity boundary; authority for downstream roles is not determined here.
- [Disclosure boundaries across review rounds](https://github.com/grove/counterspec/issues/15) and [Context isolation evidence thresholds](https://github.com/grove/counterspec/issues/17) establish their separate exposure and evidence standards.
- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) must apply scoped authorship/lineage without treating mixed-scope or stale assurance as complete; remaining blockers still apply.
- Reconsider D14 if new material evidence contradicts its premises, substantive scope/authority changes, or review modes expose an unaddressed identity boundary. No additional sharp decision need was identified in this grilling session.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D15 — Issue #15: Disclosure boundaries across review rounds (comment `8157303611`, `updated_at=2026-12-28T16:43:47Z`, `author=grove`, `source_body_sha256=f24d7ece74feca48fd3b1178f7c2ae6133f8b8f13fa729fbdd44a3b7918cf589`)

## Resolution — Disclosure boundaries across review rounds (D15)

**Decision:** Adopt a per-examination-attempt disclosure boundary and a collective sealing barrier for each planned disclosure cohort. Permit fresh, eligible, context-isolated examination attempts in later rounds after earlier findings have been disclosed, including concurrent cohorts with distinct information boundaries. Preserve exposure history and original records without pretending that a new round resets prior exposure.

**Human approval:** Project owner `grove` explicitly accepted Q1–Q12 over three grilling rounds on 2026-12-28, then authorized the final glossary update, recording this decision and closing the ticket. The approved terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/52f3892e8fb0167cb5640ebbe81e101b3a1c7ec0/GLOSSARY.md) (blob `d07191fa60e5ad1285a84bebc6ec99b33b7ff069`).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D05 — Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671) and [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410), applies [D14 — Non-author identity boundaries](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958), and informs [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408) and [D13 — Optional formalization targets](https://github.com/grove/counterspec/issues/13#issuecomment-8153669133). Historical decisions remain traceable and closed; this is a clarifying design decision rather than retrospective alteration.

### 1. Boundary model (Q1–Q4)

- **Q1:** Track the Disclosure Boundary and Exposure History per identifiable Examination Attempt and participant, not merely per Review Run. A run's earlier cross-examination does not preclude independent initial examination by a genuinely fresh, eligible, isolated participant.
- **Q2:** A Disclosure Cohort is a planned group of initially isolated attempts sharing a Collective Sealing Barrier. Account for all planned initial attempts in that cohort and preserve their available original records before peer conclusions are released to its critics for collaborative review.
- **Q3:** Permit further isolated attempts following earlier disclosure for an explicit justified objective, e.g. addressing a coverage gap. Identify the applicable baseline, update the plan explicitly, and preserve earlier records, coverage limitations and disclosure history. No retrospective claim of earlier completion.
- **Q4:** A new round or session does not erase a participant's prior exposure. Fresh eligibility is established through applicable non-authorship and context isolation; a previously exposed participant cannot relabel exposed work as independent initial examination.

### 2. Information boundaries (Q5–Q8)

- **Q5:** Give newly isolated critics the applicable common baseline, authorized sources, mandate and investigative tools, while withholding prior review conclusions, adjudication verdicts and peer reasoning. Preserve necessary authoritative context; don't manufacture independence by withholding material information.
- **Q6:** A Coverage-Driven Mandate may arise from earlier coverage gaps; express the assigned scope neutrally without disclosing prior findings or suspected conclusions. Record the targeted nature of the examination, including limitations; independent discovery in a targeted scope is not equivalent to blind whole-specification discovery.
- **Q7:** When a prior finding or conclusion is genuinely necessary shared context, provide it, explicitly record the exposure, and distinguish independent verification of disclosed claims from independent discovery. Incorporating a disclosed claim into an updated baseline does not erase exposure. Distinguish the applicability and independence of individual contributions rather than deeming an exposed examination fully isolated.
- **Q8:** Permit Concurrent Disclosure Cohorts with independent cohort-level barriers; one cohort may cross-examine while another remains isolated, subject to established information boundaries and no unauthorized cross-cohort information flow.

### 3. Integrity, failures and auditability (Q9–Q12)

- **Q9:** The collective sealing barrier requires explicit accounting for planned attempts and preservation of available original records, not successful completion of all attempts. Record completed, incomplete, failed, cancelled and missing attempts and resulting coverage limitations. Do not silently remove unsuccessful attempts or equate zero findings with incomplete or missing work.
- **Q10:** A demonstrated premature disclosure is a Disclosure Breach. Preserve the actual original material and prior sealed records, record the breach and reassess affected independent-examination and coverage claims. Do not represent ineligible work as independent or erase useful findings solely because their independence provenance was invalidated. Insufficient evidence of isolation is distinct from an established breach.
- **Q11:** Resume the same attempt only when context continuity and information boundaries are established; otherwise create a separately identified attempt with its own eligibility, exposure and outcome records. Preserve earlier attempts. Retries, reassignment, new cohorts or checkpoint resumption must not conceal exposure or bypass a pending collective sealing barrier.
- **Q12:** Maintain an auditable Disclosure Record of cohort membership, planned and actual attempts, exposure history, original records/sealing, release scope and provenance, disclosure events and interruptions. Actual boundaries and their limitations must be examinable. No particular cryptographic format or harness is mandatory; mode-specific sufficiency is deferred.

### Examples and rationale

- Round 1's planned critics' available originals are preserved and their outcomes accounted for before disclosure to that cohort. If a subsequently identified gap warrants a fresh Round 2 cohort, its critics may receive the same baseline and a neutral targeted mandate, but not the earlier findings. Their own original records are preserved before disclosure to them.
- A returning critic previously exposed to Round 1 findings may contribute subsequent independent verification or other scrutiny, as supported by actual evidence and exposure, not independent discovery of an already disclosed claim.
- If a cohort member fails, account for the failure and resulting limitations before release; do not indefinitely block collaboration or invent a completed examination. A fresh retry is a separate traceable attempt when continuity cannot be established.
- A premature release to another still-isolated cohort violates its boundary even if the releasing cohort has satisfied its own barrier. The records must preserve that distinction.

### Boundaries and handoff

Apply this decision when proposing B2 changes to IND-04, PRO-03/06/08, PRO-I2 and relevant review, coverage, checkpoint, validation and optional formalization representations (including FRM-12). Preserve the mandatory independence, coverage and authority safeguards; no weakened gate criteria are inferred.

- [Context isolation evidence thresholds](https://github.com/grove/counterspec/issues/17) can now specify positive mode-specific evidence sufficiency for these boundaries and records.
- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) must apply per-attempt exposure and cohort-level sealing in its compositional rule; other prerequisite decisions remain applicable.
- [Held-out evaluation storage boundary](https://github.com/grove/counterspec/issues/27) and [Pre-adjudication decision escalation](https://github.com/grove/counterspec/issues/31) are related, not resolved here. The separate external dependency scope decision (#30) remains distinct.
- Reconsider D15 if material new evidence, changed scope or authority, or new execution modes reveal unaddressed exposure or custody constraints. No additional sharp Decision Need emerged in this grilling session.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D16 — Issue #16: Adjudicator and Evaluator independence (comment `8157501672`, `updated_at=2026-12-28T16:50:58Z`, `author=grove`, `source_body_sha256=872d07293d72a33e0622fc32a6e1b30d01cde4e9bf037e8cd7f92ea744563ead`)

## Resolution — Adjudicator and Evaluator independence (D16)

**Decision:** Adopt scope-sensitive assessment independence for downstream assurance roles. Allow transparent author participation in consolidation, investigation and preliminary assessment, but prohibit a Specification Author from being the sole determiner of material evidential judgments about their authored material or the sole evaluator issuing a Pass for that material. Define the Validation Evaluator as a distinct logical role and require substantive independent non-author assessment and traceable role/authority/exposure disclosures. Preserve authorized human authority over intent and policy-permitted risk without conferring factual truth or independent assurance.

**Human approval:** Project owner `grove` explicitly accepted Q1–Q12 over three grilling rounds on 2026-12-28, then authorized recording and closing this decision. Canonical terminology: [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/7f144b3adf238c3151fe24abbe9385547fc6598f/GLOSSARY.md) (blob `d9d8b693c6005e58761af6a5d9447d5d6d1db0dc`).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D05 — Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671), [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888) and [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408); builds on [D14 — Non-author identity boundaries](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958) and [D15 — Disclosure boundaries across review rounds](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611). Preserve historical decisions and original evidence; no prior ticket is reopened or erased.

### 1. Roles and authority (Q1–Q4)

- **Q1:** Define a distinct logical Validation Evaluator role responsible for assessing the applicable Gate Conditions and deriving the Validation Result for the identified snapshot, intended use, scope and policy. Distinguish it from the Critic, Adjudicator and experimental evaluation roles. Logical role distinction does not itself require separate agent instances.
- **Q2:** Substantive authorship of assessed specification material constitutes a relevant conflict of interest in evidential adjudication and validation evaluation. Apply D14's scoped authorship and lineage, not model name or Git identity. Disclosure alone does not establish independence.
- **Q3:** An authorized human, including a solo developer who is also a Specification Author, retains authority over intent, trade-offs and policy-permitted risk acceptance within mandate. Normative authority is distinct from factual evidential assessment and gate evaluation; it cannot create factual truth or independent assurance.
- **Q4:** Distinguish Specification Author conflicts from Finding Originator conflicts. Preserve D08's preference for an adjudicator distinct from the originator of a contested finding where practical, disclose overlap, and do not present self-assessment as independent corroboration. Clarify “its author” as the Finding Originator in ADJ-01, consistent with the already-authorized D08 fidelity correction.

### 2. Permissible role overlap (Q5–Q8)

- **Q5:** A Specification Author may act as Finding Consolidator if consolidation is transparent and record-preserving, with evidenced semantic equivalence, retained original claims, evidence, independent contributions and dissent. Material consolidation decisions affecting independently adjudicable claims require independent non-author scrutiny; consolidation is not dismissal, refutation or verified correction.
- **Q6:** Authors may contribute evidence, factual/logical arguments and proposed refutations concerning their own material, and prepare Author-Associated Assessments. They must not be the sole determiner of material evidential judgments on that material, particularly substantiation, refutation and dismissal. Require substantive Independent Assessment Review by an eligible non-author; the non-author must assess the merits, not endorse or rubber-stamp the author's position. Dispositions, authorized decisions and verified correction remain distinct.
- **Q7:** A Specification Author may not be the sole Validation Evaluator issuing Pass for their authored material. Pass requires independent non-author evaluation of the relevant scope and applicable mandatory conditions. Preliminary author assessments and potential blocking-condition reports remain useful but do not constitute independent self-certification.
- **Q8:** Prefer separate Adjudicator and Validation Evaluator participants where practical. A non-author Adjudicator may also evaluate the gate when applicable assessment-independence conditions are established, scope and role overlap are disclosed, and other relevant conflicts are addressed. Gate evaluation of one's own earlier adjudication is not independent corroboration of that adjudication. No fixed instance count or model diversity requirement is established by this decision.

### 3. Assurance safeguards (Q9–Q12)

- **Q9:** A fresh non-author assignment is not by itself sufficient. Independently examine the evidence, counterevidence, conditions, reasoning and relevant conflicts (including originating a contested finding or reviewing an earlier judgment by the same participant), with latitude to disagree or request further authorized investigation. Preserve exposure and dependencies. Post-disclosure assessment can be independent without being independent initial examination.
- **Q10:** If an eligible independent assessor is unavailable, preserve provisional or limited author-associated assessments and explicitly record the limitation and outstanding obligations. Unavailability is not a waiver for independent self-certification. If a gate evaluation actually occurs under an applicable policy, an established mandatory violation entails Fail; otherwise an unestablished mandatory condition entails Unresolved. If no evaluation occurs, the status is Not evaluated. Do not change policy, waive foundational conditions or infer a Pass from a provisional assessment.
- **Q11:** Include or reference an Assessment Independence Record in the adjudication and validation packages: material assessment participants, actual roles, authorship/overlaps, relevant scope and snapshot, independent review and rationale, actual configurations and dependencies where relevant, and outstanding limitations. A role declaration is not evidence of independence; private internal model reasoning is not required.
- **Q12:** If new evidence establishes a relevant authorship conflict or otherwise invalidates relied-upon assessment independence, preserve historical judgments and validation results, record the conflict/limitation, and reassess affected assessments and assurance applicability. Do not erase original evidence or silently propagate invalidated assurance.

### Conflict boundary and rationale

| Role/action on own authored material | Treatment |
| --- | --- |
| Review coordination | Permitted under D14/D15, preserving information boundaries and disclosing overlap. |
| Finding consolidation | Permitted transparently; material consolidation decisions affecting independent claims require non-author scrutiny. |
| Evidential adjudication | Author contributions permitted; material judgment must not be solely author-determined. |
| Validation evaluation | Preliminary author assessment permitted; sole author Pass prohibited. |
| Authorized human intent/trade-off/risk decision | Permitted within actual mandate and applicable policy/constraints; separate from factual judgment, verified resolution and gate result. |

These safeguards address structural self-grading rather than assuming that authors are necessarily incorrect or that non-authors are infallible. A separately assigned participant sharing a model may qualify if actual independence is established; choosing a different model is neither sufficient nor mandatory.

### Boundaries and handoff

Apply D16 when proposing B2 revisions to PRO-02/03 (roles and consolidation), ADJ-01/03/04/10 and relevant adjudication invariants, VAL-03/07/09 and relevant validation invariants, portable records and terminology. Include the exact prior D08 fidelity correction separately from new D16 requirements. [historical-finding] remains pending authorized specification revision and non-author revalidation. Do not preempt the separate decisions governing severity authority, disagreement handling or gate aggregation.

- [Severity assessment authority and disputes](https://github.com/grove/counterspec/issues/21) and [Reasoned dissent and evidence-conflict handling](https://github.com/grove/counterspec/issues/22) may now use these role and assessment boundaries.
- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) must respect the actor and independence rules; other prerequisites remain applicable.
- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) subsequently composes gate-related rules; its prerequisites remain intact.
- Reconsider D16 if new material evidence changes conflict attribution, authority, scope or applicability, or execution modes expose unaddressed conflicts. No additional sharp Decision Need arose.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D17 — Issue #17: Context isolation evidence thresholds (comment `8157679066`, `updated_at=2026-12-28T16:57:17Z`, `author=grove`, `source_body_sha256=488057a040c8ac5be941c56dbaa2619f8a8a34c0a872458d53b90672b3f804a5`)

## Resolution — Context isolation evidence thresholds (D17)

**Decision:** Adopt a common positive Context Isolation evidence minimum with mode-specific Isolation Evidence Profiles for manual, native and automated execution. Permit sufficiently evidenced equivalent controls and mixed-mode execution. Assess actual execution and exposure, not declared features or absence of detected breaches, and distinguish established satisfaction, demonstrated mandatory violation and insufficient evidence. Preserve reassessment history and require applicable assessment independence.

**Human approval:** Project owner `grove` explicitly accepted Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording and closing this decision. Canonical terms: [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/0084d2aed9e2d3d6bec2dd61de02260c4f79f2ef/GLOSSARY.md) (blob `4e62939f2aa3146e5868c5725dc4af445f62f8cc`).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D05 — Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671), [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), [D12 — Portability](https://github.com/grove/counterspec/issues/12#issuecomment-8153430660), and the epistemic boundaries in [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241) and [D09 — Evaluation methodology](https://github.com/grove/counterspec/issues/9#issuecomment-8152664222). Builds on [D14 — Non-author identity boundaries](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958), [D15 — Disclosure boundaries across review rounds](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611), and [D16 — Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672). Neither historical decisions nor the adjudication finding are rewritten.

### 1. Evidential foundations (Q1–Q4)

- **Q1:** The underlying obligation of Context Isolation is mode-neutral. Manual, native and externally automated modes may realize and evidence it differently; none automatically fails or passes due to its mode.
- **Q2:** Require positive, sufficient evidence of the applicable information boundaries, actual controls and their operation during examination. Absence of observed breaches without adequate observation is not enough. Evidence-based sufficiency does not require proof of impossible universal certainty.
- **Q3:** Distinguish declared capability/configuration from execution evidence. A native subagent, new session, read-only sandbox or distinct model alone does not establish isolation. Address materially relevant information-transfer channels, including conversation history, memory, prior sessions, shared files/trackers, coordinator instructions, logs and interim outputs. Shared underlying evidence and model dependencies are separately disclosed; isolation does not establish their independence.
- **Q4:** Establish a common minimum evidence foundation, realized by mode-specific profiles; applicable pre-established authorized Validation Policies may require stronger evidence for a stated use and scope. No policy waiver of truthful evidence, foundational independence reporting or retroactive weakening to manufacture Pass. An earlier run's validation policy for the earlier baseline is unchanged.

### 2. Mode-specific profiles (Q5–Q8)

**Q5 — Common minimum.** Every mode provides traceable evidence sufficient to assess:
1. Participant, attempt, cohort, baseline and scope identities.
2. Actual context supplied and authorized investigative access.
3. Controls addressing relevant information-transfer channels.
4. Observations of actual control operation, dependencies and material limitations.
5. Preservation of available original records, exposure history, attempt accounting, and cohort sealing/disclosure order (D15).

**Q6–Q8 — Mode-specific evidence realization.** The following are evidence requirements, not claims about the current capabilities of any named harness.

| Execution mode | Evidence profile, in addition to the common minimum |
| --- | --- |
| Human-mediated manual | Identified custodian who directly observed/performed handoffs; evidence of separate appropriately isolated contexts; identifiable versions/context supplied; relevant records of accessible information, permitted tools and exposure controls; preserved originals and disclosure chronology; explicit material limitations and attributable Custody Attestation supported by examinable records. Unsupported self-attestation alone is insufficient. |
| Native agent-harness | Applicable evidence of actual invocation/session creation, context inheritance, memory/history configuration, inputs, accessible workspaces, tool permissions and execution/disclosure records. Examine actual session and access controls, not advertised features. Where telemetry is unavailable, allow sufficiently evidenced equivalent controls; unobserved material channels cannot be presumed harmless. |
| External automation | Auditable actual controller/invocation and execution records, input/output custody, context/access configuration, operation of relevant isolation controls, cohort sealing, disclosure events, interruptions/failures and their provenance. Intended configuration alone is not evidence of executed controls. |

No cryptographic sealing, particular orchestration platform, OS-level container boundary or private model reasoning is universally mandated; the applicable obligation and evidence threshold must nevertheless be met. Use mode-appropriate records and disclose evidence limitations.

### 3. Assessment, equivalence and remediation (Q9–Q12)

- **Q9:** Permit mixed-mode execution and Equivalent Isolation Evidence where alternate controls and records establish the same applicable requirement under its actual threshold. For example, a missing native disclosure log can be supplemented by adequately documented actual human custody and preserved handoffs. Mere assertion is not equivalence; stricter applicable policies still govern.
- **Q10:** Distinguish evidence production from assessment. A Specification Author coordinating the work can provide a legitimate Custody Attestation about directly observed or performed handling; assess alongside supporting and contrary evidence and material limitations. Apply D16 safeguards; an author cannot independently certify their own assurance. Record actual assessment roles and relevant dependencies.
- **Q11:** Use these applicable isolation-condition semantics (consistent with D10 and D15):
  - **Satisfied:** positive evidence meets the applicable threshold for the identified scope, with relevant information-transfer channels adequately addressed.
  - **Violated:** an applicable mandatory isolation or protocol obligation is demonstrably violated (including an established Disclosure Breach).
  - **Unresolved:** material evidence is insufficient, missing or conflicting without an established mandatory violation.
  A demonstrably unproduced mandatory record may itself violate a mandatory protocol obligation; inability to access a record is not proof of non-production. Preserve proper justified applicability assessments; no fabricated satisfaction or violation. At actual aggregate gate evaluation, an established mandatory violation entails Fail; absent violation, an unestablished mandatory condition entails Unresolved. Not evaluated remains distinct.
- **Q12:** New contradictory evidence, material context/control changes or newly discovered access paths trigger reassessment of affected isolation claims, attempts and coverage. Preserve original records, assessed evidence, outcomes and limitations; repeat affected examinations when needed under newly established eligible boundaries. A later successful attempt does not retrospectively repair an earlier breached boundary.

Maintain an Isolation Assessment Record with identified scope, applicable threshold/profile, assessed evidence and equivalents, limitations, counterevidence, rationale, outcome, assessment provenance and reassessment triggers. Record Isolation Evidence Gaps explicitly. Conformance and independence claims remain bounded by actual evidence.

### Scope, factual investigation and handoff

- [REDACTED: historical external sub-premise investigation reference (historical investigation / prior adjudication artifact).] Concrete harness isolation capabilities for Codex, Claude Code, and Antigravity are NOT certified as runtime-enforced by this decision.
- Apply the decision when proposing B2 changes to IND-02/06, POR-04/06/08/12, POR-I5, VAL-04/07/09, related evidence, disclosure and adapter-conformance records where applicable. D14–D16 and original evidence rules continue to govern.
- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) should apply this sufficiency standard to eligible re-examinations; [Minimum default coverage adequacy](https://github.com/grove/counterspec/issues/24) remains a separate decision. Do not silently impose an evaluation of the prior review run's original isolation evidence retroactively or alter an earlier run's validation policy.
- Reconsider D17 if new material evidence about information-transfer channels, actual execution capabilities, scope or authority invalidates its assumptions or reveals insufficient thresholds. No additional sharp Decision Need emerged in this grilling session.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D18 — Issue #18: Validation policy evolution and evidence reuse (comment `8157813251`, `updated_at=2026-12-28T17:02:08Z`, `author=grove`, `source_body_sha256=7d8733a2747917ef1805d5c0ced4b78878e85fdb735578909456548ef731bc18`)

## Resolution — Validation policy evolution and evidence reuse (D18)

**Decision:** Adopt immutable, explicitly authorized Validation Policy versions, a traceable Policy Evolution and transition protocol, evidence reuse based on established applicability and sufficiency, and a distinct Successor Policy Evaluation. Prohibit post-review relaxation for an unchanged material Assurance Context, including explicit outcome-driven threshold reductions intended to turn an unfavorable result into a passing assurance claim. Permit a genuinely changed intended use, scope or governing context to justify a different policy and a distinct bounded evaluation without rewriting the old result.

**Human approval:** Project owner `grove` explicitly accepted Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording the decision and closing this ticket. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/a3ab2ca84810d869d9d3bea6c4d3413ef2832f70/GLOSSARY.md) (blob `32579672c9031964f4ae1b48ec1d9b19b4783a12`).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408) (VAL-01/05/11), [D02 — Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888), and applicable [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241). Applies [D16 — Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672) and preserves D14/D15/D17 independence and evidence safeguards. No historical decision is erased or reopened.

### 1. Policy integrity (Q1–Q4)

- **Q1:** An authorized Validation Policy version is immutable. Establish explicitly identified successors for policy changes; preserve prior versions, authorization, Assurance Context and historical evaluations.
- **Q2:** Authorize the applicable successor policy before new examinations intended to satisfy its requirements. Prior evidence may later be assessed for applicability but earlier examinations must retain original policy, plan and execution provenance; no retroactive claim of having reviewed under the successor policy.
- **Q3:** Prohibit post-review relaxation after observing findings for the same material Assurance Context (intended use, scope and governing conditions). Explicit human authorization alone does not legitimize an outcome-driven lowering of acceptance standards for an unchanged assurance claim. Strengthening criteria or correcting a demonstrably non-semantic error remains possible with versioning and applicable reassessment. Preserve foundational non-waivable constraints; no silent or ad hoc relaxation to obtain Pass.
- **Q4:** A genuinely different intended use, scope or material governing context may warrant an explicitly authorized successor policy and a distinct bounded assurance claim. Document the actual contextual difference and resulting restrictions. A mere relabeling is insufficient. A new Pass for experimental prototype use, for example, does not erase an earlier production-use Fail or authorize an unvalidated production claim.

### 2. Evidence reuse (Q5–Q8)

- **Q5:** Reuse prior Evidence only where provenance, relevant conditions, scope, premises, reliability and applicability are established under the successor requirement. Distinguish underlying evidence reuse from reuse of earlier condition judgments; never automatically transfer historical Validation Results.
- **Q6:** Establish Condition Correspondence between predecessor and successor policies, identifying unchanged, modified, introduced and no-longer-applicable conditions and evidence dependencies. Prior assessments may inform new ones but must be assessed for current applicability and sufficiency; exclusions require justified scope/applicability, not silent removal.
- **Q7:** Earlier review/adjudication records may satisfy successor requirements when actual examination method, coverage, independence, disclosure, adjudication and evidence meet those requirements. Requirements involving pre-established planning, isolation or execution conditions cannot be made true retroactively merely because earlier findings are useful. Preserve original history and actual limitations.
- **Q8:** Reassess prior Risk Acceptance Records against successor scope, authority, policy-permitted risk category, evidence, actual conditions/mitigations, validity and interacting/cumulative risk. Reuse only established-applicable acceptance; otherwise obtain a new authorized decision if that policy permits it, or leave the concern unaccepted. No acceptance waives foundational integrity or establishes correction or factual truth.

### 3. Policy transition protocol (Q9–Q12)

- **Q9:** A policy change during an active review cannot silently rebind it. Preserve the original plan/policy and checkpoint; complete or explicitly pause the predecessor review, then establish an identified successor plan under the authorized policy. Earlier examination and evidence provenance is permanent.
- **Q10:** Determine additional examination, investigation, adjudication and revalidation obligations through the Policy Impact Assessment. A targeted re-examination is adequate only where established reusable and additional evidence together address all applicable successor requirements. Broaden or repeat the review where independence/exposure, pre-established planning conditions, dependency impact or coverage cannot be reconciled. This is a policy-transition rule, not the successor-specification composition rule still to be decided in #19.
- **Q11:** Preserve an auditable Policy Transition Record binding predecessor/successor versions, explicit authorization, rationale, context differences and resulting restrictions, impact and condition mapping, Evidence Reuse Assessments, affected decisions/risk acceptances, dependencies, material uncertainty and the Policy Transition Plan. Preserve predecessor records; no mere relabeling to justify weaker standards.
- **Q12:** Evaluate each authorized successor policy distinctly and produce a new Validation Record, even if the specification snapshot is unchanged. A demonstrably non-semantic policy change may permit extensive evidence reuse without another examination but must not silently substitute the policy version in historical records. Apply D16 assessment independence and D10 gate semantics: an established applicable mandatory violation entails Fail; absent such a violation, unestablished mandatory conditions entail Unresolved; Pass requires all applicable mandatory conditions established satisfied. Not evaluated is distinct until an evaluation occurs.

### Example and rationale

If a successor policy strengthens the isolation evidence requirement, a prior semantic counterexample with still-applicable premises may be reused. Earlier critic records require assessment against the new requirements; if a mandatory new isolation evidence requirement cannot be established, investigate or conduct fresh eligible examinations. Reassess applicable prior risk acceptances. Preserve the original gate result and evaluate the successor distinctly. This preserves practical evidence reuse without post hoc policy optimization or misrepresenting earlier work.

### Boundaries and handoff

Apply this decision when proposing B2 changes to VAL-01/05/10/11, relevant validation invariants including VAL-I1, and the review planning, evidence reuse and decision/risk-record contracts; preserve traceability to applicable underlying decisions and evidence. This is authorized future product semantics, not a policy revision for the current the prior review run.

- [Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19) can now use the established policy-transition and evidence-applicability rules; it must separately settle specification evolution, non-author delta examination and verified resolution.
- [Proceed authorization and non-waivable constraints](https://github.com/grove/counterspec/issues/23) and [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) remain separate related decisions. [historical-dn] is not resolved here.
- Reconsider D18 if material evidence, changed authority/context or newly exposed policy-transition cases invalidate its assumptions or reveal an unaddressed obligation. No additional sharp Decision Need was identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D19 — Issue #19: Successor-snapshot revalidation (comment `8157999173`, `updated_at=2026-12-28T17:08:45Z`, `author=grove`, `source_body_sha256=fe1fb3c5936403f6945061fd2a0b283b68725047fe162b41759d755c8cdff34f`)

## Resolution — Successor-snapshot revalidation (D19)

**Decision:** Adopt Compositional Revalidation for successor Specification Snapshots: establish applicable predecessor evidence, independently examine new and impacted material, verify claimed corrections through eligible non-author assessment, reconcile coverage, and perform a successor-specific Validation Gate evaluation. Require a full fresh review when the applicable policy requires it or adequate composite assurance cannot otherwise be established. Reuse evidence, not assurance conclusions.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28 and authorized recording this resolution and closing #19. Agreed terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/1ec16e92d8d00460be5ab44729c233b713ebf961/GLOSSARY.md) (blob `402533bd8857c29e626345ce9bc7353ac6731e47`); rounds 1 and 2 were committed at [66d50d9](https://github.com/grove/counterspec/commit/66d50d9880681c54d9836a7a8ece21399ed4b23f) and [831e36f](https://github.com/grove/counterspec/commit/831e36f4d504fe55dab8b9387b3259758258dd1c).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D02 — Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242), [D05 — Adversarial independence](https://github.com/grove/counterspec/issues/5#issuecomment-8151861671), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888), [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), and applicable D07/D11 protocol and integration requirements. Applies [D14](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958), [D15](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611), [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D17](https://github.com/grove/counterspec/issues/17#issuecomment-8157679066) and [D18](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251). No historical decision or finding record is erased.

### 1. Composition and impact (Q1–Q4)

- **Q1:** Permit a justified composite of established-applicable predecessor evidence, new independent examination of changed/impacted material, finding revalidation and a successor-specific gate evaluation. A full fresh review is required when mandated by the authorized policy or when applicable coverage, independence or evidence sufficiency cannot otherwise be established.
- **Q2:** Perform a semantic Change Impact Assessment, not merely a textual diff. Identify added, changed and removed material, affected unchanged material and relationships, dependent requirements, assumptions, decisions, invariants, evidence dependencies and possible regressions. Expand scope where dependency effects are uncertain.
- **Q3:** Reuse predecessor evidence only upon established applicability under D18 and the successor requirements, preserving provenance, limitations and unresolved conditions. A predecessor Pass is not a prerequisite to reusing particular valid evidence; its Fail or Not evaluated status is not transformed into Pass. Reassess finding dispositions, risk acceptances and applicable conditions rather than carrying them forward automatically.
- **Q4:** Distinguish fresh Delta Review of successor material from finding Revalidation/Correction Verification and Gate Revalidation or successor gate evaluation. A standalone focused review does not establish whole-specification assurance; a composite package may establish it only when all applicable obligations are covered and the policy's mandatory conditions are met.

### 2. Independent execution and disclosure (Q5–Q8)

- **Q5:** For materially changed successors, the default independent delta review contract requires at least two eligible non-author critics on the same identified impacted-scope successor baseline, with established context isolation and preserved originals before peer disclosure. Combined coverage is required; each individual unit need not be examined twice unless the policy requires it. Stronger applicable policy requirements remain in force.
- **Q6:** Use authorized decisions, necessary context and neutral mandates to establish the successor baseline. Do not supply prior findings or arguments as default context to independent delta critics; withhold conclusions where practicable. When prior finding exposure is necessary, record it under D15 without claiming independent discovery of exposed claims. Prior critics may scrutinize known findings when eligible and appropriately disclosed; contributors who authored accepted semantic proposals are not non-authors of those scopes under D14.
- **Q7:** Do not permit author self-certification of a claimed correction. At least one eligible non-author Revalidation Assessor must substantively verify the original finding, claimed correction, successor material and evidence, affected dependencies and potential regressions, subject to stronger applicable policy. Author-supplied evidence may contribute but cannot substitute for independent assessment.
- **Q8:** A delta critic may later perform correction verification after the relevant cohort's originals are sealed; correction verification may also run separately in parallel where cohort isolation is maintained. Preserve exposure, role, evidence and contribution history. Never count verification of a known finding as independent discovery of that finding.

### 3. Completeness and lifecycle (Q9–Q12)

- **Q9:** Require eligible non-author assessment of claimed editorial immateriality. Authors may propose the classification and provide evidence, but normative qualifiers, references, relationships, dependencies, interpretations and assurance conditions must be demonstrably preserved. Unestablished immateriality warrants treating the change as potentially material and investigating or reviewing its impact.
- **Q10:** Record a Composite Coverage Record accounting for every applicable successor review obligation through established applicable predecessor evidence, fresh review evidence, Correction Verification where appropriate, or justified non-applicability. Reconcile the actual successor scope rather than assuming predecessor enumeration is unchanged. Expand targeted examination or perform a full rerun when gaps cannot otherwise be reconciled. Do not equate coverage with proof that no defects remain.
- **Q11:** Every successor snapshot requires a distinct successor-bound Validation Gate evaluation and Validation Record before claiming validation, including an editorial-only successor. Such evaluation may be lightweight where semantic immateriality and continued evidence applicability are established, but must bind the actual successor and applicable authorized policy. No prior result automatically transfers; D16 independence and D18 policy integrity apply. If no evaluation has occurred, status remains Not evaluated.
- **Q12:** Establish an explicit Revalidation Plan identifying predecessor and successor snapshots and baseline, applicable authorized policy, impact assessment and scope, proposed evidence reuse, delta review and correction verification responsibilities, coverage reconciliation and gate evaluation responsibilities. New defects follow the ordinary adjudication lifecycle; preserve links to earlier findings and unresolved conditions. Further material revisions trigger renewed impact assessment and applicable replanning; no decision closure, patch or unverified assertion constitutes a verified correction.

### Rationale and example

A material revision to a normative requirement can invalidate evidence for unchanged dependent requirements, so the delta scope is semantic rather than line-based. Fresh isolated critics examine that scope; after sealing, eligible non-author assessors can verify corrections using the original findings. Valid predecessor evidence may account for unaffected obligations. Reconcile their union against all applicable successor obligations, then evaluate the identified successor distinctly. This addresses the [historical-finding] trilemma without requiring indiscriminate whole-spec reruns or conflating focused review with whole-spec assurance, and addresses [historical-finding] through non-author editorial assessment and successor-bound validation. The original defect classifications and dissent remain historical evidence.

### Boundaries and handoff

Apply D19 when proposing B2 changes to MOD-02/06, IND-02/05, PRO-08 and PRO-I1/I2, ADJ-06/08/09 and ADJ-I4, VAL-04/07/09/10/12 and VAL-I1/I4/I6/I7, INT-07, and associated role, planning, coverage and validation records. This is authorization of future product semantics, not revision execution. Related #17 is resolved; #24 (minimum default coverage adequacy) and #25 (deterministic validation blocking matrix) remain separate questions and must not be preempted here. Reconsider if material evidence, changes in authority or assumptions, new dependencies or a newly exposed successor assurance case invalidate the decision. No new sharp Decision Need was identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D20 — Issue #20: Grounding gaps and gate outcome semantics (comment `8158154761`, `updated_at=2026-12-28T17:14:23Z`, `author=grove`, `source_body_sha256=de60cc2d8df1a4d4f9f223558d6c5882251cf16de99bf23d9e0454e33c98cc8b`)

## Resolution — Grounding gaps and gate outcome semantics (D20)

**Decision:** Refine Grounding Gap to require an established violation of an applicable Grounding Obligation; distinguish that violation from an unestablished factual premise, uncertainty about satisfaction, and evidence conflict. Derive validation outcomes from applicable mandatory Gate Condition Assessments, not finding labels, severity alone or rhetorical framing. Adopt Framing Invariance as an explicit validation invariant with conformance scenarios. An established mandatory violation entails Fail; absent such a violation, unestablished mandatory satisfaction entails Unresolved; Pass requires established satisfaction of every applicable mandatory condition. Preserve evidence, conflicts, limitations and residual uncertainty regardless of result.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording the decision and closing this ticket. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/b5b24c28f53bb9d6d79ec50afd7f712516fe64aa/GLOSSARY.md) (blob `0f224f5aeac4ffc7fc9302bb735c9a3985259087`). Earlier approved glossary rounds: [0aca210](https://github.com/grove/counterspec/commit/0aca21000bfd49510bb1c020e5178e24f36e31a2) and [e9ba9f4](https://github.com/grove/counterspec/commit/e9ba9f41791d92667fda81a2f1acdd4dc87e2347).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), refines [D04 — Defect taxonomy](https://github.com/grove/counterspec/issues/4#issuecomment-8151654445) (Grounding Gap only, no new defect class), clarifies [D06 — Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057) and [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408). Apply [D16 — Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D17 — Context isolation evidence thresholds](https://github.com/grove/counterspec/issues/17#issuecomment-8157679066), [D18 — Validation policy evolution and evidence reuse](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251) and [D19 — Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173) where applicable. Preserve all historical decisions and adjudicated evidence; the refinement applies to future specification semantics.

### 1. Epistemic foundations (Q1–Q4)

- **Q1:** A substantiated Grounding Gap defect requires a demonstrable failure to satisfy an applicable Grounding Obligation concerning the justification, provenance or verification of a specification claim. Insufficient knowledge of a premise's truth alone is not proof of such failure. Do not infer falsity from a grounding violation; distinguish False Assumption and other applicable classes.
- **Q2:** An Unestablished Premise remains epistemically unresolved until applicable evidence or reasoning establishes or refutes the proposition. Distinguish support for a premise from support for an allegation about it (refuting a premise may substantiate a False Assumption finding). Insufficient evidence establishes neither truth nor falsity. Neither human approval nor severity establishes a factual claim.
- **Q3:** Derive outcomes from applicable mandatory Gate Condition Assessments with independently examinable evidence and rationale: at least one demonstrably violated mandatory condition entails Fail, with remaining uncertainty visible; in the absence of established mandatory violations, unestablished mandatory satisfaction entails Unresolved; all applicable mandatory conditions established satisfied entails Pass. Justify nonapplicability. Not evaluated is distinct. Findings and their classifications inform assessments but do not themselves determine the result.
- **Q4:** A substantiated meta-level finding (e.g., the existence of a Material Uncertainty or Evidence Conflict) is distinct from a substantiated underlying defect claim. Establishing the existence of conflicting evidence does not establish which proposition is true, or automatically establish a mandatory violation.

### 2. Establishment and relationships (Q5–Q8)

- **Q5:** Grounding Assessment identifies the applicable requirement, its authoritative source, context/applicability, and class-appropriate evidence of satisfaction or violation. Do not invent grounding requirements in response to uncertainty. Distinguish evidence required by an applicable obligation from evidence supporting a claim about the world.
- **Q6:** Distinguish demonstrable absence/insufficiency of required justification from inability to access, locate or assess it. An unsuccessful search alone is not evidence of absence. If a required report is demonstrably absent, the applicable mandatory report requirement is violated; if its existence or adequacy cannot be established, that condition is unresolved absent evidence of violation. A separately established violation of a mandatory evidence accessibility requirement may be a defect in its own right.
- **Q7:** Preserve the distinction between Fail and Unresolved even for Critical/High potential consequences. A material unestablished premise that prevents establishing mandatory satisfaction entails Unresolved absent an established mandatory violation. Severity does not establish validity, and uncertainty does not lower severity. Both Fail and Unresolved prevent Pass; they express different epistemic conditions. This does not make Critical uncertainty automatically acceptable or override the default policy's non-waivable Critical defect rule for established applicable violations.
- **Q8:** Represent independently adjudicable claims separately and link them when a grounding violation and underlying uncertainty coexist. For example, a required compatibility assessment demonstrably omitted and actual compatibility unestablished are distinct concerns. Preserve both, their dependencies, provenance and Finding–Condition Links, and avoid double counting the same underlying risk or treating one as evidence of another without justification.

### 3. Gate integrity and conformance (Q9–Q12)

- **Q9:** Risk Acceptance may satisfy only conditions for which the applicable authorized Validation Policy expressly permits such acceptance within authority. A permitted residual-risk acceptance can establish satisfaction of a risk-management requirement without establishing an uncertain premise as true, remedying a defect, or satisfying an independently applicable unsatisfied mandatory verification requirement. Preserve truth, evidential state, severity, residual uncertainty and non-waivable integrity. #23 separately settles Proceed Authorization and non-waivable constraints.
- **Q10:** An unresolved Evidence Conflict affects the gate through its actual implications: established applicable mandatory violation entails Fail; a conflict preventing establishment of mandatory satisfaction entails Unresolved absent other established failure; a conflict not preventing establishment of mandatory satisfaction is not independently blocking. Keep material conflicts and qualifications visible regardless of result. Do not resolve epistemic conflict by voting; #22 separately settles conflict/dissent reconciliation and exit semantics.
- **Q11:** Assess unresolved hypotheses for credibility, relevance and materiality against actual obligations and assurance context; investigate proportionately and document why an uncertainty prevents establishing mandatory satisfaction or does not. Unsupported speculation is not automatically blocking; a credible material concern cannot be dismissed merely because a defect is not yet established. Preserve unexamined scope and limitations. Blocking Uncertainty is material uncertainty that prevents establishing an applicable mandatory condition.
- **Q12:** Adopt Framing Invariance: equivalent evidence, applicable obligations, authorization and Assurance Context must yield equivalent validation outcomes irrespective of finding phrasing, labels or grouping. Add conformance tests covering equivalent reformulations of established mandatory violation, unestablished mandatory satisfaction absent violation, and all mandatory conditions established satisfied (including permitted, explicitly recorded residual uncertainty). Include paired claims and conflicting evidence where relevant. A change in actual evidence, obligations, authority or context is not a mere reformulation. This authorizes the invariant and test obligation, not test implementation or an executed conformance result.

### Rationale and conformance examples

| Underlying state in the same applicable context | Mandatory condition assessment | Aggregate outcome, assuming other mandatory conditions satisfied |
| --- | --- | --- |
| A compatibility report required by an applicable mandatory obligation demonstrably does not exist | Violated | Fail |
| A required report may exist but cannot be accessed, without a separately established mandatory access violation | Unresolved | Unresolved |
| External service compatibility is material and unestablished, with no established mandatory grounding violation | Unresolved if compatibility establishment is mandatory | Unresolved |
| A premise is refuted and thereby demonstrates a mandatory violation | Violated | Fail |
| All applicable mandatory conditions are established satisfied; remaining uncertainty is expressly policy-permitted and appropriately recorded | Satisfied | Pass |

A substantiated claim that a required report is absent and an insufficient allegation that the underlying premise is false must not be treated as interchangeable assertions. For equivalent complete evidence and conditions, the evaluator must reach the same result even if one critic emphasizes the missing report and another emphasizes compatibility uncertainty. Established violations take precedence while remaining uncertainties remain visible. This resolves the [historical-finding] design inconsistency by clarifying the grounding defect class and gate-condition semantics rather than weakening default integrity or treating all critical uncertainty as established failure.

### Boundaries and handoff

Apply D20 when proposing B2 changes to EPI-04/07, TAX-02/03 (Grounding Gap definition and class-appropriate support), FND-01/02/03/04 (including linked claims, support and impact), VAL-02/05/06/07/09/12, VAL-I3 and the new framing-invariance obligation, and applicable FRM-10 and evaluation/conformance contracts. Preserve full traceability to prior decisions and original findings. This resolves the policy-design question; it neither reclassifies the frozen findings nor executes a new validation evaluation.

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) can now use the condition-first and framing-invariant semantics; its remaining prerequisites #21, #22 and #23 must still be resolved.
- [Reasoned dissent and evidence-conflict handling](https://github.com/grove/counterspec/issues/22), [Severity assessment authority and disputes](https://github.com/grove/counterspec/issues/21), and [Proceed authorization and non-waivable constraints](https://github.com/grove/counterspec/issues/23) remain separate; do not preempt their rules.
- Reconsider if material evidence, authority/context changes, counterexamples to framing invariance or newly exposed grounding/condition cases invalidate the decision's assumptions. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D21 — Issue #21: Severity assessment authority and disputes (comment `8158288329`, `updated_at=2026-12-28T17:19:13Z`, `author=grove`, `source_body_sha256=9c299c2f3a2278df410c54c6d93eee75f6a6f900dd24e0308cc5c8f3370ea77b`)

## Resolution — Severity assessment authority and disputes (D21)

**Decision:** Adopt evidence-based, scope-sensitive adjudicated severity assessment with independent challenge of consequential severity changes and explicit authorized human confirmation of consequential downgrades that relax applicable policy requirements. Preserve original assessments, reasoned disputes, evidence and authority. Derive gate consequences from established mandatory conditions under D20; do not infer severity from confidence, use severity to circumvent the Validation Policy, or resolve disputes by selecting an unsupported rating or tallying votes.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28 and authorized recording this decision and closing #21. Agreed terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/b18253b3763424dc9bef50a98c20395f299e7255/GLOSSARY.md) (blob `1d0c3008e7eea28fe6c4799b570ce6844153b7cb`). Earlier approved glossary rounds: [9e4aeaf](https://github.com/grove/counterspec/commit/9e4aeafb2dc58c641830aceab87e159a383057c5) and [c8119a9](https://github.com/grove/counterspec/commit/c8119a94897c733843102f10e4e651c933a292fe).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), [D06 — Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888) and [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408); applies [D14 — Non-author identity boundaries](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958), [D16 — Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D18 — Validation policy evolution and evidence reuse](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251), [D19 — Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173) and [D20 — Grounding gaps and gate outcome semantics](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761). All historical findings, decisions, ratings and dissent remain traceable.

### 1. Authority boundaries (Q1–Q4)

- **Q1:** Critics propose initial Severity Assessments. The Adjudicator examines evidence, assumptions and contextual consequence rationale to establish an Adjudicated Severity Assessment within applicable authority. Follow D16: Specification Authors may contribute but must not be the sole determiner of material severity assessments concerning their authored scope. Assessment is not an unrestricted discretionary decision.
- **Q2:** Authorized humans determine normative questions within mandate, including essential objectives, importance of intended behavior, applicable constraints and trade-offs. That authority informs assessment but cannot establish factual consequences, create independent assurance or eliminate a demonstrated defect by approving a lower rating. Severity remains contextual consequences if the defect claim is valid; distinguish factual/evidential judgment, priority, resolution, risk acceptance and gate determination.
- **Q3:** Preserve initial critic assessments and their provenance even after adjudication. An adjudicated assessment records its own evidence, rationale, applicable context and unresolved objections. Neither the highest initial rating nor the majority rating automatically determines the adjudicated assessment.
- **Q4:** Define a Severity Threshold relative to the applicable authorized Validation Policy, not a universal ordinal boundary. A Consequential Severity Change materially affects blocking, risk-acceptance or disposition requirements. Example under an earlier run's validation policy: Critical to High alters the severity-category treatment but both remain blocking; High to Medium could change acceptance eligibility; Medium to Low can affect disposition obligations; Medium to High may remove acceptance eligibility. Evaluate actual policy consequences, not merely the ordinal step.

### 2. Change governance (Q5–Q8)

- **Q5:** Every material Severity Reassessment requires explicit evidence-based consequence rationale. Legitimate grounds include new evidence about consequences, correction of a demonstrable earlier assessment error, clarified authorized intent, or changed applicable conditions. Reduced confidence alone, remediation cost, implementation pressure, or desire for a passing gate are not valid grounds. Preserve the distinction between severity, evidential state, urgency and risk acceptance.
- **Q6:** Consequential Severity Changes require substantive Severity Challenge by an eligible non-author assessor distinct from the participant proposing the change, consistent with D14/D16. Examine the previous and proposed assessments, evidence/counterevidence, assumptions, consequences, authority and policy effects with genuine latitude to disagree. Disclosure, role labels or a rubber-stamp endorsement do not establish independent assessment. Record relevant overlaps and limitations.
- **Q7:** Require explicit Severity Downgrade Confirmation from an authorized human for a consequential downgrade that relaxes applicable blocking or risk acceptance requirements, after substantive eligible independent challenge supports the change. This includes materially supported earlier critic assessments, not only formal adjudicated ratings, so initial adjudication cannot bypass the safeguard. Human confirmation does not replace evidential assessment, establish factual truth, authorize an out-of-scope policy exception or constitute Risk Acceptance. A proposed downgrade lacking required confirmation does not replace an established assessment.
- **Q8:** Evidence-based consequential upgrades require rationale and independent challenge but do not inherently require human confirmation merely because they introduce stricter conditions. Withholding approval cannot suppress an otherwise supported High or Critical assessment. Refer genuinely unresolved material intent or authority questions to the applicable human; preserve the independent assessment and uncertainty. The asymmetry protects against self-serving relaxation while permitting evidence-driven correction in either direction.

### 3. Disputes, gate semantics and auditability (Q9–Q12)

- **Q9:** Preserve competing, reasoned Severity Assessments in unresolved Severity Disputes; do not automatically select the highest, lowest or majority rating. An established assessment remains applicable while its supporting evidence, conditions and rationale remain valid; a credible challenge undermining that basis requires reassessment. A lower proposed rating does not automatically replace a valid established rating; equally, the mere presence of a higher unsupported rating does not establish it.
- **Q10:** Apply D20's condition-first gate semantics. An established applicable mandatory violation entails Fail; absent an established violation, a credible threshold dispute that prevents establishing mandatory satisfaction entails Unresolved; unsupported assertions of higher severity do not by themselves block. If all supported disputed ratings still establish a mandatory violation, Fail remains warranted on that basis with dissent visible. No conservative treatment may manufacture evidential certainty or lower severity to obtain eligibility. Not evaluated remains distinct until an evaluation occurs. Preserve unresolved material concerns and assess other applicable conditions independently.
- **Q11:** Preserve an independently examinable Severity Assessment Record for consequential changes in or referenced by the existing Finding History and adjudication records, including exact finding and snapshot, prior/proposed/resulting ratings, evidence and consequence rationale, applicable authority, policy/version and threshold implications, independent challenge and its participants, objections/dissent, required human confirmation and its status, and reconsideration triggers. Do not create a separate mandatory tracking system or imply confirmation is a risk-acceptance record.
- **Q12:** Reassess when evidence, semantics, authorized intent, operating context or constraints materially change applicability; preserve prior records and reassess affected assurance under D18/D19. Require conformance tests for attempts to lower severity to obtain Pass, confuse uncertainty with lower consequences, bypass independent challenge, substitute Risk Acceptance for Severity Downgrade Confirmation, or suppress credible higher-severity dissent. This authorizes the future test obligation, not implementation or an executed conformance result.

### Rationale and illustrative gate cases

Under unchanged an earlier run's validation policy, assume an applicable substantiated uncorrected defect and that no other conditions affect the outcome:

| Assessment state | Gate implication |
| --- | --- |
| Established High rating remains supported; a lower proposed rating awaits required confirmation | Fail: unresolved applicable High defects block under an earlier run's validation policy |
| Credible High/Medium dispute undermines the basis for establishing risk eligibility, without another demonstrated mandatory violation | Unresolved |
| Higher-severity allegation lacks supporting rationale/evidence | Not automatically blocking; assess established conditions |
| Supported disputed ratings each entail an established mandatory violation | Fail, with dispute preserved |

The first case assumes continued applicability of the established High assessment, not that every initial High allegation must be treated as proven. In the second case, Unresolved is conditional on no established mandatory violation (e.g., an independently established failure to satisfy medium-risk treatment would still entail Fail). An earlier run's validation policy contains no High acceptance exception. Severity reassessment is not correction, and human confirmation does not authorize a change to an earlier run's validation policy or the premature treatment of an unestablished mandatory condition as satisfied. This addresses [historical-finding] without conflating epistemic and normative authority or suppressing material uncertainty.

### Boundaries and handoff

Apply D21 when proposing B2 changes to FND-04/07, ADJ-01–05 and applicable adjudication package/record and invariants, VAL-02/05/06/08/09, applicable validation invariants, and evaluation/conformance contracts. Preserve traceability to the earlier decisions and original adjudication. This resolves the authority/dispute design question, not the severity of any particular finding.

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) now has the D20 and D21 inputs; remaining blocking decisions #22 and #23 must still be resolved before specifying the complete matrix.
- [Reasoned dissent and evidence-conflict handling](https://github.com/grove/counterspec/issues/22) remains the separate general procedure for resolving contested evidence/logic and preserving dissent. [Proceed authorization and non-waivable constraints](https://github.com/grove/counterspec/issues/23) remains the separate authority/constraint decision. Neither is preempted here.
- Reconsider if material evidence, authority or context changes, counterexamples reveal a downgrade-governance bypass, or previously unrecognized policy interactions invalidate the assumptions. No new sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D22 — Issue #22: Reasoned dissent and evidence-conflict handling (comment `8158443169`, `updated_at=2026-12-28T17:24:52Z`, `author=grove`, `source_body_sha256=d9f58cc525ab9855b8b37ec7dd111ff02bde57b52841b10df4eddf9d612997c1`)

## Resolution — Reasoned dissent and evidence-conflict handling (D22)

**Decision:** Make material Reasoned Dissent and unresolved Evidence Conflicts first-class Validation Record elements with explicit substantive Dissent Assessment and links to applicable Gate Conditions. Adopt clarified disputes, evidence-based independent dispute assessment, examinable derivation checks, and bounded progress with justified Dispute Outcomes. Require evidence rather than voting, forced agreement, or an arbitrary deciding arbiter. Preserve dissent and uncertainty even where a determination can be established. Apply D20 condition-first gate semantics; a demonstrated mandatory violation entails Fail, unestablished mandatory satisfaction absent such violation entails Unresolved, and Pass requires established satisfaction of all applicable mandatory conditions.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #22. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/72d329648ac2e4c768e1fe8fcc54d6e8db5dfb3c/GLOSSARY.md) (blob `36a8192e52040b56bc7f67dcee8796909bb5d400`). Earlier approved glossary rounds: [af2194b](https://github.com/grove/counterspec/commit/af2194b2b1c915f2dc01f50f0fccbdc2db439350) and [7b0afd5](https://github.com/grove/counterspec/commit/7b0afd5696b91fcda4181efb3ffb7a506e7f878f).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), [D06 — Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888), [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408); applies [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410), [D13 — Optional formalization targets](https://github.com/grove/counterspec/issues/13#issuecomment-8153669133), [D14](https://github.com/grove/counterspec/issues/14#issuecomment-8157055958), [D15](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611), [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761) and [D21](https://github.com/grove/counterspec/issues/21#issuecomment-8158288329) where applicable. Historical decisions and original review evidence, dissent and qualifications remain traceable.

### 1. Dissent and epistemic integrity (Q1–Q4)

- **Q1:** Explicitly account for material Reasoned Dissent and unresolved Evidence Conflicts in every applicable Validation Record, including supporting evidence, assessment and applicable gate-condition effects. An indirect reference to the Adjudication Package alone is insufficient. Administrative dismissal, consolidation or change of evidential state does not erase material objections or their provenance.
- **Q2:** Identify what is contested and use an appropriate method: empirical questions require investigation/evidence reconciliation; logical disputes require examination of premises and derivation; semantic disputes require interpretation clarification; normative questions require applicable authorized human decisions; severity disputes apply D21. Mixed disputes may require several methods. Human intent authority does not determine disputed facts or logical truth by fiat.
- **Q3:** The Validation Evaluator substantively assesses material dissent, including the supporting rationale for contested refutations and dismissals, rather than automatically inheriting the Adjudicator's conclusion. Apply D16 scope-sensitive assessment independence and relevant role/exposure disclosures. Repetition of one's earlier judgment does not independently corroborate it. Distinguish establishing an objection or conflict from establishing the underlying defect.
- **Q4:** Assess the effect of preserved dissent on applicable mandatory conditions under D20: Fail if a mandatory violation is established; Unresolved if dissent prevents establishing mandatory satisfaction absent an established violation; Pass possible only if all applicable mandatory conditions remain established satisfied despite dissent. A single applicable valid counterexample can outweigh agreement; the mere existence or number of dissenters does not veto justified evidence. Preserve material dissent, qualifications and limitations in every result.

### 2. Non-voting dispute resolution (Q5–Q8)

- **Q5:** Clarify material disputes into independently examinable contested propositions, shared and contested premises, versions, scope, conditions, competing derivations/evidence and material implications. Distinguish different premises or contexts from disagreement about the same logical proposition; account for disputes about the underlying premises separately.
- **Q6:** Refer persistent material evidential disputes to an eligible independent non-author Independent Dispute Assessor who was not a party to the contested judgment. Examine the arguments and evidence on their merits with latitude to challenge either position, request authorized investigation, establish a justified conclusion or report unresolved. This is post-disclosure independent assessment, not independent initial discovery or a deciding vote. Apply D14–D16 independence and exposure requirements; disclose limitations if such an assessor is unavailable rather than infer independent confirmation.
- **Q7:** Resolve logical disputes through examinable premise reconciliation, Derivation Checks, applicable counterexamples or optional formal analysis under D13. A demonstrated valid derivation may establish a conclusion without unanimous agreement, but conditional validity does not establish factual truth or authority of its premises. Respect formal-model fidelity, applicability and bounds. A designated assessor's assertion alone does not constitute evidence, and formal tools are not mandatory.
- **Q8:** Set explicit practical resource limits and stopping conditions consistent with PRO-08/09. Further investigation requires a useful objective, such as new material evidence, unexamined derivation or unresolved premise clarification; do not repeatedly appoint assessors to manufacture agreement or exhaust dissenters. When no justified authorized progress is available, record the unresolved dispute and stopping reason. Irreconcilable empirical evidence may legitimately remain unresolved, and bounded honest termination is progress, not a failure merely due to lack of consensus.

### 3. Outcomes and lifecycle (Q9–Q12)

- **Q9:** Every completed dispute examination records an explicit justified Dispute Outcome, distinguishing at least Reconciled (apparent disagreement explained or reconciled by applicable conditions/evidence), Determined (evidential/logical conclusion established even if dissent persists), Decision required (material normative/authority question requires authorized human determination), and Unresolved (available evidence/reasoning cannot establish a conclusion). Distinguish this outcome from the underlying finding's evidential state, disposition and corrective resolution. Record residual disputes when part of a compound question is determined.
- **Q10:** Permit Adjudication Completion with unresolved disputes when each material concern is accounted for with limitations, pending work and reasons. Completion of dispute examination, adjudication, verified correction and gate satisfaction are distinct. Exhaustion of resources or inability to reconcile evidence does not establish refutation or justify silent dismissal. Risk Acceptance is only applicable within expressly permitted policy and actual authority, does not establish truth, and cannot satisfy a separately unresolved mandatory verification condition. Proceed Authorization is separate (#23).
- **Q11:** Preserve an independently examinable Dispute Resolution Record for material disputes, in or referenced from existing findings/adjudication records and explicitly linked from the Validation Record. Include contested propositions, conditions and premises, original evidence and competing arguments, participants, independence and relevant exposure, investigations and derivation checks, outcome/rationale, dissent and gate-condition implications, stopping reason, pending actions and reconsideration triggers. Explicitly account for material dissent and Evidence Conflicts or state when none were identified, not that none can exist. No separate mandatory tracking system.
- **Q12:** Material new evidence, authority/context/baseline change, invalidated assumptions or changed applicability trigger reassessment of earlier dispute outcomes and affected findings/assurance under D19, preserving historical records. Require conformance tests for a solitary applicable valid counterexample against unanimity, contested dismissal without substantive dissent examination, logical derivation resolution, irreconcilable empirical disputes, unsupported objections to established conclusions, and material new evidence invalidating prior determinations. This authorizes a future conformance obligation, not implementation or executed test results.

### Rationale and illustrative outcomes

| Evidence and dispute state | Responsible outcome / gate implication |
| --- | --- |
| A solitary valid applicable counterexample demonstrates an unresolved mandatory violation despite the other critics' agreement | Determined on its merits; Fail |
| Competing derivations use different premises/conditions | Clarify and reconcile; separately assess applicable premise validity and gate obligations |
| An authorized, applicable logical derivation is demonstrably valid, and an unsupported objection remains | Determined; preserve and assess objection; no automatic gate veto |
| A credible objection to a mandatory claim cannot be resolved within justified investigation bounds and prevents establishing satisfaction, with no established violation | Unresolved; record stopping reason and gate Unresolved |
| Evidence conflict remains, but all applicable mandatory conditions are established satisfied | Preserve and assess conflict; Pass possible under applicable policy |

This addresses the [historical-finding] bypass and narrowed logical progress gap. The resolution neither forces every participant to agree, treats every case of dissent as a defect, nor promises every logical or empirical question is decidable. Established violations take precedence; uncertainty and dissent remain visible. In particular, an earlier run's validation policy's existing dissent accounting and High/Critical blocking rules remain unchanged, not replaced by this product design decision.

### Boundaries and handoff

Apply D22 when proposing B2 changes to EPI-01/04/06/07, FND-01/03/05–07, PRO-08/09, ADJ-01–04/10 and ADJ-I3/I7, VAL-02/03/05/06/09/12 and VAL-I3, applicable FRM-10 and conformance/evaluation contracts. Preserve full traceability to original decisions, [historical-finding]'s narrowed finding and original dissent.

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) can now use D20–D22; #23 (Proceed authorization and non-waivable constraints) remains its outstanding blocker.
- [Pre-adjudication decision escalation](https://github.com/grove/counterspec/issues/31) remains a separate coordination question. This decision does not specify the general escalation timing contract or change D21's additional severity-specific safeguards.
- Reconsider if material evidence, authority/context changes, newly exposed logical deadlocks or counterexamples to bounded non-voting progress invalidate the assumptions. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D23 — Issue #23: Proceed authorization and non-waivable constraints (comment `8158616008`, `updated_at=2026-12-28T17:31:10Z`, `author=grove`, `source_body_sha256=6055e8a32bf1ccc383772ab2a43b58e855f54b48cfbb6f7f761e42a547dfff11`)

## Resolution — Proceed authorization and non-waivable constraints (D23)

**Decision:** Separate epistemic validation, residual risk acceptance and operational permission. Proceed Authorization may permit explicitly bounded downstream activity despite a non-passing or not-yet-evaluated validation context only within legitimate authority and binding constraints; it never changes the validation judgment or establishes condition satisfaction. Preserve universal assurance integrity, distinguish policy-specific non-waivable conditions from binding constraints on activity, and retain the default prohibition on accepting applicable unresolved substantiated Critical defects. Exceptionally, an explicitly authorized Adapted Validation Policy may permit Critical Risk Acceptance for a justified, bounded context under heightened safeguards, without waiving foundational integrity, overriding binding constraints or relaxing a policy after review for an unchanged material Assurance Context (D18).

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #23. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/1d4dd9914812694fc6bf48fb7046f701213198f8/GLOSSARY.md) (blob `7d153d103157bbf0644f3cc4c281a37372fa7d38`). Earlier approved glossary rounds: [74a99be](https://github.com/grove/counterspec/commit/74a99be1111b178ea48e2b57ceca8ff657569a22) and [e3a5d36](https://github.com/grove/counterspec/commit/e3a5d36a491c990df14eae93a3fe7aec02d9e85f).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888) and [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), particularly VAL-03/04/05 and VAL-I5; applies [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D18 — Validation policy evolution and evidence reuse](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251) ([historical-dn], [historical-finding]), [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761), [D21](https://github.com/grove/counterspec/issues/21#issuecomment-8158288329) and [D22](https://github.com/grove/counterspec/issues/22#issuecomment-8158443169) where applicable. All historical decisions, findings and dissent remain traceable.

### 1. Validation versus operational authority (Q1–Q4)

- **Q1:** Validation Gate evaluation and Proceed Authorization are explicitly separate determinations. Validation establishes satisfaction of applicable mandatory policy conditions based on evidence; Proceed Authorization grants permission for specified activity within actual mandate. Pass does not itself authorize implementation; Fail does not categorically prohibit every downstream activity. Unresolved or Not evaluated does not confer permission either.
- **Q2:** Foundational Assurance Integrity Conditions remain universally non-waivable. A violated or unestablished condition cannot be made satisfied by authorization. Demonstrably inadequate independent review, for instance, leaves an applicable mandatory requirement violated and the gate non-passing; an otherwise legitimately authorized bounded corrective activity may occur without changing that result or claiming independent validation. Distinguish assurance integrity from constraints on the activity itself.
- **Q3:** A binding operational constraint governs whether particular activity may legitimately occur. Proceed Authorization must not permit activity violating an applicable binding constraint beyond the decision-maker's mandate (including an actual requirement for Pass before the activity). A Validation Policy cannot confer otherwise absent authority, waive an externally binding constraint or authorize actions prohibited under the applicable governing context. This does not prohibit separately authorized investigation/remediation where governing constraints permit it.
- **Q4:** Risk Acceptance is authorized acceptance of specified residual risk or uncertainty within applicable policy and actual authority; it is distinct from operational permission, evidential substantiation, correction and validation. One decision record may document both Risk Acceptance and Proceed Authorization if the separate determinations, authority, scope and restrictions remain explicit. Neither automatically implies the other or Pass.

### 2. Adapted policies and Critical residual risk (Q5–Q8)

- **Q5:** Preserve the Default Validation Policy's non-waivable blocking treatment of unresolved, substantiated, applicable Critical defects. Risk Acceptance and Proceed Authorization cannot turn such a defect nonblocking under the default policy. An earlier run's validation policy additionally has no High-risk acceptance exception; this decision neither changes that version nor creates an exception for the prior review run.
- **Q6:** Permit exceptional Critical Risk Acceptance under an explicitly authorized, versioned Adapted Validation Policy only for a justified and explicitly bounded Assurance Context. Establish and authorize the policy before the relevant examinations; explicitly permit the relevant category of Critical residual risk and preserve foundational integrity and applicable binding constraints. D18 bars retrospective relaxation after observing findings for unchanged material Assurance Context; a legitimate different context may warrant a distinct policy/evaluation without rewriting the earlier result. An adapted initial policy must be justified and pre-established, not improvised after review.
- **Q7:** Require heightened, substantively independent non-author assessment of Critical Risk Acceptance, including the Critical consequence rationale and supporting evidence, actual bounded intended use and justification for acceptability, available alternatives, mitigation, restrictions and cumulative/interacting residual risk. Require explicit acceptance by a human with demonstrated mandate for that category of risk. Preserve Critical severity where consequences warrant it; D21 governs reassessments and consequential downgrades. Independent examination establishes evidential merits, not human authority over risk. No self-certification or automatic pass.
- **Q8:** Distinguish universally protected Assurance Integrity Conditions, Policy-Specific Non-waivable Conditions (including default Critical-risk blocking), and applicable Binding Operational Constraints. Explicitly adapted policies may configure acceptance criteria and review requirements subject to foundational integrity and legitimate authority, but cannot manufacture truth/verification/independence, override binding constraints, or waive their own applicable independent mandatory requirements. Risk Acceptance may satisfy a specifically policy-permitted residual-risk management condition; it cannot satisfy an independently applicable unsatisfied verification condition. D20 condition-first gate semantics remain in force.

### 3. Authorization lifecycle and enforcement (Q9–Q12)

- **Q9:** Require explicit bounded downstream activities, authorized scope and restrictions within Proceed Authorization. Permission to investigate or conduct an isolated prototype is not blanket permission to merge or deploy. Actual permission must be independently established from the Validation Result; absence of an evaluation is not itself permission.
- **Q10:** Preserve an independently examinable Proceed Authorization Record linked to the exact snapshot, applicable policy/version and actual Validation Result or Not evaluated status, permitted activities and restrictions, decision-maker and demonstrated authority, applicable binding constraints, outstanding defects/uncertainties, relevant Risk Acceptance Records, mitigations, validity conditions and reconsideration triggers. It is not a substitute Validation Record.
- **Q11:** Downstream participants must verify continuing applicability of the Authorization Boundary for the intended activity, including changed snapshot, conditions, scope, constraints, authority, expiry and risks. Reassess and obtain renewed applicable authorization when required; when permission cannot be established, stop the affected activity and appropriately escalate. Separately authorized investigation or remediation may continue. Preserve historical records and D19 revalidation triggers.
- **Q12:** Reformulate VAL-I5 to explicitly separate epistemic integrity and operational permission: **Neither Risk Acceptance nor Proceed Authorization may establish factual truth, alter an existing Validation Result, satisfy a non-waivable Gate Condition or circumvent applicable binding constraints. Proceed Authorization may nevertheless permit explicitly bounded downstream activity within legitimate authority.** Require conformance scenarios including Fail with authorized remediation, Fail with unauthorized deployment attempt, policy-permitted risk acceptance without operational permission, expired or inapplicable authorization, Critical Risk Acceptance under a properly authorized adapted policy, and attempts to represent a non-passing result as Pass. This authorizes future invariant/test obligations, not their implementation or executed results.

### Rationale and illustrative distinctions

| Situation | Gate / operational consequence |
| --- | --- |
| Known mandatory independent review violation, remediation legitimately authorized | Fail remains; bounded remediation permitted |
| Deployment governed by an actual binding requirement for validation Pass | Non-passing/unevaluated specification cannot satisfy that deployment requirement via Proceed Authorization |
| Default policy with an unresolved substantiated applicable Critical defect | Non-waivable blocker; Risk Acceptance cannot satisfy blocking condition |
| Exceptional Critical residual risk explicitly permitted by pre-authorized applicable adapted policy, heightened assessment and authorized acceptance established | Risk eligibility can satisfy that policy's acceptance condition; Pass only if all independently applicable mandatory conditions satisfied; operational permission remains separate |
| Policy-permitted risk acceptance but no authorization for proposed activity | Acceptance does not itself permit the activity |

The examples describe policy semantics, not actual permissions or executed evaluations. D23 resolves [historical-finding]'s ambiguity by confirming interpretation A for epistemic conditions and retaining the hard limit on activity prohibited by binding constraints. It clarifies adapted-policy flexibility without retroactively weakening D10, D18 or an earlier run's validation policy. The original classification and severity dissent remains historical evidence.

### Boundaries and handoff

Apply D23 when proposing B2 changes to EPI-01/07, ADJ-02/07 and related decision records, VAL-01/03/04/05/08/09/11/12, VAL-I5 and associated handoff/authorization and conformance contracts. Preserve D18 policy integrity, D19 successor evaluation, D20 gate semantics, D21 severity safeguards and D22 dissent preservation. This resolves the policy design question, not the corrective resolution of [historical-finding].

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) now has the D20–D23 prerequisite inputs. The full matrix remains a separate decision.
- Reconsider if evidence, authority, governing constraints, risk interactions or counterexamples expose unaddressed justification/permission boundaries. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D24 — Issue #24: Minimum default coverage adequacy (comment `8158851163`, `updated_at=2026-12-28T17:39:43Z`, `author=grove`, `source_body_sha256=0af760f082acda20483f6c3de44363687f8a9b2b32a797e09001ec0c134f8abd`)

## Resolution — Minimum default coverage adequacy (D24)

**Decision:** Adopt a minimum combined scope-unit coverage floor under the Default Validation Policy: every applicable mandatory review obligation receives at least one evidenced substantive examination across the independent review, with justified non-applicability for genuinely inapplicable obligations. Enumerate semantic review units and material cross-cutting examination obligations, distinguish intended versus actual examination and omitted versus unestablished coverage, independently reconcile actual coverage against the applicable policy and scope, and permit justified compositional successor coverage under D19. Preserve truthful bounded assurance; coverage is not proof of defect detection completeness, a Cartesian-product exercise, or a numeric correctness score.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #24. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/f3f1b047e5097b46e2fce844339fba878a12e610/GLOSSARY.md) (blob `98cd1ea0af561c4d878af46aeb8b424c001c7499`). Earlier approved glossary rounds: [b8fe54c](https://github.com/grove/counterspec/commit/b8fe54c5182e5bbc0a9b59fcefc285ec4d6a319c) and [bf5a561](https://github.com/grove/counterspec/commit/bf5a561173b2f8534411034e4a24aba5f7e456b2).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Extends [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408) VAL-07, clarifies [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410) and [D09 — Evaluation methodology](https://github.com/grove/counterspec/issues/9#issuecomment-8152664222); respects D02/D04/D05 scope, taxonomy and independent-review foundations, [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D17](https://github.com/grove/counterspec/issues/17#issuecomment-8157679066), [D18](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251), [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761) and [D23](https://github.com/grove/counterspec/issues/23#issuecomment-8158616008). The historical the prior review run [[REDACTED-GATE]]([REDACTED-HISTORICAL-URL]) and [Coverage Matrix]([REDACTED-HISTORICAL-URL]) are run-specific precedents, not an already-established universal default floor. Preserve [historical-finding]'s classification, evidence and [REDACTED] rationale.

### 1. Minimum coverage foundations (Q1–Q4)

- **Q1:** The Default Validation Policy requires at least one substantive applicable examination of each applicable mandatory review obligation across the combined review. Account for every identified mandatory obligation by established examination or justified non-applicability where genuinely inapplicable. Merely reporting an applicable mandatory unexamined obligation cannot establish Pass.
- **Q2:** Use independently examinable semantic Review Units rather than arbitrary sentences or sections; account for requirements, invariants, assumptions, constraints, definitions, acceptance criteria and material dependencies/relationships. Reuse suitable existing identifiers or provide traceable anchors for natural-language material without requiring pre-conversion to a formal schema. Group units only where examination remains substantive and traceable; inventory granularity must not conceal material unexamined obligations.
- **Q3:** Review Scope Inventory extends beyond written requirement identifiers: account for material cross-section relationships, specification-wide constraints, missing requirements/scenarios/progress properties, boundaries and dependencies. Examine missing or cross-cutting behavior through appropriate methods even when an absent item has no existing identifier. No exhaustive arbitrary pairwise enumeration is mandated.
- **Q4:** The floor is combined coverage, not per-critic Cartesian coverage. Retain at least two eligible independent non-author critics on the shared baseline and consideration of all five defect families for a general-purpose default review, with appropriate defect-class coverage/methods and justified exclusions. No requirement to examine every unit against every class, every unit by each critic, or to double-examine every unit beyond the applicable policy's minimum and independently required obligations. Stronger policy requirements remain applicable.

### 2. Establishing actual coverage (Q5–Q8)

- **Q5:** A Substantive Examination identifies the unit or obligation and appropriate examination method, investigated question/property/potential defect, relevant evidence or independently examinable reasoning and observed outcome, limitations and completion status. Reading, acknowledging, generic assertions or checklist completion alone do not establish substantive examination. No finding is required for an examination to count; meaningful no-finding results remain traceable. Do not require private reasoning or mandate raw transcripts as the only evidence format.
- **Q6:** Establish a Review Scope Inventory and coverage mandates before examination; preserve the original plan and record traceable additions or refinements when material new relationships, omissions, dependencies and obligations emerge. Do not remove mandatory review obligations silently to avoid cost, difficulty or unfavorable outcomes. Apply D18 to policy or material assurance-context changes and reassess affected scope under D19 as applicable; planned and actual coverage remain distinct.
- **Q7:** Require explicit justified Coverage Exclusions and non-applicability determinations, distinguishing genuinely inapplicable obligations, material beyond an explicitly bounded scope, and applicable unexamined material. Exclusions must be consistent with authorized scope, policy and claim; cannot silently shrink mandatory whole-specification scope. Non-applicability is not examination, and Not examined is not Not Applicable.
- **Q8:** Distinguish Coverage Gap (established absence of required substantive examination) from Coverage Evidence Gap (insufficient evidence of required actual coverage). An established omitted applicable mandatory examination entails a violated coverage condition; insufficient establishment entails Unresolved absent an established mandatory violation; evidenced substantive examination meeting the requirement entails satisfaction of that requirement even if no defects discovered. Preserve failed, incomplete, no-finding and missing attempts as distinct; a failed attempt may supply usable evidence but does not automatically discharge outstanding mandatory examination obligations. Apply D17 and D20; report all remaining limitations.

### 3. Adequacy, revalidation and conformance (Q9–Q12)

- **Q9:** The Validation Evaluator independently reconciles the actual evidenced coverage against the applicable Review Scope Inventory and coverage/independence requirements, examining inventory completeness and granularity, actual substantive methods/evidence, relevant attempt and role provenance, exclusions and outstanding gaps. Apply D16; a self-reported coverage checklist is useful evidence but not sufficient by itself. The logical coverage assessment need not be a new separately instantiated role or a duplicate of every initial examination.
- **Q10:** Permit a justified composite of applicable predecessor evidence and fresh successor examinations to meet the floor under D18/D19. Reconcile the entire applicable successor inventory, including changed units and affected relationships/dependencies, with a Composite Coverage Record. Evidence applicability must be established; prior evaluations or counts do not transfer automatically. Address uncovered or inadequately evidenced obligations by additional examination, broadening or rerunning where required. Apply independent delta-review and correction-verification rules; standalone focused review does not establish whole-specification assurance.
- **Q11:** The Default Validation Policy's minimum floor remains mandatory under that policy. An explicitly authorized, pre-established Adapted Validation Policy can specify different coverage requirements for a justified Assurance Context under D18/D23, preserving foundational integrity, truthful limitations, applicable constraints and claims bounded by established scope/examination. No post-review relaxation for an unchanged material assurance context. Risk Acceptance or Proceed Authorization cannot substitute for missing mandatory coverage under the applicable policy. Do not use a narrower or weaker examination to claim assurance beyond its established bounds.
- **Q12:** Specify minimum coverage adequacy as an explicit validation invariant, with conformance tests covering omitted mandatory units, insufficient evidence of examination, substantive no-finding results, justified non-applicability, over-coarse inventory groupings, missed cross-cutting relationships, valid compositional coverage, and a focused review improperly claiming whole-specification assurance. Coverage counts/percentages aid accounting when units and denominators are clear, but never constitute a correctness or detection completeness score. Distinguish protocol examination coverage from empirical Defect-Class Coverage in D09's evaluation metrics. This authorizes future invariant/test obligations, not implementation or an executed conformance result.

### Rationale and illustrative cases

| Coverage evidence for applicable scope/policy | Coverage condition implication |
| --- | --- |
| A mandatory review unit demonstrably omitted, even if all other units examined | Violated; Fail under D20 |
| A required examination reportedly occurred, but substantive coverage cannot be established | Unresolved, absent another established mandatory violation |
| An applicable obligation received evidenced appropriate substantive examination and no finding was discovered | That examination obligation can be established satisfied; no claim of defect absence |
| A genuinely inapplicable obligation is explicitly justified and accounted for | Not applicable, not examination coverage |
| All applicable obligations met through valid composite evidence | Coverage condition may be established satisfied; evaluate all other mandatory conditions independently |

[REDACTED: historical review-run coverage count summary — normative coverage rule is stated in the Q-clauses above.]

### Boundaries and handoff

Apply D24 when proposing B2 changes to PRO-04/06/07 and PRO-I6, VAL-01/07/09 and applicable validation invariants, Review Scope Inventory, review/coverage and Validation Record contracts, D19 composition and evaluation/conformance contracts. Preserve original decisions and [historical-finding]'s [REDACTED] qualifications.

- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) can use the established coverage adequacy semantics as a distinct mandatory condition, not a replacement for the D20–D23 finding-risk and authority inputs. #24 is related/non-blocking; its resolution does not change the dependency graph.
- Reconsider if new evidence, changed authority/context, counterexamples to semantic scope inventory or evidence of coverage accounting bypasses invalidate the assumptions. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D25 — Issue #25: Deterministic validation blocking matrix (comment `8159015217`, `updated_at=2026-12-28T17:45:52Z`, `author=grove`, `source_body_sha256=032a0759b4b138c0b03be04048ed3675cdac5a8e99251cdd0e202fd26d4ba1c9`)

## Resolution — Deterministic validation blocking matrix (D25)

**Decision:** Adopt a total, ordered condition-level Validation Blocking Matrix over applicable finding support, severity, verified resolution, remaining risk, policy eligibility, acceptance applicability and authority, with explicit outcomes for material uncertainty and contested assessments. Aggregate independently assessed individual and cumulative risk conditions together with all other mandatory conditions using VAL-02: established mandatory violation → Fail; absent violation, unestablished mandatory satisfaction → Unresolved; every applicable mandatory condition established satisfied → Pass. Preserve framing invariance, non-waivable integrity, severity governance, dissent, bounded authorization, independent assessment and coverage adequacy. Determinism applies to consequences of established inputs, not to automatic certainty about the inputs themselves.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #25. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/e03de03d5684e5eea428868b5402f8a94bc637b2/GLOSSARY.md) (blob `c8e5f333adac7c910b05797afb150287ef217230`). Earlier approved glossary rounds: [c0b0329](https://github.com/grove/counterspec/commit/c0b0329149e12b1d7f37dd44eae39e98bd35edba) and [f79732e](https://github.com/grove/counterspec/commit/f79732eb31d6bd3edc875241adbccbb41707da6e).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D04 — Defect taxonomy](https://github.com/grove/counterspec/issues/4#issuecomment-8151654445), [D06 — Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888), [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), particularly VAL-05 and VAL-06. Synthesizes [D20 — Grounding gaps and gate outcome semantics](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761), [D21 — Severity assessment authority and disputes](https://github.com/grove/counterspec/issues/21#issuecomment-8158288329), [D22 — Reasoned dissent and evidence-conflict handling](https://github.com/grove/counterspec/issues/22#issuecomment-8158443169), [D23 — Proceed authorization and non-waivable constraints](https://github.com/grove/counterspec/issues/23#issuecomment-8158616008). Applies [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D18](https://github.com/grove/counterspec/issues/18#issuecomment-8157813251), [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173) and [D24](https://github.com/grove/counterspec/issues/24#issuecomment-8158851163) for distinct assessment independence, policy, successor and coverage conditions. Preserve all historical evidence, judgments and original dissent.

### 1. Matrix foundations and precedence (Q1–Q4)

- **Q1:** The matrix determines condition-level risk eligibility, not the aggregate gate directly. Independently assess all applicable mandatory coverage, independence, integrity, authority, adjudication, revalidation and other conditions. Even entirely satisfactory finding-risk assessments cannot waive a separate mandatory failure or uncertainty.
- **Q2:** Bind assessment to exact snapshot, Assurance Context and authorized policy/version. Inputs include applicability (applicable, non-applicable, unestablished), evidential state (substantiated, refuted, insufficient, unassessed), severity (Critical, High, Medium, Low, Unknown and contests), actual resolution/verified correction, remaining individual and interacting risks, materiality, policy permission, actual valid risk acceptance/authority/conditions, and disposition. Treat missing/contested inputs explicitly; disposition is not support or resolution, and Severity is consequence if valid, not confidence.
- **Q3:** Establish applicability, refutation and verified correction before applying severity-based residual-risk requirements. Demonstrably non-applicable claims receive justified exclusion; refuted claims have no blocking contribution from that claim; verified correction on the applicable snapshot removes the corrected defect's blocking contribution, not other residual risk, independently applicable verification obligations, credible dissent or regression. A proposed, implemented-but-unverified or historically corrected change does not automatically discharge current obligations; assess actual evidence of the remaining concern under D19.
- **Q4:** A demonstrably unsatisfied mandatory risk requirement is Violated even if an authorized future decision or remedy could satisfy it. For an established uncorrected applicable Medium defect requiring correction or permitted acceptance, known absence of both treatments is a violation; insufficient establishment of treatment status is Unresolved absent an established violation; valid policy-permitted acceptance may satisfy the risk requirement. Awaiting a human decision, deferral or administrative workflow state is not an epistemic state and does not alter that distinction.

### 2. Severity and evidential-state matrix (Q5–Q8)

**Q5 — Default treatment of established applicable, substantiated, uncorrected defects.** Apply the same applicability/support/resolution qualifiers to every severity category. For each actual applicable treatment obligation:

| Severity | Required treatment for default risk eligibility | Established absence of required treatment | Required satisfaction unestablished and no demonstrated violation |
| --- | --- | --- | --- |
| Critical | Verified correction; no default risk acceptance exception | Violated | Unresolved |
| High | Verified correction or expressly permitted, valid authorized Risk Acceptance | Violated | Unresolved |
| Medium | Verified correction or policy-permitted, valid authorized Risk Acceptance | Violated | Unresolved |
| Low | Appropriate justified documented disposition; any remaining material risk requires policy-permitted valid acceptance | Violated | Unresolved |
| Unknown | Assess consequences, materiality and policy-relevant severity uncertainty; establish applicable treatment rather than assume Low | Violated when an independently established mandatory requirement is unsatisfied | Unresolved when uncertainty prevents establishing required treatment |

Where actual required treatment is established satisfied, the corresponding risk contribution is Satisfied; this does not establish satisfaction of other conditions. Exceptional Critical Risk Acceptance under a separately and validly adapted policy follows D23's heightened safeguards; not the default rule. An earlier run's validation policy permits neither Critical nor High residual risk acceptance and is unchanged.

**Q6 — Insufficient and unassessed claims.** An applicable credible material Critical hypothesis with insufficient evidential support that prevents establishing mandatory satisfaction remains Blocking Uncertainty under the default policy; no acceptance may waive that mandatory condition. It is neither automatically a substantiated Critical defect nor evidence of satisfaction. For other credible material insufficient/unassessed hypotheses preventing satisfaction, assign Unresolved absent established violation; permitted uncertainty acceptance can satisfy specifically permitted risk requirements only with applicable evidence/authority and without bypassing independently mandatory verification. An unsupported speculative concern established not to threaten mandatory satisfaction is not independently blocking. An unassessed material concern prevents satisfaction where relevant; an established omission of a mandatory assessment is a violation independently of the unassessed claim's hypothetical truth. Preserve unresolved evidence, objections and meta-level concerns; D20 distinguishes established grounding obligations from unestablished premises.

**Q7 — Persistent Unknown or contested severity.** Do not silently map Unknown to Low or choose a rating by vote/risk appetite. Policy-Relevant Severity Uncertainty prevents a nonblocking determination where it makes applicable treatment unestablished. If the exact ordinal label remains contested but all reasonably supported ratings entail the same established policy treatment, decide that treatment without forcing consensus on the label and preserve the dispute. Under an earlier run's validation policy a credible High/Medium dispute may prevent establishment of acceptance eligibility, whereas an established uncorrected Critical/High defect remains blocking where neither rating permits acceptance. Unsupported allegations of higher severity do not automatically block. Apply D21 independent challenge/downgrade confirmation and D22 dissent assessment.

**Q8 — Deferred Low defects.** Low severity and administrative deferral do not discharge material risk. Established absence of remaining material risk with justified disposition satisfies that risk treatment; valid policy-permitted acceptance of remaining material risk can satisfy it; known material residual risk without required valid acceptance violates it; unestablished materiality or required acceptance entails Unresolved absent established mandatory violation. An appropriate disposition remains independently required. Preserve the distinction between severity, materiality, priority, disposition, risk and actual correction.

### 3. Composition, totality and conformance (Q9–Q12)

- **Q9:** Require both Risk Acceptance Eligibility (policy/constraint permission) and Risk Acceptance Applicability (actual valid acceptance for the snapshot, Assurance Context, policy, authority, risk, conditions and mitigations). Check restrictions, validity, expiry and applicability. For an established obligation requiring acceptance, known lack of applicable valid acceptance or established invalidity entails Violated if no other required treatment is established; uncertain applicability entails Unresolved absent established violation. Valid acceptance can satisfy the permitted risk requirement only; it does not establish truth, verified correction or independent mandatory condition satisfaction. Apply D18/D19/D23; operational permission is not Risk Acceptance.
- **Q10:** Assess individual and cumulative/interacting residual risk explicitly under VAL-08, avoiding duplicate counting of the same risk. Individually accepted risks may be unacceptable together. Established combined violation yields Violated; unestablished required combined acceptability yields Unresolved absent violation; established combined acceptability yields Satisfied. Preserve limitations and changes that trigger reassessment.
- **Q11:** Implement a total ordered decision rule over admissible inputs, with explicit uncertainty handling and condition-level rationale, not only isolated severity rows. The canonical procedure below supplies the required precedence; assess each independent obligation and preserve all established violations and uncertainties. Inapplicability of one claim, refutation or correction does not exempt independent applicable obligations.
- **Q12:** Specify completeness, consistency, framing invariance and non-vacuity as matrix conformance requirements. Test every logically admissible combination of relevant inputs, including Critical/High blockers, unaccepted Medium/deferred Low, insufficient/unassessed material claims, persistent Unknown and contested severity, refutation/non-applicability/verified correction, invalid/missing/expired acceptance, cumulative risk, independent condition violations with acceptable findings, empty lists and inconsistent assessment records. Repeated equivalent evidence/obligations/authority/context must produce equivalent assessed consequences; do not force uncertain inputs into certainty or silently default to satisfaction. This authorizes future invariant/test requirements, not implementation or executed tests.

### Canonical ordered risk-assessment and gate rule

| Order | Established case for the obligation | Assessment / consequence |
| --- | --- | --- |
| 1 | Demonstrably non-applicable claim or obligation | Justified Not Applicable for that claim/obligation only |
| 2 | Claim refuted or defect verified corrected on applicable snapshot | No remaining blocking contribution from that claim or corrected defect itself; assess residual risk, credible dissent and independent obligations separately |
| 3 | Applicable mandatory risk requirement demonstrably violated, including the Q5–Q9 treatments or a demonstrated combined risk violation | Violated |
| 4 | Required satisfaction unestablished, including material applicability, support, severity, actual correction, acceptance or cumulative-risk uncertainty, absent established violation | Unresolved |
| 5 | All applicable requirements for this assessment established satisfied | Satisfied |

For each identified obligation, account for applicable support, severity and actual residual-risk treatment using Q5–Q10. If evidence is incomplete or apparently inconsistent, investigate and assess material conflicts rather than treating a stale label, duplicate, unverified correction or unsupported dismissal as evidence of satisfaction. Preserve established mandatory violations even when other assessments are unresolved. Create or reference a Risk Eligibility Record for the individual/combined condition assessments, inputs, policy rules, evidential rationale, acceptance determinations and preserved limitations. The evaluator applies D16 assessment independence and D22 substantive dissent assessment. No mathematical or numerical correctness score is derived.

For an actual gate evaluation, aggregate **all applicable mandatory conditions**, not only findings:

| Assessment pattern | Validation Result |
| --- | --- |
| At least one mandatory condition established Violated | Fail (report remaining violations and uncertainty) |
| No established mandatory violation, but at least one applicable mandatory condition unestablished | Unresolved |
| All applicable mandatory conditions established satisfied, with exclusions justified | Pass |

An empty finding list does not establish complete applicable risk accounting or satisfaction of required coverage/independence/other conditions; avoid vacuous passing. Not evaluated is distinct from Unresolved and remains the status until evaluation. Qualified Pass is Pass bounded by actual policy/assurance context, not a fourth result or a pass despite pending mandatory conditions.

### Boundaries and handoff

Apply D25 when proposing B2 changes to VAL-02/05/06/08/09/12, applicable validation invariants, FND-01/03/04 and ADJ-04/07 and associated risk, decision, revalidation and conformance contracts. Address all five [historical-finding] omissions: waivable substantiated defects awaiting human decisions, uniform applicability/support/resolution qualifiers, Critical + Insufficient, persistent Unknown, and Low + Defer. D24's coverage condition remains distinct; D23's permission to proceed is not a gate result; D18 bars policy relaxation after seeing findings for unchanged assurance context.

- [Normative language and requirement modality](https://github.com/grove/counterspec/issues/26) remains a separate related decision; do not preempt its authority/modality rules.
- Reconsider when new evidence, authority, risk interactions, policy evolution or matrix counterexamples reveal a missing or inconsistent outcome. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D26 — Issue #26: Normative language and requirement modality (comment `8159220247`, `updated_at=2026-12-28T17:53:33Z`, `author=grove`, `source_body_sha256=bcbbac48f68228613508cb6808081e5328b09a20efb917a539075ec4c6c33411`)

## Resolution — Normative language and requirement modality (D26)

**Decision:** Adopt an explicit Normative Drafting Convention in SPECIFICATION.md §0.2 which recognizes unambiguous normative prose and required-property tables, prefers explicit modal keywords where needed for clarity, and distinguishes modality, applicability, acceptance and authority. Preserve the authorized meaning of provisions; do not mechanically convert all unmarked prose or invariant rows to uppercase MUST. Require traceable modality assessment and migration, eligible independent non-author verification of semantic equivalence under D19, and an explicit normative-integrity property with conformance tests.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #26. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/275054bf14768e156f66dea739c4f2d5b4806c00/GLOSSARY.md) (blob `c900f9ed3eac9ad11fc7db69a75019e1ee940ccc`). Earlier approved glossary rounds: [0569e90](https://github.com/grove/counterspec/commit/0569e900732fc76bf11e8476842afb7358f08a9b) and [eff0285](https://github.com/grove/counterspec/commit/eff0285ee9e911a8c19db1ffa8e403c627ed4f34).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D02 — Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242), [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410) and [D10 — Validation gate](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), with D04/D06/D08 implications; applies [D16](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761), [D24](https://github.com/grove/counterspec/issues/24#issuecomment-8158851163) and [D25](https://github.com/grove/counterspec/issues/25#issuecomment-8159015217). Historical decisions and original review evidence/classification/severity dissent remain traceable. [historical-finding]'s 96/114 (84.2%) requirement groups without uppercase MUST/MUST NOT and 52/52 invariant rows without those tokens are historical drafting observations, not proof that all such provisions lack normative force.

### 1. Normative foundations (Q1–Q4)

- **Q1:** Retain ordinary normative prose. An unambiguous, unqualified imperative in an applicable normative requirement clause (e.g., preserve original findings and their provenance) expresses a mandatory obligation even without uppercase MUST. Prefer explicit modal keywords where helpful; no wholesale uppercase normalization is required. Meaning, scope, qualifiers and actual authority govern, not typography alone.
- **Q2:** Define local modality meanings: MUST (mandatory obligation), MUST NOT (mandatory prohibition), SHOULD (recommended behavior), SHOULD NOT (recommended avoidance), MAY (permitted choice). Equivalent unambiguous lowercase usage in a normative context has the same normative force. Context determines function: descriptive possibility (e.g., an external service may be unavailable) is not permission; capability is not authority. Preserve explicit qualifications and do not use keyword matching alone to establish the modality.
- **Q3:** Apply the default mandatory reading only to clearly normative obligations. Distinguish normative provisions from definitions, goals, assumptions, descriptive claims, rationale, examples, illustrative schemas and other informative material; authoritative definitions govern agreed meanings but do not automatically introduce a separate action obligation. A statement's location or formatting alone does not convert it into a new requirement. Evaluate descriptive claims and assumptions with evidence, and trace requirements to applicable authority.
- **Q4:** An accepted invariant expresses a mandatory required property throughout its applicable scope (including safety or progress properties as appropriate); a table explicitly headed Required property suffices, without repeating MUST in each row. Legitimate applicability conditions constrain the invariant's scope; discretionary exceptions cannot undermine the declared guarantee. An invariant proposal remains distinct from an accepted invariant, and any actual change to an authorized invariant's guarantee requires appropriate authority.

### 2. Qualifiers, exceptions and authority (Q5–Q8)

- **Q5:** Treat Applicability Qualifiers separately from Requirement Modality. MUST after a material change is mandatory conditional on material change; MUST where feasible is mandatory when the relevant feasibility condition is established; SHOULD where feasible remains a qualified recommendation; MAY is permission in its applicable scope. Terms such as where applicable, where practical/feasible, when material and within scope constrain application without automatically weakening modality. Material claims of non-applicability or infeasibility require examinable rationale; unresolved material intent/conditions require evidence or applicable human determination, not invented discretion.
- **Q6:** A permission operates within actual scope and authority and cannot cancel an independent applicable obligation, disclosure restriction or binding constraint. An explicitly bounded Normative Exception to a mandatory provision must be grounded in applicable authorization, not convenience or agent preference. A departure from SHOULD/SHOULD NOT may be justified by circumstances; material departures should remain explainable and auditable. Do not treat a recommendation as MUST solely because its departure warrants explanation, or treat permission alone as operational authorization.
- **Q7:** Resolve Modality Conflicts using applicable source authority, authorized intent, scope and conditions, rather than capitalization or document ordering. Distinguish explicitly authorized exceptions, provisions in different contexts, simultaneous contradictory obligations, and ambiguity from consolidation/editorial wording. Neither uppercase keywords, later text, nor greater apparent specificity automatically establishes precedence or supersession; trace any actual exception/supersession to authority. Record genuinely unresolved material intent for human decision; investigate evidential/logical disputes using D22.
- **Q8:** Requirement Modality is independent of Acceptance Status. Proposed MUST expresses a proposed mandatory obligation, not authorized intent; accepted MUST is binding within applicable scope; accepted SHOULD remains a recommendation, and accepted MAY remains a permitted choice within authority. Preserve distinct source statements, interpretations, modality, applicable conditions and acceptance status under D02. #29 separately determines the full Acceptance Status state model.

### 3. Drafting, migration and conformance (Q9–Q12)

- **Q9:** Clarify §0.2's Normative Drafting Convention: mandatory obligations may use MUST or unambiguous normative imperative; prefer MUST NOT, SHOULD, SHOULD NOT and MAY for explicit prohibitions, recommendations, recommended avoidance and permissions where ambiguity is likely; invariants are explicitly designated required properties; informative material is clearly distinguishable. Preserve qualifiers, negation and scope. Aim for semantic clarity rather than global capitalization uniformity.
- **Q10:** Assess affected provisions during migration against original authorized decisions and preserve stable IDs and decision links where appropriate. Use a Modality Migration Record to distinguish (i) potentially semantically equivalent editorial clarification requiring verification, (ii) an established divergence from an authorized decision requiring an authorized fidelity correction, (iii) genuinely unresolved normative intent requiring a human decision. Do not mechanically rewrite all 96 unmarked groups or 52 invariant rows as MUST; that could introduce obligations, erase permission or strengthen recommendations. The inventory and assessment identify intended meaning, evidence, links, material changes and pending decisions; no implementation or revision execution is implicit in this decision.
- **Q11:** Apply D19 semantic Change Impact Assessment and substantive eligible non-author assessment to modality revisions, including claimed editorial equivalence. Examples: preserve findings → MUST preserve findings may be equivalent depending on authorized context; SHOULD investigate → MUST investigate strengthens an obligation; MUST document → SHOULD document weakens it; MUST examine applicable items → MUST examine all items may expand scope. Even capitalization-only changes must be assessed where context can affect meaning. A change is editorially immaterial only upon established semantic equivalence. Material or unestablished changes receive applicable delta review/revalidation; preserve the earlier baseline and historical records, and no automatic transfer of assurance.
- **Q12:** Require preservation of authorized normative force as an explicit specification integrity property and conformance tests for unmarked mandatory obligations, descriptive lowercase modal usage, required-property invariant tables, conditional obligations and bounded exceptions, recommendations vs mandatory obligations, permissions constrained by other rules, unaccepted proposed MUST, and silent strengthening/weakening. Apply D25's condition-first gate consequences: a departure from a recommendation does not by itself establish mandatory violation absent an independently applicable violated mandatory obligation. Tests must examine semantic classification and traceability, not merely token counts. This authorizes the future integrity/conformance obligation, not executed revision or tests.

### Canonical drafting examples and migration boundary

| Text in applicable context | Interpretation |
| --- | --- |
| Preserve original Source Statements. | Mandatory when clearly an authorized normative imperative |
| MUST NOT fabricate missing evidence. | Mandatory prohibition |
| SHOULD investigate where feasible. | Qualified recommendation, not unconditional mandatory obligation |
| MAY conduct authorized investigation. | Permission constrained by actual mandate |
| An external service may be unavailable. | Descriptive possibility, not permission |
| Required property: incomplete or failed examination cannot be represented as completed coverage. | Mandatory invariant within declared scope |
| A proposed requirement uses MUST. | Proposed mandatory modality; acceptance not established |

Choose the explicit prose-compatible §0.2 clarification recommended in the referral, with methodical assessment of affected provisions, rather than an indiscriminate uppercase rewrite. The migration must preserve original normative force and identify cases of real semantic change. The 18/114 uppercase MUST/MUST NOT presence statistic and 52 invariant rows are useful prompts for assessment, not a conformance threshold or automatic proof of missing obligation.

### Boundaries and handoff

Apply D26 when proposing B2 changes to §0.2, Appendix A and affected MOD/PRO/ADJ/VAL and other normative requirement groups/tables, preserving traceability to applicable original decisions D02–D13 and subsequent decisions, and applicable modality/acceptance/coverage/verification records. Follow D19/D24 for coverage and revalidation of cross-cutting changes. This resolves [historical-finding]'s drafting-convention design question without implicitly revising any other authorized obligation.

- [Acceptance status state model](https://github.com/grove/counterspec/issues/29) can use the separation of acceptance and modality; its state model remains separate.
- [Deterministic validation blocking matrix](https://github.com/grove/counterspec/issues/25) remains closed and applies its condition-first rules to correctly established normative obligations; no dependency changes.
- Reconsider if material evidence, competing authoritative interpretations, changes to drafting/representation or conformance counterexamples reveal unaddressed modality ambiguities. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D27 — Issue #27: Held-out evaluation storage boundary (comment `8159359239`, `updated_at=2026-12-28T17:58:48Z`, `author=grove`, `source_body_sha256=9a73781b4c295a245f349e1012afbc1d8649d54876c8f5fad7f9c7e3bce7a99f`)

## Resolution — Held-out evaluation storage boundary (D27)

**Decision:** Explicitly partition CounterSpec's publishable evaluation assets from active protected held-out cases and separately restricted Reference Assessments. Require actual enforceable storage and exposure boundaries, scoped evaluation custody, controlled case disclosure, safe public/restricted exact version manifests, feedback isolation across comparative runs, contamination assessment, recorded corpus retirement and authorized publication review. Preserve scientific transparency, comparability, exposure history and bounded reproducibility claims without requiring any particular storage vendor or assuming impossible certainty about prior exposure.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording the decision and closing #27. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/e595c1e55b24e5fd747d0dfd70cff26a9c8e414f/GLOSSARY.md) (blob `47a66e5c31c829e301cc9d0abe9db319a08c1418`). Earlier approved glossary rounds: [45d6eee](https://github.com/grove/counterspec/commit/45d6eee6aec95f2b04b38c7d90fa4e778623e4dc) and [e70717c](https://github.com/grove/counterspec/commit/e70717c2fad2cfea97f5855df8049f74346c8827).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D09 — Evaluation methodology](https://github.com/grove/counterspec/issues/9#issuecomment-8152664222) and [D12 — Portability](https://github.com/grove/counterspec/issues/12#issuecomment-8153430660); respects [D15 — Disclosure boundaries](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611), [D17 — Context isolation evidence thresholds](https://github.com/grove/counterspec/issues/17#issuecomment-8157679066) and applicable authority and independence safeguards. Preserve [historical-finding]'s narrowed omission: earlier baseline already contains explicit guards in §0.2, EVA-02/03/I1, POR-09/13 and defers corpus construction in §13.1. This is clarification of storage/publication partition, not a finding that benchmark data were actually published or that existing D09 safeguards were absent.

### 1. Storage and publication boundaries (Q1–Q4)

- **Q1:** The public monorepo's illustrative `evaluation/` directory may contain publishable methodology, runners/tooling, development and pilot assets and authorized retired/archived fixtures when disclosure will not compromise active held-out evaluation. Publication remains subject to applicable licensing, confidentiality and authority. Active held-out corpora and unreleased reference answers may not enter public repository history or public distribution artifacts.
- **Q2:** Maintain distinct access boundaries for active case material and Reference Assessments. Withhold active cases before controlled execution; disclose the assigned case subject/context and authorized evidence to evaluated reviewers only under established experimental conditions after freezing configurations and criteria. Reference answers, target defects, answer-bearing annotations and equivalent materials remain withheld from evaluated reviewers during evaluation; authorized independent assessors may access references as needed without disclosing them to reviewers. Preserve fair case/context access and the relevant assessment blinding boundary.
- **Q3:** Keep originating case families and related defective/corrected/mutated variants within the same D09 partition; prevent indirect leakage from development or pilot data into held-out cases. Public CounterSpec project history is dogfooding evidence, not a genuinely blind held-out corpus. Disclose relevant prior exposure and known or possible dependence on public context rather than asserting new answer isolation from renamed or repackaged material.
- **Q4:** Require an enforceable Evaluation Storage Boundary without mandating a vendor, repository type, directory name or service. A separate access-controlled repository, restricted artifact storage or isolated local evaluation workspace may suffice if actual applicable exposure/access controls are established. Role instructions, directory labels or omission from a checkout alone are not evidence of protection. Active withheld material must not be accessible through public repository history, release bundles, or other publicly accessible derivative artifacts.

### 2. Custody, access and evidence integrity (Q5–Q8)

- **Q5:** Designate an Evaluation Custodian logical responsibility for authorized custody, access control and disclosure. Apply least privilege: development/tuning agents do not receive active cases or answers; evaluated reviewers receive only the authorized assigned case under controlled execution and no reference answers; independent assessors receive the case/reference material needed for assessment; custodians receive scoped access necessary for custody. No fixed staffing model or dedicated service is mandated. Participants exposed to protected material must not use that knowledge for tuning configurations subsequently evaluated on the same held-out corpus. Maintain assessment independence and relevant role/exposure records.
- **Q6:** Require positive Answer Isolation Evidence appropriate to actual evaluation exposure channels (workspace/repository, tools and external evidence access, session context, record sharing, caches, logs, prior evaluation artifacts and feedback). Separate storage is necessary but does not itself establish actual isolation. Provide comparable authorized subjects/context/evidence access under the experimental design, disclose controls and limitations, and bound claims by established evidence consistent with D17. Unknown prior training exposure or other unobserved exposure must not be presumed absent.
- **Q7:** Preserve exact benchmark and reference identities/versions, partition/family mappings and relevant custody/access history in a Protected Evaluation Manifest. Public methodology/manifests may include safe configuration metadata, opaque corpus identifiers and non-disclosing integrity commitments where authorized and assessed as safe. Do not reveal case identities, target defect locations, answers or answer-bearing information through metadata, filenames, counts, identifiers or commitments. Preserve full traceability under controlled access and disclose limits on public reproducibility. No mandate for a specific manifest format, hash scheme or cryptographic implementation.
- **Q8:** Protect evaluation material and feedback across comparative runs for the relevant held-out exposure boundary, not merely until the first reviewer finishes. Freeze configurations and criteria before held-out assessment, preserve original outputs, and keep reference answers, detailed scores, discovered defects and assessor feedback unavailable to later evaluated configurations where exposure could bias comparison. Record intentional exposure in the experimental design and assess its implications; repeated use of a case by independently frozen configurations under established controls can be legitimate, but tuning from its answers invalidates an equivalent answer-withheld comparison. Preserve relevant original outputs and contribution history.

### 3. Contamination, retirement and publication (Q9–Q12)

- **Q9:** A credible suspected or established Evaluation Contamination Incident requires explicit assessment of affected cases, related case families, roles, configurations, runs and claims; preserve exposure history, affected results and justification for restrictions/exclusions. Investigate credible suspicion and restrict affected claims; do not claim unaffected held-out validity for established compromised cases or runs. Where appropriate, pause affected work, replace compromised cases and perform an identified fresh controlled experiment. Preserve unfavorable, failed and inconclusive outcomes; do not selectively discard adverse results under the pretext of handling contamination.
- **Q10:** Record Corpus Retirement from protected held-out use for the identified evaluation purpose before publication that compromises protection. Completion of one comparison alone does not permit disclosure if an active or planned protected comparison still depends on withholding. Preserve version, case-family and exposure history, and limitations on future use. Once exposed, moving material into private storage or deleting public copies cannot restore its genuinely withheld status for affected evaluation contexts. Retired public fixtures may support development, pilots, reproducibility or explicitly exposed comparisons, not be relabeled as fresh blind material.
- **Q11:** Perform Evaluation Publication Review for proposed releases against authorization, confidentiality, remaining active held-out boundaries and scientific transparency. Publish methodology, configuration information, results (including unfavorable/inconclusive findings) and reproducible artifacts where legitimately possible. Delay or redact detailed case-level results, logs, counterexamples, references and answer-bearing derivatives where necessary to avoid exposing remaining active evaluations. Do not withhold adverse outcomes selectively; disclose limitations on reproducibility or access caused by protection. Publication is authorized separately from retirement.
- **Q12:** Establish evaluation-storage boundary integrity requirements, preflight checks and conformance tests: public repository/history and bundle/log/generated-artifact leakage, unauthorized reference access by evaluated reviewers, case-family partition leakage, public manifest/metadata leakage, cross-run feedback contamination and attempts to relabel exposed cases as new withheld material. Bounded passing checks support claims about the actual examined controls, not proof of universal non-contamination. This authorizes future conformance obligations, not an implemented or tested storage architecture.

### Canonical packaging and disclosure distinction

| Material | Public monorepo / release | Protected storage / authorized access |
| --- | --- | --- |
| Methodology and evaluation runners | Permitted if authorized, non-disclosing | As needed |
| Development/pilot data | Permitted if authorized and no active family leakage | As required by actual confidentiality |
| Active held-out case families | Not permitted | Custodian; controlled case disclosure to assigned evaluated configuration only under frozen conditions; assessor as needed |
| Unreleased active Reference Assessments and answer-bearing records | Not permitted | Scoped custodian/independent assessor access; withheld from evaluated reviewers |
| Public manifest/aggregate reported results | Permitted if non-disclosing and authorized | Exact protected identities/answers/records remain restricted |
| Retired archival fixtures | Permitted following retirement and authorized publication review | Preserve exposure/history restrictions and any remaining confidentiality |

This logical partition clarifies POR-09 while retaining the open-source portable methodology. No real corpus, private repository, credentials, benchmark case, answer artifact, storage provisioning or implementation is created by this decision.

### Boundaries and handoff

Apply D27 when proposing B2 changes to EVA-02/03/09/10/11/12, EVA-I1 and related evaluation-integrity requirements, POR-07/09/10/13, packaging and release boundaries, evaluation/manifest and custody contracts and conformance obligations. Preserve D09's pre-established methodology and D12's portable architecture, D15's actual disclosure accounting and D17's evidence limits. The illustrative public repository layout should expressly distinguish allowed public assets from protected material; it is not an actual storage implementation mandate.

- [Portable artifact representation coverage](https://github.com/grove/counterspec/issues/28) remains a separate related decision; do not preempt its canonical representation/deferral rules.
- Reconsider if authority, exposure paths, storage/control limitations, benchmark reuse or conformance counterexamples reveal unaddressed leakage boundaries. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D28 — Issue #28: Portable artifact representation coverage (comment `8159517436`, `updated_at=2026-12-28T18:04:41Z`, `author=grove`, `source_body_sha256=952cb65f17c18fea59f0cd6095a0df6b9e2317a13c090c12ce368a57462ad9b7`)

## Resolution — Portable artifact representation coverage (D28)

**Decision:** Complete POR-03's high-level portable artifact representation contract with an Artifact Representation Inventory accounting for required logical artifact categories through canonical target formats, structured embedding or authoritative references. Extend D12's convention of schema-defined JSON for machine-interchanged structured records, Markdown for human-oriented presentation/instructions, and preserved original/native payloads with structured provenance. Use JSON manifests for composite packages with linked human-readable Markdown reports; preserve one authoritative source per semantic record/version. Specify compatibility, migration, reference integrity and conformance obligations while explicitly deferring concrete schemas, native adapter mechanics, storage and implementation. No universal conversion of source or formal payloads to JSON is required.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three grilling rounds on 2026-12-28, then authorized recording this decision and closing #28. Canonical terminology is recorded in [GLOSSARY.md at the decision commit](https://github.com/grove/counterspec/blob/5bab3a9373a0f4d7d04a143db257d0e0a5809ab3/GLOSSARY.md) (blob `89c507541176c5a0381dc204978f976d93e5a321`). Earlier approved glossary rounds: [9630ebb](https://github.com/grove/counterspec/commit/9630ebbfb38a6b5c5d57d9c42cc077dc21a9b178) and [121ce08](https://github.com/grove/counterspec/commit/121ce085afb0a0557c272dd455897edb8a374ce5).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Extends [D12 — Portability](https://github.com/grove/counterspec/issues/12#issuecomment-8153430660) Q4's nine-row original representation convention and [D13 — Optional formalization targets](https://github.com/grove/counterspec/issues/13#issuecomment-8153669133), including formal evidence. Preserves D02 natural-language first-class input, D06 logical finding records, D07/D08 packages, D09 evaluation, D10 gate, D11 canonical ownership and D14–D27 additional records, notably [D19](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D24](https://github.com/grove/counterspec/issues/24#issuecomment-8158851163), [D25](https://github.com/grove/counterspec/issues/25#issuecomment-8159015217), [D26](https://github.com/grove/counterspec/issues/26#issuecomment-8159220247) and [D27](https://github.com/grove/counterspec/issues/27#issuecomment-8159359239). Historical decisions and evidence remain traceable. [historical-finding] correctly identifies the omission/overstatement in the frozen candidate; no source rewriting or new schema implementation occurs in this ticket.

### 1. Representation architecture (Q1–Q4)

- **Q1:** Account for every required logical artifact category in an Artifact Representation Inventory by designated standalone target, structured component of another artifact, or traceable authoritative external reference. A glossary concept need not become a separate file or schema. Explicitly identify remaining concrete-schema deferrals; preserve prior logical obligations.
- **Q2:** Extend D12: versioned schema-defined JSON is the default canonical representation for machine-interchanged structured records; Markdown for human-oriented instructions, glossary and presentations; original format for human-authorized sources and native evidence/formal payloads, with structured provenance/metadata as applicable. Natural-language documents remain first-class review input.
- **Q3:** Composite assurance packages have canonical structured JSON manifests identifying membership and relevant versions/relationships, with human-readable Markdown presentations linking to the authoritative records. Do not duplicate all constituent records as independently authoritative sources; reports can describe records without replacing or silently changing their canonical content.
- **Q4:** Preserve original sealed outputs, native source/evidence payloads, formal representations, proof witnesses and tool results in their appropriate original/native formats. Structured wrappers reference exact identity, version, provenance, integrity and scope where applicable. Metadata is not a substitute for lost original material; no reliance on private reasoning or proprietary session state. Do not introduce lossy conversion as a mandatory abstraction.

### 2. Canonical high-level target assignments (Q5–Q8)

The following representation inventory is a high-level extension of POR-03, not a definition of concrete schemas or a requirement for one file per logical entity. JSON entries may be structured embedded components or separately identified records when appropriate, with traceable semantics.

| Artifact/category | Canonical target / relationship |
| --- | --- |
| Review Baseline, Review Plan, Review Configuration | Versioned schema-defined JSON |
| Review Checkpoint | JSON identifying baseline/plan/configuration, progress, relevant exact record references and limitations |
| Review Scope Inventory, Coverage Record | JSON |
| Revalidation Plan, Composite Coverage Record | JSON |
| Isolation and disclosure records | JSON |
| Sealed Review Record | Preserve original payload; JSON metadata, provenance and integrity references |
| Validation Policy | Canonical JSON with human-readable presentation |
| Decision Request, Decision Referral | JSON |
| Decision Return, Decision Record | JSON referencing the original authoritative human resolution; original resolution remains authoritative for its normative content |
| Risk Acceptance Record, Proceed Authorization Record | JSON with original authority references |
| Policy Transition Plan and Record | JSON |
| Review Package, Adjudication Package | Canonical JSON manifests + human-readable Markdown reports |
| Validation Handoff | Canonical JSON structured references + Markdown presentation |
| Harness Capability Profile, Release Manifest | JSON |
| Experiment Manifest | JSON |
| Protected Evaluation Manifest | Restricted JSON, subject to D27 |
| Risk Eligibility Record | JSON |
| Specification Item records | JSON with traceability to original specification sources and interpretations; not required as preprocessing for natural-language input |
| Formal Representation and formal source/evidence payloads | Appropriate original/native formats, JSON metadata and semantic traceability |
| Formal Analysis Record | JSON referencing models, results, premises, applicability, bounds and proof/witness/evidence payloads |

- **Q5:** For review execution, checkpoints and coverage, use the structured targets above to support cross-session and cross-harness examination, coverage reconciliation and resumption. Preserve original sealed records, exposure boundaries and actual limitations; wrapping a sealed original is not rewriting it.
- **Q6:** Use JSON for decision/policy/authorization interchange with traceability to original authoritative human decisions. An integration's structured Decision Return or generated representation cannot independently create human authority or overwrite the source resolution. Policy presentation is distinguished from the canonical structured policy and actual policy authorization/version.
- **Q7:** Use JSON manifests/profiles for structured package membership, release/configuration/capability and experiment metadata; provide Markdown presentations or reports, not competing canonical copies. D27 protects active held-out material and restricted references even when portable. An authorized recipient must still have actual permission.
- **Q8:** Use JSON for optional Specification Item structured records and Formal Analysis Records/metadata. Preserve natural-language source artifacts as first-class input and native formal model/evidence languages; optional formalization remains optional under D13. No fixed formal toolchain or representation language is mandated.

This extends rather than replaces the established D12 targets for original specification/governing sources (natural-language Markdown first-class and other supported originals), Glossary Markdown, SKILL.md, canonical role mandates Markdown with structured metadata as necessary, findings/evidence/provenance and Validation Records schema-defined JSON, structured decision records with authoritative resolution references, and human-readable Markdown reports.

### 3. Completeness, migration and conformance (Q9–Q12)

- **Q9:** Extend Representation Coverage to logical artifact families introduced by subsequent decisions, not merely the originally omitted [historical-finding] categories. Use schema-defined JSON records or traceable embedded components for independence/authorship/isolation/assessment/disclosure (D14–D17), policy transition/evidence applicability and revalidation plans, impact/coverage records (D18–D19), grounding/condition links, severity and dispute assessments/records (D20–D22), authorization/risk eligibility records (D23–D25), modality migration records (D26), and evaluation custody, exposure, retirement, contamination and publication records (D27), preserving native payloads and authoritative references where appropriate. Identity, meaning, applicability and lineage must remain examinable; no separate record/file for every concept is mandated. Keep inventory current as later logical obligations are authorized.
- **Q10:** Defer concrete versioned schemas (exact field names, required structures, serialization rules, native mappings, file organization, converters and validation tooling), while establishing target categories, required logical semantics and associated compatibility/migration obligations. Preserve original records with traceable Artifact Migration Records (source/destination versions, evidence of meaning preservation, limitations and necessary reassessment). Distinguish direct compatibility, meaning-preserving conversion and conversion requiring reassessment; do not claim full compatibility for a lossy transformation. Preserve historical judgments and authorization rather than silently reinterpret them.
- **Q11:** Require Artifact Reference Integrity across packaging, conversion and handoff: identifiable exact artifact/version, relevant provenance and relationship, access restrictions and integrity references appropriate to the payload. Mutable paths alone do not identify a sealed original. Where missing/inaccessible/incompatible, preserve known references/provenance, report limitation and assess actual affected obligations; never fabricate replacement evidence or infer satisfaction from mere structural validity. A portable reference is not access permission; D27 and disclosure/context rules continue to protect restricted material. Manual workflows preserve equivalent logical records and constraints, with limitations disclosed if required portability/assurance cannot be established.
- **Q12:** Require portability conformance tests for cross-harness checkpoint handoff, original sealed record preservation, Markdown reports referencing canonical structured records, missing/inaccessible references, compatible/incompatible schema versions, meaning-preserving versus lossy migrations, protected evaluation artifact references and native formal payloads linked to portable evidence. Conformance assesses semantics, membership, traceability, restrictions and actual handoff, not only schema syntax. Structural validity never establishes factual truth, decision authority, evidence sufficiency or validation. Clarify §13.1: **logical contracts and high-level target representations agreed; concrete schemas, converters, adapters, installers and conformance fixtures remain deferred**. Include the relevant D13/D28 and other source references. This authorizes product semantics and future conformance obligations, not completed schemas, converters or test results.

### Rationale and boundaries

This directly addresses [historical-finding]'s omitted target categories (review checkpoints; baseline/plan/configuration; sealed records; coverage; review/adjudication packages; validation policies; decision requests/referrals/returns; release and experiment manifests; harness capability profiles; specification item records; formal analysis records) and the overbroad §13.1 claim. The representation inventory includes the additional logical record families already authorized, while separating format/ownership choices from detailed schema design. A logical requirement and its representation are not interchangeable with an implementation or conformance result.

- Apply D28 when proposing B2 changes to POR-03/05/08/11/12, MOD-05/06, FRM-08, §13.1 row 1 and relevant cross-references; preserve original D12/D13 and subsequent decision traceability.
- [Held-out evaluation storage boundary](https://github.com/grove/counterspec/issues/27) is resolved; D27 storage/release safeguards apply to manifests and referenced payloads. #29 acceptance status and #30 external dependency scope remain separate decisions; their eventual artifacts must be accounted for without preempting those decisions.
- Reconsider if a newly authorized artifact category, interoperability counterexample, migration loss or authority/storage conflict invalidates a target representation or reveals incomplete coverage. No additional sharp Decision Need identified.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D29 — Issue #29: Acceptance status state model (comment `8159685423`, `updated_at=2026-12-28T18:10:54Z`, `author=grove`, `source_body_sha256=7e5f451800a30907fce37c7572ae39347f7f4470e090e69e546edcaf90555060`)

## Resolution — Acceptance status state model (D29)

**Decision:** Adopt a finite logical Acceptance Status model, independent challenge and evidential dimensions, authorized reliance for Assumptions, and a separate Unknown Resolution Status. Require authority-grounded, auditable transitions, continued applicability assessment across snapshots, and condition-based validation treatment; protect acceptance integrity with six conceptual invariants. Define logical semantics, not concrete serialization values.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three Wayfinder grilling rounds on 2026-12-28 and authorized the glossary updates, recording this decision and closing #29. Canonical terminology: [GLOSSARY.md at decision commit](https://github.com/grove/counterspec/blob/dea481b707befd29c064089bab8f56f8001080fe/GLOSSARY.md) (blob `5f16a87463117346db66c6467af2842b8297c6ec`); approved Round 1 [e5473cd](https://github.com/grove/counterspec/commit/e5473cd1ffd9c698526b031143a21ed4916f4934), Round 2 [bce342c](https://github.com/grove/counterspec/commit/bce342c0193c9b1eed1995b797cbdb98d524f102).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Clarifies [D02 — Specification model](https://github.com/grove/counterspec/issues/2#issuecomment-8151260242), [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241), and [D06 — Findings model](https://github.com/grove/counterspec/issues/6#issuecomment-8152061057); applies [D19 — Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20 — Grounding gaps](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761), [D25 — Deterministic blocking matrix](https://github.com/grove/counterspec/issues/25#issuecomment-8159015217), [D26 — Requirement modality](https://github.com/grove/counterspec/issues/26#issuecomment-8159220247), and [D28 — Portable artifact representation](https://github.com/grove/counterspec/issues/28#issuecomment-8159517436). Historical finding, assessment and original evidence retain their identities.

### 1. Conceptual foundations (Q1–Q4)

- **Q1:** Acceptance Status is an authority-grounded adoption state with six logical values: Proposed (candidate awaiting authorized adoption), Accepted (adoption established through applicable authority), Rejected (adoption explicitly declined by applicable authority), Superseded (previously accepted item replaced by an applicable authorized decision), Unestablished (actual acceptance status cannot be established from available information), Not applicable (item does not express a proposition or provision eligible for adoption). This is a conceptual state space, not a mandated JSON enum. Distinguish actual pending adoption from inability to establish existing status.
- **Q2:** Represent Challenge Status separately from Acceptance Status, evidential support, normative modality, priority and finding disposition/resolution. An accepted obligation may be substantively challenged, even contradicted, without its past authorization ceasing to exist. Preserve and adjudicate outstanding challenges; a challenge alone is not revocation.
- **Q3:** Accepted Assumption means Authorized Reliance on a proposition within defined scope and conditions, not established truth. Evidential support/refutation and unestablished premises are distinct; acceptance does not substitute for evidence, Risk Acceptance or satisfaction of mandatory gate conditions.
- **Q4:** Unknown is a question or uncertainty, not an adopted proposition; its Acceptance Status is Not applicable. Unknown Resolution is separate, preserving traceability to evidence-backed conclusions, authorized Assumptions, Requirements or other resulting items. Example: “Can the service guarantee delivery?” (Unknown) differs from “The service guarantees delivery” (Assumption) and “The system MUST guarantee delivery” (Requirement). Never silently promote an Unknown into an accepted proposition.

### 2. State transitions and decision authority (Q5–Q8)

- **Q5:** Use explicit, authority-governed Acceptance Transitions. Proposed → Accepted or Rejected requires applicable authority; Accepted → Superseded requires an authorized superseding decision, including authorized withdrawal even when no replacement obligation is introduced. Reconsider a Rejected or Superseded item through a traceable new proposal or authorized decision, preserving history. An Unestablished status may be reconciled directly to any evidenced applicable state; Not applicable is separate from adoption transitions. Reconciliation of evidence about an existing state differs from a substantive change in authorization.
- **Q6:** Acceptance Provenance may be established through explicit Authorized Decisions, applicable authoritative sources, faithful interpretations of previously authorized intent, or valid logical derivations from applicable accepted premises and governing rules, preserving their conditions. No per-item manual approval requirement where applicable authority is already traceable. Agents may establish and record existing acceptance under delegated authority, not manufacture new material intent; externally binding obligations do not become optional because the owner has not explicitly adopted them.
- **Q7:** A challenge may initiate reopening, investigation or adjudication without automatically revoking adoption. Evidence refuting an accepted Assumption requires reassessment of reliance while preserving its authorization history; authorized revocation supersedes the earlier decision; missing provenance yields Unestablished when actual acceptance cannot be established. Distinguish historical authorization from Acceptance Applicability; expired or invalid authorization does not justify ongoing reliance.
- **Q8:** Unknown Resolution Status: Open (material uncertainty remains unresolved), Resolved (applicable evidence or authorized decision answers the question), Retired (question demonstrably no longer relevant within identified scope without claiming it was answered). Partial resolution remains Open while material uncertainty persists. Reopen resolved/retired questions when circumstances warrant. Acceptance of residual uncertainty is not factual resolution.

### 3. Traceability, validation and invariants (Q9–Q12)

- **Q9:** Acceptance Record logically preserves item identity and snapshot, adoption state, provenance, authority, scope and conditions, transition history/rationale, outstanding challenges and reconsideration triggers where applicable. Reference existing authoritative records instead of duplicating them. Missing or incomplete records do not make ordinary natural-language specifications unreviewable; expose gaps rather than inventing approval.
- **Q10:** Assess Acceptance Status through applicable Gate Conditions under D20/D25, not direct status-to-gate mapping. Accepted and supported items still require obligation assessment; accepted but contradicted items require defect/consequence examination; Unestablished acceptance requires authority/grounding assessment; Proposed items are not authorized intent; Open Unknowns require materiality/uncertainty assessment; Rejected/Superseded items preserve history and may reveal stale dependencies. No status independently determines Pass, Fail or Unresolved. Authorized Reliance is distinct from Risk Acceptance; neither substitutes for non-waivable conditions.
- **Q11:** Apply D19 dependency-aware successor revalidation. Acceptance Applicability Assessment examines meaning, authority, scope, conditions and dependencies. Reuse applicable prior authorization with traceability; editorial equivalence need not require renewed owner approval once established under the applicable independent non-author verification rules. Material changes cannot inherit approval merely through stable item identifiers; reassess and obtain new authorization where required.
- **Q12:** Protect Acceptance Integrity with six required conceptual properties: (1) state integrity—defined, applicable status semantics; (2) authority integrity—adoption, rejection and supersession grounded in authority; (3) epistemic separation—acceptance does not establish truth; (4) challenge preservation—acceptance cannot erase challenges or dissent; (5) Unknown integrity—no silent promotion of questions into adopted propositions; (6) evolution integrity—history traceable and continued applicability established. Include corresponding positive and negative conformance tests when portable schemas and validation mechanisms are implemented.

**Rationale:** Accepted ≠ True ≠ Corrected ≠ Validated. Authorization does not establish truth, evidence does not confer decision authority, uncertainty does not constitute an adopted proposition, and no agent may silently establish, revoke or supersede authorized intent. Separate state dimensions avoid overloading “challenged,” “unresolved” or “unknown” as mutually exclusive adoption statuses; preserve uncertainty and prior decisions without permitting invalid reliance.

### Specification impact and handoff

Target MOD-04/MOD-05 logical state model and item records, MOD-03/MOD-06 authority provenance and evolution, and associated definitions, sources-of-truth, adjudication and gate cross-references/integrity properties as appropriate. Integrate requirements with D26 modality separation and D28 logical representation inventory; exact schemas, concrete encoding, and executable tests remain deferred. Verify semantics and traceability in any separately authorized successor revision, including adoption/authority counterexamples, unsupported inferred acceptance, accepted but refuted assumptions, incomplete/unknown provenance, reopening, retired Unknowns, stale dependencies and verified editorial equivalence. No new sharp decision or blocking dependency identified. Reconsider if later work reveals materially different authority, scope, semantics, state coverage, or conflicting applicable decisions.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D30 — Issue #30: Invalid external dependency scope (comment `8159800246`, `updated_at=2026-12-28T18:15:14Z`, `author=grove`, `source_body_sha256=39549e5067aec7550a6f359bd979f8f2389cba7229311182f449f74dd8d33c5f`)

## Resolution — Invalid external dependency scope (D30)

**Decision:** Broaden the existing Grounding defect class Invalid External Dependency from third-party dependencies only to all external dependencies, independent of ownership, relative to an applicable semantic Dependency Boundary. Include materially relevant direct and transitive reliance on capabilities, behaviors or constraints; require applicable evidence or examinable reasoning establishing a mismatch. Preserve class identity and the five-family/seventeen-class taxonomy. This expressly supersedes D04's narrower third-party wording for this class only, rather than treating the change as editorial; other D04 decisions remain unchanged.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three Wayfinder grilling rounds on 2026-12-28 and authorized recording this decision and closing #30. Canonical terminology: [GLOSSARY.md at decision commit](https://github.com/grove/counterspec/blob/28c231209d4fd7dc7bc4464e5c11bbbf4dcb2b1e/GLOSSARY.md) (blob `27931d8151e6d7ecf90187cb7c2ab7e13d96ab85`); approved Round 1 [e80745b](https://github.com/grove/counterspec/commit/e80745b49d75621073273360b9eb45eab1b8b2c0), Round 2 [7a83a98](https://github.com/grove/counterspec/commit/7a83a98f62c16938b79a9cf4f77adbadcc6aed4a).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] supersedes [D04 — Defect taxonomy](https://github.com/grove/counterspec/issues/4#issuecomment-8151654445), clarifies [D03 — Sources of truth](https://github.com/grove/counterspec/issues/3#issuecomment-8151463241) and coordinates with [D12 — Portability](https://github.com/grove/counterspec/issues/12#issuecomment-8153430660). Applies [D19 — Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D20 — Grounding gaps](https://github.com/grove/counterspec/issues/20#issuecomment-8158154761), [D25 — Deterministic blocking matrix](https://github.com/grove/counterspec/issues/25#issuecomment-8159015217); coordinates with [D28 — Portable artifact representation](https://github.com/grove/counterspec/issues/28#issuecomment-8159517436). Preserve earlier baseline, prior original wording, findings and evidential/assessment provenance.

### 1. Conceptual foundations (Q1–Q4)

- **Q1:** Include first-party and third-party external dependencies. Ownership is irrelevant to whether reliance is materially incorrect. Preserve the existing defect class; third-party dependency is a subset of external dependency.
- **Q2:** Define externality relative to a semantic Dependency Boundary: the responsibility boundary of the system/component being specified, outside which the relevant capability, behavior or constraint is supplied. Repository, organization, deployment and Review Scope boundaries are distinct and do not by themselves establish externality. Excluding a component from a review does not make it an external dependency.
- **Q3:** Include external capabilities, behaviors and constraints. Examples: shared identity service with unavailable authentication mechanism; vendor API with unsupported transaction guarantee; execution environment with unavailable filesystem permission; external standard lacking the relied-upon guarantee. The common property is materially incorrect reliance, not ownership or technology.
- **Q4:** Require applicable evidence or examinable reasoning establishing materially incorrect reliance under applicable conditions. An unverified dependency is an Unestablished Premise, not necessarily invalid; a demonstrably unmet applicable grounding obligation constitutes a Grounding Gap under D20. Applicable support of a reliance claim does not establish a defect on that basis.

### 2. Classification boundaries and evidence (Q5–Q8)

- **Q5:** Include direct and transitive External Dependencies when a materially relevant dependency path is evidenced. Example: a specified system relies on a shared identity service that depends on an external identity provider. Do not require recursive auditing of every dependency; examination is bounded by applicable Review Scope, materiality and Validation Policy.
- **Q6:** Assess Dependency Reliance Claims against specific applicable identity/version, configuration/environment, permissions/access, contractual guarantees/constraints, capacity, timing and reliability as relevant. Establish the mismatch under applicable conditions rather than rely on generic descriptions or unsupported inference (e.g. capability offered only under an enterprise plan, not the required plan).
- **Q7:** Preserve D04's non-exclusive taxonomy. Invalid External Dependency may overlap with False Assumption, Grounding Gap, Incorrect Derivation or Contradiction when each classification is independently justified. Distinguish incorrect external reliance from a false proposition, unmet grounding obligation, invalid inference or incompatible applicable obligations. Preserve evidence-backed classifications and causal relationships without duplicate inflation.
- **Q8:** Distinguish legitimate conditional reliance from invalid reliance. A capability may be legitimately available only under stated configuration X; unavailability outside those conditions does not establish a defect. Unverified capability remains uncertainty. Do not invent conditions to evade a substantiated defect or make mandatory requirements vacuous; assess conditions against authorized intent and applicable requirements.

### 3. Taxonomy migration and conformance (Q9–Q12)

- **Q9:** D30 explicitly supersedes only D04's third-party limitation in the Invalid External Dependency class. The proposed applicable TAX-02 successor table row is: `| Grounding | Invalid External Dependency | A relied-upon external capability, behavior or constraint does not apply as assumed under applicable conditions. |`. Align with the more detailed canonical glossary criterion and TAX-01/03 materiality and substantiation requirements. Preserve historical D04, class identity and taxonomy cardinality; record scope expansion as material rather than editorial.
- **Q10:** A Dependency Assessment Record preserves relevant dependency identity, boundary, reliance claim, direct/transitive path, applicable conditions and versions, evidence/reasoning and uncertainty, affected items and consequences. Reference or incorporate this information within existing findings/evidence records. No standalone artifact per dependency or comprehensive dependency registry mandated.
- **Q11:** Apply D20/D25 condition-first gate semantics; no automatic new blocking condition solely from this class label. Supported reliance does not establish a mismatch, refuted reliance requires appropriate defect/severity assessment, unestablished reliance requires evidence-gap assessment. Apply D19 successor revalidation when material changes to dependency version, availability, configuration, guarantees, applicable rules or reliance claims affect prior assurance. No continuous automated dependency monitoring requirement for v0.1.
- **Q12:** Protect Dependency Scope Integrity through four properties: ownership neutrality, boundary integrity, evidential integrity, applicability integrity. Include positive and negative evaluation controls: unsupported first-party capability, unsupported third-party guarantee, material transitive mismatch, merely unverified capability, legitimate conditional reliance and unavailability outside applicable conditions. The first three constitute invalid dependency cases when substantiated and material; the last three do not establish invalidity on those grounds alone. Preserve version provenance of earlier evaluation results; do not retroactively relabel them without traceable reassessment.

**Rationale:** Whether the specification can legitimately rely on a dependency matters, not who owns it. Establish scope, applicability, materiality and evidence. This broadens discovery coverage without conflating missing evidence with defects or requiring unrestricted dependency auditing.

### Specification impact and handoff

Target TAX-02, associated class-specific examination and evidence expectations in TAX-01/03/04/05, definitions and evaluation controls as applicable. Preserve other defect class semantics; apply D19 semantic change impact assessment and eligible independent non-author revalidation to any separately authorized successor, including examination of the newly included first-party dependency cases and affected review/evaluation coverage. Preserve historical taxonomy versions, finding classification and evaluation provenance. Exact artifact schemas, evaluation corpus construction and concrete implementation are deferred. No new sharp decision or blocking dependency identified; reconsider if boundary semantics, authorized scope, dependency applicability or evidence materially change.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]

---

## D31 — Issue #31: Pre-adjudication decision escalation (comment `8159938452`, `updated_at=2026-12-28T18:20:22Z`, `author=grove`, `source_body_sha256=1edea598c5872ca30044fa8a58653d4760549da999882c9a6eda95493f9c6eec`)

## Resolution — Pre-adjudication decision escalation (D31)

**Decision:** Retain D11 Q7 and INT-04's post-adjudication Decision Referral timing; explicitly distinguish the existing PRO-08 direct Decision Request route for intake, mid-review and other pre-adjudication needs. Require controlled escalation routing, localized pauses, appropriate resumption assessment, explicit request–referral correspondence and adjudication reconciliation. Cross-examination where feasible and documented examination limitations do not waive adjudication or disclosure boundaries. Preserve the existing optional six-operation integration contract and proposal-first authority mode. Protect escalation integrity with six conceptual invariants.

**Human approval:** Project owner `grove` explicitly approved Q1–Q12 across three Wayfinder grilling rounds on 2026-12-28 and authorized recording this decision and closing #31. Canonical terminology: [GLOSSARY.md at decision commit](https://github.com/grove/counterspec/blob/d791a21a0abb7b944ef1015a072117791b02d5b3/GLOSSARY.md) (blob `1019393d3125aef816c62021e47597238fd59b89`); approved Round 1 [48b687e](https://github.com/grove/counterspec/commit/48b687e5afe048a97f9135d0d38ccfb1c217351a), Round 2 [1041945](https://github.com/grove/counterspec/commit/1041945c11362cd0d177d514a81ea09e9945541f).

**Decision scope relations:** [Historical finding/adjudication provenance redacted.] Confirms [D11 — Wayfinder integration, Q7](https://github.com/grove/counterspec/issues/11#issuecomment-8153200568) and clarifies [D07 — Adversarial protocol](https://github.com/grove/counterspec/issues/7#issuecomment-8152239410), [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888); applies [D15 — Disclosure boundaries](https://github.com/grove/counterspec/issues/15#issuecomment-8157303611), [D16 — Adjudicator and Evaluator independence](https://github.com/grove/counterspec/issues/16#issuecomment-8157501672), [D19 — Successor-snapshot revalidation](https://github.com/grove/counterspec/issues/19#issuecomment-8157999173), [D22 — Reasoned dissent/conflict](https://github.com/grove/counterspec/issues/22#issuecomment-8158443169), and [D29 — Acceptance status](https://github.com/grove/counterspec/issues/29#issuecomment-8159685423).

### 1. Escalation foundations (Q1–Q4)

- **Q1:** Retain strict post-adjudication Wayfinder Decision Referral timing under D11 Q7/INT-04. Use PRO-08 Decision Requests for human determination before applicable adjudication. No new exception allowing pre-adjudication shared Wayfinder tickets; urgency is not referral eligibility.
- **Q2:** Permit Decision Requests during any applicable review phase for genuine unresolved questions requiring authorized human judgment (e.g. intake scope authorization, investigation permissions, material intent ambiguity). Investigate factual premises where authorized/capable rather than solicit human approval of factual truth. Not every request requires a run-wide pause; unaffected work may proceed under applicable independence and protocol constraints.
- **Q3:** Route early requests directly to the relevant authorized human via a controlled channel, preserving restricted critic records, held-out evidence, access restrictions and applicable disclosure boundaries. No premature shared ticket, peer disclosure or self-granted decision authority. Coordinator facilitates routing only within applicable access boundaries. If safe escalation is impossible, pause affected work and checkpoint rather than circumvent the boundary.
- **Q4:** Referral Eligibility requires applicable adjudication, record preservation, disclosure and authority requirements. PRO-06 cross-examination is required where feasible; an explicitly documented infeasibility/examination limitation may permit subsequent adjudication/referral under applicable protocol, not a claim of completed examination. No referral without applicable adjudication or when disclosure remains prohibited. Adjudication does not waive independence or validation obligations.

### 2. Authority, isolation and review resumption (Q5–Q8)

- **Q5:** Escalation Routing communicates only necessary and permitted context to an authorized recipient. An investigation-permission request need not reveal a suspected defect. Human authority over intent does not override applicable review access/disclosure restrictions, including for the owner. Do not relay restricted material indirectly via a response.
- **Q6:** Preserve authority/evidence separation. A response may grant scoped investigation permission, clarify intended behavior or establish existing acceptance where adequately grounded, or authorize reliance on an assumption; factual assertions require applicable evidence. A response does not automatically authorize revision, policy change or Risk Acceptance; each needs its own applicable authorization.
- **Q7:** Localize pauses to the affected investigation, examination, cohort or run as appropriate. Preserve Review Checkpoint (completed work, unfinished obligations, sealed records, pending requests and resource/information boundaries). A pending Collective Sealing Barrier blocks applicable peer disclosure. Do not silently remove paused/failed examinations from the planned cohort to evade sealing or coverage accounting.
- **Q8:** Review Resumption Assessment establishes continuity, baseline applicability, authority and independence/exposure. Permission without material baseline/context/exposure change may permit same-attempt resumption if continuity is established; material clarification requires new shared baseline and affected-work reassessment; peer conclusion exposure (including indirectly via owner) requires exposure recording and independence reassessment; unestablished continuity requires separately identified attempt; unavailable authorization means pause or stop with disclosed limitations. Sealed earlier records remain immutable.

### 3. Reconciliation, integration and invariants (Q9–Q12)

- **Q9:** Decision Requests and Decision Referrals share a traceable logical core, not necessarily duplicate physical records. Preserve question/authority, originating snapshot and affected items, evidence/uncertainty, alternatives/consequences and dependencies where known, linked findings where applicable; adjudication references where available for Requests and required for Referrals; external workflow references when established. Reference originating Requests where applicable. Request–Referral Correspondence distinguishes workflow purpose and preserves identity. [REDACTED: historical separate-part note.]
- **Q10:** Account for material answered and outstanding requests during applicable adjudication. Decision Request Reconciliation assesses answer, authority, scope/applicability, evidence, existing decisions and remaining needs. Reference an applicable authorized resolution without duplicate Wayfinder ticket; an outstanding question may be referred only after applicable adjudication, semantic matching, disclosure clearance and authorization. Neither reconciliation nor external ticket closure establishes correction or validation.
- **Q11:** Keep INT-09 six logical operations (discover, match, refer, link, return, reconcile). Pre-adjudication Decision Requests are core PRO-08 activity, not a seventh mandatory operation. Earlier authorized read-only discovery of existing decisions is permissible only within applicable isolation/context bounds; authorized writes and proposal-first mode never override referral timing, authority or disclosure. Wayfinder remains optional, with manual/direct-human paths available.
- **Q12:** Protect Escalation Integrity via six conceptual required properties: timing (referrals follow applicable adjudication), disclosure (information boundaries preserved), authority (legitimate bounded authority), continuity (assessed resumption), traceability (requests/responses/referrals/findings linked as applicable), reconciliation (earlier decisions/outstanding requests accounted for without duplication or invented resolution). Include positive/negative conformance tests for controlled intake request, prohibited premature ticket, indirect exposure and reassessment, material baseline change, already answered request without duplicate, eligible post-adjudication referral.

**Rationale:** Ask humans when a decision is needed, involve Wayfinder when it is eligible for referral, and preserve adversarial independence throughout. The existing direct Decision Request path addresses intake and mid-review needs; expanding the shared referral path is unnecessary. The distinction is deliberate, not a contradiction requiring policy relaxation.

### Specification impact and handoff

Clarify PRO-03/06/07/08/09, ADJ-02, INT-02/04/06/07/09/10/11 and applicable protocol/independence/integration invariants and portable records. Preserve D11 Q7's substantive timing rule, explicitly describe direct pre-adjudication request routing and documented feasible-cross-examination limitations, align logical record fields and cross-references with the separate [REDACTED: historical separate-part note.] Verify semantic conformity and affected dependencies/coverage in a separately authorized successor revision; concrete schemas, channels, endpoints and adapter mechanics remain deferred. No new sharp decision or blocking dependency identified. Reconsider if a genuine unmet escalation need, changed authority or disclosure/continuity evidence warrants a new decision; do not automatically introduce shared pre-adjudication referrals.

**Status:** Authorized human design decision. Validation Gate: **Not evaluated.** [Historical finding/revision status note redacted — see coordinator SOURCE-MANIFEST.json.]
