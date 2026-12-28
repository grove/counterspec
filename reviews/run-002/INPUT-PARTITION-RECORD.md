# Input Partition and Redaction Record — `CS-REV-002` (RV0)

**Review Run:** `CS-REV-002` / `CS-REVAL-001`  
**Baseline:** `CS-REV-002-B2` (Specification Snapshot `CS-REV-001-B2`, commit `2471eaaac411f104656e21d07ca716e5791a719a`)  
**Updated UTC (post-QC01 intake fixes):** `2026-12-28T20:15:45Z`

## 1. Partition Architecture (Clean Initial Cohort vs. Restricted Verification Custody)

| Cohort / Role | Permitted Inputs | Prohibited Inputs |
| --- | --- | --- |
| Clean initial cohort (`C01`–`C05`) | Only the 5 allowlisted files under `reviews/run-002/clean/` (digests below) + bounded read-only public primary docs (<=10 lookups/critic; no `grove/counterspec`) | All `reviews/run-001/*`, full `SOURCE-MANIFEST.json`, `reviews/run-002/{PLAN,VALIDATION-POLICY,POLICY-TRANSITION-RECORD,AUTHORIZATION}.md`, Git history, peer outputs, B1 spec/glossary/diff, Wayfinder issues/comments |
| `QC01` (intake & reconciliation) | Both clean packet AND restricted coordinator/historical records required to verify packet fidelity, role eligibility, isolation controls, coverage and reconciliation | Not a clean critic; must not feed findings or alter mandates during RV0–RV3 |
| Verification cohort (`V01`–`V03`) | Released ONLY **after** RV2 collective seal and RV3 cross-examination: B1/B2 snapshots, `reviews/run-001/` originals/XE/adjudication/revision records, full `SOURCE-MANIFEST.json`, `PLAN.md`, `VP-001 v2`, `POLICY-TRANSITION-RECORD.md` | Must preserve individual provisional verification assessments before cross-challenge; never credited as independent fresh discovery |
| Coordinator | Full repository & pinned GitHub read-only drift verification | Not a clean critic or self-verifier; must not write unsealed originals to shared branch before RV2 seal |

## 2. Clean Packet File Manifest (`reviews/run-002/clean/`)

*Authoritative scope inventory binding:* `reviews/run-002/clean/SCOPE-INVENTORY.md` is the single authoritative `REVIEW-SCOPE-INVENTORY.md` (`reviews/run-002/REVIEW-SCOPE-INVENTORY.md` links to it rather than maintaining a competing copy).

| File | Bytes | Lines | SHA-256 | Source Binding |
| --- | ---: | ---: | --- | --- |
| `clean/AUTHORITATIVE-DECISIONS-EXCERPTS.md` | 356470 | 2149 | `9496bff650512471a07ab921c3dd3d118533facc3f810583fce3778f6cfd7cf8` | Traceably minimized from `reviews/run-001/revision/SOURCE-MANIFEST.json` (`D02`–`D31` + Map `#1`); redactions logged in §4 below |
| `clean/GLOSSARY.md` | 101999 | 1274 | `719f4caebca5ce85a5cb0395946cdf547a18f696d3080962a2f47f456216ae12` | Bit-exact from `2471eaaac411f104656e21d07ca716e5791a719a:GLOSSARY.md` (blob `7be43fd5d47db03ef58fad35fe16ecbc8ccc60da`) |
| `clean/OPERATIONAL-POLICY-AND-MANDATES.md` | 6688 | 50 | `8ae68762f191f7f96982e10478af5290f41baee1dcfe347d67c1c7383b177893` | Neutral operational excerpts from `VP-001 v2` and `PLAN.md` §2.1/§5 without historical finding counts or verification tasks |
| `clean/SCOPE-INVENTORY.md` | 22352 | 296 | `38397ee652b6ac6f03a9e84c54f426ebec0ec1abd6c773597a0f39448368273c` | Single authoritative `REVIEW-SCOPE-INVENTORY.md` (130 req + 70 inv = 200 units, 36 tables, structural sections) |
| `clean/SPECIFICATION.md` | 190344 | 972 | `9ac96ff86bb60bce591394cfdd5607efd658a136e63b5989899c2bf654d50557` | Bit-exact from `2471eaaac411f104656e21d07ca716e5791a719a:SPECIFICATION.md` (blob `eba0c957d7a0b4fc1aa5c96c0d0699c81c1810a8`) |

