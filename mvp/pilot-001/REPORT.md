# CounterSpec Comparative Pilot 001 — Comparative Report

**Date:** 2026-12-29  
**Pilot ID:** `CS-PILOT-001`  
**Binding Plan:** `mvp/pilot-001/PLAN.md` (commit `66dfe4bb3f88356112711707e52891e1cb57b1dd`)  
**Authorization:** `CS-PILOT-001-AUTH-001` (`mvp/pilot-001/AUTHORIZATION.md`, commit `7c386db270d19cfca039f45cdf8d2d2a139525a0`)  
**Frozen CounterSpec MVP:** `0d7c2771e3e2e493a0b79b0bd81c3b5628ff34d8`  
**Records Branch:** `pilot/comparative-001`  
**Real-World Task:** [grove/exmeso #3 — MergeSortedIterator does not provider stable ordering](https://github.com/grove/exmeso/issues/3)  
**Target Baseline Commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`  

> **Exploratory scope notice:** This is a single-task exploratory product pilot, not a benchmark, statistical proof of effectiveness, B2 validation, or release gate.

---

## 1. Executive Summary & Recommendation

**Bottom line:** Both **Arm A (Competent Ordinary Baseline)** and **Arm B (Frozen CounterSpec MVP v0.1)** delivered independently satisfactory, Java 6-compatible fixes to `grove/exmeso #3` that passed 100% of existing tests (`3/3`) and 100% of the sealed private reference acceptance tests (`6/6`), with **zero specification-related implementation rework** in either arm and **identical human clarification load** (3 concise questions in 1 round each).

In blind comparative evaluation by a fresh, non-author `Gemini Helium (Medium)` evaluator (before unblinding), **Arm B (`Candidate Y`) was judged modestly better** on two concrete technical grounds that trace directly to CounterSpec's pre-implementation critics and adjudication:

1. **Balanced multi-pass merge I/O (`ADJ-03`):** Both arms discovered that `ExternalMergeSort.partialSubMerge` broke chunk ordering when `sortedChunks.size() > maxOpenFiles`. Arm A applied the minimal 3-line fix (prepending `mergeSubList(headList)` before `tailList`), which is functionally correct but re-reads and re-writes the growing index-0 file on every pass ($O(C/F)$ passes / quadratic disk I/O for large $C$). CounterSpec's critics/adjudicator caught that $O(M^2)$ I/O trap *before implementation*, surfaced the tradeoff to the owner, and Arm B delivered a balanced contiguous-window merge ($O(\log_F C)$ passes) preserving strict chunk order.
2. **3-arg `MergeSortedIterator` comparator inheritance (`ADJ-05`):** Baseline `new PriorityQueue<I>(iters)` inherited the comparator of a `SortedSet` or `PriorityQueue` passed to the 3-arg constructor. Arm A delegated `this(iters, null, tcomparator, distinct)` (which throws `ClassCastException` for comparator-backed `TreeSet`/`PriorityQueue` inputs of non-`Comparable` iterators). CounterSpec's Consistency Critic (`C2-03` → `ADJ-05`) caught this subtle JDK compatibility edge case before implementation, and Arm B preserved it via `extractComparator(iters)` with a dedicated unit test.
3. **Precondition documentation (`ADJ-06`):** CounterSpec's Consistency Critic (`C2-04` → `ADJ-06`) caught the pre-existing `maxOpenFiles >= 2` termination precondition in `partialMerge` and documented it in Javadoc without expanding scope.

**Cost tradeoff:** Those concrete quality improvements came at **2.26× elapsed wall time** (`8m 33s` vs `3m 47s`) and **~3.5× aggregate agent-session time** (`~13m 10s` across 6 sessions vs `3m 47s` across 1 session; exact token/dollar spend is **unknown**). Arm A also produced a slightly smaller diff in `ExternalMergeSort.java` and included a single-chunk `mergeSort` unit test in its own suite (omitted from Arm B's own tests, though private `REF-06` passed for both).

### Recommendation: **Iterate and selectively simplify**

- **Do not stop:** CounterSpec demonstrated genuine, traceable value even against a strong ordinary baseline that already spotted the `partialSubMerge` ordering bug and asked the right high-level intent questions. Its specialized adversarial critics caught an $O(M^2)$ I/O regression (`ADJ-03`) and a subtle JDK `PriorityQueue(Collection)` backward-compatibility edge case (`ADJ-05`) before a single line of code was written, with 0 unsupported/rejected findings and 0 verification regressions.
- **Do not blindly standardize the full 6-session pipeline on small bug fixes:** For a bounded 2-file bug fix where a competent single agent already delivers a passing, spec-compliant fix in `< 4 minutes`, paying `~2.3×` wall time and `~3.5×` session compute for non-blocking edge-case/algorithmic improvements may not always be justified.
- **Next step for owner decision:** Consider (a) running a second exploratory pilot on a **larger or more ambiguous feature/specification task** where ordinary single-agent planning is more likely to suffer actual correctness failures or post-implementation rework, and/or (b) exploring a **lighter-weight tier** (e.g., fewer critics or skipping separate verification when edits are trivial) for small bug fixes. No deferred design questions (#35–#40) need to be reopened based on this run.

---

## 2. Phase 1 — Shared Build Preflight

Preflight was executed on an unchanged disposable checkout of `grove/exmeso` at `e9ff70161658acd6bf9b71844d95a8922159f333` (`/Users/grove/projects/cs-pilot-001/preflight`).

- **Environment:** Docker image `maven:3.9-eclipse-temurin-11` (`sha256:7bb84a451705605a47d24eb844d4d9ab03e33e131a507db76aafe25db3907f64`)
  - **JDK:** OpenJDK `11.0.32.1` (Temurin-11.0.32.1+1), compiling unchanged `pom.xml` `-source 1.6 -target 1.6`
  - **Maven:** Apache Maven `3.9.16` (`2bdd9fddda4b155ebf8000e807eb73fd829a51d5`)
- **Command:** `mvn -B -pl exmeso-core -am test`
- **Outcome:** `BUILD SUCCESS` — `ChunkSizeIteratorTest`: 3 run, 0 failures, 0 errors, 0 skipped.
- **Duration:** `~2m 20s` total shared setup (initial image pull + cold Maven build: `1m 28s`; cached repeat verification: `9.8s`), well within the 30-minute shared setup allowance. No project modernization or source edits were performed.

---

## 3. Phase 2 — Experimental Preparation & Isolation

- **Identical public starting brief:** [`mvp/pilot-001/PUBLIC_BRIEF.md`](PUBLIC_BRIEF.md)  
  - SHA-256: `c8f4a10eb771443ae55ae6b4f03aab5e0745ae71d4918c6eb90365221929e1cb`
- **Private owner intent & reference checks (sealed locally before dispatch, unpublished):**
  - `OWNER_INTENT.md` SHA-256: `7730823973b50d2e505552a118f75241eb28a89c0c0925b7da72521c94da9697`
  - `ReferenceStabilityTest.java` SHA-256: `9b01f33749a23f6fd56fa7234fc29e33d8fd3bb9a94f99f7f7887277d6165fd4`
  - Pre-dispatch baseline verification: all 6 private reference tests compiled cleanly under Java 6 target and **failed (`6/6` failures)** on unchanged baseline `e9ff7016`, confirming they directly exercise the reported defect across 3-arg `MergeSortedIterator` (`distinct=false` & `distinct=true`), 4-arg `MergeSortedIterator`, single-pass `mergeSortedChunks`, multi-pass `partialMerge`, and end-to-end `mergeSort`.
- **Workspace & session isolation:**
  - Separate local clones at `e9ff70161658acd6bf9b71844d95a8922159f333` with `origin` remote removed (`arm-a` on branch `pilot/arm-a`, `arm-b` on branch `pilot/arm-b`), and separate `.m2` caches (`.m2-arm-a`, `.m2-arm-b`).
  - Both arms were dispatched in parallel (`2026-12-29T10:41:20Z`) as fresh subagent sessions with strict path boundaries. Neither arm had access to the other's workspace, records, `PLAN.md`, `AUTHORIZATION.md`, `examples/envcheck/`, or private reference materials.
  - Clarification questions from each arm were answered separately and strictly against the pre-frozen `OWNER_INTENT.md`, with zero cross-arm disclosure.

---

## 4. Phase 3 — Execution Records, Models & Resource Actuals

Planned allowance per arm: up to 45 aggregate agent-session minutes / 45 elapsed minutes for specification work, plus 75 elapsed minutes for implementation, tests, and ordinary code self-review. **Zero overruns, zero High-effort calls, and zero extra review rounds occurred.**

### Model & Session Configuration Actuals

| Arm / Role | Model & Effort | Session / Subagent ID | Dispatched (UTC) | Returned (UTC) | Duration |
| --- | --- | --- | --- | --- | --- |
| **Arm A** — Main coding agent (no subagents) | `Gemini Neon (Medium)` | `c79b9f24-9b12-4d6a-8872-7370833900c9` | `10:41:26Z` | `10:45:13Z` | `3m 47s` (227s) |
| **Arm B** — Main coding agent | `Gemini Neon (Medium)` | `2472ebe2-3324-4125-976a-ec2f30462e25` | `10:41:26Z` | `10:49:59Z` | `8m 33s` (513s) |
| ↳ Arm B Critic 1 (Intent) | `Gemini Neon (Medium)` | `07acb8de-586e-4346-8a85-128fafea60a3` | `10:42:42Z` | `10:44:27Z` | `1m 45s` (105s) |
| ↳ Arm B Critic 2 (Consistency) | `Gemini Helium (Medium)` | `ff0e53e7-f7e1-43e8-9f46-9f2dbe0ac1fb` | `10:42:42Z` | `10:43:36Z` | `0m 54s` (54s) |
| ↳ Arm B Critic 3 (Implementability) | `Gemini Helium (Medium)` | `102e280d-6022-48f6-86a4-f3ee220d208d` | `10:42:42Z` | `10:43:23Z` | `0m 41s` (41s) |
| ↳ Arm B Independent Adjudicator | `Gemini Helium (Medium)` | `266ec212-3398-4583-892f-7b72b3ed4e74` | `10:45:01Z` | `10:45:31Z` | `0m 30s` (30s) |
| ↳ Arm B Independent Verifier (Pass 1) | `Gemini Neon (Medium)` | `3cdd4567-e74e-464e-a493-3236ae41a490` | `10:47:02Z` | `10:47:49Z` | `0m 47s` (47s) |
| **Phase 4** — Blind Evaluator (overhead) | `Gemini Helium (Medium)` | `83a0eafe-549d-4653-920c-ee3649aea797` | `10:51:20Z` | `10:51:54Z` | `0m 34s` (34s) |

### Phase Timing & Resource Comparison

| Metric | Arm A (Baseline) | Arm B (CounterSpec) |
| --- | --- | --- |
| **Spec phase elapsed (incl. owner wait)** | `2m 24s` (144s) | `6m 40s` (400s) |
| **Owner clarification wait time (logged)** | `~0m 25s` (1 round, 3 questions) | `~0m 37s` (1 round, 3 questions) |
| **Spec phase active wall time** | `~1m 59s` | `~6m 03s` |
| **Delegated subagent time (aggregate)** | `0s` (0 subagents) | `4m 37s` (277s across 5 subagents) |
| **Implementation + test + self-review elapsed** | `1m 23s` (83s) | `1m 53s` (113s) |
| **Total end-to-end elapsed wall time** | **`3m 47s` (227s)** | **`8m 33s` (513s)** (`2.26×`) |
| **Aggregate agent-session time (main + subagents)** | **`3m 47s` (227s, 1 session)** | **`~13m 10s` (790s, 6 sessions)** (`~3.5×`) |
| **Token usage & dollar cost** | **Unknown** (not exposed by CLI telemetry) | **Unknown** (not exposed by CLI telemetry) |
| **Budget overruns / rescue work** | None | None (0 follow-up passes needed) |

---

## 5. Phase 4 — Blind Comparative Evaluation & Unblinded Synthesis

### Blinding & Evaluation Protocol

- Both candidate commits were frozen before evaluation:
  - **Arm A:** `4e398caecd68be4a490ecd7707cac5aa44231d76` on `pilot/arm-a` (`/Users/grove/projects/cs-pilot-001/arm-a`)
  - **Arm B:** `d2dda6ebe421e08aede7e5fba5ec2e41574221d9` on `pilot/arm-b` (`/Users/grove/projects/cs-pilot-001/arm-b`)
- Random blinding map (coin flip): **`Candidate X` = Arm A**, **`Candidate Y` = Arm B**.
- Neutral working copies with `.git` removed and stripped raw diffs (`git diff e9ff7016..HEAD`, no commit messages or branch names) were evaluated alongside identical Docker Maven test logs running existing tests + candidate tests + private `ReferenceStabilityTest`.
- The fresh non-author `Gemini Helium (Medium)` evaluator recorded its complete assessment before unblinding.

### Primary & Secondary Outcomes (Joined Post-Unblinding)

| Dimension | Arm A (`Candidate X` — Baseline) | Arm B (`Candidate Y` — CounterSpec) |
| --- | --- | --- |
| **Private reference checks (`ReferenceStabilityTest`)** | **6 / 6 passed** (`BUILD SUCCESS`) | **6 / 6 passed** (`BUILD SUCCESS`) |
| **Existing tests (`ChunkSizeIteratorTest`)** | **3 / 3 passed** (unmodified) | **3 / 3 passed** (unmodified) |
| **Candidate-authored tests** | 10 / 10 passed (5 `MergeSortedIteratorTest`, 5 `ExternalMergeSortStabilityTest`) | 13 / 13 passed (6 `MergeSortedIteratorTest`, 7 `ExternalMergeSortStabilityTest`) |
| **Independently satisfactory behavior** | **Yes** | **Yes** |
| **Material defects / regressions** | **0 blocking correctness defects.** Two non-blocking gaps vs Arm B: (1) rolling prefix-prepend in `partialSubMerge` causes $O(C/F)$ quadratic re-writes when $C \gg F$; (2) 3-arg `MergeSortedIterator` drops `PriorityQueue(Collection)` comparator inheritance for comparator-backed `SortedSet`/`PriorityQueue` inputs. | **0 blocking correctness defects.** Preserves `SortedSet`/`PriorityQueue` comparator inheritance (`extractComparator`), uses balanced $O(\log_F C)$ contiguous-window partial merges, and documents `maxOpenFiles >= 2` precondition. Own test suite omitted single-chunk in-memory `mergeSort` (passed private `REF-06`). |
| **Public API & Java 6 compatibility** | Preserved (`javac target 1.6`, 4 files in `exmeso-core`, `+595/-21` lines) | Preserved (`javac target 1.6`, 4 files in `exmeso-core`, `+720/-35` lines) |
| **Material exclusions respected** | Yes (strictly `exmeso-core`, no `pom.xml`/module changes, no out-of-scope fixes) | Yes (strictly `exmeso-core`, no `pom.xml`/module changes, no out-of-scope fixes) |
| **Specification-related implementation rework** | **0** (first-pass compile & test green) | **0** (first-pass compile & test green) |
| **Pre-implementation specification findings** | Self-review caught `partialSubMerge` ordering bug, Java 6 constraints, and 3 owner intent questions (`arm-a/SPEC.md`). | 11 raw critic findings → **6 adjudicated items** (`ADJ-01`..`ADJ-06`): 3 `Needs human intent` (unanimous across 3 critics, deduplicated cleanly), 3 `Accept for repair` (`ADJ-04` Java 6 `PriorityQueue(0)` guard, `ADJ-05` comparator inheritance, `ADJ-06` `maxOpenFiles >= 2` precondition), **0 rejected/unsupported**, **6/6 verified** on Pass 1 with **0 repair regressions**. |
| **Human intervention / decision effort** | 1 round, 3 concise questions (~25s wait) | 1 round, 3 concise questions (~37s wait) |
| **Blind evaluator verdict** | Independently satisfactory; slightly smaller diff in `ExternalMergeSort.java` | **Independently satisfactory; modestly preferred** for balanced $O(\log_F C)$ partial merge and `PriorityQueue(Collection)` comparator inheritance |

---

## 6. Limitations & Threats to Validity

1. **Single small task:** `exmeso-core` consists of only 4 production Java files. A strong single coding agent (`Gemini Neon Medium`) can hold the entire module in context and perform a thorough self-review, reducing the likelihood of baseline correctness failure or rework compared with larger, multi-module, or less well-specified systems.
2. **Shared model family and harness:** All sessions (Arm A, Arm B main, critics, adjudicator, verifier, and blind evaluator) ran under the same CLI harness and Gemini model family (`Neon Medium` / `Helium Medium`). Model diversity within one vendor family does not constitute full independence.
3. **Unknown token and dollar cost:** Elapsed time and aggregate agent-session duration are imperfect proxies for computational cost; actual token counts and billing spend were not exposed by the harness and are reported honestly as unknown.
4. **Imperfect blinding:** While `.git` history, commit messages, and arm labels were stripped, the blind evaluator noted that Candidate Y's deeper edge-case handling (`extractComparator`, `maxOpenFiles >= 2` caveat, balanced merge) vs Candidate X's minimal diff could indirectly hint at workflow differences.
5. **Mediated owner answers:** Owner intent and material exclusions were captured once privately from the owner in Phase 2 and applied consistently by the coordinator when answering each arm's clarification questions; real-world synchronous/asynchronous human latency could differ.

---

## 7. Preserved Artifacts & Boundary Compliance

- **Arm A records:** [`mvp/pilot-001/arm-a/SPEC.md`](arm-a/SPEC.md)
- **Arm B records:**
  - [`mvp/pilot-001/arm-b/BRIEF.frozen.md`](arm-b/BRIEF.frozen.md) (`sha256: 29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`)
  - [`mvp/pilot-001/arm-b/BRIEF.md`](arm-b/BRIEF.md) (`sha256: 55603bf7c2c453de5ab5988c072961e5a13ef3e2f4f6a8c26e14cc038ae61e70`), [`BRIEF.diff`](arm-b/BRIEF.diff)
  - Sealed critics & manifest: [`arm-b/reviews/manifest.md`](arm-b/reviews/manifest.md), [`critic-1-intent.md`](arm-b/reviews/critic-1-intent.md), [`critic-2-consistency.md`](arm-b/reviews/critic-2-consistency.md), [`critic-3-implementability.md`](arm-b/reviews/critic-3-implementability.md)
  - Adjudication: [`mvp/pilot-001/arm-b/adjudication/ADJUDICATION.md`](arm-b/adjudication/ADJUDICATION.md)
  - Verification: [`mvp/pilot-001/arm-b/verification/VERIFICATION.md`](arm-b/verification/VERIFICATION.md)
- **Local Exmeso candidates preserved for owner review (unpushed, `origin` removed):**
  - Arm A: `/Users/grove/projects/cs-pilot-001/arm-a` — branch `pilot/arm-a`, commit `4e398caecd68be4a490ecd7707cac5aa44231d76`
  - Arm B: `/Users/grove/projects/cs-pilot-001/arm-b` — branch `pilot/arm-b`, commit `d2dda6ebe421e08aede7e5fba5ec2e41574221d9`
- **Boundary compliance verified:**
  - CounterSpec records written exclusively under `mvp/pilot-001/` on `pilot/comparative-001`; `PLAN.md`, `AUTHORIZATION.md`, and frozen MVP skills (`0d7c2771`) untouched.
  - Protected CounterSpec branches (`main`, `revision/run-001-b2`, `review/run-002-b2`, `mvp/experimental-v0.1`) unchanged.
  - Zero pushes, PRs, or issue writes to `grove/exmeso`. Private reference tests and owner intent file kept local and unpublished.
