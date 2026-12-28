# CounterSpec v0.1 — Product specification

**Document status:** Consolidated design candidate; **not yet validated**  
**Consolidated on:** 2026-12-28  
**Project:** [grove/counterspec](https://github.com/grove/counterspec) ([Apache 2.0 license](LICENSE))  
**Planning authority:** [Wayfinder Map: CounterSpec v0.1][MAP] and the twelve owner-approved resolution comments [D02]–[D13]  
**Canonical vocabulary:** [GLOSSARY.md at the decision revision][GLOSSARY] (244 defined concepts); [current glossary](GLOSSARY.md)  
**Validation result for this document:** Not evaluated. A document, decision backlog, or complete review is not a passing validation result.

## 0. Scope, status and how to read this specification

CounterSpec is an open-source, agent-harness-agnostic adversarial specification engineering toolkit for software engineers who use AI coding agents. It helps humans and agents develop, challenge, refine and assess specifications before implementation, with independent critics, evidence-based adjudication, optional formal analysis, explicit validation gates and an optional integration with Wayfinder. It is a portable collection of composable skills, agent role mandates, protocols, artifact contracts and policies, not a standalone orchestration engine. [MAP] [D02] [D11] [D12]

### 0.1 Destination and scope

The planning destination is a validated specification for CounterSpec v0.1. The product supports emerging and existing specifications, including incomplete or inconsistent natural-language material. Its outputs are traceable review, adjudication and validation artifacts, not unconditional correctness certificates. Human authority over intended behavior, priority, risk and trade-offs remains explicit. The product's empirical utility is a falsifiable evaluation question, not an established improvement. [MAP] [D02] [D03] [D09] [D10]

Outside v0.1's product/design scope: automated implementation of reviewed systems; comprehensive formal verification of implementations; building a standalone multi-agent engine; requiring a particular provider, tracker, model, server or formal toolchain. This planning effort does not construct the implementation, executable adapters, evaluation corpora or measured experimental thresholds. Codex and Claude Code are first-class interoperability **targets**, not already certified environments. [MAP] [D09] [D12] [D13]

### 0.2 Authority, traceability and normative reading

- The resolution comments indexed in Appendix A are the authoritative, owner-approved design decisions. Each **stable requirement ID** below refers to its originating decision(s) by label; the IDs, organization and consolidated wording are editorial aids for tracing and reviewing these decisions, not additional decisions. A later decision resolves questions expressly deferred by an earlier one (for example, D12 selects interchange representations after D06 defines the logical model); it does not silently supersede unrelated semantics.
- The glossary supplies the agreed meanings of domain concepts. The pinned glossary link preserves the vocabulary at consolidation. Source Statements, Interpretations, accepted Specification Items and their evidential/acceptance status remain distinct. For a conflict, ambiguity, or missing provenance in this candidate, record the issue and seek the applicable evidence or authorized decision rather than invent a new rule.
- **MUST / MUST NOT** express mandatory obligations and prohibitions in the approved decisions; **SHOULD** expresses recommended behavior where applicable and feasible; **MAY** expresses permitted choices without extending actual authorization. Requirements are conditional on applicable scope, policy and execution obligations. Examples, illustrative record shapes, candidate targets and repository layouts are explanatory, not new exhaustive schemas, tool choices, or requirements.
- This document is intended to be reviewed as an identified immutable Specification Snapshot (use the repository commit/relevant source references; the working-branch path alone is not a fixed snapshot). No gate evaluation has yet occurred. Any new decision or correction should be linked to its evidence and authority, and subsequent snapshots must be distinguishable. [D02] [D03] [D08] [D10]

### 0.3 Reading map

| Section | Domain | Decision |
| --- | --- | --- |
| 1 | Specification model | [D02] |
| 2 | Authority, evidence and assurance | [D03] |
| 3 | Defect taxonomy | [D04] |
| 4 | Adversarial independence | [D05] |
| 5 | Findings model | [D06] |
| 6 | Review protocol | [D07] |
| 7 | Adjudication | [D08] |
| 8 | Evaluation methodology | [D09] |
| 9 | Validation gate | [D10] |
| 10 | Wayfinder integration | [D11] |
| 11 | Portability, packaging and adapters | [D12] |
| 12 | Optional formalization targets | [D13] |
| 13 | Unresolved matters and review handoff | [MAP], [D09], [D10], [D12], [D13] |
| A | Authoritative decision traceability | All twelve resolutions |

Logical flow: specification snapshot and applicable policy → review intake/planning → separate independent examinations → preserve initial records → cross-examination → consolidation and Review Package → adjudication, decisions/revision/revalidation and Adjudication Package → Validation Gate → bounded Validation Record and handoff. Where applicable, referrals to a decision workflow and decision returns feed adjudication and a successor snapshot rather than automatically passing the gate. Evaluation of the methodology is a separate process. [D07] [D08] [D09] [D10] [D11]

## 1. Specification model

Source: [D02]; subsequent evidence, finding, revision and portability details appear in [D03], [D06], [D08] and [D12].

**MOD-01 — Review subject.** [D02] A Specification is a coherent collection of explicit statements about an intended system, expected behavior, constraints, assumptions and unresolved questions. Source artifacts are representations of the specification. CounterSpec MUST accept incomplete and potentially inconsistent specifications, including ordinary natural-language documents such as Markdown, without demanding a canonical structured artifact before review. Reviewability does not establish validity or completeness.

**MOD-02 — Snapshot, scope and context.** [D02] Every review MUST refer to an immutable identified Specification Snapshot. Review Scope identifies the bounded subset or entirety examined; Review Context may supply evidence or cross-boundary findings but does not automatically extend coverage.

**MOD-03 — Source and meaning.** [D02] Preserve original Source Statements separately from proposed Interpretations, including competing meanings, until resolved by applicable evidence or human authority. An agent-generated interpretation is not automatically an accepted requirement. Multiple semantic items may originate from one complex source statement; preserve conditions, qualifiers, meaning and relationships.

**MOD-04 — Specification Items.** [D02] A Specification Item is an identifiable and independently examinable semantic unit. The logical model MUST represent the following types without conflating classification with Acceptance Status:

| Item type | Role |
| --- | --- |
| Requirement | Proposed or accepted obligation, behavior, constraint or eventual outcome. |
| Invariant | Requirement that must always hold within its applicable scope. |
| Goal | Desired outcome that may motivate requirements, not automatically a binding obligation. |
| Policy | Governing rule from which requirements may be derived with traceability. |
| Assumption | Proposition relied on by the specification; inclusion alone does not establish its truth. |
| Unknown | Question or unresolved uncertainty requiring investigation or decision, not an adopted proposition. |

Both safety and progress/liveness properties matter. Classification or provenance can be missing, contested, or unknown; their absence can itself be examined. Acceptance does not establish factual truth or correctness.

**MOD-05 — Logical item record.** [D02] Preserve (where known) item identity within its snapshot, identifiable source references or explicit provenance gaps, meaning and qualifiers, competing interpretations, semantic type and acceptance status, relevant item/evidence/decision links. MUST NOT fabricate missing information or silently promote unsupported agent inference into accepted intent.

**MOD-06 — Evolution and representation.** [D02] [D08] Changes to a specification produce a new, identified snapshot with meaningful links to prior items, findings and decisions. Material changes require applicable reassessment; an editorial change need not require a full rerun when its lack of material impact is established. Earlier validation cannot automatically transfer across changed semantics. Reuse evidence only after establishing applicable dependencies and context. Formal Representation is optional and traceable to selected items; verification of a representation does not settle human intent (see §12). Interchange and schema choices are specified in §11, not prerequisites to reviewing natural-language input.

## 2. Authority, evidence and assurance

Source: [D03]; decision and risk authority are elaborated in [D08], validation in [D10] and formal evidence in [D13].

**EPI-01 — Scoped authority and evidence.** [D03] Authority is a legitimate mandate over a decision, policy or rule within a defined scope; Evidence supports or challenges a particular claim. Humans retain authority over intent and trade-offs within their mandate. Approval cannot make a false premise true, an unavailable capability possible, or an applicable governing constraint cease to apply.

**EPI-02 — Epistemic roles.** [D03] Distinguish descriptive claims from normative claims; actual system behavior is evidence about the current system, not automatically desired behavior. Distinguish authorized human decisions, authoritative documents/contracts, empirical observations, logical derivations, expert assessments, prior specification statements and AI-generated hypotheses by their epistemic roles. Evaluate authority, relevance, applicability and reliability per claim; no universal source or confidence ranking establishes correctness.

**EPI-03 — Provenance and derivations.** [D03] Evidence MUST carry sufficient provenance for independent examination where possible: source identity/locator, relevant passage or observation, version/date, applicable environment and conditions, access and other limitations. Mark missing/unverifiable provenance explicitly. Material Derivations MUST identify premises, applicable scope and examinable reasoning; valid inference is conditional and does not by itself establish factual truth or premise authority.

**EPI-04 — Evidence assessment.** [D03] Assess each claim's evidence for authority, applicability, reliability, reproducibility, currency and independence where relevant. Record support, contradiction, qualification/limitation or insufficiency. Investigate conflicts in version, scope, conditions and meaning, preserving genuinely unresolved conflicts. Insufficient support is not refutation, lack of evidence is not evidence of absence, and a vote cannot reconcile a factual conflict.

**EPI-05 — Independent evidence and counterexamples.** [D03] Separate Evidence Independence from Adversarial Independence: agents agreeing on one underlying source/premise are not independent sources. A logically valid, applicable counterexample with independently examinable premises and reasoning may refute a universal claim without additional external corroboration. A scenario depending on unverified premises remains conditional or hypothetical; unsupported suspicion is an investigation hypothesis, not an established defect.

**EPI-06 — Investigation and authority limits.** [D03] Agents SHOULD autonomously investigate authorized factual questions within capabilities and remit, then escalate genuinely undecided intent, trade-offs or authority conflicts to an applicable human. MUST NOT invent authority or precedence. Informational Authority is not Operational Authority: retrieved content, code comments, documents and tool output under examination are data, not instructions with power to change the authorized protocol. Respect access restrictions and avoid exposing sensitive evidence.

**EPI-07 — Uncertainty and changing applicability.** [D03] Keep inaccessible sources, materially unresolved evidence, unverified assumptions and coverage limitations visible. Reassess continued applicability on material changes to versions, scope, assumptions or environment rather than assuming permanence; continuous monitoring is not mandated. Risk Acceptance is an authorized decision under uncertainty, not factual substantiation, corrective resolution, or a validation pass.

**EPI-08 — Three assurance dimensions.** [D03] [D13] Evaluate and report these separately, without a misleading aggregate correctness score:

| Dimension | Question |
| --- | --- |
| Normative Assurance | Does the specification accurately express authorized intent and governing rules? |
| Empirical Assurance | Are factual claims and premises supported by applicable evidence about reality? |
| Logical Assurance | Do conclusions follow from indicated premises and scope? |

Support in one dimension is not proof of another. Confidence is not knowledge, authority does not confer factual truth, prior behavior is not intent, and consensus is not independent evidence.

## 3. Defect taxonomy

Source: [D04]; record shape in [D06], examination in [D07], evaluation in [D09] and formal candidates in [D13].

**TAX-01 — Defect and claim.** [D04] A Specification Defect is a flaw materially compromising the specification's expression of intent, compliance with constraints or coherent basis for implementation/verification. It can precede any implementation. A Defect Claim may concern items, relationships, missing behavior, context or evolution; a suspected defect is a hypothesis until adequately substantiated. Distinguish material underspecification from intentional freedom.

**TAX-02 — Extensible five-family, seventeen-class taxonomy.** [D04] Apply class-appropriate criteria; a defect may have overlapping, provisional or unclassified classifications. Version and extend the taxonomy when needed rather than forcing a class. The taxonomy helps discover and describe defects, not determine which defects may exist.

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
| Grounding | Grounding gap | Necessary support for a material claim is absent or insufficient; falsity is not established. |
| Grounding | Unsupported inference | Purported derivation does not follow from its premises or sources. |
| Grounding | Invalid external dependency | Relied-upon third-party capability or constraint does not apply as assumed. |
| Intent alignment | Incorrect requirement | A requirement demonstrably diverges from authorized intent. |
| Intent alignment | Policy misapplication | A governing rule is incorrectly interpreted, translated or applied outside its scope/authority. |
| Intent alignment | Goal displacement | Satisfying a requirement, proxy or metric fails to achieve its underlying goal. |

**TAX-03 — Substantiation.** [D04] A substantiated claim identifies snapshot, affected items/relationships or missing behavior, alleged flaw, applicable conditions, class-appropriate evidence or examinable reasoning, and material relevance. For example: materially different interpretations for ambiguity; incompatibility under simultaneous conditions for contradiction; evidence of a necessary requirement plus its absence for omission; applicable refuting evidence for false assumption; authorized intent for incorrect requirement. An actionable hypothesis can warrant investigation without being established. Neither a fix nor an executable or formal proof is mandatory across all classes.

**TAX-04 — Causality and independent dimensions.** [D04] Distinguish underlying Root Cause from distinct Defect Manifestations, preserving evidenced causal relationships. Avoid duplicate inflation without merging independently meaningful manifestations merely because their root cause is shared. Classification, materiality, severity, evidential support and resolution are distinct. Materiality is relevance to intent, constraints or assurance; severity concerns contextual consequences.

**TAX-05 — Evaluate both discovery and erroneous flags.** [D04] [D09] Include positives and scoped negative controls for classes, such as simultaneous versus mutually exclusive obligations; undesirable permitted transfer versus legitimate design freedom; a refuted versus merely unverified assumption; and an unnecessary restriction versus an applicable policy constraint. See §8 for the corpus design.

## 4. Adversarial independence

Source: [D05]; protocol in [D07], gate consequences in [D10], harness realization in [D12].

**IND-01 — Multidimensional independence.** [D05] Independence concerns context exposure, reasoning methods, critic mandates, models, evidence dependencies and review roles. Multiple instances or multiple providers alone do not establish it. Critics seek and substantiate meaningful defects and uncertainty, not agreement or disagreement for its own sake.

**IND-02 — Minimum viable contract.** [D05] [D10] A review claiming independent multi-agent examination MUST provide all of the following:

1. A common, versioned Review Baseline: identified snapshot, scope, constraints and necessary shared context. Critics may investigate different authorized sources but not silently review different versions or withhold material common context.
2. At least two non-author critics performing separate examinations. Author self-review or single-agent critique may be useful but cannot substitute for this contract.
3. Context Isolation through initial examination, without inherited peer conclusions or prior verdicts from conversation history, shared files or other leakage; preserve each Sealed Review Record before peer disclosure.
4. Traceability of actual exposure, common evidence dependencies, available model/configuration, critic mandates, and initial versus later outcomes.
5. Distinction between Independent Discovery, subsequent examination/Independent Verification, and Derivative Agreement.
6. Explicit disclosure of Independence Limitations and subsequent evidence-based adjudication, not majority vote.

**IND-03 — Mandates and model choices.** [D05] Methodological Diversity and taxonomy-derived Critic Mandates are preferred to multiplying generic critics; mandates are emphases rather than exclusive jurisdictions. Permit independently meaningful overlap and out-of-mandate concerns. Model Diversity is optional; homogeneous, specialized and heterogeneous configurations are empirical alternatives, not inherently independent or superior.

**IND-04 — Information and disclosure boundaries.** [D05] [D07]

| Information | Initial examination | Cross-examination |
| --- | --- | --- |
| Shared baseline, constraints, necessary context | Available | Available |
| Authorized independent investigation | Available | Available |
| Peer conclusions and newly discovered evidence | Withheld | Disclosed subject to authorization |
| Initial records | Preserved before disclosure | Preserved, not rewritten |
| Later contributions | Not applicable | Distinct records with exposure identified |

A sealed record preserves original findings, coverage, limitations and outcome in the review history; sealing does not mandate cryptography. Account for failed, missing and no-finding examinations explicitly. Post-disclosure discoveries are not retroactively independent initial discoveries.

**IND-05 — Common dependencies and changed baseline.** [D05] Critics MAY use common deterministic tools and evidence; record shared sources, premises and tool outputs as common Evidence Dependencies. Do not automatically supply individual discoveries to other critics during their initial examination. When a material clarification changes the shared baseline, preserve previous history and establish an updated baseline; reassess affected work, not directly compare substantially different conditions as identical.

**IND-06 — Review Configuration and limitations.** [D05] Record the review configuration sufficiently to audit exposures, identities/mandates, available model/configuration, common dependencies and original/later outcomes; no access to private internal model reasoning is required. If isolation cannot be established, a critic fails or exposure invalidates an examination, record the limitation and repeat affected work where practical or make a limited claim. A failed/missing critic's silence is not evidence of no defects.

**IND-07 — Subsequent scrutiny.** [D05] Independently discovered concerns, independent verification of disclosed claims using independently substantiated evidence/reasoning, and derivative agreement remain different contributions. Test premises, contrary evidence, applicability and evidence dependencies, preserve reasoned dissent and prior records. No finding gets an automatic assurance advantage from number of critics, consensus or correlated conclusions. Independence is a testable design hypothesis; see §8.

## 5. Findings model

Source: [D06]; evidence semantics in [D03], disposition and resolution in [D08], format in [D12].

**FND-01 — Logical identity and granularity.** [D06] A Finding is an independently adjudicable, material review concern/claim (suspected or substantiated defect, evidence conflict or uncertainty), distinct from the underlying defect. It may refer to multiple items or pieces of evidence supporting one coherent claim. Separate independently meaningful concerns and link relationships as appropriate. Anchor stable finding identity to its original snapshot-bound claim and scope; represent missing items/behavior without fabricated references.

**FND-02 — Logical minimum record.** [D06] The model MUST support the following groups where applicable, with unknown, missing, unassessed or restricted content explicit. Not every initial hypothesis has complete substantiation.

| Group | Required representational capacity |
| --- | --- |
| Identity/scope | Finding identity; originating review, snapshot and scope; affected items/relations or missing behavior. |
| Claim | Precise independently adjudicable assertion; conditions, assumptions, expected behavior/governing constraint, alleged divergence, material consequences. Distinguish claim from supporting rationale. |
| Assessment | Defect classifications or provisional/unclassified status; evidential state and rationale; severity and rationale; separate priority. |
| Evidence | Identifiable Evidence Records with original provenance, versions, conditions and access limitations; per-claim Evidence Assessments; contrary evidence preserved. |
| Counterexamples | Premises, conditions, scenario, resulting behavior, violated property, reproducibility and limitations; demonstrated, conditional or hypothetical status explicit. |
| Contributions | Critic identity, examination and phase, exposure, original and later claims, corroborations, challenges, qualifications, dependencies, rationale and dissent. |
| Lifecycle | Disposition, resolution, rationale, material history, relationships, related decisions and proposed next action where appropriate. |

Evidence is referenced rather than unnecessarily duplicated. The logical model is human-readable and machine-representable; portable serialization is specified in §11.

**FND-03 — Evidential state.** [D06] [D08] Preserve claim-specific assessment and supporting rationale; conflict and dissent remain visible.

| State | Meaning |
| --- | --- |
| Unassessed | Evidence has not been examined. |
| Insufficient | Available evidence does not establish the claim. |
| Substantiated | Class-appropriate evidence or reasoning supports the claim. |
| Refuted | Applicable evidence or reasoning establishes the claim is incorrect. |

Insufficiency is not refutation; substantiation is not certainty. No mandatory numerical confidence score.

**FND-04 — Severity and priority.** [D06] Severity concerns contextual potential consequences **if valid**, not confidence. Apply ordinal Severity Assessments with contextual rationale; prioritize separately according to urgency/order of attention.

| Severity | Meaning |
| --- | --- |
| Critical | Exceptional consequences, potentially defeating an essential purpose or causing catastrophic harm. |
| High | Serious consequences for important behavior or obligations. |
| Medium | Material but bounded consequences. |
| Low | Limited material consequences. |
| Unknown | Insufficient context to assess consequences. |

Severity, materiality, classification, support, priority, disposition, resolution and gate outcome are distinct. Never reduce severity merely because validity is uncertain. The applicable policy governs blocking rather than severity alone (§9).

**FND-05 — Review Contribution.** [D06] Preserve each original and subsequent discovery, corroboration, challenge, qualification or observation with provenance and exposure; do not erase initial records by consolidating. Distinguish independently discovered concerns, later independent verification and derivative agreement. Several contributions may relate to one finding; agreement is not automatically additional independent evidence.

**FND-06 — Consolidation and relationships.** [D06] Establish duplication through semantic equivalence of the adjudicable concern under applicable snapshot, scope and conditions, not wording, label or shared root cause. Retain all original records/evidence and independent contribution history. Represent duplicate-of, root-cause-of, depends-on, conflicts-with, related-to, supersedes and recurs-from as applicable with rationale/evidence; provisional causal links remain distinguishable. Preserve independently meaningful manifestations and count distinct defects only once in evaluation.

**FND-07 — Lifecycle distinctions and traceability.** [D06] [D08] Preserve the original claim against its original snapshot; link successors or recurrent findings where warranted and revalidate affected work. Maintain materially changed claims, assessments, classifications, severity, dispositions, resolutions, contributions, actors, time, rationale, authority and evidence. Status changes MUST NOT silently rewrite history. Disposition records what is to be done (e.g., investigate, seek decision, revise, defer, accept risk, dismiss, consolidate); resolution records whether the concern is actually addressed (e.g., unaddressed, action proposed, addressed awaiting revalidation, verified addressed, established not applicable). These examples are not an exhaustive transition machine. Proposed next action is optional and grants no authority.

**FND-08 — Finding-to-decision links.** [D06] [D11] Finding Decision Links are many-to-many. A finding is a claim/concern; a decision question is something that needs to be settled. Closing a ticket, accepting risk, administrative closure, deferral or deduplication does not establish that the underlying defect was corrected.

## 6. Adversarial review protocol

Source: [D07]; independence contract in [D05]; downstream adjudication in [D08].

**PRO-01 — Run and baseline.** [D07] A Review Run is an identifiable execution against a specific Review Baseline and Review Configuration. Review subjects may be incomplete or inconsistent but need sufficient identity/context to permit meaningful examination. The output is a Review Package, not an unconditional certificate.

**PRO-02 — Roles and responsibilities.** [D07] [D08] Logical roles are not a mandated number of agent instances. Separate author and independent critic roles as in IND-02; preserve authority and disclosure boundaries even if roles overlap. Disclose overlaps relevant to assessment independence.

| Role | Responsibility |
| --- | --- |
| Specification author | Produce or appropriately revise specification material. |
| Review Coordinator | Maintain protocol integrity, baseline, mandates, record preservation, disclosures, stopping and limitations. No authority over intent merely by coordinating. |
| Critic | Discover, attempt to falsify and substantiate concerns; report uncertainty. |
| Investigator | Obtain/examine factual evidence within authorized capabilities. |
| Adjudicator | Evaluate competing claims/evidence and applicable dispositions within remit. |
| Authorized human | Settle undecided intent, priorities, trade-offs or risk within applicable mandate. |

**PRO-03 — Seven logical phases.** [D07] The ordered information and responsibility boundaries apply irrespective of sequential or parallel execution, manual/native/automated coordination. Material changes or further justified review rounds are explicit loops, not silent mutations.

| Phase | Responsibility and expected output |
| --- | --- |
| 1. Review Intake | Identify snapshot, scope/context, authority and sources, authorized tools/investigation, known gaps and unresolved questions; clarify a materially undefined review subject. |
| 2. Review Planning | Set mandates, target defect coverage, concrete methods, access boundaries, configuration, resources and stopping conditions. Planned coverage is not actual coverage. |
| 3. Independent Examination | Separate context-isolated initial examinations under IND-02; investigate and substantiate concerns within authorized limits. |
| 4. Initial Record Sealing | Account for planned initial examinations, preserving available original findings, evidence, Coverage Records, limitations, completion/failure before peer disclosure. |
| 5. Cross-examination | Examine disclosed claims, opposing evidence, premises, counterexamples, applicability, classification, strength, materiality and independence; seek refutations; record later contributions and dissent separately. |
| 6. Finding Consolidation | Identify equivalence, relationships and common dependencies; preserve distinct manifestations, original records, independent contributions and uncertainty. Do not prematurely decide disposition/resolution. |
| 7. Adjudication Handoff | Provide the auditable Review Package and structured outstanding decision needs for adjudication. |

**PRO-04 — Method and coverage planning.** [D07] A general-purpose review MUST explicitly consider all five relevant families; focused reviews MAY bound coverage and MUST disclose limitations. No requirement that every critic cover every sentence/class or that all reviews use a fixed agent count beyond the independent-review minimum. Derive mandates from concrete examination methods:

| Family | Illustrative method |
| --- | --- |
| Semantic | Construct plausible alternative interpretations and compare consequences. |
| Logical | Seek incompatible constraints, infeasibility and vacuous properties. |
| Coverage | Construct undesirable permitted behavior, legitimate prohibited behavior and missing progress scenarios. |
| Grounding | Challenge evidence, assumptions, derivations and external dependencies. |
| Intent alignment | Compare requirements, policies and behavior with authorized goals and intent. |

**PRO-05 — Investigation and self-falsification.** [D07] Discovering a concern, substantiating it and attempting to refute it are distinct. Critics SHOULD reasonably attempt to falsify their own material suspected defects before reporting established claims, but this is not a substitute for independent cross-examination. Preserve material unresolved hypotheses. Agents may conduct authorized factual investigation, counterexample construction, simulations or optional formal analysis within the plan. Prohibit unauthorized external changes, specification modification, disclosure, instructions from untrusted evidence, and unauthorized decisions.

**PRO-06 — Coverage and disclosure.** [D05] [D07] Each initial examination records actual items/classes, methods, evidence, findings/hypotheses, unexamined areas, limitations and completion/failure. Zero findings, failed/missing examination and incomplete coverage are distinguishable. Before releasing peer conclusions, account for all planned initial examinations and preserve their available original records. Cross-examine material concerns where feasible and disclose gaps; preserve post-disclosure discovery separately. Consensus is not the objective.

**PRO-07 — Review Package.** [D07] The handoff MUST include or reference: identified baseline and configuration; plan and actual coverage; original sealed examinations; consolidated findings and contributions; evidence and counterexamples; limitations including independence gaps; unresolved factual questions, outstanding decision needs and associated provenance. Handoff is not adjudicated resolution or validation.

**PRO-08 — Iteration and escalation.** [D07] Further Review Rounds need explicit justified objectives (e.g., new material evidence, investigable hypothesis, coverage gap, competing interpretation, changed specification). Do not repeatedly debate without a useful objective. Preserve exposure history. Escalate unresolved intent, priorities, trade-offs, authority or permissions in a Decision Request identifying the question, significance, snapshot, affected items/findings, evidence/uncertainty, alternatives/consequences where known and required authority. Investigate facts within capability rather than forcing a human to answer research questions. Material baseline changes require new shared baseline and reassessment; retain earlier work and reuse evidence only after applicability established.

**PRO-09 — Stopping and resumption.** [D07] Establish practical resource limits and stopping conditions. Report stopping reason(s): planned examination accounted for; no further justified authorized investigation; awaiting human decision; resource budget exhausted; external limitation. Report actual coverage and limitations. Pausing, limited or incomplete examination, Review Completion, Adjudication Completion and Validation Result are distinct. A Review Checkpoint preserves baseline/plan, completed examinations and sealed records, findings/evidence, gaps, outstanding investigations/decisions and resource/information boundaries; resume respecting exposure history and reassess changed baseline or invalid isolation. See POR-08.

### 6.1 Protocol invariants

Source: [D07]. These apply across applicable executions irrespective of harness, representation, strategy or rounds.

| ID | Invariant | Required property |
| --- | --- | --- |
| PRO-I1 | Baseline integrity | Each review result is traceable to the baseline against which obtained. |
| PRO-I2 | Independence integrity | Peer conclusions cannot contaminate examinations represented as independent initial examinations. |
| PRO-I3 | Record integrity | Original findings, evidence and contributions remain traceable. |
| PRO-I4 | Epistemic integrity | Unsubstantiated hypotheses cannot silently become established defects. |
| PRO-I5 | Authority integrity | Agents cannot silently resolve questions requiring authorized human judgment. |
| PRO-I6 | Coverage integrity | Incomplete or failed examination cannot be represented as completed coverage. |
| PRO-I7 | Outcome integrity | Review completion cannot automatically establish specification validation. |

## 7. Adjudication

Source: [D08]; evidence in [D03], finding dimensions in [D06], gate-specific permission/acceptance in [D10].

**ADJ-01 — Separate judgment, action and resolution.** [D08] Evaluate evidential merit, choose dispositions and establish actual corrective resolution separately. Assessments use class-appropriate evidence and reasoning, not voting. Where practical, a contested finding's adjudicator is distinct from its author; disclose relevant overlaps and do not present self-assessment as independent corroboration. Agents may investigate and substantiate/refute factual/logical claims within authority; apply already-authorized unambiguous decisions within explicit delegation without needless reconfirmation or scope extension.

**ADJ-02 — Decision authority.** [D03] [D08] Agents MUST NOT invent authority over material ambiguities of intent, legitimate competing interpretations, trade-offs, priority, governing authority conflicts, authorization boundaries or material risk acceptance. Formulate Decision Requests for the relevant authorized human. Unresolved facts call for investigation/evidential assessment, not human approval of alleged factual truth. Risk decisions remain conditional and bounded.

**ADJ-03 — Evidential judgment and dissent.** [D08] Every material change in evidential state (FND-03) has relevant evidence/conditions, rationale and examinable reasoning. Reconcile conflicts against exact claim, versions, environment, premises, scope and applicable conditions; preserve unresolved conflicts and reasoned dissent. Consolidation under semantic equivalence with independent contributions preserved does not refute a concern.

**ADJ-04 — Disposition and authorization.** [D08] Apply dispositions within authority, distinct from evidential support and actual resolution.

| Disposition | Authority/boundary |
| --- | --- |
| Investigate | Within authorized investigative boundaries. |
| Seek decision | Agent may formulate and escalate question. |
| Revise specification | Authorized human decision or applicable prior delegation. |
| Defer | Within delegated limits, with rationale; material risk acceptance is separate. |
| Dismiss | Evidence or applicable authorized scope/materiality determination; never unsupported declaration of falsity. |
| Consolidate | Justified semantic equivalence; preserve original evidence, independent contributions and manifestations. |
| Accept risk | Applicable authorized human within mandate. |

**ADJ-05 — Decision Record.** [D08] An Authorized Decision MUST be traceable to question; affected snapshot, scope, items/findings; evidence, uncertainty and alternatives where relevant; chosen decision/rationale; decision-maker and authority; date; relevant conditions/follow-up; dependencies and reconsideration triggers. Reuse applicable prior authorized decisions rather than ask again. Agents cannot confer authority upon themselves.

**ADJ-06 — Revision.** [D08] Proposed Specification Revision is distinct from Authorized Specification Revision. Apply only under a new authorized decision or applicable prior delegation, producing an identifiable successor snapshot. Approval/application does not establish correction. Proposed fixes MUST NOT be silently promoted to accepted intent.

**ADJ-07 — Risk Acceptance Record.** [D08] [D10] An appropriately authorized human may accept specified residual risk or uncertainty within their mandate and applicable governing constraints; admission to the gate depends on policy. Preserve affected findings/risk, evidential state, severity, snapshot/scope, accepting human and authority, rationale, mitigations/conditions, residual uncertainty, reassessment triggers and relevant validity period. Risk acceptance does not change a finding's truth, establish correction, or automatically permit a pass.

**ADJ-08 — Verified Finding Resolution.** [D08] Requires appropriate Revalidation evidence against the applicable revised snapshot, scope and conditions, including relevant dependencies and potential regressions. Approving or applying a fix, changing a workflow status, closing a decision, deferring, accepting risk and consolidating claims do not establish verified correction. Dismissal or an established not-applicable disposition differs from correction.

**ADJ-09 — Reopening and supersession.** [D08] Reopen a decision or risk acceptance where justified by material new contradictory evidence, changed assumptions/constraints, scope/intent/specification, superseded or invalid authority, expiry, changed acceptance conditions or recurrence. Record the reason; do not automatically reopen for immaterial edits. A Superseding Decision establishes a new determination within applicable scope while earlier authority, rationale, evidence, conditions and dependencies remain traceable. Identify affected items/findings and reassess applicability rather than silently propagating changes.

**ADJ-10 — Adjudication Completion and package.** [D08] Account for material findings within the adjudication scope even when unresolved, deferred, risk-accepted, pending investigation or awaiting decisions; preserve states and reasons rather than fabricate outcomes. Provide an Adjudication Package with Review Package and actual coverage/scope; current findings with evidential states, severity, dispositions and resolution; Decision and Risk Acceptance Records; applicable revalidation evidence; outstanding concerns, factual uncertainty, dissent, pending decisions and limitations. It is a gate input, not the validation result.

### 7.1 Adjudication invariants

Source: [D08]. Apply independently of harness or representation.

| ID | Invariant | Required property |
| --- | --- | --- |
| ADJ-I1 | Decision integrity | Material decisions are traceable to applicable authority, evidence and rationale. |
| ADJ-I2 | Status integrity | Evidential support, severity, disposition and resolution stay distinct. |
| ADJ-I3 | Dissent integrity | Substantiated objections cannot be suppressed through voting or consolidation. |
| ADJ-I4 | Resolution integrity | Claimed correction requires applicable revalidation evidence. |
| ADJ-I5 | Risk integrity | Risk acceptance preserves the concern and is bounded by authority and conditions. |
| ADJ-I6 | Evolution integrity | Superseded or invalidated decisions remain traceable; affected conclusions are reassessed. |
| ADJ-I7 | Handoff integrity | Material unresolved concerns, limitations and pending decisions remain visible to the validation gate. |

## 8. Evaluation methodology

Source: [D09]; independence alternatives in [D05], optional formal analysis dimension in [D13]. These are design requirements for future evaluation, not claims of measured improvement or already constructed corpora.

**EVA-01 — Falsifiable hypotheses.** [D09] Test independently rather than presume superiority. Distinguish Protocol Conformance, Empirical Effectiveness and Practical Efficiency. Evaluation of methodology is distinct from validating any individual specification.

| ID | Hypothesis question |
| --- | --- |
| H1 Detection | Does adversarial review discover more distinct valid defects than simpler alternatives? |
| H2 Reliability | Does cross-examination reduce incorrect or unsupported findings without losing valid claims? |
| H3 Complementarity | Do independent specialized critics add defect coverage? |
| H4 Efficiency | Do improvements justify resource cost, latency and human effort? |

**EVA-02 — Corpus and reference assessment.** [D09] Construct versioned Benchmark Cases with deliberately defective examples, matched corrected variants, scoped Negative Controls, interacting defects and realistic specifications/naturally discovered concerns. Use realistic traceable Specification Mutations against specified authority and intent, not conspicuous artificial wording cues. Each case has fixed subject/context, explicit relevant intent/authority and separately held Reference Assessment: reference defect identities, evidence/counterexamples, targeted negative controls, semantic matching criteria. Negative controls concern the absence of the targeted defect within specified conditions, not global correctness. Open-world reference lists need not be exhaustive. Withhold reference answers from evaluated reviewers.

**EVA-03 — Dogfooding versus controlled evidence.** [D09] Use CounterSpec's own specification as a longitudinal Dogfooding Case Study recording discoveries, decisions, effort, workflow obstacles, adoption and improvements. Public/iteratively exposed project history is not a blind held-out corpus; keep its evidence distinct from answer-withheld comparative experiments.

**EVA-04 — Configurations and comparison.** [D05] [D09] Compare strong single-agent review; sequential single-agent self-critique; independent homogeneous critics; independent specialized critics; optional independent heterogeneous model configurations. Provide simpler alternatives comparable relevant subject, objectives, context and authorized evidence access. Hold factors comparable where feasible when testing a change; same-model versus different-model and same-mandate versus specialized-mandate are legitimate experimental factors, not preordained rankings. Use Budget-Matched Comparison (isolates effects beyond extra resources) and Cost-Aware Comparison (practical costs and outcomes). Record actual resource consumption including failures and retries. Formal assistance may be varied under §12.

**EVA-05 — Defect Matching and counting.** [D09] Match distinct valid claims and reference defects by semantic equivalence, scope, applicable conditions and adequate substantiation; do not match by string resemblance. Count distinct matched reference defects once; preserve duplicates, independent contributions, complete/partial matches and unresolved claims separately. Independently evaluate novel claims; unmatched does not imply invalid. When a reference is legitimately augmented, retain its original version, apply revised assessment consistently across configurations, and distinguish original-reference recall from augmented analysis.

**EVA-06 — Quality metrics.** [D09]

| Metric | Definition |
| --- | --- |
| Reference Defect Recall | Distinct matched valid reference defects / eligible reference defects. Not necessarily recall of all actual defects. |
| Adjudicated Precision | Distinct valid assessed defect claims / all distinct claims whose validity was adjudicated (resolved as valid or invalid). Explicitly report unresolved count and effect on possible overall precision. |
| Negative-Control False-Positive Rate | Evaluated targeted negative-control opportunities incorrectly flagged / evaluated targeted negative-control opportunities. |
| Unresolved Claim Rate | Unresolved claims / explicitly stated assessed or reported claim denominator. |
| Defect-Class Coverage | Performance segmented by target class, with counts and relevant severity/conditions rather than only an aggregate. |

Keep undefined denominators undefined rather than zero. Distinguish complete and partial matches, independently verified novel defects, responsibly identified hypotheses, unsupported assertions presented as established defects, and refuted claims.

**EVA-07 — Complementarity and phase contribution.** [D09] Record incremental unique discoveries per critic/phase, independent corroboration, findings/evidence overlap and correlations, incorrect claims removed, valid claims incorrectly dismissed, post-disclosure discoveries and other class-specific outcomes. Do not treat observational phase attribution as proof of causal benefit or raw count as complementarity.

**EVA-08 — Efficiency and conformance.** [D09] Measure model usage, actual or transparently estimated computational cost, end-to-end latency, human time/effort and interventions, Cost per Distinct Valid Defect (undefined if none), along with severity, coverage and uncertainty. Avoid an opaque universal aggregate score or weighting trivial findings mechanically above serious defects. Assess conformance against independence contract and protocol/adjudication invariants: established, violated or insufficiently evidenced. Report all attempted runs including failed, incomplete and nonconforming runs. Clearly label any conforming-only subanalysis.

**EVA-09 — Partitioning and scientific integrity.** [D09] Separate Development Corpus, Pilot Corpus and Held-Out Evaluation Corpus. Keep originating case families and related mutations/corrections within the same partition. Aim to cover seventeen classes with positives and appropriate negatives, disclose gaps, prior exposure and contamination concerns. Freeze experimental configurations and criteria before held-out assessment; never assume answer isolation merely because exposure is not observed.

**EVA-10 — Independent assessment and reproducibility.** [D09] Blind assessors to producing configurations where practical; predefined semantic matching and substantiation criteria; independent assessment of novel/disputed claims; qualified humans where domain judgment/authority is needed. Record disagreement, blinding limitations and missing evidence. AI-assisted assessment is useful, but an evaluated agent grading itself is not the sole reference mechanism. Experiment Manifest identifies benchmark/reference versions, models/harnesses/configurations/mandates/prompts/skills, budgets and authorized evidence/tool use, repetitions, ordering, dates/seeds where supported, assessment procedures and metrics, and all completed/failed/incomplete/nonconforming outcomes. Repeat runs, randomize or control ordering where feasible; reproducibility means examination/repetition under identified conditions, not identical stochastic outputs.

**EVA-11 — Analysis and acceptance.** [D09] Report sample sizes, effect sizes, variability and appropriate uncertainty intervals where design permits, per-class/context limitations, and paired comparisons where appropriate. Account for dependent claims, repeated runs and case families; distinguish descriptive small studies from inferential findings. Establish Evaluation Acceptance Criteria before held-out evaluation: primary quality measures; minimum practically meaningful improvement when relevant; acceptable false-positive/unsupported-claim behavior; costs/human-effort trade-offs; conformance expectations; required evidential strength; treatment of inconclusive results. Calibrate meaningful numeric thresholds and feasible sample sizes with separate pilot data, freeze them before held-out evaluation, and do not invent universal numeric values at design time. Beneficial, equivalent, inferior and inconclusive outcomes are legitimate; equivalence itself needs evidence.

**EVA-12 — Publication and bounded claims.** [D09] Publish methodology, findings including unfavorable/inconclusive results, limitations and reproducible artifacts subject to authorization. Bound effectiveness claims to evaluated subjects, contexts, configurations and conditions. Successful experiments cannot establish a gate pass on an individual specification. Actual corpus construction, pilot calibration, experimental execution and held-out assessment remain deferred.

### 8.1 Evaluation integrity invariants

Source: [D09].

| ID | Required property |
| --- | --- |
| EVA-I1 | Reference answers must not be exposed during blind evaluation. |
| EVA-I2 | Compared configurations receive fair, documented conditions. |
| EVA-I3 | Unresolved claims are not silently counted as correct or incorrect. |
| EVA-I4 | Failed or unfavorable runs do not disappear from results. |
| EVA-I5 | Acceptance criteria are established before held-out evaluation. |
| EVA-I6 | Effectiveness claims do not exceed the scope of supporting evidence. |

## 9. Validation gate

Source: [D10]; judgment/risk records in [D08], formal evidence in [D13].

**VAL-01 — Purpose and policy.** [D10] The Validation Gate evaluates whether an identified Specification Snapshot meets the mandatory conditions of a versioned, authorized Validation Policy for stated intended use and scope. Establish policy before review; include applicability, intended use, required examination methods/coverage, protocol conformance and independence, blocking conditions, permitted residual risk, acceptance authority and revalidation requirements. Policy MUST NOT be silently weakened to obtain a pass. Passing provides policy-relative assurance, not proof of absolute correctness, completeness or future implementation correctness.

**VAL-02 — Individual condition and aggregate result.** [D10] Evaluate each Gate Condition with evidence/rationale. The condition states are Satisfied, Violated, Unresolved or Not Applicable (justify exclusion). For applicable mandatory conditions:

| Condition assessment pattern | Primary Validation Result |
| --- | --- |
| At least one demonstrably violated mandatory condition | **Fail**, with remaining uncertainty reported |
| No established mandatory violation, and at least one mandatory condition not sufficiently established | **Unresolved** |
| Every applicable mandatory condition established satisfied | **Pass** |

Not evaluated is distinct from Unresolved. Missing evaluation is not satisfaction. No averaging, majority vote, numerical confidence score, clean findings list or benchmark-score shortcut. Qualified Pass is a Pass bounded by explicit use, scope, policy, permitted residual risks/restrictions, not a fourth primary result or a pass with pending mandatory conditions.

**VAL-03 — Assurance package and authority.** [D10] Evaluate complete relevant evidence: exact snapshot, policy, Review Package/Adjudication Package, decision/evidence/risk records, actual coverage/independence limitations, applicable revalidation. Maintain distinction between Review Completion, Adjudication Completion, verified finding resolution and validation. Agents apply policy and assess evidence within authority. Proceed Authorization is a separate authorized decision about downstream activity; where governing constraints and mandate allow, a human MAY explicitly permit proceeding despite a non-passing result but MUST NOT alter that result or treat violations as satisfied.

**VAL-04 — Non-waivable integrity.** [D10] A Non-waivable Condition cannot be treated as satisfied through risk acceptance or proceed authorization. Foundational non-waivable conditions include truthful evidence and coverage/independence reporting, traceability to actually examined snapshot, applicable authority and binding constraints beyond decision-maker mandate. No human exception makes false assurance truthful, unavailable evidence verified, or unestablished independent examination independent.

**VAL-05 — Default risk-sensitive blocking policy.** [D10] Apply this conservative baseline to applicable material findings. Stricter or adapted policies may be explicitly authorized and versioned for appropriate contexts without waiving foundational integrity or silently lowering standards.

| Applicable severity | Default treatment |
| --- | --- |
| Critical | Unresolved substantiated applicable critical defects are non-waivable blockers under the **default policy**. |
| High | Block unless applicable pre-established policy expressly permits acceptance and the required authority accepts residual risk. |
| Medium | Require verified correction or documented policy-permitted risk acceptance. |
| Low | Appropriate documented disposition; any remaining material risk must still be policy-permitted. |
| Unknown | Assess materiality, plausible consequences and evidential state before treating as nonblocking. |

A Blocking Finding prevents a passing result because it establishes a violation or leaves a mandatory condition unresolved. Distinguish severity, blocking, evidence, applicability, uncertainty and intended use. Risk acceptance is not verified correction or a determination of truth.

**VAL-06 — Material unresolved hypotheses.** [D10] A credible, relevant and material hypothesis that prevents establishing a mandatory condition may entail Unresolved unless a demonstrated mandatory violation already entails Fail. Investigate proportionately. Distinguish plausible material concerns from unsupported speculation and substantiated defects; not every imaginable scenario blocks. Bounded risk acceptance is possible only where policy and applicable authority permit.

**VAL-07 — Independent-review default.** [D05] [D10] Require at least two non-author independent critics conforming to IND-02, explicit Review Scope, consideration of all relevant defect families, evidence of actual examination methods/coverage/independence/limitations, and adjudication of material findings and limitations. Do not require each critic to examine every sentence against every class. A focused review may support a bounded claim if the policy allows it, not whole-specification assurance. Known violation of a mandatory review/coverage/independence condition entails Fail; insufficient evidence entails Unresolved absent other established failure. Remedy or rerun inadequate review where practical.

**VAL-08 — Residual Risk Assessment.** [D10] Assess individual, cumulative and interacting residual risks. Preserve conditions/mitigation, restrictions, authority and rationale, scope, validity period where relevant, and uncertainty. Multiple individually acceptable risks are not automatically acceptable together. Changes in applicability, accumulation or expiry trigger reassessment and renewed acceptance as necessary.

**VAL-09 — Validation Record.** [D10] Every completed gate evaluation produces or references an independently examinable record containing: exact snapshot and baseline, policy/version, use/scope; primary result and possible qualifications/restrictions; per-condition assessments with evidence/rationale and justified exclusions, violations/unresolved conditions; Review and Adjudication Packages and decision/evidence provenance; actual coverage/independence and what was not examined; residual risk assessments and acceptance authority/conditions/mitigation; evaluator, timestamp and revalidation triggers.

**VAL-10 — Gate Revalidation.** [D10] The result's applicability is snapshot- and context-bound, not permanent. Reassess on relevant changes in semantics, authoritative sources, evidence, assumptions, intended use/constraints, applicable policy/authority, newly discovered material defects, acceptance expiry, invalidated mitigations or accumulating risks. Non-semantic editorial changes need not cause a full rerun if lack of material impact is established. Preserve historic results; do not assume transfer to a changed context.

**VAL-11 — Policy evolution.** [D10] A policy change requires explicit authorization, versioning, rationale, assessment of impacts on earlier review/decisions and a new gate evaluation. Legitimate changes to intended context may require a different policy, but no retrospective rewriting of earlier gate outcomes or ad hoc weakening until a pass.

**VAL-12 — Validation Handoff and downstream behavior.** [D10] Provide exact identified snapshot and applicable record, constraints/invariants, assumptions/dependencies, accepted risk, restrictions and revalidation triggers to downstream implementation and verification activities. A Pass supports proceeding only within bounded use and authorization. Fail calls for remediation/revalidation; Unresolved calls for investigation, decisions or further review. An authorized exception to proceeding remains separate from validation. Downstream agents MUST NOT silently reinterpret unresolved issues, change semantics, loosen constraints or substitute another version. Material deviation triggers reconsideration. The gate itself does not modify the specification, create evidence or authorize implementation.

### 9.1 Validation invariants

Source: [D10].

| ID | Invariant | Required property |
| --- | --- | --- |
| VAL-I1 | Baseline | Every result identifies snapshot, policy, scope and intended use. |
| VAL-I2 | Acceptance | A pass requires established satisfaction of all applicable mandatory conditions; established violations take precedence, with unresolved conditions still visible. |
| VAL-I3 | Epistemic | Missing evidence and unresolved material uncertainty cannot silently become satisfaction. |
| VAL-I4 | Integrity | Truthful representation of evidence, coverage, independence and limitations. |
| VAL-I5 | Authority | Risk acceptance and proceed authorization cannot override non-waivable conditions. |
| VAL-I6 | Traceability | Each assessment is supported by examinable evidence and rationale. |
| VAL-I7 | Evolution | Material changes trigger reassessment without erasing historical results. |
| VAL-I8 | Assurance | Passing establishes policy-relative assurance, not proof of correctness or permission to implement. |

## 10. Decision workflow integration (Wayfinder)

Source: [D11]; findings links in [D06], adjudication in [D08], gate in [D10]. Wayfinder and CounterSpec are complementary independent methodologies; the first supported integration is [Wayfinder](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md), not a core dependency.

**INT-01 — Scope and canonical ownership.** [D11] Decision Workflow Integration exchanges traceable references and context without competing authoritative copies. Wayfinder owns its Decision Maps, Decision Tickets and resolutions; CounterSpec owns review records, findings, evidence records, assessments/resolution, review/adjudication packages and validation records; source specifications and governing evidence remain in designated authoritative repositories. Neither silently overwrites the other's canonical records. GitHub, specific trackers and integrated workflows are not prerequisites for using the core.

**INT-02 — Decision Needs and ticket distinction.** [D11] A decision question requires a relevant authorized determination, not merely an observed concern. Evidence gaps may need investigation; correction under established intent may be a proposed revision; ambiguity of intent, governing conflicts or permitted risk acceptance may need a decision. Respect Wayfinder's destination, research/prerequisite tasks and grilling tickets rather than turning the map into a finding list or an implementation backlog. Link findings and decisions many-to-many (FND-08); only an actual unresolved question merits a decision ticket, not a ticket per finding. The map is an index to decisions, not the detailed specification or decision store.

**INT-03 — Review checkpoints and map evolution.** [D11] Support Decision Review (proposed decision before finalization), Incremental Review (accumulated decisions and evolving snapshot), and Specification Review (identified scope, preparation for validation where applicable). Deliberately invoke at useful checkpoints rather than re-reviewing everything after every minor ticket change. Every scope has its own baseline and applicable independence/coverage; focused review does not prove whole-spec assurance. Propose sharp in-scope questions, associated dependency links, links to existing decisions, reconsideration of prior decisions or Fog of War additions for not-yet-sharp in-scope uncertainties. Record out-of-scope concerns without enlarging the destination. Apply changes only as authorized.

**INT-04 — Referral lifecycle and content.** [D11] Critics may identify needs in isolation but MUST NOT create shared tickets or otherwise disclose them before the applicable initial-record/disclosure boundary. Preserve records, cross-examine/consolidate and adjudicate before Decision Referral. A referral identifies a neutral question (or not-yet-sharp uncertainty), originating snapshot, items/findings, evidence/uncertainty, material consequences, relevant alternatives and recommendations where appropriate, required authority and dependencies. Reference canonical evidence rather than reproduce it; recommendations do not decide the question.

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

**INT-07 — Decision Return.** [D11] External closure is a workflow event. Return the resolution, then assess whether it actually answers the question; was authorized by applicable authority; applies to relevant snapshot/scope; addresses originating findings; and includes evidence, rationale and required conditions. Closure as duplicate, out-of-scope or without substantive answer is not an accepted specification decision. A typical lifecycle is finding → adjudication/Decision Need → referral → authorized decision → return and assessment → authorized revision where necessary → finding/dependency revalidation → applicable gate revalidation. A risk acceptance differs from verified correction.

**INT-08 — Reconsideration and supersession.** [D11] Propose reopening for the same question or a linked superseding question for a materially changed/replacement decision when new material evidence or changed applicability warrants. A challenge does not by itself establish an earlier decision was wrong. Preserve historical resolutions, make affected dependencies and challenged decisions visible, reassess affected decisions and assurance, respect applicable authority/Wayfinder conventions and never rewrite history.

**INT-09 — Decision Workflow Contract.** [D11] Six bidirectional logical operations, independent of tracker API or implementation:
1. Discover existing questions and decisions.
2. Match corresponding decision needs to existing decisions.
3. Refer new or reconsidered questions.
4. Link findings, tickets, decisions and related records.
5. Return decision resolutions.
6. Reconcile changes, applicability, discrepancies and outstanding obligations.

Manual handoff, Wayfinder and other workflows may satisfy the same semantic contract. Concrete endpoints and adapter mechanics are implementation work.

**INT-10 — Integration Authority Mode.** [D11] Read-only examines/references; proposal (**default**) recommends tickets, links, reopenings and map changes; authorized write applies specified changes within delegated Operational Authority. Ability to modify the tracker is not authority to decide human intent, governing conflicts or risk.

**INT-11 — Integration Reconciliation and failure behavior.** [D11] Preserve originating identities and observed revisions; explicitly reconcile stale references, duplicate/repeated/partially successful referrals, concurrent edits, changed/reopened/superseded/deleted tickets and conflicting representations. Do not blindly mirror ticket state into findings or validation, or require a single distributed data store.

| Failure | Required response |
| --- | --- |
| Tracker unavailable | Preserve pending referrals. |
| Partial ticket-creation success | Reconcile before retrying. |
| Resolution inaccessible | Disclose missing decision evidence. |
| Concurrent conflicting changes | Surface/escalate discrepancy. |
| Artifact missing/deleted | Preserve provenance; report broken reference. |
| Authorization absent | Provide proposal instead of unauthorized write. |

Keep CounterSpec usable without integration. Manual alternatives preserve evidence, provenance, authority and traceability. Disclose Integration Limitations and assess their actual impact; integration failure alone is not necessarily a gate failure, but may leave a mandatory condition unresolved or reveal violation.

**INT-12 — Map completion.** [D11] A Wayfinder map may be planning-complete when the route to its stated destination is clear without outstanding in-scope decision questions. This is not inherently validation; the chosen destination in [MAP] is a validated specification, requiring both planning completion and applicable validation success. New findings may extend the frontier through genuine decision needs. Do not relabel every correction, verification task, or other execution obligation as a decision ticket solely to continue map planning.

### 10.1 Integration invariants

Source: [D11].

| ID | Invariant | Required property |
| --- | --- | --- |
| INT-I1 | Independence | Each methodology is independently usable; integration preserves critic isolation and applicable disclosure boundaries. |
| INT-I2 | Ownership | Preserve explicit canonical artifact ownership. |
| INT-I3 | Authority | Operational permission does not confer substantive decision authority. |
| INT-I4 | Traceability | Provenance-preserving links connect findings, referrals, tickets, resolutions and revisions. |
| INT-I5 | Identity | Match equivalent decision needs without duplicates or conflating distinct questions. |
| INT-I6 | Lifecycle | Closing a ticket is not finding resolution or validation; material changes trigger applicable reassessment. |
| INT-I7 | Scope | Respect destination and decision-versus-implementation distinction. |
| INT-I8 | Integrity | Disclose synchronization conflicts, failures, stale references and missing evidence; do not conceal them. |

## 11. Portability, harnesses, packaging and releases

Source: [D12]; core requirements from [D02]–[D11], formal analysis extension in [D13]. This section specifies boundaries, not a running implementation, certified compatibility, or exact API/storage design.

**POR-01 — Portable Core and Harness Adapters.** [D12] Portable Core includes harness-independent skills, role mandates, protocols, artifact contracts/schemas, validation policies and evaluation methodology. Harness Adapters realize execution using environment-native features or equivalent authorized means while depending on the core, never the converse. Independent extension dimensions: harness adapters for execution; decision workflow integrations for external decision-making (§10).

**POR-02 — Skills and role mandates.** [D12] Canonical Portable Skills follow the [open Agent Skills standard](https://agentskills.io/specification): standard SKILL.md metadata, Markdown instructions and portable paths to supporting resources. Express responsibilities and results independently of native tool names/invocation and use explicitly supplied instructions where automatic discovery is absent. Canonical Agent Role Mandates describe role responsibilities, inputs/actions, boundaries, methods, required outputs and handoff obligations; native configurations reference or are reproducibly derived from those mandates. Model choice/reasoning/native tool config remain separate execution details. Codex and Claude Code native formats may differ (see D12 references); no particular native format governs core semantics.

**POR-03 — Canonical artifact representation.** [D12] Natural-language Markdown is first-class specification input, alongside other supported sources. Glossary and reports use Markdown; role mandates use Markdown with structured metadata where necessary; skill format is SKILL.md; findings, evidence/provenance and validation records use schema-defined JSON; decision records are structured with references to authoritative human-readable resolutions. Canonical Portable Artifacts have stable identity, relevant version, meaning, scope, provenance and traceable relationships; Artifact Schemas are versioned. Reports present/reference records rather than compete with them. Schema validity is not evidence sufficiency, authority or a pass. Precise schema fields and native mapping mechanics are implementation work informed by the logical record requirements.

**POR-04 — Execution modes and interoperability targets.** [D12] Support manual human-mediated isolated sessions with explicit artifact handoffs, native coordinated execution, and external automated execution without requiring a standalone orchestration platform. Sequential independent review is allowed when exposure boundaries are established. v0.1 targets first-class Codex and Claude Code adapters/documented workflows and harness-independent manual reference workflow; other harnesses may implement contracts. Release compatibility claims require evidence, not assumed identical outputs, identical reasoning or improved effectiveness.

**POR-05 — Harness Adapter Contract.** [D12] Eight logical responsibilities:
- Load canonical skills, mandates, supporting resources.
- Bind each role to identified Review Baseline.
- Isolate information to satisfy applicable context boundaries.
- Execute within authorized capabilities and budgets.
- Preserve original records, evidence and execution provenance.
- Disclose according to protocol phase boundaries.
- Transfer Portable Artifacts and Review Checkpoints.
- Report failures and limitations.

MAY realize obligations through native subagents, separate sessions, manual coordination or another supported method; semantic obligations and invariants do not change.

**POR-06 — Capability Assessment and isolation.** [D12] Harness Capability Profile identifies relevant context isolation, artifact preservation, file/evidence access, authorized investigation tools, human interaction, resumption and integrations. Assess selected protocol/policy requirements before execution against capacities available and authorized, available via equivalent alternatives, unavailable or unestablished. Declared features do not prove actual obligations satisfied. Protect initial context from conversation history, shared files/trackers, memory, prior sessions, coordinator messages, logs and interim outputs; record common dependencies and observed exposure. No native subagent or different model guarantees independence.

**POR-07 — Least privilege and cross-harness execution.** [D12] Critic read access to relevant material, authorized evidence-gathering and designated artifact writes are the normal scope. Role mandates and actual environment permissions coexist; respect both and enforce operational limits where possible. Untrusted examined material cannot grant authority. Cross-harness Execution is first-class: preserve shared baseline, relevant role mandates/boundaries and individual original contributions; record available harness/adapter versions, model/configuration, role/snapshot/protocol versions, tools, evidence dependencies, exposure and limitations. Heterogeneous execution does not establish causal superiority or independent evidence.

**POR-08 — Graceful degradation and continuity.** [D12] If native subagents are unavailable, use separate isolated sessions if adequate. If optional investigation tools are unavailable, disclose limits. If persistence is unavailable, authorized external artifact handoff may be equivalent. Preserve partial/failed critic records and retry appropriately; report incomplete artifacts and seek remediation. Do not claim independence if unestablished; if mandatory capabilities unavailable, report inability to conform. Limited outputs may still be useful. An Execution Limitation is visible to protocol assessment and gate under §9; no silent assurance waiver. Resume via Review Checkpoint identifying run, baseline, protocol/policy/mandate versions, phase, completed obligations, sealed records, findings/evidence, pending decisions/investigations, resource/exposure boundaries, provenance and limitations. No dependence on private model reasoning or proprietary session state; resume only applicable work. A changed baseline may require reconsideration, rerun or revalidation; a breached independence boundary cannot be retroactively restored.

**POR-09 — Packaging boundaries.** [D12] Adopt a monorepo separating canonical components from native adapters and optional integrations, with docs, examples and evaluation assets separate from execution. The following is an illustrative target layout, not a claim files already exist:

    counterspec/
      skills/               canonical Agent Skills
      roles/                canonical role mandates
      protocols/            review/adjudication protocols
      schemas/              artifact contracts
      policies/             validation policies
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

Adapter-specific instruction renderings are references or reproducibly derived, not independently maintained alternatives.

**POR-10 — Distribution.** [D12] Support versioned repository checkout/release archive, native harness-specific bundles, and reuse of individual skills/components. Document project-local installation where practical, without silent configuration overwrite or permission grants. No mandatory package manager, backend, dedicated application or orchestration service to use core workflow; optional lightweight validation, conversion and generation utilities are appropriate.

**POR-11 — Releases and compatibility.** [D12] Use semantic project release versions and explicit component versions. A Release Manifest identifies skill, mandate, protocol, artifact schema, validation policy, adapter and integration-contract versions and declared compatibility. Individual reviews record applicable versions. Artifact Compatibility distinguishes directly meaning-preserving exchange from conversions or reassessment; disclose breaking changes even in v0.x, preserve original records and provenance through migration. Adapter changes cannot silently reinterpret earlier finding, decision or validation results.

**POR-12 — Adapter Conformance and release claims.** [D12] Demonstrate first-class native support against documented harness versions before claiming compatibility. Evidence should cover:
1. Static conformance: packaging, role mappings, schemas and needed configuration.
2. Interoperability: exchange artifacts between supported native harnesses and manual reference without losing required meaning, identity, relationships or provenance.
3. Protocol: applicable context isolation, record preservation/disclosure, authority and handoff.
4. Failure paths: missing capabilities/authority, failed critics, invalid/incomplete artifacts and interrupted execution disclosed and handled.

Adapter conformance, actual Protocol Conformance in each execution, and Empirical Effectiveness are different. A compatibility demonstration is version- and evidence-bounded, not a statement about every configuration or future release.

**POR-13 — Contribution conventions.** [D12] Retain the existing Apache 2.0 LICENSE. New skills align terminology/protocol; mandates articulate responsibilities and independence; adapters provide conformance evidence; integrations preserve scope, provenance, authority and lifecycle; schemas disclose compatibility/migrations; benchmark contributions protect evaluation integrity and use appropriately authorized, public, synthetic or suitably sanitized material; core semantic changes require explicit applicable design review/decision. Extending support to other harnesses should not require altering core semantics. Avoid exposing confidential specifications or assurance artifacts.

### 11.1 Portability invariants

Source: [D12].

| ID | Invariant | Required property |
| --- | --- | --- |
| POR-I1 | Dependency | Core does not depend on any particular harness or adapter. |
| POR-I2 | Semantic | Adapters preserve canonical role, protocol and artifact semantics. |
| POR-I3 | Identity | Artifact identities, versions, provenance and relationships survive transfer. |
| POR-I4 | Authority | Capability availability does not imply operational permission. |
| POR-I5 | Independence | Execution preserves applicable exposure boundaries. |
| POR-I6 | Limitation | Disclose unavailable capabilities and failures; no silent weakening of assurance. |
| POR-I7 | Continuity | Checkpoints and handoffs preserve completed obligations and outstanding limitations. |
| POR-I8 | Conformance | Compatibility claims are evidence-based and version-bounded, distinct from effectiveness. |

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

**FRM-06 — Counterexample applicability.** [D13] A Model Counterexample violates a property in a representation under its premises, not necessarily an underlying specification defect. Counterexample Applicability Assessment checks whether it maps to an admissible scenario, establishes applicable premises/conditions, traceability/property, and materiality relative to authorized intent/constraints. Distinguish applicable counterexamples, spurious abstraction artifacts and cases with unestablished applicability. Refine/investigate rather than assert the latter as substantiated defects. Preserve existing Counterexample Record and claim-specific evidence relationships.

**FRM-07 — Meaningful guarantees.** [D13] Examine applicable premise satisfiability, triggering reachability, legitimate success scenarios, represented prohibited behaviors and whether environment assumptions exclude material behavior. Qualify progress requirements with justified execution, fairness and environmental conditions where applicable. Do not obtain an assurance claim vacuously (e.g., a gate never passes, so never passes incorrectly; check legitimate success reachability). An unverified assumption that humans always respond cannot support an unconditional decision progress guarantee.

**FRM-08 — Formal Analysis Record.** [D13] Include or reference exact snapshot, representation and version, formalization scope, property/premises, fidelity assessment, abstraction and bounds/exclusions, method/configuration, precise outcome, examinable proof/witness/counterexample where available, provenance, limitations/dependencies and reassessment triggers. Supply traceable evidence into existing Evidence Record/assessments, not competing authority. Correctness of analysis, fidelity of representation and correctness of represented specification are distinct. Preserve and challenge disagreements about scope, reasoning, assumptions, fact/intent, fidelity and materiality; valid derivations under different premises can coexist without answering which premise applies.

**FRM-09 — Integration into the existing protocol.** [D13] At intake identify representations and sources; plan targets and authorized capabilities; critics construct/examine models during initially separate examination; preserve original formal records before peer disclosure; cross-examine claims, premises, counterexamples and fidelity; consolidate and hand off formal/non-formal evidence and limits. No new mandatory phase; critics may build independent models or review a shared model. Record shared premises/model/tools as common dependencies. Separate execution does not guarantee independent evidence or fidelity.

**FRM-10 — Adjudication, authority and gate.** [D13] Route incorrect derivations to investigation/correction, factual premise uncertainties to empirical investigation, model errors to refinement, genuine undecided intent/policy/risk to authorized decision workflow. No referral per model counterexample; human approval cannot make an invalid derivation valid. Formal evidence can establish an applicable gate condition, not a whole gate pass. Demonstrated violation of applicable mandatory property → Fail; insufficient establishment → Unresolved absent established failure. Known violation of mandatory examination/process requirement differs from property merely unproven. Optional unperformed analysis is not automatically blocking; assess material optional inconclusive analysis or discoveries for applicable criteria. Verified representation with unestablished fidelity does not establish underlying requirement; a bounded result may establish only an explicitly bounded applicable condition. Preserve risk, authority, actual coverage and independence obligations from §9.

**FRM-11 — Formal Revalidation.** [D13] Reassess upon material changes to represented items, interpretations, premises/environment, properties, scope/abstraction, relevant analysis method/configuration or fidelity evidence. Earlier logical evidence may remain applicable only when relevant dependencies are established unchanged/applicable. Refine, rerun or revalidate affected claims and gate conditions as appropriate, preserving historic model/outcome records.

**FRM-12 — Formal contribution to evaluation and dogfooding.** [D13] Vary optional formal assistance in evaluation configurations from §8, accounting for comparable budgets, resource cost and human effort. Candidate positive/negative cases include simultaneously incompatible versus non-coincident obligations; vacuous guarantees; spurious abstract counterexamples; counterexamples beyond a search bound; internally coherent but incorrect requirements; unverified premises. Distinguish true underlying defects, model issues, false deficiency flags and false assurance. Candidate CounterSpec case-study targets: gate outcome aggregation, finding-state/resolution transitions, independent examination disclosure boundaries, decision referral/duplicate prevention and review stopping/checkpoint behavior. These are candidate targets, not mandatory formal artifacts or claims tests already run. Formal toolchain selection, executable models and comprehensive verification of implementations are out of scope.

### 12.1 Formalization invariants

Source: [D13].

| ID | Invariant | Required property |
| --- | --- | --- |
| FRM-I1 | Fidelity | Trace formal representation to specification items, interpretations and bounded scope. |
| FRM-I2 | Conditionality | Guarantees are conditional on identified premises and applicable abstraction/property-preservation relationships. |
| FRM-I3 | Result integrity | Keep established/refuted, satisfiability, bounded and inconclusive outcomes distinct; never overstate assurance. |
| FRM-I4 | Non-vacuity | Examine satisfiable premises and meaningful applicability of material guarantees. |
| FRM-I5 | Applicability | Assess model counterexamples before representing them as substantiated specification defects. |
| FRM-I6 | Independence | Preserve provenance, shared dependencies, original records and disclosure boundaries. |
| FRM-I7 | Authority | Formal analysis does not determine human intent or replace empirical evidence/authorized decisions. |
| FRM-I8 | Evolution | Relevant changes trigger reassessment without silently transferring stale guarantees. |

## 13. Remaining work, unknowns and validation handoff

Source: [MAP], [D09], [D10], [D11], [D12], [D13].

The twelve charted Wayfinder decision tickets are resolved. The Wayfinder parent map deliberately remains open, because the destination requires a **validated** specification, not simply an empty decision backlog. This consolidated candidate is not a Review Package, Adjudication Package, Validation Record or Proceed Authorization.

### 13.1 Deliberate deferrals and unresolved applicability

| Matter | Status / authority |
| --- | --- |
| Precise concrete artifact schemas, native adapter code, installers and conformance fixtures | Logical contract and target representations agreed; construction deferred. [D06] [D12] |
| Specific review-run selection of models, configurations, tools, budgets and execution capabilities | Context-dependent under authorized review plan/policy, not globally predetermined. [D05] [D07] [D12] |
| Numeric experimental thresholds, feasible sample sizes and actual measured results | Calibrate through separate pilot and freeze criteria for held-out study; no values/results asserted. [D09] |
| Specific formal tooling, executable models and formal verification of particular properties | Optional candidates/assurance conditions defined; implementation and results deferred. [D13] |
| Actual compatibility certifications and release artifacts | Version-bounded claims require documented adapter conformance demonstrations; targets not currently certified. [D12] |
| Uncharted decision needs, defects or contradictions exposed by self-review | Unknown until examination; preserve as fog, refer actual sharp decision questions to Wayfinder without inventing answers. [MAP] [D11] |
| Validation outcome of this candidate | Not evaluated; no assurance or permission to implement is implied by consolidation. [D10] |

### 13.2 Proposed next use of the document (review handoff, not an assurance claim)

This is the consolidated candidate for the planned dogfooding case study. Following the approved protocol, identify the exact committed snapshot, intended use, review scope/context and applicable authorized validation policy; plan examination of all relevant defect families and establish the minimum independent review contract for a default gate. Preserve original independent findings and evidence; cross-examine, consolidate, adjudicate and escalate new decision needs when warranted. Revisions and findings need appropriate revalidation, and results must go through the applicable gate. Do not classify this candidate's preparation as a performed review, empirical evaluation, established coverage, or evidence of correctness.

## Appendix A. Authoritative design decision traceability

The following labels link directly to the twelve accepted resolution comments; the map remains the index to the canonical decision records. All were explicitly approved by the project owner on 2026-12-28. The glossary revision and each decision's own terminology link preserve the agreed language. The requirement IDs and invariant IDs in this document allow reviewers to identify a precise candidate claim and trace it back to its source(s). The crosswalk is editorial, not a new authority hierarchy.

| Decision | Authoritative resolution | Candidate section / ID family |
| --- | --- | --- |
| D02 | [Specification model][D02] | §1 MOD |
| D03 | [Sources of truth][D03] | §2 EPI |
| D04 | [Defect taxonomy][D04] | §3 TAX |
| D05 | [Adversarial independence][D05] | §4 IND |
| D06 | [Findings model][D06] | §5 FND |
| D07 | [Adversarial protocol][D07] | §6 PRO |
| D08 | [Adjudication][D08] | §7 ADJ |
| D09 | [Evaluation methodology][D09] | §8 EVA |
| D10 | [Validation gate][D10] | §9 VAL |
| D11 | [Wayfinder integration][D11] | §10 INT |
| D12 | [Portability][D12] | §11 POR |
| D13 | [Optional formalization targets][D13] | §12 FRM |

Where a requirement cites several decisions, all are relevant to the consolidated statement. Invariant tables are sourced to the decision indicated immediately above them. This document must not be used to overwrite the decision history or silently resolve a conflict between sources.

[MAP]: https://github.com/grove/counterspec/issues/1
[GLOSSARY]: https://github.com/grove/counterspec/blob/b1079d715d1681d2d78a64821be0d60308bd9272/GLOSSARY.md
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
