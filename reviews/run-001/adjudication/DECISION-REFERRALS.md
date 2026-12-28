# CounterSpec Adjudication 001 — Decision Needs Classification & Proposal-Only Referrals (`A3`)

**Adjudication ID:** `CS-ADJ-001`  
**Phase:** `A3 — Decision Needs and proposed actions`  
**Date:** `2026-12-28`  
**Baseline:** `CS-REV-001-B1` (`SPECIFICATION.md` `0b40390`, `626f06f5...`)  
**Authority Mode (`INT-10`):** **Proposal-only.** Zero GitHub Wayfinder tickets created, edited, closed, reopened, or linked; zero human intent resolved; zero map changes applied.

---

## 1. Live Wayfinder Map & Issue Matching (`INT-05`)

Read-only comparison executed via `gh` CLI on `2026-12-28`:
- **Map `#1` (`Wayfinder Map: CounterSpec v0.1`):** `OPEN`, last updated `2026-12-28T14:34:32Z` (exact match to `BASELINE-SOURCES.json`).
- **Issues `#2`–`#13` (`D02`–`D13`):** ALL `CLOSED`, last updated `2026-12-28T13:08:36Z`–`14:34:24Z` (zero drift, zero new issues opened since `CS-REV-001-B1`).
- **Matching implication:** Every confirmed unresolved decision below is **either** a new sharp in-scope question extending Map `#1` (`#new`) **or** a reconsideration / linked superseding clarification of an existing closed resolution (`#reconsider D0X`).

---

## 2. Classification of All 15 Candidate Decision Needs (`DN-01`–`DN-15`)

*(Note: `CF01` sub-claim (3) (`ADJ-01` `"its author"`) was split out of `DN-01` in A2 as already settled by `D08 §1`. `CF28` Part 2 (`INT-04` pre-adjudication timing, verbatim faithful to `D11 Q7`) was surfaced in A2 as a new decision item `DN-16` below — tracked separately from the 15 original candidate DNs.)*

