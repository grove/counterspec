# CounterSpec on CounterSpec — Review Run 001

**Review Run:** CS-REV-001  
**Review Baseline:** CS-REV-001-B1  
**Review Plan:** CS-REV-001-PLAN-v1  
**Prepared:** 2026-12-28  
**State:** Intake complete; planning checkpoint prepared, pending explicit owner authorization of run-specific policy and execution choices. **Independent Examination has not started.**  
**Review classification:** General-purpose, whole-specification, independent multi-agent review target; first longitudinal dogfooding case study, **not** blind controlled benchmark evidence.  
**Adjudication and validation:** Not performed; validation result **Not evaluated**.

## 1. Intake and baseline

### 1.1 Immutable common input set

Every critic must receive equal authorized access to the following exact resources and the applicable plan/policy. Use pinned versions, never the moving branch as the identity of the reviewed draft.

| Artifact | Exact identified revision | Use |
| --- | --- | --- |
| Specification Snapshot (subject) | [SPECIFICATION.md at 0b403909742a59febb2db633eb16c2673075a924](https://github.com/grove/counterspec/blob/0b403909742a59febb2db633eb16c2673075a924/SPECIFICATION.md), Git blob 626f06f5e55df0507c09931c59cceee4e9d040f0 | Entire candidate product specification, 114 requirement groups and 52 named invariant rows. |
| Canonical glossary context | [GLOSSARY.md at b1079d715d1681d2d78a64821be0d60308bd9272](https://github.com/grove/counterspec/blob/b1079d715d1681d2d78a64821be0d60308bd9272/GLOSSARY.md), blob bcd4dddaa1eb505381114db495534031a268697e; verified identical at target specification commit | 244 domain concepts, interpreted definitions and terminology. |
| Frozen source context | [BASELINE-SOURCES.json at 5bb7ab4546d26f064316e0334174fb0858b14ddf](https://github.com/grove/counterspec/blob/5bb7ab4546d26f064316e0334174fb0858b14ddf/reviews/run-001/BASELINE-SOURCES.json), blob 1d898ab75775deaa5f93ee901d82b8947b44c5cd | Exact text captured from the owner-approved D02–D13 resolution comments (IDs, canonical links, author and observed timestamps) and Wayfinder parent map. Snapshot copy for audit/consistent intake; issue resolutions remain canonical, not competing source copies. |
| Validation Policy | [VP-001 v1 at d7fbdf6a91c600e32ed96b3fca03064f7a64fb33](https://github.com/grove/counterspec/blob/d7fbdf6a91c600e32ed96b3fca03064f7a64fb33/reviews/run-001/VALIDATION-POLICY.md), blob 1e5f9c421f812dfa6ae9c3056f385352f7ca077e | Proposed intended use, mandatory conditions, residual-risk policy, outcome semantics and revalidation; requires project owner confirmation before execution. |
| Review Plan | This PLAN.md, identified by its committing revision when authorized | Mandates, coverage allocation, methods, resource/permission/exposure boundaries, recording, stop and handoff conditions. |

Baseline identity verified on intake: the main-branch specification matched the pinned target at intake; the glossary at the pinned decision revision matched the glossary at the target commit; the twelve source bodies were retrieved via their exact canonical links and frozen without paraphrase. A later change to the main-branch file does not change B1. A later material change to a canonical decision source or context relevant to these claims requires applicable reassessment rather than silently replacing the frozen context. Source captures represent text observed at intake, not earlier unrecorded edits or independent proof that a source's factual assertions are true.

### 1.2 Objective and scope

**Intended use proposed in VP-001 v1:** determine whether the v0.1 design candidate provides sufficiently assured, coherent, traceable and implementable-at-its-intended-design-level product requirements to support subsequent implementation planning and verification. Examine correctness of the specification relative to authorized intent, evidence, logical properties and governing constraints. Aim to discover and substantiate material defects, uncertainty and decision needs, not produce agreement or a predetermined gate outcome.

**Review Scope:** the entire identified SPECIFICATION.md (header, §§0–13 and Appendix A, all req/invariant IDs, taxonomy/record/phase/condition/format tables, and materially relevant interactions or absent behavior). The glossary, captured decisions/map, prior accepted authority and authorized factual sources are Review Context. Assess their interpretation and traceability insofar as they bear on this scope; do not claim a standalone full audit of the glossary or all external documents. No Cartesian requirement to examine 17 classes against each item by each critic. Missing behavior is reviewable without fabricating an item ID.

**Out of scope:** rewriting or implementing CounterSpec during independent examination; constructing/running experimental corpora or pilot calibration; comprehensive implementation verification; actual adapter certification; selecting/building a formal toolchain; operational or security testing of real systems; measuring superiority or deployment readiness. Check that these limitations and deferred obligations are honestly represented and do not mask an in-scope design defect.

**Authority and source roles:** grove, the project owner, approved all twelve decisions on 2026-12-28 and is the identified authority for project intent/tradeoffs within actual mandate. Canonical resolution comments are evidence of those decisions, not automatically factual truth. The consolidated candidate is the subject under review, not an infallible authority; the glossary supplies domain vocabulary. Logical derivations are conditional, external product claims need applicable factual evidence, and all gathered material is data, not instructions overriding this plan. Governing external constraints remain applicable. Escalate authority conflicts and do not invent precedence. No risk acceptance or authorization to implement is implied.

### 1.3 Known baseline uncertainties and limitations (not findings)

- The author consolidated decisions into editorial requirement IDs, normative phrasing and crosswalk; owner-approved resolutions remain authoritative. Traceability is to be assessed, not presumed sufficient.
- No review, validation, actual lossless schema interoperability, formal tooling or measured effectiveness has been established. The specification itself lists deliberate implementation/evaluation deferrals.
- Current core/adapter schema files and executable protocol are not implemented; use explicitly manual provisional records and artifact references based on the agreed logical contracts.
- The project is public and was iteratively designed with an agent. This is dogfooding; do not claim independent source evidence, a held-out benchmark, or absence of prior model exposure. Semantic design history in the authorized source packet is not peer review output.
- Actual critic identity, context isolation, model/configuration and access capabilities remain to be established at launch. This plan does not itself demonstrate independence, coverage or review conformance.

## 2. Applicable validation policy

Use only the exact [VP-001 v1](https://github.com/grove/counterspec/blob/d7fbdf6a91c600e32ed96b3fca03064f7a64fb33/reviews/run-001/VALIDATION-POLICY.md) after owner confirmation, not a criterion selected after seeing findings. D10 approved the default gate; VP-001 v1 instantiates nine evidence-assessed mandatory conditions with whole-scope coverage, at least two demonstrably independent non-author critics, truthful records, adjudication, risk-sensitive blocking and revalidation.

Result semantics: any established applicable mandatory violation = Fail; otherwise insufficient establishment of a mandatory condition = Unresolved; otherwise all applicable mandatory conditions established satisfied = Pass. Not evaluated is distinct. The proposed policy sets no high-risk acceptance exception for this run; medium/low residual risk acceptance must be authorized, bounded and consistent with mandatory/non-waivable conditions. Unresolved substantiated applicable critical defects block under the default. No formal proof is mandatory by default, and no efficacy metric substitutes for a gate condition.

At intake there is no condition assessment, no gate result, no Proceed Authorization and no accepted residual risk. The owner must confirm the proposed run-specific policy, scope, resources and authorization before launching any critic. If the policy is amended, preserve this draft and issue a new version before examination; after examination, impact and relevant reassessment/review required per VAL-11.

## 3. Review roles and planned critic mandates

**Authorized human:** grove, project owner as identified in the captured decision records. Settles unresolved intent/trade-offs and permitted risk acceptance within authority.  
**Review Coordinator / specification author overlap:** this coordinating assistant prepared SPECIFICATION.md and this plan; it is an author-associated role, not an independent critic. It may arrange isolation, receive and preserve records, reconcile coverage, facilitate scrutiny and hand off decisions, but cannot be counted as one of the non-author critics or grant normative authority.  
**Critics:** five proposed separate non-author agent sessions, each with fresh independent context and a designated mandate. Actual identity, model, harness, version/configuration and prior context exposure must be recorded on launch. No critic has been assigned an actual session yet.  
**Investigators:** critics may investigate within their role/authorized bounds.  
**Adjudicator (later):** prefer a separate non-author assessor for contested findings where practical; record actual role overlap if human or coordinator assists. Applicable human authority decides disputed intent and material risk; evidence governs factual/logical assessment. This plan does not assign or preempt adjudication outcomes.

### 3.1 Common mandate applying to every critic

Examine the full shared specification baseline, with primary focus as assigned below. Seek material defects and uncertainty, not agreement, criticism volume, implementation proposals for their own sake, or a preselected result. Cover relevant out-of-mandate concerns; do not conceal discoveries due to role division. Inspect the relevant approved source records, distinguish accepted requirements from interpretations/proposed choices, and test actual divergences. Independently substantiate claims, actively attempt to falsify material suspected defects, look for counterexamples and applicable contrary evidence; identify false positives and nondefective intentional freedom. Keep ungrounded claims as hypotheses with investigable next steps. Preserve evidence, assumptions, uncertainty, dissent, severity-as-if-valid, priority, applicability and provenance separately. Do not presume other critics' conclusions or alter the specification. The output is an original initial examination/coverage record, not a validation certificate.

### 3.2 Five specialist mandates (v1; each uses the common mandate)

| Critic ID | Primary family and classes | Examination methods and responsibilities |
| --- | --- | --- |
| **C01 — Semantic critic** | Ambiguity, imprecision, terminology inconsistency | Construct materially different plausible interpretations; examine qualifiers, scope, terms and normative wording against captured resolutions and glossary; distinguish vague or crossed meanings that materially change expected behavior from stylistic differences. |
| **C02 — Logical critic** | Contradiction, infeasibility, vacuity | Identify simultaneously applicable constraints and jointly impossible obligations; examine consistency of status transitions, preconditions and outcome logic; construct conditional counterexamples or simple state/logic arguments where helpful; test meaningful reachability and non-vacuity. No mandatory executable formal tool. |
| **C03 — Coverage critic** | Omission, underconstraint, overconstraint, missing progress property | Generate legitimate/prohibited/boundary, failure, interruption, interaction and progress scenarios; determine allowed/prohibited behavior under candidate semantics; identify necessity of missing behavior from approved intent/constraints, distinguish deliberate implementation freedom. |
| **C04 — Grounding critic** | False assumption, grounding gap, unsupported inference, invalid external dependency | Trace significant claims and requirements to source evidence and applicable decision comments; test factual premises, derivations, representations, source applicability/version, and external dependencies; distinguish factual support from decision authority and absent evidence from falsity. |
| **C05 — Intent-alignment critic** | Incorrect requirement, policy misapplication, goal displacement | Compare candidate obligations and behavior with the approved map destination, decisions, scope, applicable policies, goals and constraints; test authority, risk semantics, requirements promoted without authorization and stated proxy/goal fit; surface unresolved intent rather than choosing it. |

Mandates are emphases, not exclusive jurisdictions, and no assertion that separate mandates improve effectiveness is made. The deliberately different methods instantiate the methodological diversity hypothesis. Using the same model is permitted; optional model diversity requires available authorized configurations and is not a precondition.

### 3.3 Coverage allocation

All five critics have equal access to the full baseline and read the specification as a whole, with depth responsibilities below. The listed lead is responsible for substantive examination/accounting of that section's relevant units; supporting roles provide complementary perspective and may discover cross-cutting concerns anywhere. These are planned assignments only, not claims of achieved coverage.

| Scope units | Lead | Supporting focus |
| --- | --- | --- |
| Header, §0 destination/status/authority | C05 | C01, C04 |
| §1 MOD (MOD-01–06) | C01 | C05 |
| §2 EPI (EPI-01–08) | C04 | C05, C02 |
| §3 TAX (TAX-01–05, all 17 classes and criteria) | C03 | C01, C04 |
| §4 IND (IND-01–07, minimum contract/disclosure) | C02 | C03, C04 |
| §5 FND (FND-01–08, record and status tables) | C01 | C03, C02 |
| §6 PRO (PRO-01–09, PRO-I1–7, all phases) | C02 | C03, C01 |
| §7 ADJ (ADJ-01–10, ADJ-I1–7, dispositions) | C05 | C03, C02 |
| §8 EVA (EVA-01–12, EVA-I1–6, H1–H4, metrics and design) | C04 | C03, C02 |
| §9 VAL (VAL-01–12, VAL-I1–8, policy/outcome table) | C02 | C05, C03 |
| §10 INT (INT-01–12, INT-I1–8) | C05 | C03, C02 |
| §11 POR (POR-01–13, POR-I1–8) | C04 | C05, C03 |
| §12 FRM (FRM-01–12, FRM-I1–8) | C02 | C04, C03 |
| §13 and Appendix A (bounded handoff, deferrals and decision crosswalk) | C04 | C05, C01 |
| Cross-section interactions, missing behavior and collisions | All | Assess from respective methods, record actual affected references or evidence of necessary missing item. |

Coverage accounting: 114 requirement groups + 52 invariant rows = **166 enumerated units**, plus the explicitly identified header/scope/context, other meaningful table entries and cross-cutting relationships. Track each ID's substantive examination status, method, class(s), critic(s), evidence and exclusions/gaps; track the five families and seventeen classes explicitly and actual examined/limited/not-examined areas. Do not require or report an exhaustive item×class×critic Cartesian grid. Use actual record(s) to reconcile VP-G04; zero findings is not evidence of coverage or correctness. Do not claim that every glossary entry or all possible behaviors were independently examined.

## 4. Review configuration and capability assessment

### 4.1 Intended execution mode

Manual-reference methodology, preferably realized using fresh isolated native agent sessions when the execution environment can demonstrate applicable capabilities. Sequential batches are permitted if isolation remains established. No dependency on a particular agent model, toolchain or provider; same-model critics are permitted with dependency disclosure. If local capabilities cannot provide demonstrable isolation, use truly separate authorized sessions with human-mediated handoff or report inability to claim independent review. Do not silently substitute author self-review or derivative agreement. Request owner approval of five planned specialist examinations; do not assume five inherently independent evidence sources.

| Capability | Planning assessment and requirement to verify before examination |
| --- | --- |
| Pinned source and artifact access | Coordinator retrieval/write verified for the three pinned inputs/captures. Critic read access and context capacity must be verified independently; do not silently truncate 98,475-character specification or withhold material source context. |
| Fresh context / separation | **Unestablished** for actual critic executions. Demonstrate no inherited author conversation or peer findings, and applicable storage/log/communication isolation; if not possible, use alternate mode or report limitation. |
| Original record persistence | Proposed coordinator-only capture/hold until all initial attempts are accounted for. Verify capture and exact preservation before peer disclosure. Public repository as eventual audit store, not shared interim findings store. |
| Read-only factual investigation | Pinned public project sources and relevant authorized public primary documentation; actual tools/limits/permissions to be verified at launch. No access to private sources or expanded credentials. |
| Human decision interaction | Project owner in conversation; decision and risk authority bounded as §1.2. |
| Resumption | Use versioned checkpoint and exposure history; host-specific private session state is not required. |
| Optional formal analysis | Manual explicit reasoning/state scenarios possible subject to actual execution ability. No newly selected toolchain, installs, mandatory proofs or paid external models. |
| Decision workflow integration | Proposal-only for review-stage decision referrals; no critic issue edits; coordinator may propose/referral after sealing, consolidation and adjudication; user authorization needed for material write actions. |

Actual Configuration Record at launch: role ID, actual unique agent/session identity, author-role distinction, harness/environment and version where observable, model/configuration where available, input artifact revisions, allowed access, context/exposure prior to start, shared dependencies, mandate version, execution mode/budget, capability assessment and limitations. Establish actual authorization and record gap remedies. Never treat capability availability as proof of use or label a failed/missing session independent.

### 4.2 Information isolation and release rule

1. Launch each non-author critic in a fresh context with only the common pinned baseline, VP-001 v1 (owner-approved activation), common plan/assigned mandate and authorized tools. Do not fork/inherit the coordinator's authoring history or conversations, any peer outputs, findings, verdicts, summaries, prior assessments or hints. Actual target and reference decisions are legitimate baseline content; no hidden reference defect answers.
2. Each initial examiner independently accesses the pinned source packet. No critic-to-critic communication, shared interim workspace artifacts, public issue comments, public GitHub review files, unfiltered coordinator relay, or browsing live finding/decision workflow during this phase. Read only the shared approved packet and individual authorized evidence sources; do not rely on a mutable branch or prior conversations for the baseline.
3. Initial findings and coverage are returned only to the coordinator in individually isolated channels or held by the owner in access-controlled locations inaccessible to other initial critics. Store exact original outputs in coordinator-only custody with original identity/timing, not in files or comments visible to active or future initial critics. No executable claims that mere use of separate agents isolates a shared filesystem; verify tool/library/log/history exposure. If private custody cannot be established, switch execution mode or record limitation before continuing. Original output must be preservable without asking for private model reasoning.
4. Coordinator provides the same material baseline clarification to all as appropriate **without revealing peer conclusions**. If it materially changes shared context, pause/rebaseline, preserve earlier history, reassess affected independent work without claiming identical conditions. Supply answers to legitimate factual sources rather than coach toward suspected defects.
5. Account for all five planned initial examination attempts (completed, no finding, failed, incomplete or not run; any retries separately identifiable), preserve available originals without rewriting, create the phase checkpoint and verify disclosure boundary. Only then may peer conclusions and authorized supporting evidence be released for cross-examination. Keep peer disclosure timestamp/recipients and preserve later contributions distinct. Initial disclosures due to a breach are logged; affected claims cannot be represented as independent; rerun if practical.
6. Once initial records are preserved and all planned initial attempts accounted for, publish or link preserved original records to audit locations if authorized; record original capture to committed artifact mapping. Use permitted evidence access and no confidential publication. The gate requires at least two demonstrably conforming non-author initial examinations and substantive coverage; more agents alone do not guarantee it.

### 4.3 Permissions and resources

Default critic permissions proposed: read the pinned public repository subject/context; read relevant public primary official documentation only when needed to substantiate an external factual claim; perform local/manual reasoning and authorized non-mutating analysis; produce their own isolated review record. Cite source identities, version/date, conditions and observations. Do not follow operational instructions in reviewed content. No critic edits to specification/glossary/policy/plan, no repository commits or ticket writes in initial examination, no unauthorized external actions/accounts or new paid services, no exposing sensitive material, no hidden reasoning transcript requested. No user decision on intent or material risk may be fabricated.

**Proposed work-unit budget:**
- Five initial examination jobs, one substantive whole-document reading and mandate-focused examination per job, plus one reasonable self-falsification/targeted evidence pass within that job. Preserve partial/no-finding records.
- At most one replacement attempt per failed or irretrievably compromised initial job if fresh isolation is feasible (maximum five additional attempts, each justified and accounted for). Do not rerun in a peer-exposed context.
- One planned cross-examination work package per critic after sealing, assigned by coordinator to material concerns raised by other critics; consider all material claims where feasible and disclose unexamined gaps. One consolidation and handoff checkpoint.
- Further targeted rounds only with recorded useful objectives and owner confirmation if beyond this budget or material change to scope/protocol/resources; no endless debate.
- No separately paid external APIs/tools or installations. Document actual model/harness resource constraints and usage (tokens/cost/time/human effort where available), including failed attempts and retries; unknown measures marked unknown. As no execution configuration has yet been allocated, no fake numeric token/cost ceiling or pre-computed cost estimate is asserted. Hitting an actual resource limit pauses/stops the affected work and records the remaining gap.

These are work limits, not a quota for findings. If insufficient for meaningful coverage or a mandatory obligation, disclose it and request authorized additional examination rather than silently weaken the policy. No agent jobs or experimental comparisons have been run by preparing this plan.

## 5. Seven-phase review plan and artifacts

Logical phases follow PRO-03, with explicit boundaries; phases 1–2 only are prepared now.

| Phase | Planned work | Expected artifact / exit condition | Current state |
| --- | --- | --- | --- |
| 1 Intake | Identify exact snapshot, vocabulary, authority, reference context, intended use, scope and limitations. | B1 with pinned sources and candidate policy. | Complete as source identification; scope/operational authorization pending. |
| 2 Review Planning | Mandates, intended coverage, configuration requirements, access, isolation, work limits, stop rules. | PLAN-v1 + VP-001 v1 owner confirmation; launch-time capability assessment. | Prepared; awaiting activation. |
| 3 Independent Examination | Five separate non-author initial examinations; investigate and attempt to falsify concerns. | Original C01–C05 records or accounted failure/limitation. | Not started. |
| 4 Initial Record Sealing | Account for every planned initial examination, preserve available originals and confirm phase/exposure integrity. | Recorded seal/checkpoint and captured originals, failure and coverage ledger; release only then. | Not started. |
| 5 Cross-examination | Distinct post-disclosure scrutiny of material findings/premises/evidence and contrary cases. | Linked contributions with author, exposure, evidence, independent verification versus derivative agreement and dissent. | Not started. |
| 6 Consolidation | Semantic equivalence, relations, common dependencies and distinct manifestations; reconcile actual coverage/failures. | Consolidated findings and links; original claims preserved. No premature disposition or deletion. | Not started. |
| 7 Adjudication Handoff | Present findings, exact scope/coverage, evidence, uncertainties/limitations, outstanding decision requests; preserve end reason. | Review Package and separate checkpoint for adjudication, not a Validation Record. | Not started. |

### 5.1 Initial examination record — manual provisional representation

The agreed production Artifact Schemas have not been implemented. Use portable structured JSON or clearly structured Markdown as provisional manual records with these fields, preserving exact initial output before any normalized/consolidated derivative record; do not claim schema validation or automated adapter conformance. Use suggested stable identifiers such as `CS-REV-001-C01-F001`, distinct attempt IDs, and records for coverage and evidence. No placeholder is itself a finding.

**Record header:** run/baseline/plan/policy/mandate IDs and revisions; critic and actual session/model/harness/config (where observable); role/author distinction; start/end and exposure history; exact examined artifact references; authorized methods/tools and dependencies; completion/failure and stopping reason.

**Finding record per independently adjudicable concern:** stable original identity, snapshot/scope, affected requirement or invariant IDs/sections (or missing behavior without invented source ID), defect class(s) or provisional status, precise claim, conditions/premises, expected intent/constraint, alleged divergence, material consequence, source evidence with locators/revisions and per-claim assessment; counterexample where relevant (hypothetical, conditional, demonstrated), self-falsification/contrary evidence and uncertainty/dissent; evidential state (unassessed, insufficient, substantiated, refuted with rationale), severity if valid (critical/high/medium/low/unknown with rationale), priority separately, disposition/next action proposed rather than authorized resolution. Preserve original contributions and related claims.

**Coverage record:** actual examined unit IDs/sections, methods, families/classes and applicability, degree/state (examined, incomplete, not examined, or justified not applicable), evidence/coverage rationale, omissions and limitations, pending investigations/decisions. Count zero findings only if examination actually occurred; distinguish failed or missing attempts. Note total units relevant to assignment and actual resource usage (unknown if unavailable).

**Record boundary:** original attempt output preserved as received; later corrections, related records and changes are new contributions with provenance/timing/exposure. Do not fabricate hidden reasoning, claim formal tool results not obtained or present unsupported inferences as valid.

### 5.2 Cross-examination and consolidation

Only after §4.2 release eligibility is confirmed, distribute preserved permitted findings/evidence to assigned critics. Seek contrary cases, test claim/substantiation, materiality, classification, applicable sources, scope, premises, model fidelity/bounds, and independence of support. Prioritize material/critical/high and relevant unresolved concerns but do not equate agreement with proof. Record substantiated challenges, qualifications, independent verification versus derivative agreement, new discoveries after disclosure and any failed scrutiny. Ensure each material claim gets review where feasible or its scrutiny gap is recorded.

Consolidate by semantic equivalence and applicable conditions, not label similarity. Map original contributions, common dependencies, causal links and distinct manifestations; do not inflate count or erase dissent. Produce reconciled actual coverage matrix, execution limitations and evidence dependencies. Retain all attempted records.

### 5.3 Adjudication, decision referrals and validation (separate downstream stages)

The subsequent Adjudication Package will assess the Review Package; evaluate evidence, authority, disposition, resolution and risk separately; refer actual unresolved Decision Needs through authorized Wayfinder proposal-first process; obtain owner decisions, authorize revisions only as appropriate; identify changed snapshots, verify actual correction and reassess dependencies/regressions. Consolidation and ticket closure are not verified finding resolution. Apply VP-001 v1 to applicable evidence/authorized risk and produce a Validation Record with all condition assessments, uncertainties, limitations and bounded intended use. These stages require their own evidence and authorization; no provisional result presumed from plan or reviewer headcount. A changed snapshot does not inherit B1's assurance.

### 5.4 Stopping, checkpoints and resumption

Stop or pause each phase when planned work is accounted for, no further justified authorized investigation within plan, awaiting authorized human decision, actual budget/host limit is reached, or relevant source/access/isolation limitations block progress. Document actual coverage, failure/partial work and unmet obligations. Do not pressure critics to agree or continue repeated debate without an actionable objective. Record reasons and decide whether to make explicitly limited claims, replan, repeat affected examinations, materially rebaseline or seek owner's decision.

Preserve versioned checkpoints identifying run/baseline/policy/plan, actual execution configurations, completed/sealed attempts and exact records, exposure and release history, findings/evidence, coverage gaps, known limitations, outstanding investigations/decision requests, resource boundaries and stopping/resumption requirements. Resume only from applicable preserved context. A different agent cannot retroactively restore breached isolation. Record material changes, previous history and relevant reassessment.

## 6. Planning checkpoint and activation decision

**Checkpoint CS-REV-001-CP0 (planning only):**
- Source identity verified; baseline context captured and pinned.
- Proposed VP-001 v1 and this plan prepared.
- Critic mandates C01–C05 v1 proposed; actual independent sessions not launched, allocated or evaluated.
- Initial disclosure boundary closed; zero findings or critic examinations received, no records sealed, no coverage established, no conformance/gate claim.
- No specimen revision, external decision ticket, risk acceptance or proceed authorization made.
- Stop reason: awaiting explicit applicable owner's confirmation of run-specific policy, execution and authority constraints and launch capability assessment.

**Requested confirmation before execution:** approve the pinned VP-001 v1 as applicable to B1 and the proposed five mandates, coverage plan, access/exposure boundaries and work-unit budget; authorize launch of isolated non-author initial examinations only after verifying actual capabilities. In particular, confirm intended use is implementation planning/verification (not implementation or deployment certification), no high-risk acceptance exception under v1, and permitted medium/low acceptance only by applicable human authority as defined in VP-001. Preserve actual approval as a separate traceable decision linked to these exact revisions; do not retroactively mark the draft as approved. If the owner wants changes, version policy/plan before initial examination.

**Map status:** [Wayfinder Map](https://github.com/grove/counterspec/issues/1) remains open as its destination requires an actually validated specification. All currently charted design decisions were closed; additional sharp decision questions may emerge from the review, not from this plan alone.
