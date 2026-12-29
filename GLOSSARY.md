# CounterSpec — Specification Review

The shared domain language for examining specifications against intended system behavior, evidence, and explicit human decisions.

## Language

**Specification**:
A coherent collection of explicit statements about an intended system, its expected behavior, constraints, and assumptions. It may be expressed across multiple artifacts and may contain unresolved questions or defects.
_Avoid_: Specification document, spec file (when referring to the whole specification)

**Specification Snapshot**:
An immutable representation of the **Specification** at a particular version. Review observations refer to the snapshot against which they were discovered.
_Avoid_: Current spec (when referring to a reviewed version)

**Review Scope**:
The explicitly bounded portion of a **Specification Snapshot** being examined. Review coverage is limited to this scope; **Review Context** is distinct.
_Avoid_: Whole-spec review (when only a subset is examined)

**Review Unit**:
An identifiable semantic item, relationship or examination obligation within a **Review Scope**.

**Review Scope Inventory**:
A traceable enumeration of the **Review Units** and cross-cutting examination obligations within an identified **Review Scope**.

**Review Context**:
Material relevant to examining a **Review Scope** but not itself within that scope. It can supply evidence or reveal cross-boundary defects without becoming covered by the review.
_Avoid_: Review Scope (when referring to supporting material)

**Source Statement**:
An original statement in the material expressing a **Specification**, distinct from any meaning subsequently inferred from it.
_Avoid_: Extracted requirement (when the statement has not been interpreted or classified)

**Interpretation**:
A proposed meaning or inference derived from one or more **Source Statements**, distinct from what was explicitly stated. Competing interpretations may coexist until resolved; an interpretation does not become an accepted requirement merely because an agent proposes it.
_Avoid_: Requirement (when acceptance has not been established)

**Specification Item**:
An individually identifiable semantic unit of a **Specification Snapshot** that preserves its meaning and qualifiers and can be independently examined and traced to its **Source Statements** and **Interpretations**, or explicitly identified as lacking provenance. Its semantic type and **Acceptance Status** are distinct.

**Acceptance Status**:
The authority-grounded adoption state of a **Specification Item**, distinct from evidential support, challenge, modality and correctness. Its logical states are Proposed (candidate awaiting authorized adoption), Accepted (adoption established through applicable authority), Rejected (adoption explicitly declined by applicable authority), Superseded (previously accepted item replaced by an applicable authorized decision), Unestablished (actual acceptance status cannot be established from available information), and Not applicable (the item does not express a proposition or provision eligible for adoption). Acceptance does not in itself establish factual truth or specification correctness.

**Acceptance Transition**:
A traceable change or reconciliation of **Acceptance Status** supported by applicable **Authority** or **Evidence** of existing authority.

**Acceptance Provenance**:
The identifiable decisions, authoritative sources, interpretations and derivations establishing an item's adoption state.

**Acceptance Applicability**:
The continued validity of an item's authorization within the relevant snapshot, scope, conditions and authority.

**Acceptance Record**:
An auditable account of a **Specification Item**'s **Acceptance Status**, provenance, scope, conditions, history and outstanding challenges.

**Acceptance Applicability Assessment**:
Examination of whether an existing authorization remains applicable to an identified item, snapshot and context.

**Acceptance Integrity**:
Preservation of valid adoption semantics, authority, epistemic separation, challenge history and traceability across specification evolution.

**Challenge Status**:
Whether an item is subject to an outstanding substantive challenge, independently of its **Acceptance Status**.

**Requirement**:
A **Specification Item** expressing a proposed or accepted obligation on the intended system, including required behavior, constraints, or eventual outcomes.
_Avoid_: Goal, preference (when an obligation is intended)

**Requirement Modality**:
The normative force of an obligation, prohibition, recommendation or permission expressed by a specification provision.

**Applicability Qualifier**:
A condition or restriction governing the circumstances in which a **Normative Provision** applies.

**Normative Exception**:
An authorized, explicitly bounded departure from an otherwise applicable **Normative Provision**.

**Modality Conflict**:
An incompatibility or ambiguity concerning the normative force of potentially applicable specification provisions.

**Normative Drafting Convention**:
Rules governing how specification material expresses normative force, applicability, exceptions and informative content.

**Modality Assessment**:
Evidence- and authority-based determination of a provision's intended normative force, applicability and consistency with authorized decisions.

**Modality Migration Record**:
A traceable account of drafting changes, original authority, semantic equivalence assessments, material differences and unresolved decisions.

**Invariant**:
A **Requirement** expressing a property that must always hold within its applicable scope.
_Avoid_: Requirement (when the always-holds distinction matters)

**Goal**:
A **Specification Item** expressing a desired outcome, which may motivate **Requirements** without itself imposing a binding obligation.
_Avoid_: Requirement (unless an obligation is intended)

**Policy**:
A **Specification Item** expressing a governing rule from which **Requirements** may be derived while preserving traceability to the rule.
_Avoid_: Implementation requirement (when referring to the underlying rule)

**Assumption**:
A **Specification Item** expressing a proposition about the relevant context or system on which the **Specification** relies, whose truth must not be presumed solely because it appears in the specification.
_Avoid_: Verified fact (unless independently established)

**Authorized Reliance**:
Explicitly or traceably authorized reliance on an **Assumption** within defined scope and conditions, without establishing its factual truth.

**Unestablished Premise**:
A relied-upon proposition whose truth or falsity has not been established by applicable **Evidence** or reasoning.

**Unknown**:
A **Specification Item** expressing an unresolved question or uncertainty relevant to the **Specification** that may require investigation or a human decision.
_Avoid_: Assumption (when no proposition has been adopted)

**Unknown Resolution**:
The evidenced or authorized resolution of an **Unknown**, preserving its history and links to resulting conclusions or **Specification Items**. An **Unknown** has the **Acceptance Status** Not applicable; its resolution is a distinct lifecycle.

**Unknown Resolution Status**:
The independent lifecycle state of an **Unknown**: Open (material uncertainty remains unresolved), Resolved (applicable evidence or an authorized decision answers the question), or Retired (the question is demonstrably no longer relevant within the identified scope, without claiming it was answered). A partially answered question remains Open while material uncertainty persists; previously resolved or retired questions may be reopened.

**Formal Representation**:
An optional machine-checkable or mathematical expression of one or more **Specification Items**, traceable to the items it represents. Verification of the representation does not by itself validate the underlying human intent.
_Avoid_: Validated specification (when referring only to a verified formal model)

## Sources of truth

**Authority**:
A person, role, institution, or governing artifact with a legitimate mandate over a particular decision, policy, or rule within an explicit scope. Authority over intent or rules does not establish the truth of factual assertions.
_Avoid_: Ground truth, infallible source

**Evidence**:
Information supporting or challenging a **Specification Item**, **Interpretation**, or other relevant claim. Its relevance and strength depend on the claim, context, applicability, and reliability; changes to relevant versions or conditions may limit its continued applicability.
_Avoid_: Proof (unless a proof is actually established)

**Epistemic Role**:
The kind of support a source or claim can provide, such as an authorized decision, declared rule, empirical observation, expert judgment, logical conclusion, prior statement, or hypothesis. Sources are assessed in relation to the claim rather than by a universal ranking.

**Descriptive Claim**:
A statement about what is, was, or occurs under stated conditions, rather than what the intended system ought to do. Observed implementation behavior is not by itself a requirement.
_Avoid_: Requirement (when only describing behavior)

**Normative Claim**:
A statement about what ought to be, such as a desired outcome, governing rule, or system obligation. Its authority or acceptance is distinct from the truth of any factual premises on which it relies.
_Avoid_: Descriptive Claim

**Normative Provision**:
A specification provision expressing an obligation, prohibition, recommendation or permission within an applicable scope.

**Informative Provision**:
Specification material providing description, explanation, rationale or illustration without independently imposing an obligation.

**Derivation**:
A conclusion inferred from identifiable premises through a stated reasoning or formal relationship, with an applicable scope. Its validity does not establish that the premises are factually true or authorized.
_Avoid_: Verified fact (when the premises are unestablished)

**Derivation Check**:
Examination of whether a proposed conclusion follows from its identified premises under applicable logical relationships and conditions.

**Provenance**:
The traceable origin of **Evidence**, including source identity, relevant location, version or date, conditions, and known limitations where applicable. Missing or unverifiable provenance is distinct from established provenance.

**Evidence Assessment**:
A claim-specific evaluation of **Evidence** considering authority, applicability, reliability, reproducibility, currency, and independence where relevant. It records whether evidence supports, contradicts, qualifies, or is insufficient to establish the claim without treating uncertainty as falsity.

**Evidence Conflict**:
An apparent incompatibility between evidence or conclusions relevant to the same claim. A conflict may reflect differences in version, scope, applicability, or actual inconsistency and remains unresolved until appropriately reconciled.

**Evidential Dispute**:
A reasoned disagreement concerning the support, applicability or logical implications of **Evidence** relevant to a claim.

**Dispute Clarification**:
Identification of the contested propositions, premises, applicable conditions and competing arguments underlying a dispute.

**Material Uncertainty**:
Insufficiently established information or interpretation whose resolution could materially affect a **Specification** or its assurance. Establishing the existence of uncertainty does not itself establish an underlying defect.

**Evidence Independence**:
The degree to which distinct pieces of **Evidence** provide support that does not depend on a shared underlying source or premise. Independent agents citing the same source do not thereby provide independent evidence.

**Hypothesis**:
A proposed claim, explanation, or suspected defect that warrants examination but is not yet established by sufficient **Evidence**.
_Avoid_: Established finding (when support is still insufficient)

**Counterexample**:
A case that violates a universal claim within its applicable scope and conditions, supported by independently examinable premises and reasoning. A hypothetical case resting on unverified premises is not an established counterexample to the claim as applied.

**Authorized Decision**:
A determination made by a human with the relevant **Authority** over intent, policy, priorities, or trade-offs. It may establish what has been decided within that scope, but does not by itself establish factual claims.

**Risk Acceptance**:
An **Authorized Decision** accepting specified residual risk or uncertainty within applicable policy and the decision-maker's **Authority**, preserving the finding, evidence, severity, rationale and residual uncertainty. It is distinct from **Proceed Authorization**. It does not transform an unverified **Assumption** or **Hypothesis** into an established fact, establish correction, or automatically pass a validation gate.