| DN ID | Linked CF(s) | A3 Classification | Live Wayfinder Match (`INT-05`) | Rationale & Split/Merge Notes |
| --- | --- | --- | --- | --- |
| **`DN-01`** | `CF01` (sub-claims 1–2 only) | **Confirmed unresolved human decision** | New sharp ticket (links `#7`, `#8`, `#10`) | `D07`/`D08`/`D10` permit role overlap with disclosure; AI spec-author non-overlap in Phase 6/Adjudication/Gate Evaluation + `Evaluator` role + `VAL-09` overlap disclosure need owner determination. *Sub-claim (3) (`"its author"`) split to settled fidelity fix (`D08 §1`).* |
| **`DN-02`** | `CF02` + `CF16` | **Confirmed unresolved human decision** | New sharp ticket (links `#2`, `#5`, `#8`, `#10`) | Composite `S1→S2` revalidation rule, `ADJ-08` actor independence, `S1`-finding visibility for `S2` critics, editorial-immateriality authority, and lightweight `S2` `Validation Record`. Bundle `CF02` + `CF16` by semantic scope (revalidation evolution). |
| **`DN-03`** | `CF03` | **Confirmed unresolved human decision** | Reconsider / clarify `#4` + `#10` (new linked ticket) | Decides how `Substantiated` `Grounding gap` and `FND-01` meta-findings (`Evidence Conflict`, `Material Uncertainty`) map to `Fail` vs `Unresolved` so wording cannot flip gate outcomes. |
| **`DN-04`** | `CF04` | **Confirmed unresolved human decision** | New sharp ticket (links `#8`, `#10`) | First-class dissent in `VAL-09`, gate outcome when substantiated dissent persists, and non-voting exit for non-ambiguous logical-derivation disputes (empirical deadlocks remain `Unresolved` per `EPI-01/04`). |
| **`DN-05`** | `CF05` | **Confirmed unresolved human decision** | Reconsider / extend `#8` (`ADJ-02`) | Who may assign, revise, or downgrade `Severity` across blocking thresholds (`Critical`/`High` → `Medium`/`Low`) and how contested severity is resolved at `VAL-05`. |
| **`DN-06`** | `CF06` | **Confirmed unresolved human decision** *(optional factual check)* | New sharp ticket (links `#5`, `#10`, `#12`) | Mode-tiered positive sufficiency threshold for marking `Context Isolation` `Satisfied` (especially manual mode `POR-04`). Optional check of live Codex/Claude Code isolation docs does not block defining the policy rule. |
| **`DN-07`** | `CF07` | **Confirmed unresolved human decision** | Extend `#10` (`VAL-07`) | Whether `Default Validation Policy` (`VAL-07`) should include a default combined scope-unit coverage adequacy floor (analogous to `VP-001 v1` `VP-G04`). |
| **`DN-08`** | `CF08` | **Confirmed unresolved human decision** | Reconsider / clarify `#5` (`IND-02 #2`) + `#8` (`ADJ-06`) | Whether fresh context-isolated same-model sessions satisfy `"non-author"` for AI-drafted specs (with disclosure), and whether adopted `ADJ-06` revision critics are disqualified on `S2`. *(Note: solo human-author mediation already partially guarded by `PRO-02` + `POR-04`.)* |
| **`DN-09`** | `CF09` | **Confirmed unresolved human decision** | Reconsider / extend `#10` (`VAL-05`) | Complete deterministic `(Severity × Evidential State × Resolution)` → `(Satisfied / Violated / Unresolved)` decision table, qualifiers on `High`/`Med`/`Low`, `Critical`+`Insufficient` acceptance, persistent `Unknown`, and `Low`+`Defer`. |
| **`DN-10`** | `CF10` | **Confirmed unresolved human decision** | Clarify `#9` + `#12` (`POR-09`) | Explicit directory/storage boundary separating public monorepo `evaluation/` from withheld active `Held-Out Evaluation Corpora` and `Reference Assessments`. |
| **`DN-11`** | `CF11` | **Confirmed unresolved human decision** | Clarify drafting convention (`§0.2`) | Choose between updating `§0.2` (imperatives, `"Required property"` tables, and lowercase modals carry mandatory force unless qualified) vs rewriting all 96/114 reqs + 52 invariants to uppercase RFC-2119. |
| **`DN-12`** | `CF12` + `CF25` | **Confirmed unresolved human decision** *(split into 2 sub-questions)* | Reconsider / clarify `#10` (`VAL-I5`, `VAL-05`, `VAL-11`) | **12a (`CF12`):** Clarify `VAL-I5` `"override"` (`Proceed Authorization` on `VAL-04`/external constraints) and adapted-policy `Critical` risk acceptance. **12b (`CF25`):** Evidence reuse under evolved `P-v2` (`VAL-11`) and unchanged-scope relaxation prohibition. |
| **`DN-13`** | `CF14` | **Confirmed unresolved human decision** | Extend `#12` (`POR-03`) | Assign canonical target representations now for the omitted portable artifacts (~12 types), OR narrow `§13.1` row 1 to mark them deferred to schema design. |
| **`DN-14`** | `CF19` | **Confirmed unresolved human decision** | Extend `#2` (`MOD-04/05`) | Define logical conceptual state space of `Acceptance Status` (without premature JSON syntax) and applicability to `Assumption` and `Unknown`. |
| **`DN-15`** | `CF23` + `CF33` | **Split: two distinct decisions** | **15a:** Clarify `#5`/`#7` (`IND-04`/`PRO-08`); **15b:** Harmonize `#4` (`D04`) vs `GLOSSARY.md` | **Not semantically equivalent** — split per `PLAN.md` §4 A3! **15a (`CF23`, Med):** per-critic vs run-level `Disclosure Boundary` for fresh Round 2 critics. **15b (`CF33`, Low):** harmonize `D04`/`TAX-02` `"third-party"` vs `GLOSSARY.md` `"external"`. |

