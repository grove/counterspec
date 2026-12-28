# CounterSpec — B2 Revision Owner Authorization

**Decision ID:** `CS-REV-001-B2-AUTH-001`  
**Decision date:** 2026-12-28  
**Decision-maker:** `grove`, project owner  
**Plan:** `CS-REV-001-B2-PLAN-v1`  
**Predecessor:** `CS-REV-001-B1` / `CS-ADJ-001-CP3`  
**Target candidate:** `CS-REV-001-B2`  
**Decision:** Approved for execution by a separate coding-agent Revision Author, subject to the approved plan's authorization, intake, factual evidence, scope and role-separation checks.  
**Validation Gate:** Not evaluated.

## Explicit approval

The project owner stated in the project planning conversation:

> I approve the B2 revision plan. Let's record my authorization in GitHub before handing off to the coding agent.

This records explicit approval of the **exact previously presented and committed** B2 revision plan, including the bounded investigations, dedicated revision branch, authorized source edits and hard-stop boundary (§6). It grants scoped revision authorization under ADJ-06; it does not amend the approved plan, change history or grant independent assurance authority.

## Binding artifacts

| Artifact | Exact identity |
| --- | --- |
| [B2 Revision Plan — CS-REV-001-B2-PLAN-v1](https://github.com/grove/counterspec/blob/b1794138ecb772b813cb87daeb3081c326530e56/reviews/run-001/revision/PLAN.md) | Commit `b1794138ecb772b813cb87daeb3081c326530e56`; blob `c98ac560533f51b86215de4a84ec8fd41bdc91c5` |
| [B1 Specification Snapshot](https://github.com/grove/counterspec/blob/0b403909742a59febb2db633eb16c2673075a924/SPECIFICATION.md) | Commit `0b403909742a59febb2db633eb16c2673075a924`; blob `626f06f5e55df0507c09931c59cceee4e9d040f0` |
| [Frozen B1 glossary](https://github.com/grove/counterspec/blob/b1079d715d1681d2d78a64821be0d60308bd9272/GLOSSARY.md) | Blob `bcd4dddaa1eb505381114db495534031a268697e` |
| [Approved live glossary at D31 checkpoint](https://github.com/grove/counterspec/blob/d791a21a0abb7b944ef1015a072117791b02d5b3/GLOSSARY.md) | Blob `1019393d3125aef816c62021e47597238fd59b89` |
| [Adjudication CP3 handoff](https://github.com/grove/counterspec/blob/959fbdc9a4a060486b8b6d69e054fd5e7548a3f4/reviews/run-001/adjudication/CHECKPOINT-CP3-ADJUDICATION.md) | Commit `959fbdc9a4a060486b8b6d69e054fd5e7548a3f4`; blob `da56e8ade06f24ef33e1a5be5b6553da3a034cbf` |
| [Revision proposals](https://github.com/grove/counterspec/blob/959fbdc9a4a060486b8b6d69e054fd5e7548a3f4/reviews/run-001/adjudication/REVISION-PROPOSALS.md) | Blob `e160c4df2dada8b877ca345b03837f4050753188` |
| [Adjudication register](https://github.com/grove/counterspec/blob/959fbdc9a4a060486b8b6d69e054fd5e7548a3f4/reviews/run-001/adjudication/ADJUDICATION-REGISTER.md) | Blob `422003cf772c2bdcc4a502008fe1bfbce4a3551e` |
| [Decision referrals](https://github.com/grove/counterspec/blob/959fbdc9a4a060486b8b6d69e054fd5e7548a3f4/reviews/run-001/adjudication/DECISION-REFERRALS.md) | Blob `3bc68a7af2a6f11a5657262800ba9d5af69dc1a8` |
| [VP-001 v1](https://github.com/grove/counterspec/blob/b1794138ecb772b813cb87daeb3081c326530e56/reviews/run-001/VALIDATION-POLICY.md) | Blob `1e5f9c421f812dfa6ae9c3056f385352f7ca077e`; historical, immutable and B1-bound |
| [Wayfinder Map #1](https://github.com/grove/counterspec/issues/1) | 30 closed child decisions (D02–D31), including all 18 D14–D31 follow-up decisions, as pinned and identified in plan §2; compare live authority before edits |

All additional input identities, exact decision references and historical provenance are binding as specified in the approved plan §§2–2.3. At authorization intake, main pointed to the exact plan commit; the plan blob, SPECIFICATION.md, live GLOSSARY.md and VP-001 v1 hashes matched the approved planning state. The commit containing this authorization is the authorized revision branch base, subject to R0 verification of the actual commit, ancestry and complete manifest. Do not silently adopt intervening unrelated changes.

## Authorized execution and delegated operational scope

- Execute **R0–R4** of the approved plan, with R0 verification before substantive work. Establish and record the actual Revision Author and any contributors/researchers, role history, model/harness/configuration where known, access boundaries, exposure, capability limitations and contributions. Material semantic contributors are authors of their contributed scope; no author self-certification. No particular model is mandated.
- Authorize both bounded primary-source investigations in plan §3: **INV-01 (CF24 Part 2, required)** and **INV-02 (CF06 external evidence #7, optional/non-blocking)**, including CF24 Part 1 reference pinning. Apply the proposed source-lookup and time limits in §3. Preserve evidence provenance and uncertainty. If INV-01 exposes a material unsettled packaging decision, facts cannot be established, or further authority is needed, stop affected work, record the Decision Request/referral proposal and seek owner determination. Do not settle intent or create a shared Wayfinder ticket. INV-02 omission/inconclusiveness is a disclosed limitation, not a mandatory blocker by itself. Documentation checks do not certify actual execution isolation or adapter conformance.
- Authorize consolidation of **D14–D31 (18 approved design decisions)** and the **21 specified fidelity/editorial proposals** grounded in D02–D13, together with evidence-dependent CF24 Part 2 edits only insofar as they implement already authorized intent within the approved plan. Preserve original meaning, authority, stable identities where appropriate, scope, qualifiers, and traceability; account for all 38 CFs and all 53 original findings with preserved splits, severity history and dissent. Do not represent author-claimed remediation as verified correction. New material intent or an expansion of the approved scope requires separate authorization.
- Create and use the dedicated branch `revision/run-001-b2` from the exact authorized main commit containing this record. The executing coding agent may create/update **new scoped revision execution records** beneath `reviews/run-001/revision/` and make the authorized semantic edits to root `SPECIFICATION.md` and `GLOSSARY.md` only on that branch; commit auditable phases, push the branch to origin, freeze an exact candidate commit, and record its immutable identities and handoff. Keep the approved PLAN.md and this AUTHORIZATION.md immutable. Do not force-push, merge or write directly to main as part of revision execution. No other semantic source changes or historical record edits are authorized.
- Prepare the change register, author-proposed semantic impact assessment, source evidence, candidate snapshot, revision package, revalidation inputs and proposal-only successor policy/transition scope as described in §4–5. Author checks and proposed editorial classifications are not independent assurance; do not perform a gate assessment.
- Stop at **`reviews/run-001/revision/CHECKPOINT-CP4-REVISION.md`** (revision handoff) or an earlier required incomplete checkpoint. Report exact commits, hashes, artifact links, scope accounting, limitations, protected-path verification and outstanding obligations, including why any required item is blocked. Do not label incomplete work a review-ready B2.

## Explicit limits

No permission to implement CounterSpec, install/execute adapters, construct held-out corpora, create concrete schemas or formal toolchains, alter historical Run 001/Adjudication 001 artifacts, change VP-001 v1, modify the map or Wayfinder tickets, authorize a successor policy, perform independent B2 revalidation, verify finding correction, adjudicate new findings, change severity, accept risk, grant Proceed Authorization, evaluate the Validation Gate or close Map #1. A successor review requires separate owner-approved plan and applicable successor policy, preserving D18/D19 and other approved safeguards; no B1 assurance result carries forward automatically. All changes beyond the authorized plan require further applicable human authorization.

**Handoff status:** Owner-approved revision plan, ready for coding-agent intake. R0–R4 have not been executed in this planning conversation; no B2 candidate, correction, risk acceptance or gate result is claimed. Validation Gate remains **Not evaluated**.
