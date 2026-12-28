# CounterSpec Adjudication 001 — Proposed Revisions, Investigations & Revalidation Plan (`A3`)

**Adjudication ID:** `CS-ADJ-001`  
**Phase:** `A3 — Decision Needs and proposed actions`  
**Date:** `2026-12-28`  
**Baseline:** `CS-REV-001-B1` (`SPECIFICATION.md` `0b40390`, `626f06f5...`)  
**Status:** **PROPOSAL ONLY.** Zero edits have been applied to `SPECIFICATION.md`, `GLOSSARY.md`, `VALIDATION-POLICY.md`, or historical review artifacts. Every revision requires explicit owner authorization (`ADJ-06`) before producing a successor snapshot (`B2`). No immateriality certification or gate eligibility is claimed.

---

## 1. Direct Fidelity, Consistency & Editorial Revision Proposals (Grounded in Existing `D02`–`D13`)

These proposals do **not** require new policy decisions (`D02`–`D13` already settle intent), though all still require owner revision authorization (`ADJ-06`).

| CF | Severity | Target File(s) & Locator(s) | Authority | Proposed Change (Exact Scope) | Regression / Revalidation Scope |
| --- | --- | --- | --- | --- | --- |
| `CF01` *(sub-claim 3)* | *(part of High)* | `SPECIFICATION.md` `ADJ-01` (L290) | `D08 §1` | Replace `"distinct from its author"` with `"distinct from the originating critic (author of the contested finding)"` to eliminate collision with `Specification author`. | Check `ADJ-01`, `PRO-02`, `GLOSSARY.md` (`Adjudicator`, `Self-Review`). |
| `CF13` | `Medium` | `SPECIFICATION.md` `POR-12` (L582–586) | `D12 Q17` | Restore mandatory phrasing: `"Evidence should cover:"` → `"Require evidence-bounded checks ... with the following categories:"`. | Check `POR-12`, `POR-I8`, `CF11` modality consistency. |
| `CF15` | `Medium` | `SPECIFICATION.md` `POR-06` (L549), `POR-08` (L553), `PRO-09` (L270) | `D05`, `D07`, `D12` | Add Phase-3 coordinator-only custody / split-input rule for `Review Checkpoints`; add `Review Checkpoints` to `POR-06` leakage list. | Cross-check `PRO-I2`, `POR-I5`, `POR-I7`, and `CF06`/`DN-06`. |
| `CF17` | `Medium` | `SPECIFICATION.md` `VAL-02` (L398–406), `VAL-04` (L410), `VAL-I2` (L445), `VAL-I5` (L448) | `D10`, `D13` | Require non-empty set of applicable mandatory conditions (`|A| ≥ 1`) for `Pass`; prohibit `Not Applicable` exclusion of foundational non-waivable conditions. | Check `VAL-02/04`, `VAL-I2/I5`, `FRM-12` gate aggregation model. |
| `CF18` | `Medium` | `SPECIFICATION.md` `FND-03/07`, `ADJ-08/10` (L314/318), `EVA-06`, `VAL-02/05/06` | `D06`, `D08`, `D09`, `D10` | Disambiguate `"unresolved"` across the four uses (e.g., `unaddressed` for finding resolution, `Unresolved` for gate/condition state, `unestablished` for hypotheses); fix `ADJ-10` L318 contrast. | Scan all occurrences of `unresolved` in `SPECIFICATION.md` and `GLOSSARY.md`. |
| `CF20` | `Medium` | `SPECIFICATION.md` `FND-02`, `EVA-06`, `POR-07/08/11/13` | `D04`, `D06`, `D09`, `D12` | Add versioned `Defect Taxonomy` and `GLOSSARY.md` versions to `POR-11` `Release Manifest` and `POR-07/08`/`FND-02`; add taxonomy extension governance to `POR-13`; clarify `provisional`/`unclassified` reporting in `EVA-06`. | Check `TAX-02`, `POR-I3`, `POR-11`. |
| `CF21` | `Medium` | `SPECIFICATION.md` `EVA-08` (L369); `GLOSSARY.md` (`Conformance Assessment`) | `D09`, `D12 Q19`, `D13 Q19` | Update `Conformance Assessment` scope from `"independence contract and protocol/adjudication invariants"` to all applicable CounterSpec invariants including `POR-I1`–`I8` and `FRM-I1`–`I8`. | Sync `EVA-08`, `GLOSSARY.md`, `POR-12`, `FRM-12`. |
| `CF22` | `Medium` | `SPECIFICATION.md` `PRO-09` (L270); `GLOSSARY.md` (`Review Completion`, `Stopping Reason`) | `D07`, `D13` | Partition the 5 `PRO-09` stopping reasons into *Completed*, *Paused / Awaiting Input*, and *Stopped Incomplete*; resolve `GLOSSARY.md` `Review Completion` self-contradiction. | Check `PRO-I6`, `FRM-12` stopping/checkpoint target. |
| `CF24` *(Part 1 + pending Part 2)* | `Medium` | `SPECIFICATION.md` `§10` (L455), `POR-02` (L531), `POR-09/10` (L555–578) | `D03`, `D11`, `D12` | Pin reference dates/commit SHAs for Wayfinder and `agentskills.io` (Part 1). Hold Part 2 packaging layout update pending `INV-01` (with `Seek decision` contingency). | Check `EPI-03`, `POR-02`, `POR-09`, `POR-10`. |
| `CF26` | `Medium` | `SPECIFICATION.md` `FRM-06/07` (L643–645), `FRM-I5` (L667) | `D13` | Add symmetric `Witness Applicability Assessment` for existential reachability/satisfiability/non-vacuity witnesses under overapproximations. | Check `FRM-05/06/07`, `FRM-I2/I4/I5`. |
| `CF27` | `Low` | `SPECIFICATION.md` `PRO-03` Phase 6 (L247), `PRO-07` (L266), `ADJ-04` (L305) | `D06`, `D07`, `D08` | Distinguish Phase 6 provisional structural grouping from `ADJ-04` `Consolidate` disposition; note `Consolidated Finding` ID syntax is deferred to `§13.1`. | Check `PRO-I3`, `ADJ-I3`, `FND-01/06`. |
| `CF28` *(Part 1)* | `Low` | `SPECIFICATION.md` `PRO-08` (L268), `INT-04` (L463); `GLOSSARY.md` | `D07`, `D08`, `D11` | Cross-reference `Decision Request` ↔ `Decision Referral` field sets. *(Part 2 timing is in `DN-16` — do NOT edit `INT-04` timing without owner decision on `D11 Q7`.)* | Check `GLOSSARY.md` (`Decision Request`, `Decision Referral`). |
| `CF29` | `Low` | `SPECIFICATION.md` `INT-12` (L508) | `D11 Q18` | Restore general conditional Map-Completion rule and empty-map prohibition from `D11 Q18`. | Check `INT-12`, `INT-I6`, `VAL-02`. |
| `CF30` | `Low` | `SPECIFICATION.md` `ADJ-08` (L314) | `D06`, `D08` | One-word fix: `"established not-applicable disposition"` → `"established not-applicable resolution"`. | Check `FND-07`, `ADJ-I2`. |
| `CF31` | `Low` | `SPECIFICATION.md` `§13` heading (L672) | `D10` | Rename `"validation handoff"` → `"review handoff"`. | Check `§0.3` row 13, `§13.2`, `VAL-12`. |
| `CF32` | `Low` | `SPECIFICATION.md` `§0` (L10), `§0.1` (L14), `§0.3` row 13 (L45), `MOD-06` (L73) | `D08`, `D10`, `D11`, `D13` | Add missing `[D11]` to `§0.3` row 13, `[D10]` to `MOD-06`, `[D11]` to `§0.1`, `[D08]/[D10]/[D13]` to `§0` (noting `C05` materiality dissent on `§0`/`§0.1`). | Crosswalk consistency check vs Appendix A. |
| `CF34` | `Low` | `SPECIFICATION.md` `ADJ-07` (L312) | `D08 §2` | Restore `"which risks qualify for validation; that belongs to the gate"` phrasing (replacing `"admission to the gate depends on policy"`). | Check `ADJ-10`, `ADJ-I7`, `VAL-03`. |
| `CF35` | `Low` | `SPECIFICATION.md` `INT-I8` (L523) | `D11 Q19.8` | Restore omitted clause: `"or silently claiming synchronization or assurance"`. | Check `INT-I8` vs `D11 Q19.8`. |
| `CF36` | `Low` | `SPECIFICATION.md` `MOD-02` (L54) | `D02` | Replace `"supply ... cross-boundary findings"` with `"reveal cross-boundary defects"`. | Check `GLOSSARY.md` (`Review Context`, `Finding`). |
| `CF37` | `Low` | `SPECIFICATION.md` `MOD-03` (L56) | `D02` | Split merged sentence back into `D02`'s two sentences to fix `"until resolved"` attachment. | Editorial read check. |
| `CF38` | `Low` | `SPECIFICATION.md` `FND-06` (L217) | `D06 §3` | Restore `"such as"` before `duplicate-of...`. | Check `GLOSSARY.md` (`Finding Relationship`). |

