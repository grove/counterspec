# CounterSpec Review — Critic Mandate 3 (Implementability, Acceptance Criteria, and Tests)

## 1. Review Metadata

- **Mandate:** Critic Mandate 3 — Implementability, Acceptance Criteria, and Tests (`mvp/roles/critic-implementability.md`)
- **Target brief:** `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md`
  - **SHA-256:** `29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`
  - **Baseline commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`
- **Authorized context inspected:**
  - `/Users/grove/projects/counterspec/mvp/pilot-001/PUBLIC_BRIEF.md`
  - `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/main/java/org/geirove/exmeso/MergeSortedIterator.java`
  - `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/main/java/org/geirove/exmeso/ExternalMergeSort.java`
  - `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/main/java/org/geirove/exmeso/ChunkSizeIterator.java`
  - `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/main/java/org/geirove/exmeso/CloseableIterator.java`
  - `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/test/java/org/geirove/exmeso/ChunkSizeIteratorTest.java`
- **Session identifier:** `102e280d-6022-48f6-86a4-f3ee220d208d`
- **Scope limitations:** Read-only static review. No build, test, or Docker Maven commands were executed. No files outside the authorized list were read.

---

## 2. Findings

### `C3-01`
- **Claim:** The empty-iterator / empty-chunk contract is left undecided, allowing divergent implementations with no acceptance test.
- **Evidence:**
  - `BRIEF.frozen.md`, Section 4.1 (*Open / Edge Cases to Verify*): *"Should `MergeSortedIterator` skip `!iter.hasNext()` when populating the queue (while still closing all `iters` in `close()`), or leave empty-iterator behavior unchanged?"*
  - `BRIEF.frozen.md`, Section 3.1.2: *"Wrap each input iterator `I` in an internal immutable entry pairing the iterator with its 0-based ordinal position `index` assigned in `iters` iteration order. Order entries in the internal `PriorityQueue` by..."* (no rule for `!iter.hasNext()`).
  - `MergeSortedIterator.java` lines 23 and 33 insert all `iters` into `pq` without checking `hasNext()`; `ExternalMergeSort.java` line 336 (`ChunkFile.compareTo`) executes `return comparator.compare(next, o.next);`, which passes `null` if a chunk file is empty.
- **Test/implementation gap:** Two implementations reading the brief could validly diverge: one skips `!iter.hasNext()` when populating `pq` (succeeding on empty iterators/chunks while still closing them in `close()`), while the other enqueues all iterators and fails with `NullPointerException` or `NoSuchElementException`. Section 5 contains no acceptance test or pass/fail criterion for empty iterators or empty chunk files.
- **Consequence:** Incompatible edge-case behavior between direct `MergeSortedIterator` callers and `ExternalMergeSort.mergeSortedChunks`, plus untestable empty-input behavior.
- **Proposed repair or decision question:** Decide whether empty iterators/chunks must be skipped (still closed by `close()`), rejected, or left unchanged as out of scope. Record that decision in Section 3.1 (or Section 2 if out of scope) and add a matching test criterion in Section 5 if changed.

### `C3-02`
- **Claim:** `distinct = true` tie-breaking is simultaneously prescribed as settled acceptance criteria and flagged as an open confirmation question.
- **Evidence:**
  - `BRIEF.frozen.md`, Section 3.1.5: *"deduplication retains the **first** occurrence (from the earliest iterator in `iters`, and earliest position within that iterator) and skips subsequent equal elements."*
  - `BRIEF.frozen.md`, Sections 5.2, 5.3, and 5.5 mandate *"specifically the first occurrence from the earliest iterator in `iters`"*, *"retains `chunk0`'s element"*, and *"retains the minimum `seqIndex`"*.
  - `BRIEF.frozen.md`, Section 4.2: *"Confirm that retaining the first occurrence (earliest chunk / earliest element) is the intended behavior."*
  - `PUBLIC_BRIEF.md` (*Clarification Policy*): explicitly lists *"tie-breaking semantics under `distinct = true`"* as a detail to confirm with the owner before finalizing the specification.
- **Test/implementation gap:** The brief cannot be treated as frozen for implementation/testing while Section 4.2 still treats the exact rule asserted in Sections 3.1.5 and 5.2/5.3/5.5 as unconfirmed.
- **Consequence:** Rework of `MergeSortedIterator` / `ExternalMergeSort` Javadoc and regression tests if the owner selects a different deduplication tie-break rule (or prefers to leave it unspecified).
- **Proposed repair or decision question:** Confirm Section 4.2 with the owner and remove the open item; if the answer differs from "first occurrence", update Sections 3.1.5, 3.4, and 5.2/5.3/5.5 accordingly.

### `C3-03`
- **Claim:** The multi-pass partial merge strategy is simultaneously prescribed as a concrete list-ordering change and left open for confirmation.
- **Evidence:**
  - `BRIEF.frozen.md`, Section 3.2.3: *"Specifically, in `partialSubMerge`, merging `headList = sortedChunks.subList(0, chunksToMerge)` must place the resulting merged file **before** `tailList` (at index 0 of `result`), rather than appending it after `tailList`: `result = [mergeSubList(headList), ...tailList]`"*.
  - `BRIEF.frozen.md`, Section 4.3: *"Confirm that preserving `sortedChunks` order across partial merges is required, and whether prepending `mergeSubList(headList)` before `tailList` is acceptable (vs. a more complex pass-by-pass balanced merge)."*
- **Test/implementation gap:** Section 5.4 tests the observable chunk-order outcome (`[chunk0..chunk4]` with `maxOpenFiles = 2` or `3`), which passes under both a prepend strategy and a balanced merge, but Section 3.2.3 prescribes the prepend implementation before Section 4.3 is resolved.
- **Consequence:** Rework if the owner expects a balanced multi-pass merge (to avoid repeatedly re-reading the growing index-0 merged file when `chunks >> maxOpenFiles`, where `chunksToMerge = Math.min(Math.max(2, chunks - maxOpenFiles), maxOpenFiles)` shrinks the list by `chunksToMerge - 1` per pass).
- **Proposed repair or decision question:** Obtain owner confirmation on Section 4.3. If order preservation alone is required, state whether `result = [mergeSubList(headList), ...tailList]` is the approved minimal strategy.

### `C3-04`
- **Claim:** Section 3.1.2 omits the Java 6 `PriorityQueue` non-zero `initialCapacity` requirement and Section 5 lacks an empty-`iters` test case for the refactored 3-arg constructor.
- **Evidence:**
  - `BRIEF.frozen.md`, Section 3.1.2 prescribes wrapping each iterator in `iters` and ordering entries in an internal `PriorityQueue`, without mentioning `initialCapacity`.
  - `MergeSortedIterator.java` line 23 (3-arg constructor) currently uses `new PriorityQueue<I>(iters)`, which accepts an empty `Collection`.
  - `MergeSortedIterator.java` lines 31–32 (4-arg constructor) explicitly guards `int initialSize = Math.max(1, iters.size()); this.pq = new PriorityQueue<I>(initialSize, icomparator);`.
- **Test/implementation gap:** `java.util.PriorityQueue(int initialCapacity, Comparator)` throws `IllegalArgumentException` when `initialCapacity < 1`. A developer who refactors the 3-arg constructor to pass `iters.size()` directly instead of `Math.max(1, iters.size())` breaks empty-collection construction—including `ExternalMergeSort.mergeSortedChunks(Collections.<File>emptyList())`, which routes through the `else` branch of `mergeSortedChunksNoPartialMerge` (line 225) to the 3-arg constructor. Section 5 specifies no test for empty `iters`.
- **Consequence:** Runtime regression (`IllegalArgumentException`) on empty inputs when replacing `new PriorityQueue<I>(iters)` with a comparator-backed `PriorityQueue`.
- **Proposed repair or decision question:** Specify `Math.max(1, iters.size())` for both constructors in Section 3.1.2 and add a regression check in Section 5 asserting that both constructors return an iterator with `hasNext() == false` when given an empty `Collection`.

---

## 3. Limitations & Unverified Hypotheses

- **Build and runtime behavior not executed:** Static review only; Java 6 compilation compatibility and Maven execution in `maven:3.9-eclipse-temurin-11` were not run.
- **`SortedSet` / `PriorityQueue` `iters` input edge case:** The current 3-arg constructor uses `new PriorityQueue<I>(iters)`, which in Java 6 preserves a `SortedSet` or `PriorityQueue`'s own comparator if passed as `iters`. Switching both constructors to entry-wrapping changes that implicit behavior to always use `Comparable`. Whether any caller passes a `SortedSet`/`PriorityQueue` for `iters` was not verified outside `exmeso-core`.
- **Single-chunk `distinct = true` bug:** Explicitly marked out of scope in `BRIEF.frozen.md` Section 2 (`mergeSortedChunksNoPartialMerge` when `sortedChunks.size() == 1`). Note that `partialSubMerge` always merges at least `chunksToMerge >= 2` chunks (`Math.max(2, ...)`), so `mergeSubList` does not hit the single-chunk branch.
- **No owner clarification answers present:** The open questions in Section 4 of `BRIEF.frozen.md` have no recorded owner responses in the authorized files.