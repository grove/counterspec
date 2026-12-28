# Review Run 001 — Validation Policy VP-001 v1

**Status:** Proposed run-specific instance of the owner-approved Default Validation Policy; requires owner confirmation before initial examination.  
**Run / baseline:** CS-REV-001 / CS-REV-001-B1  
**Proposed on:** 2026-12-28  
**Authority:** [D10 — Validation gate resolution](https://github.com/grove/counterspec/issues/10#issuecomment-8152985408), approved by grove on 2026-12-28; [D08 — Adjudication](https://github.com/grove/counterspec/issues/8#issuecomment-8152436888); [SPECIFICATION.md §9 at the target commit](https://github.com/grove/counterspec/blob/0b403909742a59febb2db633eb16c2673075a924/SPECIFICATION.md#9-validation-gate). The default policy's result semantics, integrity conditions and severity framework are already agreed. Run-specific intended use, operational coverage criteria, and permitted risk boundaries below are proposed for explicit confirmation. No approval is fabricated.

## 1. Intended use and application

Evaluate the entire consolidated [CounterSpec v0.1 product specification](https://github.com/grove/counterspec/blob/0b403909742a59febb2db633eb16c2673075a924/SPECIFICATION.md), frozen at commit 0b403909742a59febb2db633eb16c2673075a924, blob 626f06f5e55df0507c09931c59cceee4e9d040f0, as a proposed normative foundation for subsequent implementation planning and verification of CounterSpec v0.1.

The claim is **design-specification assurance for this intended use**. It does not certify implemented software, deployment readiness, future correctness, compatibility of an unbuilt adapter, measured defect detection superiority, experimental results, completeness of all conceivable requirements, or an unrestricted proof of correctness. Formal analysis is optional; no mandatory formal proof is prescribed for Run 001. Public project dogfooding is distinct from a controlled blind experiment.

Scope includes all normative sections and tables, requirements, invariant families, cross-section dependencies, status/scope and decision traceability. The pinned glossary and frozen Wayfinder decision records are shared reference context. Their correspondence to the specification is in scope; this is not a standalone exhaustive audit of every glossary entry or independent verification of all external source facts. Concrete implementation and corpus construction remain out of scope.

## 2. Mandatory gate conditions

At eventual evaluation, attach individual evidence, rationale, scope/applicability and status for each condition. Conditions are logical, not numeric scores. All are applicable to the stated whole-specification use unless a justified exclusion is consistent with this policy; exclusions cannot remove mandatory whole-spec coverage or foundational integrity. No condition has been evaluated at planning time.

| ID | Mandatory condition and acceptance evidence | Rule source |
| --- | --- | --- |
| VP-G01 | **Identity and baseline.** Exact specification snapshot, decision-context revisions, intended use, scope and policy version are identified and mutually consistent. Examine records of actual baselines, successor snapshots and applicability. | MOD-02/06, PRO-I1, VAL-01/09, VAL-I1 |
| VP-G02 | **Intent, provenance and authority.** Material normative obligations and interpretations are traceable to applicable authorized decisions/governing constraints or justified derivations. Source links are assessed for semantic correspondence, not just presence; no unsupported inference silently becomes accepted intent. Substantive decisions and external claims are assessed within actual authority/evidence. | MOD-03/05, EPI-01–06, ADJ-I1, VAL-04, VAL-I5 |
| VP-G03 | **Independent examination.** At least two actually established non-author independent critics examine the same baseline, with isolated initial contexts, preserved initial records before peer exposure, original vs later contributions distinguishable, common dependencies and limitations disclosed. Confirm from execution records, not declared harness capabilities or agent count. | IND-02–06, PRO-I2, VAL-07 |
| VP-G04 | **General-purpose coverage.** All 114 requirement groups and 52 named invariant rows, the taxonomy/class definitions, relevant scope/status/cross-section relationships, and source traceability are accounted for by the combined examinations. All five families and all seventeen classes are considered for this scope by appropriate methods; relevant applicability and any exclusions have rationale. Every identified mandatory review unit must receive at least one substantive applicable examination, or a justified non-applicability determination within the policy. Cross-cutting and missing-behavior concerns remain reviewable. No requirement that every critic examine every unit against every class; coverage accounting is not proof of detection completeness. An established omitted required examination is a violation; insufficient evidence of actual coverage is unresolved. | TAX-02/03, PRO-04/06, PRO-I6, VAL-07 |
| VP-G05 | **Protocol and truthful record integrity.** The review actually satisfies applicable independence, baseline, evidence, authority, disclosure, preservation, coverage and handoff obligations. Initial attempts (including no-finding, failed and missing outcomes), contributions, contrary evidence, dependencies and limitations are auditable. Material findings are cross-examined where feasible and gaps are visible. Review Package is complete for the claim and reflects actual coverage. | IND-02, FND-02/05–07, PRO-03–09 and PRO-I1–7, VAL-03/04 |
| VP-G06 | **Adjudication.** All material findings are individually accounted for, assessed by evidence and applicable authority, with justified dispositions, separate support/severity/priority/resolution, reasoned dissent, applicable decision/risk records and verification evidence for claimed corrections. No unresolved decision or factual uncertainty that precludes a mandatory condition is silently treated as settled. Adjudication Package remains auditable. | ADJ-01–10, ADJ-I1–7, VAL-03/06 |
| VP-G07 | **Risk-sensitive defect eligibility.** No unresolved applicable substantiated defect violates the blocking rules in §3. Legitimate acceptance is documented and authorized within policy and actual mandate, never represented as correction. Unknown or credible material unresolved concerns affecting mandatory conditions are investigated and explicitly assessed; speculative possibilities alone do not automatically block. Individual, cumulative and interacting residual risks must be acceptable under this policy, with applicable limitations, mitigations and reassessment triggers. | FND-03/04, ADJ-07/08, VAL-05/06/08 |
| VP-G08 | **Revalidation and applicability.** Claimed corrections have appropriate revalidation evidence for the applicable snapshot, affected dependencies and potential regressions. Changed relevant premise, authority, policy, baseline, acceptance or scope is addressed by applicable reassessment; no historic result carried forward silently. | MOD-06, ADJ-08/09, VAL-10/11, FRM-11 |
| VP-G09 | **Bounded assurance and auditability.** All assurance claims stay within demonstrated normative, empirical and logical evidence, actual review scope, policy and intended use. No assertion of tested implementation, measured effectiveness, unperformed formal result or unsupported compatibility. Supporting records are independently examinable, residual restrictions and uncertainty are disclosed, and the eventual Validation Record can report every mandatory assessment and limitations. | EPI-08, EVA-12, VAL-01–04/09/12, POR-I8, FRM-I1–8 |

Foundational non-waivable conditions include truthful evidence and coverage/independence reporting, traceability to actual snapshot, applicable authority, and binding governing constraints beyond the decision-maker's authority. Risk acceptance or proceed authorization cannot satisfy a violated/unestablished foundational condition. This checklist instantiates approved obligations for this run; it is not a claim those obligations are already satisfied.

## 3. Risk-sensitive blocking policy for Run 001

Apply the Default Validation Policy with these proposed explicit run-specific boundaries. Severity is consequence **if valid**, not certainty; materiality and blocking remain distinct. Assess applicability, scope, evidential state, relevant constraints and intended use.

| Severity | Run 001 treatment |
| --- | --- |
| Critical | An unresolved substantiated applicable critical defect blocks. No risk acceptance waives it under the default policy. |
| High | Blocks unless pre-established policy expressly permits acceptance of the relevant risk and applicable authority accepts it. **No high-risk acceptance exception is proposed in VP-001 v1**; therefore unresolved substantiated applicable high defects block this run under this version. |
| Medium | Verified correction or documented policy-permitted risk acceptance. A substantiated applicable medium defect lacking either does not pass the risk condition. |
| Low | Document and justify disposition; if remaining risk is material, it must be permitted and accepted under the policy. |
| Unknown | Investigate materiality, plausible consequences and evidence before considering nonblocking; a credible material unresolved concern preventing establishment of a mandatory condition remains unresolved absent a demonstrated violation. |

**Permitted residual risk:** for medium/low material risk only, the project owner or other demonstrably authorized human may explicitly accept risk within their actual mandate for the stated snapshot/use/scope, provided it is compatible with governing constraints and all other mandatory/non-waivable conditions. Document finding identity and evidence state/severity, actual accepting authority, rationale, limitations and residual uncertainty, applicable mitigations/restrictions, validity conditions or expiry and reassessment triggers. Demonstrate that individually accepted risks and their aggregate interactions remain acceptable for the bounded use. Risk acceptance does not establish correction, refutation, empirical truth or automatic overall Pass. Deferral alone is not acceptance.

A known applicable mandatory condition violation entails Fail even if other conditions are unresolved. Lack of sufficient evidence to decide a material condition is Unresolved, not a demonstrated failure solely because proof is absent. A known failure to perform a mandatory examination/process requirement is distinct from insufficient evidence that performance occurred. Disclose all relevant uncertainties in either case.

## 4. Condition and gate result semantics

Every applicable condition is assessed as **Satisfied**, **Violated**, **Unresolved**, or **Not Applicable** with justified scope/applicability rationale. Keep condition and supporting artifact links, source references, evaluator, limitations and rationale.

| Aggregate | Result |
| --- | --- |
| One or more applicable mandatory conditions demonstrably violated | **Fail**. Report other violations and unresolved assessments. |
| None demonstrably violated, but at least one applicable mandatory condition not sufficiently established | **Unresolved**. |
| Every applicable mandatory condition established satisfied | **Pass**. A Qualified Pass is still Pass, explicitly limited to applicable scope/use and disclosed policy-permitted residual risks; never pass with an unresolved mandatory condition. |

**Not evaluated** is a distinct pre-evaluation state. No averaging, headcount, confidence scores, absence of findings or benchmark-score shortcut. The planned review, review completion, adjudication, and validation remain distinct. A Proceed Authorization may only be an independent, separately recorded decision within actual governing authority; it never alters the gate result or makes an unestablished condition satisfied. No such authorization is given by this plan.

## 5. Record and evolution obligations

At evaluation, the Validation Record must bind exact snapshot, baseline, policy/version and authorization, intended use/scope, all condition assessments/evidence/rationales and justified exclusions, result and qualifications, Review Package and Adjudication Package, decisions, actual coverage and independence limitations, residual risks and cumulative interactions, risk acceptance authority/conditions, evaluator, timestamp, and revalidation triggers. Preserve dissent and outstanding uncertainty.

Material changes to specification semantics, sources/evidence/assumptions, scope/use, constraints, policy/authority, discovered defects, risk validity or combined risk trigger reassessment of affected obligations; nonsemantic edits need not trigger a full rerun when immateriality is established. Preserve historic records and do not transfer stale assurance. Any policy change must be authorized, versioned, recorded with rationale/impact, and applied through a new appropriate evaluation. Never silently weaken criteria after viewing findings; replan/re-examine as necessary. Formal result dependencies require relevant reassessment (FRM-11).

## 6. Authorization checkpoint

- Authority for default semantics: D10, as approved 2026-12-28.
- Proposed run-specific choices: whole-specification implementation-planning/verification intended use; condition checklist and coverage matrix; no pre-authorized high residual-risk exceptions; medium/low acceptance only by applicable human authority under §3; no mandatory formal-method requirement.
- **Owner decision:** Pending explicit confirmation of this run-specific policy version before any Independent Examination.
- No risk acceptance records, validation judgments, proceed authorization or completed review are asserted.
