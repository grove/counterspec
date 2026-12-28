# CounterSpec Adjudication 002 — Owner authorization

**Authorization ID:** `CS-ADJ-002-AUTH-001`  
**Adjudication:** `CS-ADJ-002`  
**Date:** 2026-12-28 (owner's local date)  
**Authority:** Project owner (`grove`), explicit approval in the project planning conversation, recorded here on the owner's request.  
**Status:** Authorized for execution of the exact plan below, within its limits. This is a record of the owner's approval, not a new adjudication judgment or a gate evaluation.

## 1. Explicit approval and binding scope

The owner explicitly stated:

> I approve the Adjudication 002 plan. Let's record my authorization in GitHub before handing off to the coding agent.

This approval binds `CS-ADJ-002-PLAN-v1` exactly as committed, including phases A0–A4, the scoped model/role configuration, eligibility constraints, independent challenge requirements, resource limits, protected paths, and hard stop at `CS-ADJ-002-CP6`. This record memorializes the approval; it does not amend or supersede the approved plan, revalidation policy or any prior decision.

| Binding item | Identity |
| --- | --- |
| Execution plan | [`reviews/run-002/adjudication/PLAN.md`](https://github.com/grove/counterspec/blob/bafee10a5a8e26d98b7f37e8c8221d431a7d02f2/reviews/run-002/adjudication/PLAN.md) |
| Plan ID / commit | `CS-ADJ-002-PLAN-v1` / `bafee10a5a8e26d98b7f37e8c8221d431a7d02f2` |
| Plan Git blob SHA-1 | `84f7ff023424c3e517bf5bdf4e899df37a4ab3ff` |
| Execution branch | `review/run-002-b2` |
| Parent handoff | [`CS-REVAL-001-CP5`](https://github.com/grove/counterspec/blob/e5892d20616f45cb47b78b33d750f2f9a099e02f/reviews/run-002/CHECKPOINT-CP5-REVALIDATION-HANDOFF.md) |
| CP5 commit / checkpoint blob | `e5892d20616f45cb47b78b33d750f2f9a099e02f` / `2cf990e8ca08bfeb10e06742d9c2c21a6b0ee488` |
| Subject / review baseline | `CS-REV-001-B2` / `CS-REV-002-B2` |
| Frozen B2 candidate commit | `2471eaaac411f104656e21d07ca716e5791a719a` |
| SPECIFICATION.md Git blob / SHA-256 | `eba0c957d7a0b4fc1aa5c96c0d0699c81c1810a8` / `9ac96ff86bb60bce591394cfdd5607efd658a136e63b5989899c2bf654d50557` |
| GLOSSARY.md Git blob / SHA-256 | `7be43fd5d47db03ef58fad35fe16ecbc8ccc60da` / `719f4caebca5ce85a5cb0395946cdf547a18f696d3080962a2f47f456216ae12` |
| Governing policy | [`VP-001 v2`](https://github.com/grove/counterspec/blob/e5892d20616f45cb47b78b33d750f2f9a099e02f/reviews/run-002/VALIDATION-POLICY.md), blob `814fe884e17160e73b53d3661caae9bd0c05bd14` |
| Policy Transition Record | [`CS-PT-001`](https://github.com/grove/counterspec/blob/e5892d20616f45cb47b78b33d750f2f9a099e02f/reviews/run-002/POLICY-TRANSITION-RECORD.md), blob `0b4d9852c28699b25a20a2f9518858146e1a13fb` |
| Parent review/revalidation approval | `CS-REVAL-001-AUTH-001`, commit `5b17963a7a11711c61ff94d1bdd1b6aabf5f3c59` (historical authority only) |

The commit recording this authorization is the authorized execution base. Before A0, the Primary Adjudicator shall locate that commit, verify the complete binding plan/authorization identities, CP5 ancestry, protected refs and input pins, and stop dependent work on material mismatch or drift. The prior review/revalidation approval is not independent authorization of adjudication execution.

## 2. Authorized work and roles

Execute only the approved plan's A0–A4 on the named branch, with auditable phase commits and read-only access to frozen evidence and decisions. Specifically authorize:
- A0 intake, provenance, role/eligibility, coverage/integrity and read-only source/drift verification.
- A1 individual evidence-grounded provisional assessments of all 31 fresh consolidated findings and all 38 predecessor correction assessments, including associated originals, dissent, split claims, verification discoveries, follow-up decisions, fidelity proposals and investigation records; seal provisional registers before challenge disclosure.
- A2 substantive independent read-only challenge, preserved verbatim challenge records, independent correction-assessment scrutiny, reconciliation, D21 severity governance and D22 non-voting dispute handling. No consequential relaxing downgrade confirmation is delegated.
- A3 proposal-only decision referral, outstanding factual investigation and B3 revision inputs; distinguish settled fidelity from genuine human Decision Needs.
- A4 package and owner handoff at CP6; preserve unresolved items/limitations and stop.

Use the approved plan's model allocation and actual scope-sensitive non-author eligibility rules:

| Role | Recommended model / effort |
| --- | --- |
| Primary Adjudicator (fresh main session) | Gemini Neon — High |
| TCR-01 (validation, severity and matrix) | Gemini Helium — High |
| TCR-02 (independence, lifecycle and authority) | Gemini Neon — High |
| TCR-03 (fidelity, provenance and correction verification) | Gemini Helium — High |
| Conditional Independent Dispute Assessor | Gemini Neon or Helium — High, preferably alternate to disputed judgment proposer |

All challengers/nonparty assessors read-only; separate fresh eligible sessions, no prior material contribution or conflict as specified by the plan. A new session or model label alone does not establish independence. Record actual runtime models, effort, roles, lineage, evidence, exposure, attempts and limitations; materially weaker configuration requires owner confirmation. Main session alone commits authorized execution records.

Authorize only the bounded follow-ups in plan §6: up to one targeted completion/replacement attempt per TCR mandate; up to one fresh nonparty Independent Dispute Assessor attempt for persistent material evidential dispute; up to ten total read-only primary-source fact lookups across adjudication. Any required work beyond the authorized extent remains pending and requires separate authorization. No open-ended iteration to manufacture agreement, no access to held-out cases, no implementation.

## 3. Protected artifacts and explicit exclusions

This authorization does not permit:
- Modifications to B2 SPECIFICATION.md or GLOSSARY.md, immutable historical artifacts (including all Run 001 and Run 002 review/revalidation records), the approved plan, prior authorizations, VP-001 v1/v2, the Policy Transition Record or source baseline.
- Writes to Wayfinder Map #1 or GitHub issues #2–#31, opening/reopening/closing/editing/linking/commenting on tickets, creating issues or PRs, or executing decision referrals.
- Inventing or deciding human intent, authorizing revisions, actual B3 creation, risk acceptance, consequential relaxing Severity Downgrade Confirmation, Proceed Authorization, implementation or certification.
- Validation Gate evaluation, actual condition-level gate verdicts, Validation Record or any claim of successful validation.
- Merging, rebasing, force-pushing, resetting or modifying other branches.

Protect `main` at `88b9a577a711c376b18c72cde50cf293102766d6` and `revision/run-001-b2` at `0d5f1b65ce5288f58a03a6b2c26c88406a1e67da`. Execution changes are limited to new adjudication records under `reviews/run-002/adjudication/`, with the plan and this authorization untouched. Push authorized phase commits only to `review/run-002-b2`. If external drift occurs, record it and follow the plan's stop rules, not unilateral repair.

## 4. Completion and hard stop

Stop at `CS-ADJ-002-CP6` (`reviews/run-002/adjudication/CHECKPOINT-CP6-ADJUDICATION.md`). A bounded incomplete handoff with explicit unresolved or unassessed scope is required if plan obligations cannot be met. Report actual runtime configurations, complete accounting, outcomes, disputed or pending matters, limitations, commit identities, independence/protected-path checks and next owner obligations. Subsequent owner decisions, revision work, severity confirmations, risk/proceed decisions, gate evaluation and merges require separate authority.

**Validation Gate status: Not evaluated.** No adjudication judgments or downstream actions are made by recording this authorization. Wayfinder Map #1 remains open.