*Total standalone fidelity/editorial CFs:* **19** (`CF13, CF15, CF17, CF18, CF20, CF21, CF22, CF24[P1], CF26, CF27, CF28[P1], CF29, CF30, CF31, CF32, CF34, CF35, CF36, CF37, CF38` — **20** items counting `CF24[P1]` & `CF28[P1]`, plus `CF01[sub-3]` = **21** proposed edits!).

---

## 2. Decision-Dependent Revision Proposals (Blocked on Owner Decisions in `DECISION-REFERRALS.md`)

Do **not** draft normative wording as settled until `grove` records authorized decisions for:
- `DN-01` (`CF01` sub-claims 1–2): `PRO-02`, `PRO-03` Phase 6, `ADJ-01`, `VAL-03/09`, `GLOSSARY.md` (`Evaluator`).
- `DN-02` (`CF02`, `CF16`): `MOD-06`, `ADJ-08`, `ADJ-I4`, `VAL-07/10`, `VAL-I1/I7`.
- `DN-03` (`CF03`): `TAX-02` (`Grounding gap`), `FND-01/03`, `VAL-05/06`.
- `DN-04` (`CF04`): `VAL-02/05/06/09`, `FND-03`, `ADJ-I3`.
- `DN-05` (`CF05`): `ADJ-02`, `FND-04/07`, `VAL-05`.
- `DN-06` (`CF06`): `IND-02/06`, `POR-04/06/12`, `VAL-04/07`.
- `DN-07` (`CF07`): `VAL-07`, `GLOSSARY.md` (`Default Validation Policy`).
- `DN-08` (`CF08`): `IND-02 #2`, `ADJ-06`, `GLOSSARY.md` (`Self-Review`).
- `DN-09` (`CF09`): `VAL-05` decision table & qualifiers.
- `DN-10` (`CF10`): `POR-09`, `POR-13`, `EVA-02/09`.
- `DN-11` (`CF11`): `§0.2` (or full spec RFC-2119 rewrite if chosen).
- `DN-12a/b` (`CF12`, `CF25`): `VAL-01/05/11`, `VAL-I5`.
- `DN-13` (`CF14`): `POR-03`, `§13.1` row 1 (plus `[D13]` citation).
- `DN-14` (`CF19`): `MOD-04/05`, `GLOSSARY.md` (`Acceptance Status`).
- `DN-15a` (`CF23`): `IND-04`, `PRO-03/06/08`, `PRO-I2`.
- `DN-15b` (`CF33`): `TAX-02` (`Invalid external dependency`) vs `GLOSSARY.md`.
- `DN-16` (`CF28` Part 2): `INT-04` / `PRO-08` (`D11 Q7`).