**Risk Acceptance Eligibility**:
Whether the applicable authorized **Validation Policy** explicitly permits acceptance of an identified residual risk under its established severity, scope, conditions and applicable constraints. Its assessment is **Eligible** when applicable permission and its eligibility conditions are established, **Ineligible** when an established applicable policy prohibits or does not explicitly permit the risk or an eligibility condition is demonstrably unsatisfied, and **Unestablished** when permission or required eligibility conditions cannot be established absent established ineligibility. Neither Ineligible nor Unestablished establishes valid acceptance. It is distinct from the actual **Risk Acceptance** decision and **Risk Acceptance Applicability**.

**Risk Acceptance Applicability**:
Established validity of a **Risk Acceptance** for the current snapshot, **Assurance Context**, policy, authority, conditions and residual risk.

**Critical Risk Acceptance**:
An explicitly authorized **Risk Acceptance** of Critical residual risk under an applicable **Adapted Validation Policy**, subject to heightened evidential, authority and assurance requirements.

**Informational Authority**:
A source's legitimate relevance to establishing a rule, fact, or constraint within its domain. It does not confer **Operational Authority** over CounterSpec or its agents.

**Operational Authority**:
Authorization to govern CounterSpec's review protocol, actions, or access. **Informational Authority** alone does not confer permission to direct those actions.

**Binding Operational Constraint**:
An applicable constraint governing whether a particular activity may legitimately take place.

**Review Limitation**:
A material boundary or constraint on the assurance provided by a specification review, such as inaccessible evidence, unresolved conflicts, uncertain premises, or limits of coverage.

**Normative Assurance**:
Support for the conclusion that a **Specification Item** accurately expresses authorized intent or governing rules.

**Empirical Assurance**:
Support for the conclusion that a descriptive claim or factual premise is consistent with applicable **Evidence** about reality.

**Logical Assurance**:
Support for the validity of a **Derivation** or formal relationship given its identified premises and scope. It does not by itself establish normative or empirical assurance.

## Defect taxonomy

**Specification Defect**:
A flaw in a **Specification** that materially compromises its ability to express intended behavior, respect applicable constraints, or provide a coherent basis for implementation and verification. A defect may concern one or more **Specification Items**, missing items, their external context, or their evolution.
_Avoid_: Implementation bug (when the flaw is in the specification itself)

**Intentional Freedom**:
Behavior or design choices deliberately left unconstrained within a **Review Scope** because prescribing them is unnecessary to satisfy the intended outcomes and obligations. It is distinct from a material omission or underspecification.

**Defect Classification**:
One or more descriptive categories assigned to a **Specification Defect** according to the nature of the flaw. Classification is distinct from severity, evidential support, and resolution status.

**Semantic Defect**:
A **Specification Defect** in the clarity, precision, or consistency of expressed meaning.

**Logical Defect**:
A **Specification Defect** in the coherence, satisfiability, or adequacy of the specification's logical properties under applicable premises.

**Coverage Defect**:
A **Specification Defect** arising when required behavior or boundaries are insufficiently specified, undesirable behavior is permitted, or legitimate behavior is unnecessarily prohibited.

**Grounding Defect**:
A **Specification Defect** in the factual premises, evidence, assumptions, derivations, or external dependencies on which the specification relies.

**Intent Alignment Defect**:
A **Specification Defect** in the correspondence between expressed requirements or policies and the authorized intent or desired outcomes they are meant to capture.

### Semantic defect classes

**Ambiguity**:
A **Semantic Defect** in which two or more plausible **Interpretations** of a statement lead to materially different meaning or behavior.

**Imprecision**:
A **Semantic Defect** in which material conditions, boundaries, or criteria are insufficiently defined to establish the intended obligation or outcome.

**Terminology Inconsistency**:
A **Semantic Defect** in which conflicting uses or meanings of terms materially alter interpretation within or across relevant contexts.

### Logical defect classes

**Contradiction**:
A **Logical Defect** in which simultaneously applicable obligations or constraints cannot be jointly satisfied.

**Infeasibility**:
A **Logical Defect** in which no compliant solution is possible under applicable, established constraints, rather than merely difficult or expensive.

**Vacuity**:
A **Logical Defect** in which a property holds trivially without establishing or meaningfully exercising its intended guarantee, for example because a relevant antecedent is unreachable.

### Coverage defect classes

**Omission**:
A **Coverage Defect** in which a necessary requirement, condition, or scenario is absent, as distinguished from **Intentional Freedom**.

**Underconstraint**:
A **Coverage Defect** in which the **Specification** permits materially undesirable behavior.

**Overconstraint**:
A **Coverage Defect** in which the **Specification** prohibits legitimate behavior that the applicable intent and constraints should permit.

**Missing Progress Property**:
A **Coverage Defect** in which the system can satisfy its specified constraints while indefinitely failing to accomplish a required outcome. It may also constitute an **Omission** or **Underconstraint**.

### Grounding defect classes

**False Assumption**:
A **Grounding Defect** in which applicable **Evidence** establishes that a relied-upon **Assumption** is false.
_Avoid_: Unverified assumption (when falsity is not established)

**Grounding Obligation**:
An applicable requirement concerning the justification, provenance or verification of a specification claim.

**Grounding Assessment**:
Evidence-based assessment of an applicable **Grounding Obligation** and its satisfaction, distinguishing established violation from insufficiently established satisfaction.

**Grounding Gap**:
A **Grounding Defect** involving an established failure to satisfy an applicable **Grounding Obligation**. A gap does not establish that the underlying claim is false; an unverified premise alone does not establish an obligation violation.

**Unsupported Inference**:
A **Grounding Defect** in which a purported **Derivation** does not follow from its stated premises or sources.

**Dependency Boundary**:
The semantic responsibility boundary relative to which relied-upon capabilities, behaviors and constraints are classified as external.

**External Dependency**:
A relied-upon capability, behavior or constraint supplied outside the applicable **Dependency Boundary**, regardless of ownership.

**Third-party Dependency**:
An **External Dependency** supplied by an organizationally independent party.

**Transitive External Dependency**:
An **External Dependency** relied upon indirectly through one or more materially relevant dependency relationships.

**Dependency Reliance Claim**:
An assertion that a specification relies on an identified dependency to supply a capability, behavior or constraint under defined conditions.

**Dependency Applicability Assessment**:
Evidence-based examination of whether an **External Dependency** satisfies a **Dependency Reliance Claim** under applicable conditions.

**Dependency Evidence Gap**:
Insufficient applicable evidence to establish or refute a **Dependency Reliance Claim**, distinct from an established dependency mismatch or **Grounding Gap**.

**Dependency Assessment Record**:
A traceable account of an **External Dependency**, its boundary, reliance claims, applicable conditions, evidence, reasoning and affected **Specification Items**.

**Dependency Scope Integrity**:
Preservation of ownership-neutral classification, meaningful dependency boundaries, evidential integrity and condition-specific applicability throughout external dependency examination.

**Invalid External Dependency**:
A **Grounding Defect** in which applicable evidence or examinable reasoning establishes that a relied-upon **External Dependency** does not provide the capability, behavior or constraint assumed by the specification under applicable conditions.

### Intent alignment defect classes

**Incorrect Requirement**:
An **Intent Alignment Defect** in which a **Requirement** demonstrably diverges from authorized intent.

**Policy Misapplication**:
An **Intent Alignment Defect** in which an applicable **Policy** is incorrectly interpreted, translated, or applied beyond its authority or scope.

**Goal Displacement**:
An **Intent Alignment Defect** in which satisfaction of a **Requirement**, metric, or proxy fails to fulfill the underlying **Goal** it is intended to represent.

### Applying the taxonomy

**Defect Claim**:
An assertion that a **Specification Defect** exists in a **Specification Snapshot**, referring to affected items, relationships, or missing behavior. It may be a **Hypothesis** for investigation or a **Substantiated Defect Claim**.

**Substantiated Defect Claim**:
A **Defect Claim** supported by class-appropriate evidence or examinable reasoning that establishes a material flaw under identified applicable conditions. It does not imply that every possible consequence or resolution has been established.

**Materiality**:
The relevance of an alleged flaw to intended behavior, applicable constraints, or the assurance provided by a specification. It is distinct from the magnitude of potential consequences.

**Severity**:
The magnitude or seriousness of the potential consequences of a **Specification Defect** if the claim is valid, assessed in its context independently of classification and evidential support.

**Root Cause**:
An evidenced underlying defect or condition that gives rise to one or more **Defect Manifestations**.

**Defect Manifestation**:
A distinct expression or consequence of a **Specification Defect**, potentially sharing a **Root Cause** with other manifestations.

**Defect Taxonomy**:
CounterSpec's versioned, extensible vocabulary of defect families and classes. A **Specification Defect** may have overlapping or provisional classifications, or remain unclassified when the taxonomy is insufficient.

**Negative Control**:
A specification example expected not to exhibit a particular defect class within its assessed scope, used to evaluate whether a critic incorrectly identifies legitimate behavior or uncertainty as a defect.

## Adversarial independence

**Adversarial Independence**:
The degree to which specification critics examine a common review subject without improperly inheriting one another's conclusions or correlated assumptions. Its dimensions include context exposure, methods, mandates, models, evidence, and review roles; separate agents alone do not establish independence.

**Review Baseline**:
The shared, versioned review contract identifying a **Specification Snapshot**, **Review Scope**, and applicable constraints and relevant context. Independent critics examine the same baseline even when their investigations or methods differ.

**Specification Author**:
A human or agent participant that materially shapes the semantic content of a **Specification**. Attribution concerns the actual contributor and relevant session continuity, not merely a shared underlying AI model, formal ownership, **Authority**, or the person committing the text.

**Authorship**:
The relationship between a **Specification Author** and the material in a **Specification** to which that participant made a substantive semantic contribution. Approval, coordination or shared model identity alone does not establish authorship. Discovering a defect, making an unadopted proposal or mechanically applying an established decision does not alone establish authorship; a substantive adopted semantic contribution does.

**Authorship Scope**:
The specification material and relationships to which a participant's **Authorship** applies, including relationships whose examination requires assessing that participant's substantive contribution.

**Authorship Lineage**:
The traceable continuity of **Authorship** through successive **Specification Snapshots**, preserving attribution to retained semantics independently of changes in wording or item identity and preserving historical contributions that have been replaced.

**Authorship Provenance**:
Traceable **Evidence** of a participant's substantive semantic contribution, its adoption, contributor identity and relevant **Authorship Scope** and **Authorship Lineage**. Missing provenance is distinct from established non-authorship.

**Authorship Assessment**:
An evidence-based determination of a participant's **Authorship** for identified specification material in an identified **Specification Snapshot**. Its outcome is Author (authorship established), Non-author (non-authorship sufficiently established), or Unestablished (insufficient evidence to determine authorship eligibility).

