# CounterSpec Review — Critic Mandate 1: Intent, Missing Behavior, and Ambiguity

## 1. Review Metadata

- **Mandate:** Critic Mandate 1: Intent, Missing Behavior, and Ambiguity (`critic-intent.md`)
- **Target brief:** `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md` (SHA-256: `29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`)
- **Authorized context:** `/Users/grove/projects/counterspec/mvp/pilot-001/PUBLIC_BRIEF.md`
- **Inspected codebase (read-only):** `/Users/grove/projects/cs-pilot-001/arm-b` (baseline commit `e9ff70161658acd6bf9b71844d95a8922159f333`; files inspected: `MergeSortedIterator.java`, `ExternalMergeSort.java`, `ChunkSizeIterator.java`, `CloseableIterator.java`, `ChunkSizeIteratorTest.java`)
- **Session identifier:** `07acb8de-586e-4346-8a85-128fafea60a3`
- **Scope limitations:** Read-only specification and source inspection only; no builds or tests were executed, no other modules (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`) were inspected, and no external issue comments or owner clarification replies were available.

---

## 2. Findings

### C1-01

- **Claim:** The brief leaves empty-iterator and empty-chunk-file handling in `MergeSortedIterator` completely unspecified while explicitly flagging it as an unresolved open question.
- **Evidence:** Section 3.1.2 states *"Wrap each input iterator `I` in an internal immutable entry pairing the iterator with its 0-based ordinal position `index` assigned in `iters` iteration order. Order entries in the internal `PriorityQueue` by..."* without stating whether iterators where `!iter.hasNext()` are skipped or enqueued. Section 4.1 then leaves the choice open: *"Currently, `MergeSortedIterator` inserts all `iters` into `PriorityQueue` without checking `iter.hasNext()`, which can cause `ChunkFile.compareTo` to compare `null` values if an empty chunk file is passed. Should `MergeSortedIterator` skip `!iter.hasNext()` when populating the queue (while still closing all `iters` in `close()`), or leave empty-iterator behavior unchanged?"*
- **Scenario:** A caller invokes `ExternalMergeSort.mergeSortedChunks(Arrays.asList(emptyChunk, chunk1, chunk2))` or constructs `new MergeSortedIterator<T, I>(iters, comparator, false)` where one or more input iterators have `!iter.hasNext()` (or where `iters` itself is empty).
- **Consequence:** Two reasonable developers will implement incompatible behavior:
  1. Enqueuing all `iters` unconditionally causes `ChunkFile.compareTo` to call `comparator.compare(null, o.next)` (throwing `NullPointerException` for standard comparators); even with a null-tolerant comparator, `readNext()` unconditionally calls `iter.next()` on the polled empty iterator, either throwing `NoSuchElementException` or setting `this.next = null` and silently truncating all remaining non-empty iterators.
  2. Filtering `!iter.hasNext()` before enqueuing (while keeping all `iters` for `close()`) handles empty chunks/iterators gracefully—and if all iterators are empty or `iters` is empty, initializing `PriorityQueue` without `Math.max(1, ...)` would throw `IllegalArgumentException` in Java 6.
- **Proposed repair or decision question:** Decision question for the owner: *Should `MergeSortedIterator` skip input iterators where `!iter.hasNext()` when populating the internal `PriorityQueue` (while still closing every iterator in `iters` inside `close()`), or explicitly preserve the existing precondition that all input iterators are non-empty and document that precondition in Javadoc?* Once decided, specify the chosen behavior normatively in Section 3.1 (including empty-`iters` queue sizing `Math.max(1, ...)` if applicable) and remove Section 4.1.

---

### C1-02

- **Claim:** Section 3.2.3 prescribes a prefix-prepend partial-merge strategy that degrades multi-pass external merge sort to quadratic $O(M^2)$ disk I/O, while Section 4.3 simultaneously flags that strategy as unconfirmed.
- **Evidence:** Section 3.2.3 prescribes: *"Specifically, in `partialSubMerge`, merging `headList = sortedChunks.subList(0, chunksToMerge)` must place the resulting merged file **before** `tailList` (at index 0 of `result`), rather than appending it after `tailList`: `result = [mergeSubList(headList), ...tailList]`."* Section 4.3 then asks: *"Confirm that preserving `sortedChunks` order across partial merges is required, and whether prepending `mergeSubList(headList)` before `tailList` is acceptable (vs. a more complex pass-by-pass balanced merge)."*
- **Scenario:** `ExternalMergeSort.mergeSort` or `mergeSortedChunks` is run on a large input that produces $M = 500$ sorted chunks with the default `maxOpenFiles = 25` (or any workload where $M \gg \text{maxOpenFiles}$).
- **Consequence:** Because `partialSubMerge` always merges the prefix `[0, chunksToMerge)` and prepends the resulting merged file back to index `0`, the growing merged file at index `0` is re-read and re-written on *every* subsequent partial-merge pass (e.g., for $M = 500, k = 25$, ~20 passes re-read/re-write an average of ~250 chunks each, doing ~5,000 chunk-equivalents of I/O instead of ~1,000 for a 2-pass balanced adjacent merge). Because Section 3.2.3 mandates the prepend approach while Section 4.3 treats it as an open choice, a developer must either knowingly ship $O(M^2)$ I/O in an external merge sort or deviate from Section 3.2.3 to implement a balanced pass-by-pass adjacent merge.
- **Proposed repair or decision question:** Decision question for the owner: *For multi-pass partial merges (`sortedChunks.size() > config.maxOpenFiles`), is preserving `sortedChunks` order required, and if so, is the minimal $O(M^2)$ I/O prefix-prepend (`[mergeSubList(headList), ...tailList]`) acceptable, or must `partialMerge` preserve both chunk order and balanced $O(M \log_k M)$ I/O (e.g., level-by-level merging of consecutive windows `[0..k-1]`, `[k..2k-1]`, ...)?* Resolve Section 4.3 and update Section 3.2 to state the approved strategy unambiguously.

---

### C1-03

- **Claim:** The brief commits to "retain first occurrence" tie-breaking under `distinct = true` in Sections 3.1.5 and 5.2, while Section 4.2 marks that exact intent as unconfirmed despite `distinct = true` being the default mode of `ExternalMergeSort`.
- **Evidence:** Section 3.1.5 specifies: *"deduplication retains the **first** occurrence (from the earliest iterator in `iters`, and earliest position within that iterator) and skips subsequent equal elements."* Section 5.2 makes this a required acceptance test. However, Section 4.2 states: *"Confirm that retaining the first occurrence (earliest chunk / earliest element) is the intended behavior."* Meanwhile, `PUBLIC_BRIEF.md` (Clarification Policy) explicitly cites *"tie-breaking semantics under `distinct = true`"* as an example requiring owner confirmation rather than silent assumption.
- **Scenario:** A caller uses `ExternalMergeSort.newSorter(serializer, keyComparator).build().mergeSortedChunks(Arrays.asList(chunk0, chunk1, chunk2))` (where `distinct` defaults to `true` in `ExternalMergeSort.Builder`) to merge records compared by key only, where equal keys carry distinct payloads (such as timestamps or updated values).
- **Consequence:** Retaining the *first* occurrence (`chunk0`) vs. the *last* occurrence (`chunk2`, common in log-compaction / overwrite semantics) yields completely opposite results for the default configuration of `ExternalMergeSort`. Because Section 4.2 shows this product intent has not yet been confirmed by the owner, implementing Sections 3.1.5 and 5.2 as written risks building the wrong deduplication semantics and requiring rework of both code and regression tests.
- **Proposed repair or decision question:** Decision question for the owner: *When `distinct = true` and multiple elements compare equal under `Comparator<T>`, should `MergeSortedIterator` and `ExternalMergeSort` retain the **first** occurrence in `iters`/`sortedChunks`/input order (matching `TreeSet` in single-chunk `mergeSort`), or the **last** occurrence?* Once confirmed, remove Section 4.2 from the brief.

---

## 3. Limitations & Unverified Hypotheses

- **Unverified Java 6 runtime/compiler edge cases:** Because no Maven build or test suite was executed in this review, Java 6 compilation behavior and `ChunkSizeIteratorTest` execution were not empirically verified.
- **Out-of-scope single-chunk `distinct = true` behavior in `mergeSortedChunks`:** `ExternalMergeSort.mergeSortedChunksNoPartialMerge` returns a raw `ChunkFile` without deduplicating when `sortedChunks.size() == 1` even if `config.distinct == true`. Section 2 explicitly marks this out of scope, so it is not raised as a defect; however, when adding Javadoc under Section 3.4, care should be taken not to overstate deduplication guarantees on `mergeSortedChunks` for the 1-chunk case.
- **Unchecked `maxOpenFiles < 2` boundary:** In existing `ExternalMergeSort.partialSubMerge`, `config.maxOpenFiles < 2` with `sortedChunks.size() > 1` causes `chunksToMerge` to be `1` (an infinite loop). This is pre-existing and not introduced by the brief, so it is treated as out of scope.
- **Other modules not inspected:** Callers of `MergeSortedIterator` or `ExternalMergeSort` in `exmeso-jackson`, `exmeso-kryo`, or `exmeso-msgpack` were outside the authorized inspection scope, so any downstream assumptions those modules make about empty chunks or `distinct = true` tie-breaking could not be verified.