### Additional Decision Need Surfaced During A2 Reconciliation (Not in Original DN-01–DN-15)

| New ID | Linked CF | Classification | Live Wayfinder Match | Sharp Question |
| --- | --- | --- | --- | --- |
| **`CS-ADJ-001-DN-16`** | `CF28` (Part 2) | **Confirmed unresolved human decision** (Low severity) | Reconsider / clarify `#11` (`D11 Q7` / `INT-04`) | Should `INT-04` (`D11 Q7`) be amended to permit pre-adjudication Wayfinder `Decision Referrals` for intake/mid-review blockers (and align with `PRO-06` `"where feasible"`), **or** should `INT-04` stay strict with intake/mid-review escalations routed via `PRO-08` `Decision Requests`? |

*Accounting note:* `15/15` original candidate DNs classified (`15` confirmed unresolved human decisions, `0` dropped, `DN-15` split into `15a`+`15b`, `DN-01` narrowed by moving `CF01` sub-claim 3 to fidelity fix, plus `DN-16` added separately from A2).

---

## 3. Proposal-Only Referral Packet (`INT-04`–`INT-06`, `INT-10`)

Every confirmed referral is **neutral, sharp, proposal-only**, for owner `grove` (sole applicable human authority for intent, policy, trade-offs, and risk within mandate). Recommendations are explicitly distinguished from decisions.

1. **`DN-01` (High, `CF01` sub-claims 1–2):** *May an AI specification-authoring agent serve as Phase 6 consolidator, sole Adjudicator, or sole Validation Gate Evaluator, and should `PRO-02`/`GLOSSARY.md`/`VAL-09` define an `Evaluator` role and require overlap disclosure?*
   - **Alternatives:** (a) Prohibit AI spec-author agents from sole evidential refutation/adjudication and sole `Pass` evaluation; define `Evaluator` role & require `VAL-09` overlap disclosure; preserve solo human authority over intent/risk. (b) Allow with disclosure only.
   - **Recommendation (non-binding):** (a).
   - **Dependencies:** `DN-08` (`non-author` definition), `DN-05` (`severity` authority), `DN-04` (`dissent`).

2. **`DN-02` (High/Med, `CF02` + `CF16`):** *What compositional revalidation rule, actor-independence bar, editorial-immateriality authority, and `S2` `Validation Record` requirement apply when revising `S1 → S2`?*
   - **Alternatives:** (a) Composite rule: non-author `IND-02` delta on revised/impacted scope + dependency-verified `S1` reuse + separate `F1`-aware `ADJ-08` verification + lightweight `S2` `Validation Record` + non-author/authorized editorial check. (b) Full fresh whole-spec `IND-02` rerun on any material change.
   - **Recommendation (non-binding):** (a) — directly needed for Run 001's own `B1 → B2` cycle.
   - **Dependencies:** `DN-08` (adopted-revision critics on `S2`), `DN-15a` (per-critic disclosure boundary).

3. **`DN-03` (High, `CF03`):** *How should `VAL-05`/`VAL-06` classify a `Substantiated` `Grounding gap` and `FND-01` meta-findings (`Evidence Conflict`, `Material Uncertainty`) of `Critical`/`High` severity?*
   - **Alternatives:** (a) Distinguish *normative provenance-citation violation* (`Fail`) from *empirically unestablished premise* (`Unresolved`). (b) Route all `Grounding gap` / meta-uncertainty findings through `VAL-06` (`Unresolved`) absent refutation. (c) Make ungrounded Critical premises non-waivable `Fail`.
   - **Recommendation (non-binding):** (a).
   - **Dependencies:** `DN-09` (`VAL-05` matrix).

4. **`DN-04` (High, `CF04`):** *Should `VAL-09` list preserved dissent as a first-class field, what gate outcome applies when substantiated dissent persists, and what non-voting exit handles non-ambiguous logical-derivation disputes?*
   - **Alternatives:** (a) First-class `VAL-09` dissent + force unresolved substantiated dissent on blocking findings to `Unresolved` (escalated to independent arbiter or bounded uncertainty acceptance). (b) Designated non-author arbiter issues binding evidential determination with dissent visibly recorded.
   - **Recommendation (non-binding):** (a).
   - **Dependencies:** `DN-01`, `DN-09`.