**Critic**:
A review role whose purpose is to identify and substantiate material specification defects and uncertainty rather than independently approve intent or seek agreement or disagreement for its own sake.

**Non-Author Critic**:
A **Critic** without **Authorship** of the material being independently examined. Non-authorship is distinct from **Context Isolation**, **Model Diversity** and other dimensions of **Adversarial Independence**; it alone does not establish independent examination.

**Non-Author Eligibility**:
Sufficiently established non-authorship for an identified **Review Scope**, based on an applicable **Authorship Assessment**. It is distinct from satisfying the other conditions of **Adversarial Independence**; an Unestablished authorship assessment does not establish eligibility.

**Critic Mandate**:
A **Critic**'s designated focus and methodological responsibility within a review, potentially derived from one or more classes in the **Defect Taxonomy**. It is an emphasis, not an exclusive restriction on relevant discoveries.

**Coverage-Driven Mandate**:
A **Critic Mandate** derived from an identified coverage gap, expressed neutrally without disclosing prior findings or suspected conclusions. Its targeted scope remains distinguishable from an untargeted examination.

**Independent Initial Examination**:
A **Critic**'s initial examination of the **Review Baseline** without exposure to the conclusions of peer critics, producing a record before collaborative review.

**Self-Review**:
Examination performed by a **Specification Author** of the material under review. It can contribute useful feedback but does not count as independent criticism of the author's own work.

**Mixed-Scope Examination**:
An examination containing both **Self-Review** of authored material and non-author examination of other material. Its respective scopes are distinguishable; partial non-author examination is not fully independent examination of the entire scope.

**Methodological Diversity**:
The use of different investigative and reasoning techniques or **Critic Mandates** to examine the same **Review Baseline**, distinct from differences in agent or model identity.

**Independent Corroboration**:
Support for a conclusion through meaningfully independent examinations or evidence, with dependencies and exposure made explicit. Repetition of a conclusion or reliance on the same premises does not by itself establish independent corroboration.

**Cross-Examination**:
Structured substantive peer scrutiny of recorded initial findings, their supporting evidence, premises, and reasoning by other eligible critics after the **Independent Initial Examination** and applicable **Collective Sealing Barrier**. Newly substantiated conclusions and reasoned dissent remain distinguishable from original records. Performing required scrutiny wherever feasible is a protocol obligation; truthful accounting of limitations does not establish that scrutiny occurred or that its independently assessed assurance condition is satisfied. Adequacy is assessed against each applicable material concern or other scrutiny obligation under the authorized policy, not merely an aggregate completion percentage. Genuinely inapplicable finding-specific scrutiny requires independently established absence of the applicable material concerns, rather than merely zero reported findings.

**Documented Cross-Examination Infeasibility**:
An evidence-supported **Review Limitation** identifying actual constraints that prevent adequate required **Cross-Examination** despite appropriate bounded recovery efforts, with the affected findings or obligations, evidence of the constraint, actual scrutiny, recovery attempts, remaining limitations, independent assessment and reassessment triggers preserved in the existing review and validation records. It is distinct from feasible-but-skipped scrutiny and unestablished feasibility or execution. It may permit applicable adjudication and decision referral without representing missing scrutiny as completed, **Review Completion** or successful validation; under the **Default Validation Policy** its unmet cross-examination assurance condition is **Unresolved** absent established violation. It does not waive independent coverage, eligibility, disclosure or other mandatory obligations.

**Context Isolation**:
A review information boundary that prevents a **Critic** from receiving peer conclusions or verdicts before its **Independent Initial Examination** is recorded, while preserving access to the shared **Review Baseline** and authorized investigative context. It does not establish independence of models or underlying evidence. Earlier peer conclusions remain withheld from newly isolated attempts unless necessary shared context includes them; such exposure is recorded and examination of disclosed claims is distinguished from **Independent Discovery**.

**Isolation Evidence**:
Positive **Evidence** concerning the establishment and actual operation of an applicable **Context Isolation** boundary, including relevant controls and observations of their execution. A declared capability or absence of detected breaches without adequate observation is not sufficient by itself.

**Isolation Evidence Threshold**:
The minimum evidential requirements for establishing **Context Isolation** under the applicable protocol, **Execution Mode** and **Validation Policy**. The underlying obligation is mode-neutral; its evidential realization may differ by execution mode and may be strengthened by an applicable authorized policy without waiving foundational integrity.

**Isolation Evidence Profile**:
The mode-specific evidential realization of the common **Isolation Evidence Threshold**, covering participant, attempt, cohort and baseline identity, actual supplied context and authorized access, relevant information-transfer controls and their observed operation, original-record preservation and disclosure ordering, and material limitations. Different modes may provide equivalent evidence without identical representations.

**Custody Attestation**:
An attributable account by a custodian who directly observed or performed information handling, supported by relevant examinable handoff, context, access, preservation and disclosure evidence. It is distinct from an unsupported assertion of isolation.

**Isolation Execution Trace**:
A record of actual execution events and operation of controls relevant to establishing **Context Isolation**, including applicable context, access, input/output custody, session or controller activity, sealing, disclosure and failure events. A description of intended configuration alone is not a trace of actual execution.

**Isolation Assessment**:
An evidence-based assessment of **Context Isolation** for an identified **Examination Attempt** or **Disclosure Cohort**, evaluating applicable **Isolation Evidence** against the relevant **Isolation Evidence Threshold** and distinguishing established satisfaction, demonstrated violation and insufficient establishment.

**Equivalent Isolation Evidence**:
Alternative **Isolation Evidence** that establishes the same applicable isolation requirement under the **Isolation Evidence Threshold**, including evidence from mixed **Execution Modes**. Equivalence concerns evidential sufficiency rather than identical representations and does not follow merely from an unsupported assertion.

**Isolation Evidence Gap**:
Missing, insufficient or conflicting evidence material to establishing **Context Isolation**. It is distinct from a demonstrated **Disclosure Breach** or other established mandatory violation.

**Isolation Assessment Record**:
The traceable record of an **Isolation Assessment**, including applicable scope and **Isolation Evidence Threshold**, assessed evidence and alternatives, rationale, outcome, conflicts and limitations, assessment provenance, and reassessment triggers. Historical assessment and evidence remain traceable when applicability changes.

**Sealed Review Record**:
The preserved original record of a critic's **Independent Initial Examination**, including its available findings and coverage, before disclosure of peer findings. Post-disclosure confirmations, challenges and revisions remain distinguishable from the initial record; sealing does not require cryptographic storage.

**Common Evidence Dependency**:
An underlying source, premise, shared tool output, or other evidential dependency on which multiple examinations rely. Shared dependencies limit what may be claimed as **Evidence Independence**.

**Model Diversity**:
Use of different underlying AI models or providers in a review configuration. It is an optional experimental dimension of **Adversarial Independence**, not a guarantee of independent reasoning or evidence.

**Independent Discovery**:
Identification of a defect or hypothesis by a **Critic** without prior exposure to that finding.

**Independent Verification**:
Examination of a disclosed **Defect Claim** using independently substantiated evidence or reasoning. It may support or challenge the claim but is distinct from **Independent Discovery**.
_Avoid_: Independent discovery (after exposure to the finding)

**Derivative Agreement**:
Acceptance or repetition of an existing conclusion without independently substantiating it. It is not **Independent Corroboration**.

**Independent Multi-Agent Review**:
A review involving at least two non-author critics separately examining a common **Review Baseline**, initially under **Context Isolation** with **Sealed Review Records** and traceable common evidence dependencies. Limited or compromised examinations cannot be represented as having met this independence contract.

**Review Configuration**:
The auditable characteristics of a particular review, including baseline, critic mandates, models or configurations where available, information exposure, evidence dependencies, and recorded outcomes.

**Independence Limitation**:
A **Review Limitation** affecting the independence or comparability of critic examinations, such as peer exposure, failed or missing examinations, unestablished isolation, or correlated dependencies.

**Critic Complementarity**:
The extent to which different **Critics** contribute additional distinct, validated defect discoveries rather than duplicating one another's results. Independent corroboration of a shared discovery is valuable but distinct from additional defect coverage.

**Reasoned Dissent**:
A supported objection or alternative interpretation that remains unresolved despite other reviewers' conclusions. Its evidential merits remain examinable independently of the number of critics holding either position.

**Dissent Record**:
A traceable account of a reasoned objection, supporting evidence, contested assessment, provenance and current reconciliation status.

**Dissent Assessment**:
An examination of the evidential merits, materiality and assurance implications of preserved **Reasoned Dissent**.

## Findings model

**Finding**:
An identifiable review record expressing one coherent, independently adjudicable material claim or concern about a **Specification Snapshot** within its **Review Scope**, including suspected or substantiated defects, evidence conflicts, or material uncertainty. It is distinct from the underlying defect and anchors the claimed affected items, relationships, or missing behavior.
_Avoid_: Specification Defect (when referring to the record rather than the underlying flaw)

**Finding Originator**:
A participant responsible for originating an identifiable **Finding**. This relationship is distinct from **Authorship** of the reviewed specification material.

**Review Contribution**:
An identifiable discovery, corroboration, challenge, qualification, or other relevant contribution associated with a **Finding**, traceable to its critic, review examination, and supporting evidence. Consolidation must preserve individual contributions and their independence provenance.

**Consolidated Finding**:
A **Finding** that brings together multiple **Review Contributions** or records concerning the same adjudicable claim without erasing original evidence, independent discoveries, uncertainty, or reasoned dissent.

**Evidential Support**:
The degree to which applicable, examinable **Evidence** or reasoning substantiates the claim expressed in a **Finding**. It is distinct from severity, priority, disposition, and resolution.

**Priority**:
The relative urgency or order in which a **Finding** warrants attention, considering its context, consequences and other relevant review or decision needs. It is distinct from **Severity**.

**Finding Disposition**:
A recorded determination about how a **Finding** is to be handled, with applicable rationale and authority, distinct from the truth of its claim or whether the underlying concern has been addressed. Administrative closure, deferral, consolidation, and risk acceptance do not by themselves establish correction.

**Finding Resolution**:
The state or outcome of addressing the underlying concern represented by a **Finding**. Verified resolution identifies the applicable snapshot and supporting evidence; a disposition such as **Risk Acceptance** does not by itself establish that the underlying defect has been corrected.

**Finding Identity**:
An identifiable reference to a **Finding** that remains stable as its classification, evidence, or disposition evolves within its original snapshot-bound claim.

**Finding Claim**:
The precise assertion or concern expressed by a **Finding**, including relevant conditions, assumptions, expected behavior or governing constraint, alleged divergence, and material consequences. It is distinguishable from the evidence and reasoning offered in its support.

