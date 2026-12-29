# CounterSpec Review — Critic Mandate 2 (Consistency, Counterexamples, and Edge Cases)

## 1. Review metadata

- **Mandate:** Critic Mandate 2 — Consistency, Counterexamples, and Edge Cases (`mvp/roles/critic-consistency.md`)
- **Target files & frozen hash:**
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md` (SHA-256: `29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`)
  - Authorized context: `/Users/grove/projects/counterspec/mvp/pilot-001/PUBLIC_BRIEF.md`
  - Inspected baseline (`e9ff70161658acd6bf9b71844d95a8922159f333`): `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core/src/main/java/org/geirove/exmeso/{MergeSortedIterator,ExternalMergeSort,ChunkSizeIterator,CloseableIterator}.java` and `.../src/test/java/org/geirove/exmeso/ChunkSizeIteratorTest.java`
- **Scope limitations:** Read-only inspection via file reads only; no build/tests were executed, no other modules or test files were inspected, and no peer/adjudication files were accessed.

---

## 2. Findings

### `C2-01`
- **Claim:** The proposed `MergeSortedIterator` queuing mechanism does not guard against empty iterators or empty chunk files, causing `NullPointerException` or `NoSuchElementException` during construction, while §4.1 leaves that behavior unresolved.
- **Evidence:**
  - `BRIEF.frozen.md` §3.1.2: *"Wrap each input iterator `I` in an internal immutable entry pairing the iterator with its 0-based ordinal position `index` assigned in `iters` iteration order."* (No `!iter.hasNext()` check is specified before inserting into `PriorityQueue`.)
  - `BRIEF.frozen.md` §4.1: *"Currently, `MergeSortedIterator` inserts all `iters` into `PriorityQueue` without checking `iter.hasNext()`, which can cause `ChunkFile.compareTo` to compare `null` values if an empty chunk file is passed. Should `MergeSortedIterator` skip `!iter.hasNext()` when populating the queue (while still closing all `iters` in `close()`), or leave empty-iterator behavior unchanged?"*
  - `MergeSortedIterator.java` lines 23–24, 33–34, 44–45, 58–59 (`pq.poll()` followed unconditionally by `iter.next()` inside `readNext()`).
  - `ExternalMergeSort.java` line 299 (`this.next = iter.hasNext() ? iter.next() : null;`) and line 322 (`return comparator.compare(next, o.next);`).
- **Counterexample:**
  1. **Empty chunk in multi-chunk merge:** Call `ExternalMergeSort.mergeSortedChunks([emptyChunk, chunk1])` where `emptyChunk` contains 0 elements and `chunk1` contains `[(1, "b")]`. `ChunkFile` initializes `emptyChunk.next = null`. When `MergeSortedIterator` inserts both entries into `PriorityQueue`, `ChunkFile.compareTo` calls `comparator.compare(null, (1, "b"))`, throwing `NullPointerException` (for standard non-null-safe comparators).
  2. **Single empty iterator:** Call `new MergeSortedIterator(Collections.singletonList(emptyIter), tcomp, false)`. The entry is added to `pq` even though `emptyIter.hasNext()` is `false`; the constructor calls `readNext()`, polls `emptyIter`, and invokes `emptyIter.next()`, throwing `NoSuchElementException`.
- **Consequence:** An implementer following §3.1.2 literally leaves `MergeSortedIterator` and `mergeSortedChunks` crashing on empty inputs instead of skipping them cleanly; alternatively, guessing to skip `!iter.hasNext()` without resolving §4.1 introduces an unconfirmed behavioral change.
- **Proposed repair or decision question:** Decide explicitly before implementation: **(A)** Skip entries with `!iter.hasNext()` when populating `pq` (while keeping every iterator in `this.iters` so `close()` still closes all of them), or **(B)** Keep empty-iterator/chunk behavior unchanged and document non-empty iterators as a caller precondition.

---

### `C2-02`
- **Claim:** `BRIEF.frozen.md` contradicts itself on specification readiness by committing to `distinct = true` tie-breaking and the multi-pass partial merge strategy as mandatory requirements/tests in §§3 and 5 while simultaneously listing both as unconfirmed open questions in §§4.2–4.3.
- **Evidence:**
  - `BRIEF.frozen.md` §3.1.5: *"deduplication retains the **first** occurrence (from the earliest iterator in `iters`, and earliest position within that iterator) and skips subsequent equal elements."*
  - `BRIEF.frozen.md` §5.2: *"emits exactly one element per distinct key, specifically the first occurrence from the earliest iterator in `iters`."*
  - `BRIEF.frozen.md` §5.5: *"retains the minimum `seqIndex` (`distinct = true`)."*
  - `BRIEF.frozen.md` §4.2: *"Confirm that retaining the first occurrence (earliest chunk / earliest element) is the intended behavior."*
  - `BRIEF.frozen.md` §3.2.3: *"Specifically, in `partialSubMerge`, merging `headList = sortedChunks.subList(0, chunksToMerge)` must place the resulting merged file **before** `tailList` (at index 0 of `result`), rather than appending it after `tailList`"* (and §5.4 asserts strict `[chunk0..chunk4]` order for multi-pass merges).
  - `BRIEF.frozen.md` §4.3: *"Confirm that preserving `sortedChunks` order across partial merges is required, and whether prepending `mergeSubList(headList)` before `tailList` is acceptable (vs. a more complex pass-by-pass balanced merge)."*
  - `PUBLIC_BRIEF.md` Clarification Policy: *"If any behavioral detail or edge case is not settled by the issue and codebase (for example, tie-breaking semantics under `distinct = true`, multi-pass partial merges, direct `MergeSortedIterator` callers, or public API constraints), do not guess silently—send concise, concrete clarification questions to the coordinator and wait for the owner's answer before finalizing your specification or implementation."*
- **Counterexample:** For `sortedChunks = [chunk0([(1, "first")]), chunk1([(1, "second")])]`, `distinct = true`, §§3.1.5 and 5.2 mandate emitting `(1, "first")`, whereas §4.2 marks that exact choice as pending confirmation. Similarly, for 5 chunks with `maxOpenFiles = 2`, §§3.2.3 and 5.4 mandate prepending `mergeSubList(headList)` and preserving strict `[chunk0..chunk4]` order, while §4.3 treats both the requirement and the strategy as pending confirmation.
- **Consequence:** Reviewers and implementers cannot distinguish owner-approved contract requirements from provisional assumptions in the frozen brief, risking rework if the owner picks a different option (e.g., balanced merge or last-occurrence deduplication).
- **Proposed repair or decision question:** Obtain explicit owner confirmation for §§4.2 and 4.3 (and §4.1) before treating the brief as finalized, then either remove the resolved items from §4 or update §§3 and 5 to match the owner's decision.

---

### `C2-03`
- **Claim:** Replacing `new PriorityQueue<I>(iters)` with an entry comparator that falls back to `((Comparable<I>) a.iter).compareTo(b.iter)` alters existing 3-arg `MergeSortedIterator` behavior if a caller passes a `SortedSet<I>` or `PriorityQueue<I>` with a custom `Comparator`.
- **Evidence:**
  - `BRIEF.frozen.md` §3.1.2: *"Primary key: `icomparator.compare(a.iter, b.iter)` if `icomparator != null`, otherwise `((Comparable<I>) a.iter).compareTo(b.iter)` (preserving the existing `Comparable` contract of the 3-arg constructor)."*
  - `MergeSortedIterator.java` line 23: `this.pq = new PriorityQueue<I>(iters); // NOTE: C must implement Comparable<C>`.