## 3. Broadened Leakage Scan & Unavoidable Exposure Disclosure

- **Broadened automated leakage scan on derived non-subject clean files** (`AUTHORITATIVE-DECISIONS-EXCERPTS.md`, `SCOPE-INVENTORY.md`, `OPERATIONAL-POLICY-AND-MANDATES.md`): **`0` hits** across `CF\d+`, bare `CF`, `DN-\d+`, `CS-REV-001` (non-B2), `CS-ADJ-001`, `C0x-Fxxx`, `Run 001`, `Adjudication 001`, `INV-01/02`, `VP-G\d+`, `A2`, `959fbdc9`, `REVISION-PACKAGE`, `CHANGE-REGISTER`, `CHANGE-IMPACT-ASSESSMENT`, `INVESTIGATIONS.md`, `ADJUDICATION-REGISTER`, `VP-001 v1`, `reviews/run-001`, and `114 requirement groups`.
- **Inter-decision normative scope qualifiers restored (post-QC01 fix):** `D14`–`D31` `**Decision scope relations:**` lines preserve `Clarifies / Confirms / Refines / Supersedes / Extends / Builds on` relations (including `D20`'s *"refines D04 (Grounding Gap only, no new defect class)"*). Residual `INV-02`, `959fbdc9`, `Run 001`, `VP-G04`, `114/52/166`, bare `CF`, `A2`, and `Part 1` hints were redacted.
- **Unavoidable design-level exposure (logged explicitly so no item is counted as blind rediscovery):**
  1. `SPECIFICATION.md` itself identifies `CS-REV-001-B2` as successor to `CS-REV-001-B1` (`0b403909...`) and cites `[D02]`–`[D31]`.
  2. `D14`–`D31` inherently encode owner clarifications issued after an earlier baseline; their normative Q&A text is retained in full.
  3. Specific unavoidable decision-text exposures retained for normative fidelity: `D16` Q4 (`ADJ-01` "its author" ambiguity reference), `D25` (lists the 5 earlier matrix omissions addressed by D25), and `D26` (references earlier `96/114` and `52` modality counts in prose).
  4. Therefore, `CS-REV-002` is a **fresh independent examination** of B2, NOT a claim of historical ignorance or blind rediscovery.
- **Technical filesystem boundary & verified detective control:** All subagents run inside `/Users/grove/projects/counterspec` with NO OS chroot/container allowlist blocking read-only access outside `reviews/run-002/clean/`. Prior to RV1 launch, Coordinator verified on QC01's completed session (`6d5c3d1e-b01a-460d-854e-06a5ce1a327f`) that `transcript_full.jsonl` **exists and is readable** (1,019,662 bytes, 52 events), logging exact `read_file` paths, `search_web` queries, and `send_message` recipients. Enforcement is therefore **detective (post-hoc transcript audit)** rather than OS-level preventive sandboxing; this limitation is disclosed explicitly under `IND-10`.
## 4. Redaction Audit Log for `clean/AUTHORITATIVE-DECISIONS-EXCERPTS.md` (104 entries)

| Source | Source-body line | Action |
| --- | --- | --- |
| Map #1 | L33 | Renamed heading & marked administrative follow-up paragraph |
| Map #1 | L35 | Omitted historical review/adjudication prose line |
| Map #1 | L37 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L38 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L39 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L40 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L41 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L42 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L43 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L44 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L45 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L46 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L47 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L48 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L49 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L50 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L51 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L52 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L53 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L54 | Stripped historical DN label from Map #1 ticket bullet |
| Map #1 | L66 | Replaced Execution boundary line containing historical refs |
| Map #1 | L96 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L98 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L100 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L102 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L104 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L106 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L108 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L110 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L112 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L114 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L116 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L118 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L120 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L122 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L124 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L126 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L128 | Redacted historical CF/DN/run refs from summary bullet |
| Map #1 | L130 | Redacted historical CF/DN/run refs from summary bullet |
| D14 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D14 | L36 | Surgically redacted inline historical provenance tokens preserving normative text |
| D14 | L43 | Minimized **Status:**/**Boundary:** historical provenance note |
| D15 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D15 | L43 | Surgically redacted inline historical provenance tokens preserving normative text |
| D15 | L46 | Minimized **Status:**/**Boundary:** historical provenance note |
| D16 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D16 | L44 | Surgically redacted inline historical provenance tokens preserving normative text |
| D16 | L51 | Minimized **Status:**/**Boundary:** historical provenance note |
| D17 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D17 | L14 | Surgically redacted inline historical provenance tokens preserving normative text |
| D17 | L50 | Surgically redacted inline historical provenance tokens preserving normative text |
| D17 | L52 | Surgically redacted inline historical provenance tokens preserving normative text |
| D17 | L55 | Minimized **Status:**/**Boundary:** historical provenance note |
| D18 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D18 | L39 | Surgically redacted inline historical provenance tokens preserving normative text |
| D18 | L42 | Minimized **Status:**/**Boundary:** historical provenance note |
| D19 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D19 | L32 | Surgically redacted inline historical provenance tokens preserving normative text |
| D19 | L38 | Minimized **Status:**/**Boundary:** historical provenance note |
| D20 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D20 | L40 | Surgically redacted inline historical provenance tokens preserving normative text |
| D20 | L50 | Minimized **Status:**/**Boundary:** historical provenance note |
| D21 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D21 | L14 | Surgically redacted inline historical provenance tokens preserving normative text |
| D21 | L32 | Surgically redacted inline historical provenance tokens preserving normative text |
| D21 | L36 | Surgically redacted inline historical provenance tokens preserving normative text |
| D21 | L41 | Surgically redacted inline historical provenance tokens preserving normative text |
| D21 | L51 | Minimized **Status:**/**Boundary:** historical provenance note |
| D22 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D22 | L40 | Surgically redacted inline historical provenance tokens preserving normative text |
| D22 | L44 | Surgically redacted inline historical provenance tokens preserving normative text |
| D22 | L50 | Minimized **Status:**/**Boundary:** historical provenance note |
| D23 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D23 | L18 | Surgically redacted inline historical provenance tokens preserving normative text |
| D23 | L40 | Surgically redacted inline historical provenance tokens preserving normative text |
| D23 | L44 | Surgically redacted inline historical provenance tokens preserving normative text |
| D23 | L49 | Minimized **Status:**/**Boundary:** historical provenance note |
| D24 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D24 | L40 | Surgically redacted inline historical provenance tokens preserving normative text |
| D24 | L44 | Surgically redacted inline historical provenance tokens preserving normative text |
| D24 | L49 | Minimized **Status:**/**Boundary:** historical provenance note |
| D25 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D25 | L28 | Surgically redacted inline historical provenance tokens preserving normative text |
| D25 | L32 | Surgically redacted inline historical provenance tokens preserving normative text |
| D25 | L67 | Surgically redacted inline historical provenance tokens preserving normative text |
| D25 | L72 | Minimized **Status:**/**Boundary:** historical provenance note |
| D26 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D26 | L27 | Surgically redacted inline historical provenance tokens preserving normative text |
| D26 | L46 | Surgically redacted inline historical provenance tokens preserving normative text |
| D26 | L52 | Minimized **Status:**/**Boundary:** historical provenance note |
| D27 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D27 | L50 | Minimized **Status:**/**Boundary:** historical provenance note |
| D28 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D28 | L52 | Surgically redacted inline historical provenance tokens preserving normative text |
| D28 | L59 | Surgically redacted inline historical provenance tokens preserving normative text |
| D28 | L65 | Minimized **Status:**/**Boundary:** historical provenance note |
| D29 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D29 | L36 | Minimized **Status:**/**Boundary:** historical provenance note |
| D30 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D30 | L36 | Minimized **Status:**/**Boundary:** historical provenance note |
| D31 | L7 | Replaced **Traceability:** line containing historical CF/DN/adjudication links |
| D31 | L25 | Surgically redacted inline historical provenance tokens preserving normative text |
| D31 | L34 | Surgically redacted inline historical provenance tokens preserving normative text |
| D31 | L36 | Minimized **Status:**/**Boundary:** historical provenance note |

> **Post-QC01 RV0 Addendum (applied prior to commit `552b161ee17a329c9c42ae33fc5442ab42476e01`):** After QC01's intake assessment (`QC01-INTAKE-ASSESSMENT.md`), `D14`–`D31` `L7` entries above were updated to retain normative `**Decision scope relations:**` (including `D20`'s *"refines D04 (Grounding Gap only, no new defect class)"*) while stripping historical CF/DN/adjudication prefixes, and the additional residual tokens flagged by QC01 (`INV-02`, `959fbdc9`, `Run 001 / Adjudication 001`, bare `CF`, `VP-G04`, `114/52/166`, `A2`, `Part 1` hint) were scrubbed to `0 hits` on the broadened leakage scan in §3.