5. **`DN-05` (High, `CF05`):** *Who holds authority to assign, revise, or downgrade Finding `Severity` across blocking thresholds (`Critical`/`High` → `Medium`/`Low`), and how are contested ratings treated at `VAL-05`?*
   - **Alternatives:** (a) Add `severity` to `ADJ-02`; require authorized human determination for blocking-threshold downgrades; treat unresolved disputes conservatively (highest substantiated rating or `Unresolved`). (b) Allow non-author Adjudicator downgrade with mandatory human confirmation only when crossing a blocking threshold.
   - **Recommendation (non-binding):** (b) or (a).
   - **Dependencies:** `DN-09`.

6. **`DN-06` (High, `CF06`):** *What positive, mode-specific sufficiency threshold marks `Context Isolation` (`IND-02 #3`, `POR-06`) `Satisfied` vs `Unresolved` across manual, native, and automated modes?*
   - **Alternatives:** (a) Mode-tiered floors (manual: human custody attestation + pinned baseline/timestamps; native: isolated context + workspace/tool/log audit). (b) Restrict default-gate `Pass` to mechanically verifiable isolation modes only.
   - **Recommendation (non-binding):** (a).
   - **Dependencies:** `DN-15a`, optional factual check of live Codex/Claude Code isolation docs (`INV-02`).

7. **`DN-07` (Medium, `CF07` — `High` dissent preserved):** *Should CounterSpec's `Default Validation Policy` (`VAL-07`) add a minimum combined scope-unit coverage adequacy floor?*
   - **Alternatives:** (a) Adopt a `VP-G04`-style default floor (≥1 substantive examination per mandatory scope unit or justified N/A). (b) Keep coverage floors strictly run-policy-defined (`VAL-01`).
   - **Recommendation (non-binding):** (a).

8. **`DN-08` (High, `CF08` — `Medium` dissent preserved):** *Do fresh context-isolated same-model sessions satisfy `"non-author"` (`IND-02 #2`) for AI-drafted specs (with disclosure), and are critics whose `ADJ-06` revision is adopted into `S2` barred from `IND-02` on `S2`'s revised units?*
   - **Alternatives:** (a) Confirm session/context/role separation with mandatory same-model disclosure; bar adopted-revision critics on the specific units they drafted. (b) Require distinct model families.
   - **Recommendation (non-binding):** (a).
   - **Dependencies:** `DN-01`, `DN-02`.

9. **`DN-09` (High, `CF09` — `Medium` dissent preserved):** *Specify the complete deterministic `(Severity × Evidential State × Resolution)` → `(Satisfied / Violated / Unresolved)` decision table for `VAL-05`, explicit `unresolved substantiated applicable` qualifiers on `High`/`Med`/`Low`, `Critical`+`Insufficient` acceptance under default policy, persistent `Unknown`, and `Low`+`Defer`.*
   - **Recommendation (non-binding):** Supply explicit table + qualifiers; keep `Critical`+`Insufficient` non-waivable under default policy (or `Unresolved` pending investigation).
   - **Dependencies:** `DN-03`, `DN-04`, `DN-05`, `DN-12a`.

10. **`DN-10` (Medium, `CF10` — `High` dissent preserved):** *Define the explicit storage/publication boundary separating public monorepo `evaluation/` (`POR-09`/`POR-13`) from withheld active `Held-Out Evaluation Corpora` and `Reference Assessments` (`EVA-02`/`EVA-I1`).*
    - **Recommendation (non-binding):** Restrict public `evaluation/` to methodology, runners, and public dev/pilot/archived corpora; mandate external/access-controlled storage for active held-out cases and reference answers.

