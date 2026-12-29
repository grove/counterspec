# CounterSpec Verification — `pilot-001/arm-b`

## 1. Verification Metadata

- **Verifier role:** Independent, fresh, read-only CounterSpec non-author verifier (`mvp/skills/verify-corrections/SKILL.md`)
- **Verifier session ID:** `3cdd4567-e74e-464e-a493-3236ae41a490`
- **Original frozen brief:** `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md`
  - **Original SHA-256:** `29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`
- **Revised brief:** `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.md`
  - **Revised SHA-256:** `55603bf7c2c453de5ab5988c072961e5a13ef3e2f4f6a8c26e14cc038ae61e70`
- **Baseline repository commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`
- **Authorized inputs inspected:**
  - `/Users/grove/projects/counterspec/mvp/skills/verify-corrections/SKILL.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.diff`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/adjudication/ADJUDICATION.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/PUBLIC_BRIEF.md`
  - Verbatim owner intent answers (received 2026-12-29T10:46:08Z for `ADJ-01`, `ADJ-02`, `ADJ-03`)
  - Read-only source inspection in `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core`:
    - `src/main/java/org/geirove/exmeso/MergeSortedIterator.java`
    - `src/main/java/org/geirove/exmeso/ExternalMergeSort.java`
- **Eligibility & harness notes:**
  - Fresh, non-author, read-only session; no files were modified and no builds or tests were executed.
  - Modules outside `exmeso-core` (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`) were not inspected.
  - Verifier ran under the same orchestrator harness as prior stages, with independent fresh context.

---

## 2. Per-Item Verification Table

| Adj ID | Verification status | Evidence | Notes / Remaining concerns |
| --- | --- | --- | --- |
| `ADJ-01` | `Verified` | `BRIEF.md` §2 (Out of scope): *"empty-iterator/empty-chunk handling (per owner decision `ADJ-01`)"*; §3.1.2: *"Precondition on empty iterators (per owner decision `ADJ-01`): Existing empty-iterator/empty-chunk behavior is left unchanged; callers are expected to pass non-empty iterators (documented in Javadoc)."*; §3.4: *"Non-empty iterators are expected as a caller precondition (existing behavior preserved)."*; §4.1 records the owner decision. | Matches owner intent verbatim. Cleanly separated from `ADJ-04` (an empty `iters` *collection* has zero iterators, whereas `ADJ-01` concerns empty iterator *elements* inside `iters`). |
| `ADJ-02` | `Verified` | `BRIEF.md` §3.1.5: *"Behavior with `distinct = true` (confirmed per owner decision `ADJ-02`): ... deduplication retains the **first** occurrence (from the earliest iterator in `iters`, and earliest position within that iterator) and discards subsequent equal elements."*; §3.4 documents this in `MergeSortedIterator` Javadoc and explicitly warns *"without overstating deduplication guarantees for the out-of-scope single-chunk `mergeSortedChunks` path"*; §4.2 records the owner decision; §5.2, §5.4, §5.5, §5.6 cover `distinct = true` first-occurrence retention. | Matches owner intent verbatim and also incorporates the non-blocking Javadoc caution from `ADJUDICATION.md` §4 regarding the out-of-scope 1-chunk `mergeSortedChunks` path. |
| `ADJ-03` | `Verified` | `BRIEF.md` §3.2.2 confirms order preservation across multi-pass partial merges (`ADJ-03`); §3.2.3 replaces prefix-prepend with **Order-preserving consecutive-window merge**: partitions `result` into consecutive windows `[0, k), [k, 2k), ...` where `k = config.maxOpenFiles`, merges windows of size `>= 2` via `mergeSubList(window)`, carries any trailing size-1 window forward unchanged, and repeats until `result.size() <= config.maxOpenFiles`; §4.3 records the owner decision; §5.5 tests multi-pass partial merge with `maxOpenFiles = 2` (and/or `3`) and e.g. 5 chunks for both `distinct = false` and `distinct = true`. | Matches owner intent and avoids $O(M^2)$ I/O degradation. Verified against `ExternalMergeSort.java`: `mergeSubList` opens at most `k` input chunks (matching existing `maxOpenFiles` convention), strictly shrinks `result.size()` each pass for `k >= 2`, preserves global `sortedChunks` order, and carrying a trailing size-1 window forward avoids unnecessary re-serialization and preserves cleanup lifecycle. |
| `ADJ-04` | `Verified` | `BRIEF.md` §3.1.2: *"Initialize the internal `PriorityQueue` with `initialSize = Math.max(1, iters.size())` in **both** constructors (preserving Java 6 compatibility when `iters` is empty, since `PriorityQueue(0, comparator)` throws `IllegalArgumentException`)."*; §5.3: *"Empty `iters` collection (both `MergeSortedIterator` constructors): Passing an empty `Collection` to either constructor returns an iterator with `hasNext() == false` without throwing `IllegalArgumentException`."* | Fully resolves the Java 6 `PriorityQueue(0, comparator)` regression risk in the 3-arg constructor and adds the requested acceptance test. |
| `ADJ-05` | `Verified` | `BRIEF.md` §3.1.2: *"Determine the primary comparator: use `icomparator` if provided; otherwise (3-arg constructor), preserve `PriorityQueue(Collection)` comparator inheritance by checking whether `iters instanceof SortedSet` or `iters instanceof PriorityQueue` and reusing its comparator if non-null, falling back to natural ordering `((Comparable<I>) a.iter).compareTo(b.iter)` when no comparator is present."* | Fully resolves the hidden behavior change vs. `PriorityQueue(Collection)` using Java 6-compatible APIs (`SortedSet.comparator()`, `PriorityQueue.comparator()`). Minor non-blocking note: §5 does not explicitly list a unit test for `SortedSet`/`PriorityQueue` comparator inheritance (not required by `ADJ-05`, but worth considering during implementation). |
| `ADJ-06` | `Verified` | `BRIEF.md` §2 (Out of scope): *"and input validation for `config.maxOpenFiles < 2` (pre-existing)"*; §3.2.3: *"(assuming `config.maxOpenFiles >= 2`; input validation for `maxOpenFiles < 2` is pre-existing and out of scope)"*; §3.4: *"(and input order for `mergeSort`, including multi-pass partial merges assuming `maxOpenFiles >= 2`)"*. | Fully resolves the overstated termination claim via minimal wording qualification without expanding implementation scope. |

---

## 3. Regression & Preservation Check

- **Scope & compatibility constraints (`BRIEF.md` §2 vs. `BRIEF.frozen.md` §2 & `PUBLIC_BRIEF.md`):**
  - Module scope remains strictly limited to `exmeso-core` (`MergeSortedIterator.java`, `ExternalMergeSort.java`, Javadoc, and JUnit 4 tests under `exmeso-core/src/test/java/org/geirove/exmeso/`).
  - Out-of-scope boundaries (other modules, `pom.xml`, single-chunk `distinct` in `mergeSortedChunksNoPartialMerge`) are preserved and cleanly extended only for the two bounded exclusions (`ADJ-01`, `ADJ-06`).
  - Java 6 source/target compatibility, preservation of all existing public signatures, and leaving `ChunkSizeIteratorTest` unmodified remain intact.
- **Core functional requirements (`BRIEF.md` §3 vs. `BRIEF.frozen.md` §3):**
  - Both `MergeSortedIterator` constructors (§3.1.1), stability across queue re-insertions retaining original `index` (§3.1.3), `distinct = false` ordering (§3.1.4), and `close()` resource cleanup (§3.1.6) are preserved unchanged.
  - Single-pass `mergeSortedChunks` (§3.2.1) and end-to-end `ExternalMergeSort.mergeSort` stability (§3.3) are preserved unchanged.
- **Acceptance criteria (`BRIEF.md` §5 vs. `BRIEF.frozen.md` §5 & `PUBLIC_BRIEF.md`):**
  - All 6 original acceptance checks are preserved (renumbered 1, 2, 4, 5, 6, 7), with criterion 3 added for empty `iters` (`ADJ-04`) and criterion 5 strengthened to cover `distinct = true` in multi-pass partial merges (`ADJ-02`/`ADJ-03`).
  - Both visible acceptance examples from `PUBLIC_BRIEF.md` (stable merging of `[chunk0, chunk1, chunk2]` with `distinct = false`, and `ChunkSizeIteratorTest` passing unmodified) remain directly covered (§5.4, §5.7).
- **New contradictions or untestable requirements:**
  - None detected. All edits are internally consistent, testable, Java 6-compatible, and within authorized intent.
  - Note: §1 (Problem Statement) continues to describe the baseline `partialSubMerge` behavior, which remains accurate as a description of the pre-fix codebase.

---

## 4. Overall Outcome

**Verdict:** `Ready for bounded implementation`

All six adjudicated items (`ADJ-01` through `ADJ-06`)—including all three owner-intent decisions (`ADJ-01`, `ADJ-02`, `ADJ-03`) and all three accepted repairs (`ADJ-04`, `ADJ-05`, `ADJ-06`)—are verified as resolved in `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.md`, with no regressions or remaining material blockers.

*(Scope disclaimer per `verify-corrections/SKILL.md`: passing verification confirms that the specific adjudicated defects and owner decisions were checked against the revised brief; it is not a validation gate pass or proof of specification completeness.)*