**Evidence Record**:
An identifiable record of **Evidence** with **Provenance** and any relevant access limitations, capable of being referenced by multiple findings. Claim-specific **Evidence Assessments** preserve how that evidence bears on each distinct claim.

**Counterexample Record**:
An identifiable account of a proposed or demonstrated **Counterexample**, preserving its premises, applicable conditions, scenario, resulting behavior, violated property, and reproducibility or limitations where relevant. Its conditional, hypothetical, or demonstrated nature remains explicit.

**Evidential State**:
A qualitative characterization of **Evidential Support**: unassessed, insufficient, substantiated, or refuted, with a supporting rationale. **Evidence Conflicts** and **Reasoned Dissent** remain independently visible; insufficient support does not imply refutation.

**Severity Assessment**:
A contextually justified assessment of **Severity** assuming the alleged defect claim is valid, expressed as Critical, High, Medium, Low, or the non-ordinal state **Unknown Severity**. Severity is not a measure of evidential confidence.

**Unknown Severity**:
An unestablished assessment of the consequence magnitude of a **Finding**, assuming its claim is valid. It is a non-ordinal state, not a severity magnitude above Critical or below Low, and is distinct from an **Unknown** specification item.

**Uncontested Unknown Severity**:
**Unknown Severity** for which no materially supported competing severity assessment or unresolved credible **Severity Dispute** across a policy-relevant threshold is being bypassed. Unsupported allegations alone do not establish such a dispute; relabelling a supported assessment Unknown does not erase its history or applicable severity governance.

**Adjudicated Severity Assessment**:
A **Severity Assessment** established through evidence-based adjudication under applicable authority and independence requirements.

**Severity Threshold**:
A policy-relative severity-category boundary at which the applicable authorized **Validation Policy** assigns materially different blocking, **Risk Acceptance Eligibility**, or disposition requirements; not a universal ordinal boundary independent of policy or context.

**Consequential Severity Change**:
A revision of a **Severity Assessment** that materially affects applicable blocking, risk acceptance or disposition requirements.

**Severity Reassessment**:
Evidence-based reconsideration of an earlier **Severity Assessment**, preserving the complete relevant assessment history. Relabelling a supported severity assessment Unknown does not reset its applicable independent challenge or confirmation obligations.

**Severity Challenge**:
Substantive examination of a **Severity Assessment** or proposed change against applicable evidence, contextual consequences and authority. An independent Severity Challenge is performed by an eligible non-author assessor distinct from the proposer, with latitude to disagree. Reassessments from Unknown Severity to Medium or Low require substantive independent Severity Challenge.

**Severity Downgrade Confirmation**:
Explicit confirmation by an authorized human, after a substantive independent **Severity Challenge** supports the proposed assessment, of a consequential relaxing severity downgrade or a specially governed reassessment from **Uncontested Unknown Severity**. The Default Validation Policy requires confirmation for Unknown to Low, not for genuinely uncontested Unknown to Medium after supported independent challenge; under an Adapted Validation Policy the additional confirmation depends on whether the resulting category permits a disposition-only route without verified correction or valid Risk Acceptance. The ordinary safeguards for materially supported competing ratings and consequential relaxing downgrades remain applicable. Confirmation is distinct from factual substantiation and **Risk Acceptance**.

**Effective Severity Treatment**:
The applicable policy treatment of a **Severity Assessment**, considering supported earlier ratings, disputes and required independent challenges and human confirmations. A supported proposed reassessment awaiting required confirmation, or whose required confirmation has been declined, does not replace the prior effective treatment; its evidence, proposed rating, independent challenge and confirmation status remain visible rather than implying that the evidence is absent or factually refuted. A challenge or confirmation does not by itself establish risk acceptance or validation. Effective severity treatment is distinct from the aggregate **Validation Result**.

**Severity Dispute**:
An unresolved, reasoned disagreement concerning the contextual consequences of a **Finding** or its appropriate **Severity Assessment**.

**Policy-Relevant Severity Uncertainty**:
Uncertainty or disagreement about **Severity** that materially affects the treatment required by the applicable **Validation Policy**.

**Severity Assessment Record**:
The auditable account of a **Severity Assessment** or **Severity Reassessment**, preserving the complete relevant history of initial, proposed, independently challenged and established ratings, evidence and consequence rationale, applicable authority, policy implications and **Effective Severity Treatment**, challenge history, dissent, required confirmation and its status (including pending or declined), and reassessment triggers.

**Proposed Next Action**:
A suggested investigation, clarification, human decision, specification revision, or formal analysis associated with a **Finding**, distinct from authorized action or **Finding Resolution**.

**Duplicate Finding**:
A **Finding** whose underlying adjudicable claim is semantically equivalent to another finding under the applicable snapshot, scope, and conditions. Shared terminology, class, or root cause alone does not establish duplication.

**Finding Relationship**:
An explicitly represented connection between findings, such as duplicate, causal, dependency, conflicting, related, superseding, or recurring claims, with an appropriate rationale or evidence. Proposed relationships remain distinguishable from established ones.

**Successor Finding**:
A **Finding** linked to an earlier finding when a revised formulation or changed **Specification Snapshot** warrants a new record. The original finding and its review history remain traceable.

**Recurring Finding**:
A **Successor Finding** representing a concern that was previously addressed and has reappeared under a later **Specification Snapshot**.

**Revalidation**:
Examination of a finding's applicability or resolution against an explicitly identified **Specification Snapshot**, using applicable evidence and relevant conditions, including affected dependencies and potential regressions where relevant. Earlier acceptance or resolution does not automatically transfer to changed semantics.

**Correction Verification**:
Evidence-based examination of whether a claimed revision addresses an existing finding against a specified successor **Specification Snapshot**, including affected dependencies and potential regressions where relevant. Author-supplied evidence may contribute but does not on its own constitute independent verification.

**Correction Acceptance Matrix**:
A revision-planning record linking proposed corrections to their adjudicated findings, applicable authority, expected outcomes and regression cases, including preservation of previously correct semantics. It supplies acceptance criteria for subsequent **Correction Verification**; agreement on the criteria is not evidence that a correction has been made or verified.

**Revalidation Assessor**:
A participant responsible for assessing a finding's applicability or verified resolution against an identified successor **Specification Snapshot**. Eligibility to provide independent assurance is determined by the applicable non-author and independence requirements.

**Compositional Revalidation**:
Establishing assurance for a successor **Specification Snapshot** through established applicable predecessor evidence, additional examination of changed and impacted material, finding **Revalidation**, and a successor-specific **Gate Revalidation** or gate evaluation, rather than automatically repeating the entire review. The composite assurance package must establish all applicable scope and policy requirements; a focused review alone does not establish whole-specification assurance.

**Composite Coverage Record**:
Traceable accounting of all applicable successor review obligations through established applicable predecessor evidence, fresh examination, **Correction Verification** where relevant, and justified non-applicability. Coverage gaps require additional examination rather than unsupported assurance.

**Finding History**:
The preserved record of material changes to a **Finding**, including prior assessments and dispositions, actors, timing, rationale, evidence, and authority where applicable. Corrections and later contributions do not silently overwrite the original record.

**Finding Decision Link**:
A traceable relationship between a **Finding** and one or more questions or decisions concerning its resolution. Several findings may inform one decision, and closing a decision ticket does not itself establish **Finding Resolution**.

**Finding–Condition Link**:
A traceable relationship identifying how a **Finding** informs the assessment of a specific **Gate Condition**.

## Adversarial protocol

**Review Run**:
An identifiable execution of CounterSpec's **Adversarial Review Protocol** against a particular **Review Baseline** and **Review Configuration**. It is distinct from subsequent runs or reassessments against other baselines.

**Adversarial Review Protocol**:
The ordered logical review phases from **Review Intake** and planning through independent examination, preservation of initial records, cross-examination, consolidation, and handoff for adjudication. Its information and responsibility boundaries are independent of a particular orchestration implementation.

**Review Intake**:
Establishment of the **Review Baseline** and known sources, authority, authorized investigation capabilities, scope, limitations, and unresolved questions needed for meaningful review.

**Review Plan**:
The intended examination of a **Review Baseline**, identifying **Critic Mandates**, targeted defect coverage, available methods, investigation boundaries, and resource budgets. Intended coverage is distinct from observed **Review Coverage**.

**Review Coverage**:
The examination actually performed against a **Review Scope**, including the items, defect classes, methods, and limitations relevant to the review's claims of assurance. Planned or attempted coverage does not imply complete or successful detection.

**Review Coordinator**:
The logical role responsible for review protocol integrity, shared baseline, critic assignment, preservation of original records, information boundaries, and disclosure of limitations. Coordination does not confer authority over specification intent or correctness.

**Investigator**:
The logical review role that gathers and examines authorized **Evidence** or factual premises relevant to a review. It does not independently settle choices of intent or priorities.

**Adjudicator**:
The logical review role that examines findings, supporting or conflicting evidence, and competing arguments to facilitate their disposition within applicable authority. It does not assume human authority over intent or risk, and relevant overlaps with a **Finding Originator** of a contested finding or a **Specification Author** of the assessed material must be disclosed.

**Assessment Independence**:
The independence of an evidential or validation assessment from conflicting contributions and responsibilities, including **Authorship** of the material being assessed. Disclosure of a conflict or **Role Overlap** alone does not establish independence.

**Author-Associated Assessment**:
An assessment in which a **Specification Author** evaluates material within their **Authorship Scope**. It may contribute useful evidence and reasoning but is not itself an independent assessment of that material.

**Independent Assessment Review**:
Substantive scrutiny of an assessment, its evidence and reasoning by a participant with **Non-Author Eligibility** for the assessed scope and applicable **Assessment Independence**. It independently assesses the merits rather than merely endorsing the conclusion. It considers relevant contrary evidence and conflicting contributions or responsibilities; post-disclosure assessment is distinct from independent initial examination.

**Independent Dispute Assessor**:
A participant with applicable **Non-Author Eligibility** and **Assessment Independence**, responsible for substantively examining a dispute without acting as a deciding vote.

**Provisional Assessment**:
A preliminary or limited assessment not yet established as satisfying the applicable requirements for a definitive evidential judgment or **Validation Result**. It may preserve useful evidence and reasoning without claiming definitive or independent assurance.

**Assessment Independence Record**:
Traceable information and **Evidence** concerning material assessment participants, actual roles, assessed scope, **Authorship**, relevant **Role Overlap**, configurations and dependencies where relevant, independent scrutiny and limitations. Declaring a role independent does not establish its independence.