11. **`DN-11` (Medium, `CF11` — `High` dissent preserved):** *Update `§0.2` so imperatives, `"Required property"` tables, and lowercase modals carry mandatory force unless qualified by `SHOULD`/`MAY`, **or** normalize all 96/114 requirement groups + 52 invariants to uppercase RFC-2119?*
    - **Recommendation (non-binding):** Option (a) (`§0.2` update, minimal churn, aligns with `D02`–`D13` prose).

12. **`DN-12a` (`CF12`, Med) & `DN-12b` (`CF25`, Med):** *Clarify `VAL-I5` `"override"` and adapted-policy `Critical` risk acceptance (`12a`); clarify `VAL-11` `P-v2` evidence reuse and unchanged-scope relaxation prohibition (`12b`).*
    - **Recommendation (non-binding):** Confirm Interpretation A for epistemic conditions + hard bar on external constraints beyond mandate (`12a`); prohibit ad hoc post-review relaxation for an unchanged intended use/scope (`12b`).

13. **`DN-13` (Medium, `CF14`):** *Assign canonical target representations in `POR-03` for the ~12 omitted portable artifacts now, or narrow `§13.1` row 1 to mark them deferred to schema design?*
    - **Recommendation (non-binding):** Assign concise high-level target representations (JSON for machine-interchanged checkpoints/manifests/coverage/formal/policies; Markdown + structured refs for packages) and cite `[D13]` in `§13.1`.

14. **`DN-14` (Medium, `CF19`):** *Define logical conceptual states for `Acceptance Status` (`MOD-04`/`MOD-05`) and applicability to `Assumption` and `Unknown`?*
    - **Recommendation (non-binding):** `proposed/candidate`, `accepted` (on `Assumption` = authorized reliance, not factual truth), `challenged`, `unresolved`, `rejected/superseded`, `unknown` (never an adopted proposition).

15. **`DN-15a` (`CF23`, Med):** *Confirm whether `Disclosure Boundary` (`IND-04`/`PRO-03`/`PRO-08`/`PRO-I2`) is tracked **per-critic** (allowing fresh isolated Round 2 critics to remediate coverage gaps) or **per-run**.*
    - **Recommendation (non-binding):** Per-critic exposure tracking with sealed Round 2 records.

16. **`DN-15b` (`CF33`, Low):** *Harmonize `D04`/`TAX-02` `"third-party"` vs `GLOSSARY.md` `"external"` in `Invalid external dependency`.*
    - **Recommendation (non-binding):** Update `TAX-02` `"third-party"` → `"external"` to match `GLOSSARY.md`.

17. **`DN-16` (`CF28` Part 2, Low — surfaced in A2):** *Amend `INT-04` (`D11 Q7`) to allow pre-adjudication Wayfinder referrals for intake/mid-review blockers (and align with `PRO-06` `"where feasible"`), or keep `INT-04` strict and route mid-review escalations via `PRO-08` `Decision Requests`?*
    - **Recommendation (non-binding):** Keep `INT-04` strict for Wayfinder referrals post-adjudication, while explicitly noting `PRO-08` `Decision Requests` handle Phase 1 intake and mid-review pauses (zero conflict with `D11 Q7`).

---

## 4. Dependency Graph (Execution / Decision Order)

```mermaid
flowchart LR
    DN08["DN-08 (non-author)"] --> DN01["DN-01 (AI author/Evaluator)"]
    DN08 --> DN02["DN-02 (S1→S2 + CF16)"]
    DN15a["DN-15a (per-critic disclosure)"] --> DN02
    DN15a --> DN06["DN-06 (isolation threshold)"]
    DN05["DN-05 (severity auth)"] --> DN09["DN-09 (VAL-05 matrix)"]
    DN03["DN-03 (Grounding gap)"] --> DN09
    DN04["DN-04 (dissent/conflict)"] --> DN09
    DN12a["DN-12a (VAL-I5 override)"] --> DN09
    DN01 --> DN04
    DN01 --> DN09
    DN07["DN-07 (VAL-07 floor)"] --> DN09
    DN12b["DN-12b (VAL-11 evolution)"] --> DN02
```