- **Counterexample:** A caller constructs a `TreeSet<I>` with a custom `Comparator<I>` (where `I` either does not implement `Comparable<I>`, or implements `compareTo` differently from the `TreeSet`'s comparator) and passes it to `new MergeSortedIterator<T, I>(treeSet, tcomparator, false)`.
  - **Existing behavior:** `PriorityQueue(Collection)` checks `iters instanceof SortedSet` (or `PriorityQueue`) and reuses `treeSet.comparator()`.
  - **Proposed behavior:** The wrapper comparator ignores `treeSet.comparator()` and calls `((Comparable<I>) a.iter).compareTo(b.iter)`, throwing `ClassCastException` if `I` is not `Comparable` or silently changing the primary ordering if `compareTo` differs from `treeSet.comparator()`.
- **Consequence:** Potential runtime regression for callers relying on `PriorityQueue(Collection)`'s comparator-inheritance semantics, even though the existing code comment only notes `Comparable`.
- **Proposed repair or decision question:** Either state explicitly in the Javadoc and brief that the 3-arg constructor always uses `I`'s natural ordering (`Comparable<I>`) and does not inherit a `SortedSet`/`PriorityQueue` comparator, or check `iters instanceof SortedSet` / `iters instanceof PriorityQueue` when `icomparator == null`.

---

### `C2-04`
- **Claim:** The brief's multi-pass order-preservation guarantee omits the precondition `config.maxOpenFiles >= 2`; when `maxOpenFiles <= 1` and `sortedChunks.size() > maxOpenFiles`, `partialMerge` enters an infinite loop.
- **Evidence:**
  - `BRIEF.frozen.md` §3.2.3: *"(Note: this keeps the change minimal while guaranteeing strict chunk-order preservation across any number of partial merge passes.)"*
  - `ExternalMergeSort.java` lines 231–252:
    ```java
    while (result.size() > config.maxOpenFiles) {
        result = partialSubMerge(result);
    }
    ...
    int chunksToMerge = Math.min(Math.max(2, chunks - config.maxOpenFiles), config.maxOpenFiles);
    ```
- **Counterexample:** Configure `withMaxOpenFiles(1)` and call `mergeSortedChunks([chunk0, chunk1])` (`chunks = 2`). `chunksToMerge = Math.min(Math.max(2, 2 - 1), 1) = 1`. `headList` has size 1 (`[chunk0]`) and `tailList` has size 1 (`[chunk1]`). `result = [mergeSubList(headList), chunk1]` still has size 2, so `while (result.size() > 1)` never terminates and continuously writes temporary `exmeso-merged-*` files.
- **Consequence:** Pre-existing non-termination hazard if a test or caller uses `maxOpenFiles = 1` (or `<= 0`). This is not introduced by the proposed `headList`/`tailList` reorder, so expanding scope to validate/fix `maxOpenFiles` is optional, but the unqualified wording in §3.2.3 overstates termination.
- **Proposed repair or decision question:** Qualify §3.2.3 (and/or Javadoc) with the precondition `maxOpenFiles >= 2` to match the existing algorithm without enlarging task scope.

---

## 3. Limitations & Unverified Hypotheses

- **Out-of-scope items intentionally not raised as defects:** Single-chunk `distinct` handling in `mergeSortedChunksNoPartialMerge` when `sortedChunks.size() == 1` is explicitly excluded by `BRIEF.frozen.md` §2.
- **No dynamic verification:** Because this review is read-only and restricted to file inspection, no Maven build (`mvn -B -pl exmeso-core -am test`) or JUnit tests were run.
- **External callers uninspected:** Modules outside `exmeso-core` (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`) were not inspected, so whether any of them pass empty chunks or `SortedSet`/`PriorityQueue` instances to `MergeSortedIterator` is unverified.
- **Pre-existing null-element limitation:** Both `MergeSortedIterator` and `ChunkFile` use `null` as the end-of-stream sentinel (`hasNext()` returns `next != null`). Whether `exmeso-core` callers ever pass `null` elements is outside the brief and was not verified.