**Assessment Independence Limitation**:
An **Independence Limitation** affecting the independence of an evidential or validation assessment, such as an established or unassessed material author conflict, other conflicting responsibilities, or unavailable or insufficient independent scrutiny.

**Role Overlap**:
Participation by the same actor in multiple logical roles within an assurance workflow. It is distinct from decision authority and does not by itself establish or invalidate independence.

**Adjudication Handoff**:
The presentation of consolidated findings, preserved contributions, evidence, uncertainty, coverage limitations, and outstanding decision needs to the adjudication process.

**Review Completion**:
A **Review Run** having reached its specified stopping conditions, with its actual coverage and limitations recorded. Completion, a limited or interrupted examination, adjudicating findings, and satisfying the specification validation gate are distinct outcomes.

**Examination Method**:
A concrete way of challenging a specification, claim, premise, or relationship in pursuit of a **Critic Mandate**, such as searching for counterexamples, competing interpretations, incompatible obligations, or grounding failures.

**Substantive Examination**:
An evidence-supported application of an appropriate **Examination Method** to an identified review obligation.

**Self-Falsification**:
A critic's attempt to challenge or refute its own suspected defect through relevant evidence and reasoning before presenting it as substantiated. It is distinct from independent cross-examination.

**Autonomous Investigation**:
Fact-finding and examination performed by an authorized agent within the **Review Plan**, scope, capabilities, and access boundaries, without silently changing the specification or assuming authority over human intent.

**Coverage Record**:
An account of the actually examined items, defect classes, methods, outcomes, limitations, and completion of an examination. An empty finding list is distinct from an absent, incomplete, or failed examination.

**Coverage Exclusion**:
An explicitly justified exclusion from applicable review obligations, consistent with the **Review Scope** and **Validation Policy**. It is distinct from failing to examine applicable mandatory material.

**Coverage Gap**:
An established absence of required substantive examination coverage.

**Coverage Evidence Gap**:
Insufficient evidence to establish that required examination coverage was achieved.

**Examination Attempt**:
An individually identifiable execution of a **Critic**'s examination against an identified **Review Baseline**. A resumed attempt retains its identity when its context continuity and information boundaries can be established; otherwise a separately identified attempt has its own eligibility, exposure and outcome records.

**Disclosure Boundary**:
The information boundary of an **Examination Attempt** separating initially isolated examination from exposure to peer conclusions. Disclosure and exposure history remain attributable to the attempt and participant; a new **Review Round** does not erase prior exposure.

**Exposure History**:
The traceable record of information made available to a participant or **Examination Attempt**, including relevant prior exposure to peer findings, reasoning or verdicts. Exposure remains attributable across review rounds.

**Disclosure Cohort**:
A planned group of initially isolated **Examination Attempts** sharing a **Collective Sealing Barrier**.

**Concurrent Disclosure Cohorts**:
**Disclosure Cohorts** operating at overlapping times while maintaining their separate **Disclosure Boundaries** and **Collective Sealing Barriers**, including when one cohort is in collaborative examination while another remains isolated.

**Collective Sealing Barrier**:
The condition that all planned initial attempts in a **Disclosure Cohort** are accounted for and their available original records preserved before releasing peer conclusions to its critics for collaborative examination. Completed, incomplete, failed, cancelled and missing attempts are explicitly accounted for; successful completion of every attempt is not required, and actual coverage limitations remain visible.

**Disclosure Event**:
An identifiable release of information to a participant or **Examination Attempt**, with its scope and provenance.

**Disclosure Breach**:
An established violation of an applicable **Disclosure Boundary** or **Collective Sealing Barrier**. It affects claims of independence and coverage that rely on the violated boundary; insufficient evidence of isolation is distinct from an established breach.

**Disclosure Record**:
An auditable record of **Disclosure Cohort** membership, planned and actual **Examination Attempts**, **Exposure History**, preservation of original records, sealing and **Disclosure Events**, including interruptions and applicable limitations.

**Finding Consolidation**:
The organization of related **Findings**, equivalent claims, shared evidence dependencies, and evidenced causal relationships, preserving original contributions, uncertainty, and dissent without itself deciding disposition or resolution.

**Finding Consolidator**:
The logical role responsible for **Finding Consolidation**, preserving original claims, evidence, independently adjudicable concerns, contributions, and dissent. It is distinct from **Evidential Adjudication** and does not itself establish dismissal or corrective resolution.

**Review Package**:
The auditable collection or references to the **Review Baseline**, **Review Configuration**, plan and actual coverage, original review records, consolidated findings and contributions, evidence, limitations, unresolved factual questions, and decisions for **Adjudication Handoff**.

**Review Round**:
An identifiable examination or follow-up within a review, undertaken for a stated objective against an applicable **Review Baseline**, with its plan, disclosure history and outcomes preserved. Further rounds may include fresh isolated **Examination Attempts** after earlier disclosure, but do not automatically constitute **Independent Initial Examinations** or retrospectively change earlier coverage or records.

**Decision Request**:
An explicit question necessitating authorized judgment or permission, with affected snapshot, items and findings, relevant evidence and uncertainty, possible alternatives and consequences where known, and the authority required. It is distinct from a **Finding** or a factual investigation.

**Baseline Change**:
A change to a **Review Baseline**, including material specification, scope, or contextual changes that require an explicitly identified successor baseline and reassessment of affected work. Earlier records are not silently rewritten or carried forward as if conditions were unchanged.

**Change Impact Assessment**:
Assessment of semantic changes between identified **Specification Snapshots** and their effects on specification material, relationships, decisions, premises, dependencies, invariants, evidence and potential regressions. It is distinct from merely identifying textual differences.

**Editorial Immateriality Assessment**:
Assessment establishing that a revision does not materially change specification semantics or assurance conditions, including relevant qualifiers, references, relationships and dependencies. A claim of editorial immateriality requires substantive eligible non-author assessment; unestablished immateriality is not an exemption from impact assessment or applicable review.

**Impacted Scope**:
Specification material and relationships whose examination, evidence applicability or assurance may be affected by a change, including unchanged material affected through dependencies and new or removed material.

**Delta Review**:
Fresh examination of changed and **Impacted Scope** against an identified successor **Review Baseline**. It is distinct from verification of a claimed correction to an existing finding and does not by itself establish assurance of unexamined scope.

**Delta Review Cohort**:
A **Disclosure Cohort** undertaking fresh independent examination of changed and **Impacted Scope** against a successor **Review Baseline**, under the applicable independence, context isolation and disclosure requirements.

**Revalidation Plan**:
A snapshot-specific plan identifying predecessor and successor snapshots, applicable authorized **Validation Policy**, **Impacted Scope**, proposed evidence reuse, additional examination, **Correction Verification**, coverage reconciliation and successor gate evaluation responsibilities. Further material revisions require renewed impact assessment and applicable replanning.

**Stopping Reason**:
The recorded reason a review examination stops or pauses, such as planned work accounted for, no further justified investigation within the plan, awaiting a human decision, exhausted resource budget, or external limitation. It does not itself establish specification validation.

**Pre-adjudication Decision Request**:
A **Decision Request** requiring authorized human determination before applicable adjudication, routed without bypassing disclosure or authority boundaries.

**Escalation Routing**:
Controlled transfer of a **Decision Request** to an applicable authorized recipient, limited by authority, access permissions and disclosure boundaries.

**Decision Escalation Record**:
A traceable account of a **Decision Request**, routing, applicable authority, permitted context, response, disclosure events and resulting review actions.

**Review Blocker**:
An unresolved condition preventing authorized or meaningful continuation of affected review work.

**Review Resumption Assessment**:
Examination of whether paused review work may continue under its existing baseline, attempt identity, authority, context continuity and independence conditions, or requires reassessment or a new attempt.

**Review Checkpoint**:
A preserved account of review progress sufficient to resume responsibly across sessions, including baseline, plan, completed and sealed examinations, findings, evidence, gaps, pending investigations or decisions, and applicable resource and information boundaries.

**Protocol Invariant**:
A property required of CounterSpec's own **Adversarial Review Protocol** across applicable executions, irrespective of harness, execution strategy, review rounds, or representation. It is distinct from an invariant of a specification being reviewed.

## Adjudication

**Adjudication**:
Evidence- and authority-based evaluation of a **Finding** and determination of its appropriate disposition, preserving the distinction between claim substantiation, authorized decisions, and verified resolution. It is not a majority vote or automatic specification validation.

**Evidential Adjudication**:
Evaluation of a claim's **Evidential State** against applicable evidence, conditions, reasoning, and counterevidence, including relevant **Reasoned Dissent**. It is distinct from deciding what ought to be done about the claim.

**Delegated Authority**:
Explicitly granted permission for an agent or role to make particular determinations or apply previously authorized decisions within defined boundaries. It does not confer authority over unstated intent, new trade-offs, unsupported factual claims, or risk acceptance beyond that mandate.

**Adjudication Rationale**:
The traceable justification for an evidential judgment or **Finding Disposition**, identifying applicable conditions, supporting or opposing evidence, reasoning, uncertainty, and required decision authority as relevant.

**Evidence Reconciliation**:
Investigation of an **Evidence Conflict** to establish whether apparently incompatible evidence addresses the same claim under the same applicable conditions. Conflicts that cannot be justified as reconciled remain visible.

**Dispute Outcome**:
The justified result of a dispute examination, distinguishing reconciliation, an established determination, a required human decision or an unresolved dispute. It is distinct from a finding's evidential state, disposition and corrective resolution.

**Dispute Resolution Record**:
The auditable account of a dispute's clarification, investigation, assessment, outcome, preserved dissent and assurance implications.

**Decision Record**:
An auditable record of an **Authorized Decision**, identifying the question, affected snapshot, scope, items and findings, evidence and uncertainty, alternatives where relevant, decision, rationale, decision-maker, authority, date, conditions and reconsideration triggers.

**Proposed Specification Revision**:
A suggested change to a **Specification** intended to address a finding or express a decision. It is distinct from authorization to make that change and from verified **Finding Resolution**.

**Authorized Specification Revision**:
A revision made or approved within applicable **Authority** or **Delegated Authority**, resulting in an identifiable successor **Specification Snapshot**. Authorization does not by itself establish that the associated findings are resolved.

**Risk Acceptance Record**:
A **Decision Record** documenting a **Risk Acceptance**, including affected findings and scope, evidential state and severity, accepting authority, rationale, conditions or mitigations, residual uncertainty and reassessment triggers.

**Verified Finding Resolution**:
An outcome supported by appropriate **Revalidation** evidence that a finding's underlying concern has been addressed within an identified successor **Specification Snapshot** and applicable scope. Authorization to revise, dismissal, deferral, or risk acceptance alone does not establish it.

