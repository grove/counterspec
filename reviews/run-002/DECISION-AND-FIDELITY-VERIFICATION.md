# CounterSpec `CS-REVAL-001` — Decision, Fidelity, Change Register, Investigations & Glossary Verification

**Target Snapshot:** `CS-REV-001-B2` (`2471eaaac411f104656e21d07ca716e5791a719a`)  
**Sources Verified:** [V01-provisional.md](verification/V01-provisional.md), [V02-provisional.md](verification/V02-provisional.md), [V03-provisional.md](verification/V03-provisional.md), [V01-xc01.md](verification/V01-xc01.md), [V02-xc01.md](verification/V02-xc01.md), [V03-xc01.md](verification/V03-xc01.md)  
**Validation Gate Status:** **Not evaluated.**

---

## 1. All `30/30` Authoritative Design Decisions (`D02`–`D31`) — Follow-Up `18/18` Detailed Check

### 1.1 Prior Design Decisions (`D02`–`D13`, `12/12` preserved with explicit supersession/confirmation)
All 12 resolution comment bodies (`#2`–`#13`) were verified zero-drift at RV0 intake (`BASELINE-MANIFEST.json`) and checked semantically by `CS-REV-002` (`C05-original.md` §5) and `CS-REVAL-001`:
- `D30` expressly supersedes **only** `D04`'s third-party-only wording for `Invalid External Dependency`; `D31` expressly confirms `D11 Q7`.
- **Open defects touching `D02`–`D13`:** `D03 Q7` (`EPI-03` untracked `should…where applicable → MUST…where possible`), `D04` (`§0.2`/`App. A` silent on `D20`'s narrowing of `Grounding gap`), `D12 Q2` (`POR-02` `"one level deep"` advisory vs mandatory), `D13 Q19 #5` (`FRM-06`/`FRM-I5` sole `[D13]` attribution despite `Witness Applicability Assessment` absence from `D13`).

### 1.2 Follow-Up Decisions (`D14`–`D31`, `18/18` Verified)

| Decision | Verdict | Primary Verifier | Key B2 Gaps / Divergences |
| --- | --- | --- | --- |
| `D14` (`#14`, `CR-01`) | **`partial`** | `V01` | `IND-09` L235 drops `"and relevant session continuity"` vs `IND-03`; `GLOSSARY.md` omits `Participant` (`C02-F006` High). |
| `D15` (`#15`, `CR-02`) | **`partial`** | `V01`/`V02` | `paused` omitted from 5-state barrier lists + `PRO-10(a)` intra-cohort phase split (`C02-F005`/`C03-F001`); `"accounted for"` collides with `PRO-09`/`PRO-I6` (`C01-F003`/`C03-F002`/`C05-F002`); narrow checkpoint custody parenthetical (`C04-F006`). |
| `D16` (`#16`, `CR-03`) | **`partial`** | `V01` | `ADJ-01` L383 drops `D16 Q4` `"Prefer"` (`C01-F004`); `ADJ-04` L398 `Consolidate` omits `Agent`/`ADJ-11`/`dissent` (`C05-F007`). |
| `D17` (`#17`, `CR-04`) | **`faithful`** | `V01` | `IND-10` core profiles match `D17 Q1–Q12` (cross-unit `PRO-09`/`POR-08`/`POR-07` gap tracked under `CF06`/`D15`). |
| `D18` (`#18`, `CR-05`) | **`faithful`** | `V01`/`V02` | `VAL-01`/`05`/`10`/`11`/`16` faithful (minor: `PRO-09` lacks cancelled/superseded exit state for `VAL-16` transitions). |
| `D19` (`#19`, `CR-06`) | **`faithful`** *(2 seam flaws)* | `V01`/`V02` | Core `ADJ-14`/`VAL-10` faithful; seams: `POR-03` omits `Editorial Immateriality Assessment` (`C03-F010`); `VAL-14` Ord.3/4 breaks `D19 Q7` `addressed awaiting revalidation` determinism (`C02-F001`). |
| `D20` (`#20`, `CR-07`) | **`partial`** | `V01` | `TAX-02` L162, `VAL-02/06`, `VAL-I9` faithful; **`§0.2` L22 & `App. A` L903/L910 omit `D20`'s narrowing of `D04` `Grounding gap`** (`C04-F003`/`C05-F004`). |
| `D21` (`#21`, `CR-08`) | **`partial`** | `V01` | `ADJ-12` core faithful; `Unknown → Low/Medium` confirmation unspecified (`C03-F007`); `VAL-05` leaves default `High → Med` threshold indeterminate (`C01-F001`). |
| `D22` (`#22`, `CR-09`) | **`faithful`** | `V01` | `ADJ-13`, `VAL-03`, `VAL-09` faithful (minor: orphaned `GLOSSARY.md` `Dissent Record`, `ADJ-04` `Consolidate` omits `dissent`, `FND-07` omits `Dispute Outcome = Unresolved`). |
| `D23` (`#23`, `CR-10`) | **`faithful`** | `V01` | `VAL-04`/`15`, `VAL-I5` exact `D23 Q12` wording (minor: `VAL-04`/`15` retain `"unresolved"`, `§0.2` silent on `"reformulates"`). |
| `D24` (`#24`, `CR-11`) | **`partial`** | `V01` | `VAL-13` L574 omits Phase-3 custody/versioning for live inventory additions (`C03-F014`); `VAL-07` L561 omits Phase-5 XE (`C03-F006`). |
| **`D25`** (`#25`, `CR-12`) | **`divergent`** | `V01` | **2 direct literal regressions** (`VAL-14` Ord.4 `"unverified correction"`, Ord.3 `Low` parenthetical) + `Unknown` non-monotonicity + circular `VAL-05` `High/Med/Low` eligibility! |
| `D26` (`#26`, `CR-13`) | **`partial`** | `V01` | `§0.2` L25/L27/L31 ambiguities + **untracked `EPI-03` shift** + `CHANGE-REGISTER.md` §5 omissions. |
| `D27` (`#27`, `CR-14`) | **`partial`** | `V01` | `EVA-13` lacks human authority role for retirement/publication & Table 21 omits active-case raw run outputs/logs/scores (`C03-F008`); `POR-03` omits `Reference Assessment`. |
| `D28` (`#28`, `CR-15`) | **`partial`** | `V02` | `POR-03` misses `Defect Taxonomy`, `Protocols`, `Reference Assessment`/`Benchmark Cases`, `D31` records, `Dissent Record`, `Editorial Immateriality Assessment`; Row 13 omits original human response ref (`C03-F010`/`C04-F004`). |
| `D29` (`#29`, `CR-16`) | **`partial`** | `V02` | `Acceptance Applicability` unmodeled in `MOD-05`/`MOD-07` (`C01-F002`); `GLOSSARY.md` L41 & L820–821 omit `"withdrawal without replacement"` (`C01-F007`). |
| `D30` (`#30`, `CR-17`) | **`partial`** | `V03` | Core `TAX-02`/`05`/`06`/`TAX-I1`–`I4` faithful; missing taxonomy version ID (`C03-F012`), missing `POR-03`/`01`/`09` home (`C04-F004`), `§0.2`/`App. A` `D04`/`D20` & phantom `[D30]`. |
| `D31` (`#31`, `CR-18`) | **`partial`** | `V03` | `INT-04` omits `authority` & `INT-05` (`C05-F005`); `paused` barrier & intra-cohort split (`C02-F005`/`C03-F001`); narrow checkpoint parenthetical (`C04-F006`); orphaned `Decision Escalation Record` (`C03-F010`/`C04-F004`). |

*Summary (`D14`–`D31`):* **`5` `faithful`** (`D17`, `D18`, `D19`, `D22`, `D23`), **`12` `partial`**, **`1` `divergent`** (`D25`).

---

## 2. `CR-01`–`CR-42` Reconciliation & `21/21` Fidelity Proposals (`CR-19`–`CR-39`)

- **Resolution of `PLAN.md` §4 `CR-01–CR-41` vs `CHANGE-REGISTER.md` `CR-01–CR-42`:** Verified by `V03-XC01` directly against `PLAN.md` §4 and pinned `CHANGE-REGISTER.md` (`blob 38975f83...`): **`CHANGE-REGISTER.md` contains `42` records** — `18` (`D14`–`D31`, `CR-01`–`CR-18`) + `21` (`REVISION-PROPOSALS.md` §1, `CR-19`–`CR-39`) + `2` (`INV-01`/`INV-02`, `CR-40`–`CR-41`) + **`1` (`CR-42`: B2 header, `§0.3`, `Appendix A`, `§13`, glossary sync)**. `PLAN.md` §4's `"CR-01–CR-41"` is an **exact off-by-one reference typo** overlooking `CR-42` (`18+21+2 = 41`). Zero CR records are missing or unmapped.
- **Additional minor historical-record discrepancies noted (immutable artifacts untouched):**
  1. `REVISION-PROPOSALS.md` §1 footer states `"19"` standalone CFs while listing `20` standalone CFs + `CF01[sub-3]` = `21` table rows (`V03-XC01`).
  2. `CHANGE-REGISTER.md` `CR-42` item 5 states `"ONLY the 4 targeted glossary updates"` while enumerating `5`–`6` updated concepts + `1` added (`CHANGE-IMPACT-ASSESSMENT.md` states `"+1 new, 5 updated vs D31"`).
  3. `ADJUDICATION-REGISTER.md` `CF29` Summary Table L56 records A2 `uphold` / `Low (dissent preserved: Med)`, while body text L314–317 retains stale A1 text (`V03`, verified `V02-XC01`).
- **`21/21` Fidelity Proposals (`CR-19`–`CR-39`):** Detailed row-by-row verification in [V03-provisional.md](verification/V03-provisional.md) §3.2:
  - **Cleanly applied (`10/21`):** `CR-20`, `CR-25` *(minor glossary parenthetical)*, `CR-27` *(raw SHA timestamps un-reverified)*, `CR-30` *(P1 link)*, `CR-31`, `CR-32`, `CR-33`, `CR-35`, `CR-36`, `CR-37`, `CR-38`, `CR-39` — note: **12** rows cleanly applied (`12` of `21`: `CR-20`, `25`, `27`, `30`, `31`, `32`, `33`, `35`, `36`, `37`, `38`, `39`), **`9` partial/regressed** (`CR-19`, `21`, `22`, `23`, `24`, `26`, `28`, `29`, `34`).

---

## 3. Independent Verification of Both Investigations (`INV-01` & `INV-02`)

| Investigation | Primary Verification (`V02`, `9/10` web lookups) | Verdict & Key Findings |
| --- | --- | --- |
| **`INV-01`** (`CF24`, Agent Skills & Wayfinder pinning) | Verified Agent Skills `docs/specification.mdx` (`SKILL.md`, `references/`, `"Keep file references one level deep from SKILL.md"`), `skills-ref validate`, and Wayfinder `Fog of War`/`Not yet specified` concepts. | **Factual doc quotes: Corroborated** (with **`SHOULD` advisory hop-depth** qualifier vs `POR-02`). **Raw commit SHAs (`217be548...`, `61703f8f...`), blob SHAs & digests: `Unestablished`** via `search_web` summaries (author-reported only). **`INV-01` §2.5 design conclusion (`"no blocking Decision Request"` + `§13.1` `"documented co-installation"`): `REFUTED`** — directly contradicts `POR-02`/`POR-10` self-containment (`C04-F001`) AND bypassed `ADJUDICATION-REGISTER.md` L290's explicit `Seek decision` contingency (`V02`, verified `V01-XC01`/`V03-XC01`). |
| **`INV-02`** (`CF06` #7, Codex & Claude Code subagent docs) | Verified `developers.openai.com` → `learn.chatgpt.com` redirects, Codex sandbox/approval inheritance over TOML, Claude Code fresh context / `fork` / `Sibling roster` / `CLAUDE.md` / `omitClaudeMd: true` / `git status` / `isolation: worktree`. | **Substantively Corroborated** (with **nuance**: Claude Code documents configurable `blockReadsOutsideWorkingDirectories` alongside shared `.claude/skills`/`.claude/agents` read-through, softening `INVESTIGATIONS.md`'s blanket `"does not block read access"`). Version numbers (`v2.1.271`/`v2.1.349`), HTTP headers & byte hashes: **`Unestablished`** via `search_web` (dated `2026-12-28`, non-certification disclaimer honored). **Missed downstream implication:** `POR-07` L749 still omits Phase-3 peer outputs/checkpoints (`C04-F006`). |

---

## 4. `CF26` Authorization Resolution (`AUTH-001` & `REVISION-PROPOSALS.md`)

Independently resolved by `V03-XC01` (closing `V02`'s disclosed `Unestablished` question):
- **`CS-REV-001-B2-AUTH-001` DID authorize executing `REVISION-PROPOSALS.md` §1's `CF26` row** (`Witness Applicability Assessment` in `FRM-06`/`FRM-07`/`FRM-I5`).
- **Three defects STILL remain open:**
  1. `REVISION-PROPOSALS.md` §1 misclassified `CF26` as `"Grounded in Existing D02–D13"` (`D13 Q19 #5` covers `Model Counterexamples` only; expanding a named invariant requires explicit authority under `D26 Q4`).
  2. `SPECIFICATION.md` `FRM-06`/`07`/`12`/`I5` attribute this mandatory expansion **solely to `[D13]`**, omitting `AUTH-001`/`CF26` (`C01-F008`/`C04-F002`/`C05-F003`).
  3. `FRM-I5` L870 drops `satisfiability` and narrows `FRM-06`/`GLOSSARY.md` (`"particularly under an overapproximation"`) to `"(under overapproximations)"` (`C02-F008`), and `GLOSSARY.md` `Formalization Invariant` L1273 lags (`C01-F007`).

---

## 5. Independent Editorial Equivalence & `D26` Modality Migration Audit

- **`CR-38` (`MOD-03`):** **Editorial equivalence VERIFIED** (two-sentence split, zero force/qualifier shift).
- **`CR-34` (`§0`, `§0.1`, `§0.3`, `MOD-06`, `App. A`):** **Editorial equivalence REJECTED** (phantom `[D30]`, `D26→MOD-04`, and materially false `§0.2`/`App. A` `D04` statement omitting `D20` narrowing).
- **`CHANGE-REGISTER.md` §5 (`"95/96 unmarked retained"` & `"0 unresolved modality"`):** **REFUTED** by concrete B2 counterexamples: **`EPI-03`** (`should…where applicable` → `MUST…where possible`, untracked!), **`ADJ-01`** (`Prefer` → declarative `"is distinct"`), **`PRO-09`** (`"accounted for"` → `Completed`), **`VAL-14`** (Ord.3/4 & `Low` parenthetical regressions vs `D25`), **`FRM-I5`** (unattributed invariant expansion + narrowing), **`POR-02`** (`"one level deep"` unmarked modality), and **`§0.2` L25/L27/L31** internal ambiguities.

---

## 6. `GLOSSARY.md` Growth (`+160` Net) & Synchronization Audit

- **Net Growth (non-overclaim boundary):** B1 `244` concepts *(historical record; not directly diffed)* → B2 `404` concepts (`1,274` lines, read verbatim) = **`+160` net growth**. **Do NOT equate `+160` net growth with all modified/added/removed definitions** (exact partition `Unestablished` without B1→B2 glossary diff).
- **Verified B2 `GLOSSARY.md` vs `SPECIFICATION.md` Divergences:**
  1. `Acceptance Status` (`Superseded`, L41) & `Superseding Decision` (L820–821) omit `"withdrawal without replacement"` (`C01-F007`).
  2. `Validation Result` (L988–989) omits `|A| >= 1` non-vacuity (`C01-F007`/`C02-F004`).
  3. `Formalization Invariant` (L1273) omits existential witness applicability (`C01-F007`).
  4. `Review Completion` (L664–665) & `Stopping Reason` (L752–753) mirror `PRO-09`'s `"planned examination accounted for"` collision (`C01-F003`/`C03-F002`/`C05-F002`).
  5. `Collective Sealing Barrier` (L706–707) omits `paused` (`C02-F005`/`C03-F001`).
  6. `Decision Escalation Record` (L763–764) & `Dissent Record` (L494–495) are orphaned (0 occurrences in `SPECIFICATION.md` or `POR-03`; `C03-F010`/`C04-F004`).
  7. Missing canonical terms **`Participant`** (`C02-F006`) and **`Material Risk`** (`C01-F006`).
  8. Reverse lag: `Referral Eligibility` (L1106–1107) matches `D31 Q4` (`authority` included) while `SPECIFICATION.md` `INT-04` L631 omits it (`C05-F005`).
  9. Minor: `Conformance Assessment` (L891) omits `"model, dependency"` in `"including"` list; `Unresolved Claim Rate` (L881–882) lacks distinctness note vs gate `Unresolved`/`unaddressed` (`V01-XC01`).