---

## 3. Bounded Factual Investigations (Non-Authoritative Evidence Gathering)

| Inv ID | Linked CF | Evidence Gap | Proposed Bounded Action |
| --- | --- | --- | --- |
| **`INV-01`** | `CF24` (Part 2) | `C04`'s single-critic `agentskills.io/specification` skill-root-relative path claim (`2026-12-28`, no immutable hash). | Fetch current `agentskills.io/specification` (with date/version) to verify whether relative references outside a skill root are forbidden/discouraged before finalizing `POR-09`/`POR-10`. |
| **`INV-02`** | `CF06` (ext. #7) | `C04`'s single-critic Codex / Claude Code subagent default context-inheritance observation (`2026-12-28`, no immutable hash). | Optional: verify current official Codex/Claude Code subagent docs with pinned dates/URLs during adapter design (does **not** block `DN-06`). |

---

## 4. Suggested Successor Revalidation Scope (`B1 → B2`)

Once `grove` resolves the confirmed Decision Needs and authorizes a scoped `B2` revision commit:
1. Apply approved edits into a **new identified successor snapshot (`B2`)** — keep `B1` (`0b40390`) immutable.
2. Execute non-author **targeted `ADJ-08` verification** of each remediated CF + cross-section dependency checks (especially the interacting clusters: `CF01+CF04+CF05+CF08`, `CF02+CF16+CF23`, `CF03+CF09+CF12+CF17+CF18+CF25`, `CF13+CF14+CF15+CF20+CF21+CF24`, and `CF22+CF26`).
3. Re-run `IND-02`-compliant fresh isolated review on all materially modified sections (per whatever compositional rule `grove` approves in `DN-02`!), preserving `B1` history and sealing `B2` originals before disclosure.
4. Only **after** `B2` adjudication and revalidation complete, conduct a **separate** Validation Gate evaluation under the applicable authorized policy (`VP-001` revision if needed). Do **not** carry `B1` assurance silently to `B2`.

---

## 5. Material Residual Risk Notice (No Acceptance Executed)

Under `VP-001 v1` §3, `B1` currently has **8 unresolved substantiated applicable `High` defects** (`CF01`–`CF06`, `CF08`, `CF09`) — **no High residual-risk acceptance exception exists in `VP-001 v1`** — plus **18 `Medium`** (`CF07`, `CF10`–`CF26`) and **12 `Low`** (`CF27`–`CF38`). No risk acceptance is authorized, executed, or recommended for any non-waivable condition or High defect.