**Decision Reopening**:
Reconsideration of an established **Decision Record** or **Risk Acceptance Record** when a material change, new evidence, altered authority, expiry, or other justified trigger affects its applicability. The earlier decision remains historically traceable.

**Superseding Decision**:
An **Authorized Decision** that replaces a prior decision within explicitly applicable scope while preserving the earlier record, authority, rationale, conditions and affected downstream dependencies.

**Adjudication Completion**:
Accounting for material findings within the adjudication scope, including their dispositions and any unresolved concerns, limitations, or decisions still required. It is distinct from verifying all corrections or passing a validation gate.

**Adjudication Package**:
The auditable collection or references to the **Review Package**, current findings and assessments, authorized decision and risk records, revalidation evidence, outstanding concerns and limitations for the validation gate. It is not itself a validation decision.

**Adjudication Invariant**:
A required property of applicable CounterSpec adjudications, including integrity of decision authority, status, dissent, verified resolution, risk acceptance, evolution, and validation handoff.

## Evaluation methodology

**Evaluation Hypothesis**:
A falsifiable claim about CounterSpec's comparative detection, reliability, critic complementarity, or efficiency to be tested against appropriate alternatives.

**Protocol Conformance**:
The extent to which a **Review Run** follows the applicable CounterSpec protocol, independence contract and invariants, distinct from its defect detection effectiveness.

**Empirical Effectiveness**:
The observed ability of a review methodology to identify and substantiate meaningful specification defects while avoiding incorrect or unsupported findings under the evaluated conditions.

**Practical Efficiency**:
The relationship between review outcomes and computational cost, elapsed time, and human effort under the evaluated conditions. Greater defect detection alone does not establish greater efficiency.

**Specification Mutation**:
A deliberate, traceable alteration to a specification intended to introduce or remove an identifiable target defect for evaluation against specified intent, constraints, and conditions.

**Benchmark Case**:
A fixed, identifiable review subject and relevant context paired with an independently established **Reference Assessment** for controlled evaluation. The reference answers are not disclosed to critics during the evaluated review.

**Reference Assessment**:
The evaluation reference for a **Benchmark Case**, identifying known target defects, scoped negative controls, applicable intent and supporting evidence or counterexamples, and criteria for recognizing valid discoveries. It need not be exhaustive for an open-world specification.

**Reference Defect**:
An independently established target defect within a **Reference Assessment**, identifiable separately from the findings produced by evaluated reviewers.

**Dogfooding Case Study**:
A longitudinal examination of CounterSpec's use on its own evolving specification, capturing practical discoveries, decisions, effort and workflow limitations. It is distinct from a controlled, answer-withheld benchmark.

**Experimental Configuration**:
An identifiable arrangement of reviewer roles, models, mandates, context exposure, methods, and resources being compared in an evaluation. Configurations may vary deliberately selected factors while sharing comparable benchmark conditions.

**Budget-Matched Comparison**:
A comparison of **Experimental Configurations** under comparable computational and investigation resource budgets, designed to separate architectural effects from additional expenditure of resources.

**Cost-Aware Comparison**:
A comparison of **Experimental Configurations** in practical deployment conditions that records actual resource usage and outcomes rather than requiring equal budgets.

**Defect Matching**:
Assessment of whether a reported valid defect claim corresponds to a **Reference Defect**, based on semantic equivalence, applicable scope and conditions, and sufficient substantiation. Partial matches, novel discoveries, duplicates and unresolved claims remain distinguishable.

**Reference Defect Recall**:
The fraction of eligible **Reference Defects** matched by distinct valid discoveries in an evaluation. It measures coverage of the reference set, not necessarily all defects in the specification.

**Adjudicated Precision**:
The fraction of assessed distinct claimed defects established as valid, excluding unresolved claims from the point estimate while explicitly reporting their number and effects on uncertainty.

**Negative-Control False-Positive Rate**:
The fraction of evaluated **Negative Controls** incorrectly flagged as containing the targeted defect under their specified conditions.

**Unresolved Claim Rate**:
The fraction of assessed or reported claims whose validity remains unresolved under the evaluation protocol, with the denominator explicitly stated.

**Defect-Class Coverage**:
Discovery performance across the relevant classes in the **Defect Taxonomy**, rather than treating all discoveries as one undifferentiated total.

**Phase Contribution**:
The incremental discoveries, corroborations, valid or invalid claims retained or rejected, and other observable outcomes associated with a review phase. It is distinct from proof that the phase caused every observed difference.

**Conformance Assessment**:
An evidence-based assessment of a **Review Run** against its applicable protocol, independence and adjudication invariants, distinguishing established conformance, violations and insufficient evidence.

**Cost per Distinct Valid Defect**:
The computational or monetary resource expenditure of an evaluation divided by its number of distinct valid defect discoveries, with the cost unit and scope explicit. It is undefined when no valid defects are discovered.

**Development Corpus**:
Benchmark cases available for designing and refining CounterSpec's skills, prompts and review configurations, distinct from a held-out evaluation corpus.

**Pilot Corpus**:
Benchmark cases used to estimate variability, test experimental feasibility, and calibrate meaningful acceptance criteria before the held-out evaluation.

**Held-Out Evaluation Corpus**:
Benchmark cases reserved for evaluating frozen configurations and predefined criteria rather than tuning those configurations. Related specification variants remain separated from development and pilot cases by keeping their originating case families together.

**Active Held-Out Corpus**:
A **Held-Out Evaluation Corpus** reserved for current or planned controlled evaluation whose required exposure protections remain in effect.

**Corpus Retirement**:
The recorded end of a corpus's protected held-out role for an identified evaluation purpose, preserving its exposure history and limitations on future use.

**Evaluation Storage Boundary**:
The enforced separation between publishable evaluation assets, protected benchmark material and restricted **Reference Assessments**.

**Evaluation Custodian**:
The logical role responsible for authorized custody, access control and disclosure of protected evaluation material.

**Controlled Case Disclosure**:
Authorized release of benchmark subject material to an evaluated configuration under established experimental exposure conditions.

**Answer Isolation Evidence**:
Evidence supporting the claim that reference answers remained inaccessible to evaluated reviewers during the applicable evaluation.

**Public Evaluation Asset**:
Evaluation material authorized for publication without compromising active held-out evaluation integrity.

**Evaluation Publication Review**:
Assessment of proposed evaluation disclosures against authorization, confidentiality, scientific transparency and ongoing held-out exposure requirements.

**Benchmark Contamination**:
Exposure to or dependence on benchmark cases, reference answers, or related development material that undermines the intended independence of an evaluation. Possible contamination remains an evaluation limitation rather than being presumed absent.

**Evaluation Contamination Incident**:
An event or credible suspected event that compromises the required exposure boundaries of an evaluation and requires assessment of its affected scope and validity.

**Blinded Assessment**:
Assessment of defect claims without disclosure of their producing experimental configuration where practical, using predefined semantic matching and substantiation criteria and preserving evaluator uncertainty or disagreement.

**Experiment Manifest**:
A documented description of benchmark and reference versions, experimental configurations, resources, execution, evaluation procedures and outcomes sufficient to examine or repeat an experiment under specified conditions.

**Protected Evaluation Manifest**:
A restricted manifest binding exact evaluation assets, versions, partitions and custody information without prematurely exposing protected material.

**Evaluation Acceptance Criterion**:
A predefined criterion for judging whether experimental evidence supports a practically meaningful improvement, equivalence, inferiority, or an inconclusive result, considering quality, costs, false claims, protocol conformance and uncertainty. It is established before held-out evaluation and is distinct from validating an individual specification.

**Evaluation Integrity Invariant**:
A required condition of the evaluation methodology that protects answer isolation, fair comparison, honest treatment of unresolved and failed runs, predefined evaluation criteria, or evidence-bounded effectiveness claims.

## Validation gate

**Validation Gate**:
An evidence-based evaluation of whether an identified **Specification Snapshot** satisfies the mandatory conditions of an applicable **Validation Policy** for its stated intended use and scope. Passing does not establish absolute correctness, completeness, or correctness of a future implementation.

**Validation Evaluator**:
The logical role responsible for assessing **Gate Conditions** against applicable evidence and deriving the **Validation Result** for the identified snapshot, scope, intended use and **Validation Policy**. It is distinct from the **Adjudicator**, experimental evaluation roles and human authority over intent, trade-offs or risk.

**Assurance Context**:
The intended use, scope and material governing conditions to which a validation claim applies. A materially changed context establishes a distinct bounded assurance claim rather than modifying the meaning of an earlier result.

**Validation Policy**:
A versioned, authorized set of acceptance criteria for an identified **Assurance Context**, including required examination and independence, blocking conditions, permitted residual risk and revalidation requirements. It is established before review; an authorized version remains immutable and is not retroactively substituted for another policy.

**Policy Evolution**:
Authorized, versioned change of a **Validation Policy**, preserving historical policy identity, authorization and evaluation records. A successor policy is authorized before new examinations intended to satisfy its requirements; prior examinations retain their original policy provenance.

**Policy Relaxation**:
Reduction of applicable acceptance or assurance requirements relative to an earlier **Validation Policy** for comparable circumstances. Post-review relaxation for an unchanged material **Assurance Context** is prohibited; a legitimately different context may justify a new policy and distinct evaluation without rewriting the earlier result.

**Policy Impact Assessment**:
Assessment of how **Policy Evolution** affects existing evidence, examinations, decisions, **Risk Acceptance Records**, applicable gate conditions and assurance obligations. Historical records retain their original policy provenance; continued applicability is established rather than assumed.

**Condition Correspondence**:
A traceable relationship between predecessor and successor **Gate Conditions**, distinguishing unchanged, modified, newly introduced and no-longer-applicable conditions and their evidence dependencies. Correspondence alone does not establish satisfaction of a successor condition.

**Evidence Reuse Assessment**:
Evidence-based determination of whether earlier **Evidence** remains applicable and sufficient for a successor requirement, considering provenance, scope, premises, conditions, reliability and the actual examination or assessment that produced it. Evidence reuse is distinct from transferring a prior condition assessment or **Validation Result**.

**Policy Transition Record**:
The auditable record of an authorized **Policy Evolution** between identified predecessor and successor policies, including authority, rationale, material **Assurance Context** changes, **Policy Impact Assessment**, **Condition Correspondence**, evidence reuse, affected decisions and risk acceptances, and additional obligations. It preserves historical policy and assessment identities.

**Policy Transition Plan**:
An identified plan for the additional examination, investigation, adjudication and reassessment obligations arising from an authorized policy transition. It preserves predecessor review bindings and checkpoints and identifies the successor policy before new examinations intended to meet it.

**Successor Policy Evaluation**:
A distinct **Validation Gate** evaluation against a newly authorized successor **Validation Policy**, using established applicable prior and additional evidence, with its own **Validation Record**. It preserves predecessor results and does not retrospectively substitute the successor criteria into earlier evaluations.

**Validation Result**:
A recorded outcome of evaluating a **Validation Gate**, bound to its specification snapshot, policy, scope and supporting assurance package. Pass means all applicable mandatory conditions are established as satisfied; Fail means at least one is demonstrably violated; Unresolved means satisfaction is insufficiently established without an established failing condition. Pass, Fail and Unresolved are the validation outcomes; an assurance limitation does not create a Qualified Pass outcome. Not evaluated is distinct from Unresolved.

**Framing Invariance**:
The property that equivalent evidence, obligations, authorization and **Assurance Context** yield equivalent validation outcomes regardless of the representation of findings.

**Qualified Pass**:
A passing **Validation Result** bounded by its applicable intended use, scope, policy and disclosed permitted residual risks or restrictions. Pending mandatory conditions do not qualify for a pass.

**Proceed Authorization**:
An **Authorized Decision** permitting a downstream activity within the decision-maker's mandate, potentially notwithstanding a non-passing **Validation Result**. It does not alter the evidence, gate criteria, or original validation result.

**Proceed Authorization Record**:
An auditable **Decision Record** establishing permitted downstream activities, authority, applicable constraints, validation context, restrictions and reconsideration triggers.

**Authorization Boundary**:
The limits of activities permitted by an applicable authorization, including scope, conditions, resources and validity.

**Gate Condition**:
An individual criterion of a **Validation Policy** whose applicability and satisfaction are evaluated against the identified **Specification Snapshot**, use, scope and supporting evidence.

**Risk Eligibility Condition**:
A **Gate Condition** governing whether applicable findings and residual risks satisfy the authorized **Validation Policy**'s risk criteria.

**Gate Condition Assessment**:
The evidence-based assessment of a **Gate Condition** as satisfied, violated, unresolved, or not applicable, with supporting rationale and justified exclusions. Applicable mandatory conditions determine the **Validation Result** without averaging their assessments.

**Non-waivable Condition**:
A **Gate Condition** that cannot be treated as satisfied through **Risk Acceptance** or **Proceed Authorization**, including foundational integrity requirements and applicable mandatory constraints beyond the decision-maker's **Authority**.

**Assurance Integrity Condition**:
A foundational **Non-waivable Condition** governing the truthfulness and evidential integrity of an assurance claim.

**Policy-Specific Non-waivable Condition**:
A mandatory **Gate Condition** that cannot be satisfied through exceptions or **Risk Acceptance** under the applicable **Validation Policy**, distinct from universally protected assurance integrity requirements.

**Blocking Finding**:
A **Finding** that prevents a passing **Validation Result** under the applicable **Validation Policy**, because it establishes a violation or leaves a mandatory condition unresolved. Blocking is distinct from the finding's **Severity Assessment** or **Finding Disposition**.

**Finding Risk Assessment**:
Assessment of a **Finding**'s applicability, evidential support, severity, resolution and remaining risk against applicable risk eligibility requirements.

**Validation Blocking Matrix**:
The explicit ordered decision rules mapping finding and risk assessment inputs, including **Risk Acceptance Eligibility** and **Risk Acceptance Applicability** under the applicable authorized **Validation Policy**, to condition-level outcomes. The matrix consumes policy permissions rather than independently defining them; its risk-condition assessments are distinct from the aggregate **Validation Result**.

**Risk Eligibility Record**:
A traceable account of individual and cumulative risk assessments, applicable authorized policy and decision rules, separate **Risk Acceptance Eligibility** and **Risk Acceptance Applicability** assessments, acceptance determinations and resulting condition assessments.

**Blocking Uncertainty**:
**Material Uncertainty** that prevents establishing satisfaction of an applicable mandatory **Gate Condition**.

**Residual Risk**:
Risk or material uncertainty remaining after examination, adjudication, correction or mitigation, within an identified scope and intended use. Its acceptance does not establish the truth or resolution of the underlying claim.

**Unaccepted Residual Risk**:
**Residual Risk** for which no applicable, valid **Risk Acceptance** has been established.

**Residual Risk Assessment**:
An assessment of individual, cumulative and interacting **Residual Risks**, including their applicability, materiality, consequences, permitted acceptance, mitigations, conditions and reassessment triggers.

**Default Validation Policy**:
CounterSpec's predefined, directly usable conservative baseline **Validation Policy** for independent adversarial review, requiring sufficient coverage, adjudication and risk-sensitive treatment of findings and uncertainty. For applicable, substantiated, unaddressed defects, the default prohibits **Risk Acceptance** of Critical and High residual risk, permits consideration of Medium and Low residual risk subject to applicable conditions and constraints, and does not establish eligibility from Unknown severity alone. Low defects require justified disposition and established absence of remaining material risk or valid applicable Risk Acceptance of that risk; deferral alone is insufficient. Its identified version must be explicitly authorized and bound to the **Assurance Context** before review; selecting the baseline is not itself authorization, Risk Acceptance or validation. The default independently assesses applicable **Cross-Examination** assurance: evidenced adequate scrutiny satisfies its condition, feasible-but-omitted mandatory scrutiny violates it, and documented infeasibility or unestablished satisfaction leaves it Unresolved absent established violation. Explicitly authorized, versioned **Adapted Validation Policies** may adapt the baseline without waiving foundational integrity requirements.

**Adapted Validation Policy**:
An explicitly authorized, versioned **Validation Policy** that modifies default acceptance criteria for a justified **Assurance Context** while preserving foundational integrity. An adaptation permitting High residual risk must explicitly authorize the relevant risk category before examination; exceptional **Critical Risk Acceptance** retains heightened independent assessment and human authority requirements. A pre-authorized adaptation may specify different cross-examination requirements for a justified, bounded Assurance Context while preserving foundational integrity and limiting the resulting claim to established assurance. Neither adaptation nor individual Risk Acceptance permits retrospective policy relaxation for an unchanged material Assurance Context.

**Validation Coverage Assessment**:
Evaluation of evidenced **Review Coverage**, examination methods and limitations against the coverage and independence requirements of the applicable **Validation Policy**. A justified focused scope is distinct from inadequate examination of a mandatory scope.

**Minimum Coverage Floor**:
The minimum applicable substantive examination coverage required by the applicable **Validation Policy**.

**Coverage Reconciliation**:
The traceable comparison of applicable review obligations against established **Substantive Examinations**, reusable evidence, exclusions and outstanding gaps.

**Coverage Adequacy**:
Established satisfaction of applicable coverage requirements for an identified **Assurance Context** and **Review Scope**. It does not establish detection completeness.

**Validation Record**:
The auditable record of a **Validation Gate** evaluation, binding its **Validation Result** to the identified specification snapshot, policy version, intended use, scope, condition assessments, evidence, review and adjudication packages, limitations, residual risks, evaluator, timing and revalidation triggers.

**Gate Revalidation**:
Reassessment of a **Validation Gate** and the applicability of its result when material changes to the snapshot, context, policy, evidence, authority, risks or other relevant conditions occur. It preserves historical validation records and is distinct from the **Revalidation** of an individual finding.

**Validation Handoff**:
The provision of an identified **Specification Snapshot**, its applicable **Validation Record**, constraints, assumptions, dependencies, accepted residual risks, restrictions and revalidation triggers to downstream activities. It does not itself confer **Proceed Authorization** or permit unrecorded changes.

**Validation Invariant**:
A required property of applicable CounterSpec validation gates protecting baseline identity, mandatory acceptance criteria, epistemic integrity, truthful examination records, authority, traceability, evolution or bounded assurance claims.

## Decision workflow integration

**Decision Workflow Integration**:
An optional connection between CounterSpec and an external decision-making workflow, such as Wayfinder, that exchanges traceable references to decision needs, findings, resolutions and other relevant artifacts while preserving each system's authority and canonical records.

**Decision Map**:
In Wayfinder, a shared index of a defined planning destination, decision tickets, their dependencies, resolved decisions, unexplored questions and scope boundaries. It does not replace the individual tickets' resolution records or the **Specification**.

**Decision Ticket**:
In Wayfinder, an identifiable question to resolve on the route toward a **Decision Map**'s destination, including supported prerequisite investigations or tasks that unblock a decision. It is distinct from a **Finding** or implementation work item.

**Decision Need**:
An outstanding question requiring an applicable authorized determination, such as clarification of intent, resolution of a governing conflict or permitted risk acceptance. A **Finding** may expose one or more decision needs, but an evidence gap or correction under established intent does not necessarily require a new decision.

**Fog of War**:
In Wayfinder, in-scope planning uncertainty that is not yet sufficiently sharp to express as an actionable **Decision Ticket**. It is distinct from questions already ticketed or work outside the destination.

**Decision Review**:
A review of a proposed decision and its relevant specification context before the decision is finalized, with an identified **Review Baseline** and bounded **Review Scope**.

**Incremental Review**:
A review of accumulated decisions and an evolving specification, bounded to an identified snapshot, context and scope. It does not automatically inherit or establish whole-specification coverage.

**Specification Review**:
A review of an identified **Specification Snapshot** within a stated scope, including preparation for a **Validation Gate** where applicable. Review completion is distinct from a passing **Validation Result**.

**Referral Eligibility**:
Established satisfaction of the applicable adjudication, record preservation, disclosure, cross-examination where feasible (or **Documented Cross-Examination Infeasibility**), and authority requirements for transferring a **Decision Need** to a **Decision Workflow Integration**. Referral eligibility does not establish Review Completion, validation or operational permission.

**Request–Referral Correspondence**:
Traceable semantic relationships between **Decision Requests**, **Decision Needs** and **Decision Referrals**, preserving common context, identities and workflow distinctions.

**Decision Request Reconciliation**:
Assessment of outstanding and answered **Decision Requests** against applicable authority, scope, evidence, existing decisions and remaining **Decision Needs**.

**Decision Referral**:
A structured handoff of an identified **Decision Need** to a decision-making workflow, preserving its question, originating snapshot, affected items, related findings, evidence and uncertainty, relevant alternatives, material consequences, authority and dependencies.

**Escalation Integrity**:
Preservation of timing, disclosure, authority, review continuity, traceability and reconciliation requirements throughout decision escalation.

**Decision Matching**:
Semantic assessment of whether a **Decision Need** corresponds to an existing decision question or resolution within the applicable scope and context. Matching can identify equivalent, related, distinct or previously resolved questions without conflating individual findings or relying solely on wording.

**Decision Return**:
The handoff of an external decision workflow's resolution to CounterSpec's adjudication process, with its provenance, authority, applicable scope, rationale, conditions and links to the originating **Decision Referral** or **Decision Need**. Receipt or ticket closure alone establishes neither an applicable **Authorized Decision** nor verified **Finding Resolution**.

**Decision Workflow Contract**:
The portable semantic contract of a **Decision Workflow Integration** for discovering, matching, referring, linking, returning and reconciling decision-related artifacts without requiring a particular tracker, agent harness or representation.

**Integration Authority Mode**:
The permitted operational scope of a **Decision Workflow Integration**, expressed as read-only, proposal, or authorized write access. Operational permission does not itself confer authority to substantively resolve a decision.

**Integration Reconciliation**:
The assessment of linked artifacts and their observed revisions to identify discrepancies, stale or missing references, duplicate referrals, conflicting changes and outstanding integration obligations. It does not equate external workflow state with **Finding Resolution** or **Validation Result**.

**Integration Limitation**:
A restriction, failure or unresolved discrepancy of a **Decision Workflow Integration** that affects its ability to exchange or establish relevant information, access, provenance or authorized changes. It is disclosed and assessed for its effect on adjudication and validation rather than assumed to be resolved.

**Integration Invariant**:
A required property of applicable decision workflow integrations protecting independence, canonical ownership, authority, traceability, identity, lifecycle distinctions, scope and integrity.

## Portability

**Portable Core**:
The harness-independent collection of CounterSpec skills, role mandates, specification and assurance artifact contracts, review protocols, validation policies and evaluation methodology. Its semantics and applicable invariants do not depend on an individual **Agent Harness** or **Harness Adapter**.

**Agent Harness**:
An environment that provides agents with instruction loading, context, tools, execution and coordination capabilities. Its native features are distinct from the semantic responsibilities and assurance requirements of the **Portable Core**.

**Harness Adapter**:
A harness-specific realization of the **Portable Core**'s required execution and interaction semantics using the capabilities of an identified **Agent Harness**. It depends on the core rather than redefining the core's obligations or invariants.

**Portable Skill**:
A reusable CounterSpec capability described using the open Agent Skills standard, with instructions and supporting resources that express harness-independent responsibilities and outcomes. Native invocation or configuration extensions do not replace its canonical instructions.

**Agent Role Mandate**:
The portable responsibilities of an agent role, including intended examination or decision-support behavior, permitted inputs and actions, information exposure boundaries, required artifacts and handoff obligations. A **Critic Mandate** specifies a critic's particular examination focus; native configuration and model selection are distinct from the role's semantics.

**Portable Artifact**:
An identifiable specification or assurance artifact whose meaning, applicable scope, identity, provenance and relevant version can be preserved across execution environments. Human-readable representations and structured records remain distinguishable from their canonical source.

**Canonical Target Representation**:
The designated portable representation of a logical artifact category, independent of its eventual concrete schema or storage implementation.

**Artifact Representation Inventory**:
A traceable mapping of logical artifact categories to their **Canonical Target Representations**, embedding relationships or authoritative external references.

**Representation Coverage**:
Accounting for required logical artifact categories through designated target representations, structured embedding or authoritative references.

**Artifact Payload**:
The original content of an artifact, distinguishable from structured metadata and provenance records describing it.

**Structured Artifact Record**:
A schema-governed, machine-readable representation of the logical contents or metadata of a **Portable Artifact**.

**Artifact Manifest**:
A structured record identifying a collection of artifacts, their versions, membership and relationships.

**Artifact Reference**:
A traceable link to an identifiable artifact or source, preserving the relevant version, provenance and relationship.

**Artifact Reference Integrity**:
Preservation of identifiable artifact references, relevant versions, provenance, relationships and applicable access boundaries during interchange.

**Artifact Schema**:
A versioned structural contract for representing a type of structured **Portable Artifact**, including its required fields and relationships. Structural conformance does not establish the truth, authority or epistemic adequacy of its contents.

**Execution Mode**:
The way the CounterSpec protocol is coordinated, such as human-mediated manual execution, native agent-harness coordination or external automated execution. Applicable protocol and independence requirements remain in force regardless of mode.

**Harness Adapter Contract**:
The portable logical obligations for loading and binding core instructions, establishing context boundaries, executing assigned roles within authority and budgets, preserving and disclosing original records, transferring artifacts and checkpoints, and reporting limitations. A **Harness Adapter** realizes these obligations without changing their semantics.

**Harness Capability Profile**:
An identified description of the capabilities of an execution environment relevant to CounterSpec, including context isolation, artifact preservation, permitted investigation tools, human interaction, resumption and integrations. A declared capability is distinct from evidenced satisfaction of an obligation in a particular run.

**Capability Assessment**:
Assessment of the requirements of an applicable protocol and policy against available and authorized capabilities, including equivalent alternative execution modes and unavailable or unestablished capabilities. It does not substitute for assessment of actual **Protocol Conformance**.

**Cross-harness Execution**:
Execution of portions of a CounterSpec review across different **Agent Harnesses**, preserving the shared **Review Baseline**, role mandates, appropriate information boundaries, individual execution provenance and portable outputs. Harness heterogeneity does not itself establish independence or empirical effectiveness.

**Execution Limitation**:
A restriction, failure or unestablished capability affecting an execution's ability to fulfil an applicable obligation of the **Harness Adapter Contract**, protocol or policy. It is recorded and assessed for its effect on conformance, adjudication and validation rather than silently waived.

**Release Manifest**:
An identified description of a CounterSpec release's applicable component versions, including skills, role mandates, protocols, artifact schemas, policies, adapters, integration contracts and declared compatibility requirements.

**Artifact Compatibility**:
The ability to exchange or interpret versions of a **Portable Artifact** without losing required meaning, identity, provenance or relationships. Versions requiring conversion or reassessment are distinguishable from directly compatible versions.

**Artifact Migration Record**:
A traceable account of an artifact conversion, including source and destination versions, preservation of meaning and any limitations or reassessment requirements.

**Adapter Conformance**:
An evidence-based assessment of a **Harness Adapter** against its applicable **Harness Adapter Contract** and supported environment versions, including static, interoperability, protocol and failure-path obligations. It does not establish conformance of every review execution or comparative review effectiveness.

**Portability Invariant**:
A required property of the **Portable Core** and its applicable execution and integration realizations protecting dependency direction, canonical semantics, artifact identity, authority, independence, limitation disclosure, continuity and evidence-bounded compatibility claims.

## Optional formalization

**Formal Analysis**:
Examination of a **Formal Representation** and specified properties through explicit mathematical reasoning or machine-checkable methods. Its **Logical Assurance** is bounded by the model, premises, analysis scope and method, rather than establishing empirical or normative assurance.

**Formalization Target**:
An identified specification property or logical relationship selected for optional **Formal Analysis**, such as consistency, safety, reachability, progress, non-vacuity or logical implication.

**Formalization Scope**:
The explicitly bounded specification items, selected interpretations, premises, environmental assumptions, modeled behaviors and excluded aspects to which a **Formal Representation** and associated analysis apply.

**Consistency**:
The joint satisfiability of applicable modeled constraints under identified premises and conditions. Consistency in a representation does not itself establish external feasibility, completeness or alignment with intent.

**Safety Property**:
A property requiring that an identified prohibited condition, event or behavior never occur within the applicable modeled scope and premises.

**Reachability Property**:
A property concerning whether a specified state or scenario can be reached through an admissible modeled behavior from the applicable starting conditions. Possibility of reaching an outcome is distinct from a guarantee of eventual progress.

**Progress Property**:
A property requiring an identified outcome to occur eventually under applicable modeled conditions and assumptions. Its assurance is conditional on the relevant environmental and execution premises.

**Non-vacuity Check**:
An examination of whether a claimed property meaningfully exercises its intended guarantee, including whether relevant triggering conditions or required scenarios can occur. Syntactic satisfaction alone does not establish meaningful assurance.

**Logical Implication**:
A logical relationship in which a conclusion holds whenever its identified premises hold under the applicable interpretation and scope. Establishing the implication does not independently establish the truth or authorization of those premises.

**Formal Analysis Result**:
The recorded logical outcome of an identified **Formal Analysis**, distinguishing established or refuted properties, satisfiable or unsatisfiable constraints, explicitly bounded conclusions and inconclusive analysis according to the question examined. An unperformed analysis is distinct from an inconclusive result, and a bounded result does not establish an unrestricted guarantee without justified completeness.

**Model Fidelity Assessment**:
Assessment of how a **Formal Representation** corresponds to the relevant semantics of its **Specification Snapshot**, including traceability, selected interpretations, preserved qualifiers and conditions, introduced premises and excluded behaviors. Correct analysis of a representation does not itself establish its fidelity.

**Formal Abstraction**:
A deliberate representation of selected behaviors or relationships within a **Formalization Scope**, omitting or simplifying some details. Its exact, overapproximating, underapproximating or unestablished relationship to the represented semantics and applicable property-preservation conditions bound transferable conclusions.

**Model Counterexample**:
An admissible case or behavior within a **Formal Representation** that violates an examined property under its stated premises. It is distinct from an established **Counterexample** to the underlying specification or a substantiated defect claim.

**Counterexample Applicability Assessment**:
Assessment of whether a **Model Counterexample** corresponds to an applicable specification scenario, preserving the relevant premises, modeled behavior, traceability, property, evidence and material consequences. It distinguishes applicable challenges from abstraction artifacts and concerns whose applicability remains unestablished.

**Formal Analysis Record**:
The auditable record of a **Formal Analysis**, identifying the specification snapshot, representation/version, formalization scope, property, premises, fidelity assessment, abstraction, bounds, method and configuration, result, available proof or witness evidence, limitations, dependencies and reassessment triggers. It supplies traceable evidence to the existing **Evidence Record** model rather than replacing it.

**Formal Revalidation**:
Reassessment of the applicability of a **Formal Representation**, **Formal Analysis Record** or associated logical assurance claim after relevant changes to represented items, interpretations, premises, properties, abstraction, methods or fidelity evidence. Prior records remain historically traceable, and retained assurance requires established applicability of its dependencies.

**Formalization Invariant**:
A required property of applicable CounterSpec formalization and analysis that protects fidelity, conditional assurance, result integrity, non-vacuity, counterexample applicability, independent evidence provenance, authority and evolution.
