# Technical Specification Brief: Stable Ordering in `MergeSortedIterator` and `ExternalMergeSort`

**Issue:** `grove/exmeso#3` — *MergeSortedIterator does not provider stable ordering*  
**Module:** `exmeso-core`  
**Baseline commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`  
**Target compatibility:** Java 6 source/target (`pom.xml` unchanged)

---

## 1. Problem Statement

When merging multiple sorted iterators or `ChunkFile`s that contain elements comparing equal under the supplied `Comparator<T>`, `MergeSortedIterator` uses a `java.util.PriorityQueue` without a deterministic tie-breaker. Because `PriorityQueue` makes no ordering guarantee for equal elements, equal values from later iterators/chunks can be emitted before equal values from earlier iterators/chunks.

Additionally, when `ExternalMergeSort.mergeSortedChunks(List<File> sortedChunks)` performs multi-pass partial merges (`sortedChunks.size() > config.maxOpenFiles`), `partialSubMerge` currently merges a prefix `headList` and appends the merged file *after* `tailList`, which reverses the relative order of chunks before subsequent merge passes.

---

## 2. Scope & Constraints

- **In scope:** `exmeso-core` source (`MergeSortedIterator.java`, `ExternalMergeSort.java`), concise contract Javadoc, and focused JUnit 4 regression tests in `exmeso-core/src/test/java/org/geirove/exmeso/`.
- **Out of scope:** Other modules (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`), `pom.xml` changes, unrelated bug fixes or refactorings—including single-chunk `distinct` handling in `mergeSortedChunksNoPartialMerge` when `sortedChunks.size() == 1`, empty-iterator/empty-chunk handling (per owner decision `ADJ-01`), and input validation for `config.maxOpenFiles < 2` (pre-existing).
- **API & runtime compatibility:**
  - Preserve Java 6 source/target compatibility (no diamond operator, lambdas, `Integer.compare`, etc.).
  - Preserve all existing public class, constructor, and method signatures on `MergeSortedIterator` and `ExternalMergeSort`.
  - Existing tests (`ChunkSizeIteratorTest`) must continue to pass without modification.

---

## 3. Proposed Behavior

### 3.1 `MergeSortedIterator` Stable Tie-Breaking

1. **Both public constructors** of `MergeSortedIterator<T, I>`:
   - `MergeSortedIterator(Collection<I> iters, Comparator<T> tcomparator, boolean distinct)`
   - `MergeSortedIterator(Collection<I> iters, Comparator<I> icomparator, Comparator<T> tcomparator, boolean distinct)`
   shall preserve the iteration order of `iters` as a tie-breaker whenever two queued iterators compare equal (`0`).
2. **Mechanism:**
   - Initialize the internal `PriorityQueue` with `initialSize = Math.max(1, iters.size())` in **both** constructors (preserving Java 6 compatibility when `iters` is empty, since `PriorityQueue(0, comparator)` throws `IllegalArgumentException`).
   - Wrap each input iterator `I` in an internal immutable entry pairing the iterator with its 0-based ordinal position `index` assigned in `iters` iteration order.
   - Determine the primary comparator: use `icomparator` if provided; otherwise (3-arg constructor), preserve `PriorityQueue(Collection)` comparator inheritance by checking whether `iters instanceof SortedSet` or `iters instanceof PriorityQueue` and reusing its comparator if non-null, falling back to natural ordering `((Comparable<I>) a.iter).compareTo(b.iter)` when no comparator is present.
   - Order entries in the internal `PriorityQueue` by:
     - Primary key: primary comparator (or `Comparable<I>.compareTo`).
     - Secondary key (when primary comparison returns `0`): ascending `index` (`a.index < b.index ? -1 : (a.index > b.index ? 1 : 0)`).
   - **Precondition on empty iterators (per owner decision `ADJ-01`):** Existing empty-iterator/empty-chunk behavior is left unchanged; callers are expected to pass non-empty iterators (documented in Javadoc).
3. **Stability across advances:** When an entry is polled, `entry.iter.next()` is consumed; if `entry.iter.hasNext()` is still true, the *same* entry (retaining its original `index`) is re-inserted into the `PriorityQueue`.
4. **Behavior with `distinct = false`:** Equal elements from earlier iterators in `iters` are emitted before equal elements from later iterators; within a single iterator, its existing order is preserved.
5. **Behavior with `distinct = true` (confirmed per owner decision `ADJ-02`):** Because the earliest iterator in `iters` is always polled first for any equal-key group, deduplication retains the **first** occurrence (from the earliest iterator in `iters`, and earliest position within that iterator) and discards subsequent equal elements. This matches single-chunk `TreeSet` behavior in `ExternalMergeSort.mergeSort`.
6. **Resource cleanup:** `close()` continues to close every iterator in `iters` (preserving existing exception handling).

### 3.2 `ExternalMergeSort` Multi-Pass Partial Merge Order Preservation

1. When `sortedChunks.size() <= config.maxOpenFiles`, `mergeSortedChunks(sortedChunks)` passes `ChunkFile`s in `sortedChunks` list order to `MergeSortedIterator`, which breaks ties by list index.
2. When `sortedChunks.size() > config.maxOpenFiles`, `partialMerge` must preserve the relative order of chunks across partial merge passes so that elements originating from an earlier `File` in `sortedChunks` still precede equal elements originating from a later `File` in `sortedChunks` (confirmed per owner decision `ADJ-03`).
3. **Order-preserving consecutive-window merge:** In each pass of `partialMerge` while `result.size() > config.maxOpenFiles` (assuming `config.maxOpenFiles >= 2`; input validation for `maxOpenFiles < 2` is pre-existing and out of scope):
   - Partition `result` into consecutive windows of up to `config.maxOpenFiles` chunks: `[0, k)`, `[k, 2k)`, ..., `[m, result.size())` where `k = config.maxOpenFiles`.
   - For each window of size `>= 2`, merge it via `mergeSubList(window)` and append the merged file to `nextPass`.
   - If a trailing window has size `1`, carry that `File` forward unchanged into `nextPass` without unnecessary re-serialization.
   - Replace `result` with `nextPass` and repeat until `result.size() <= config.maxOpenFiles`.
   - This strictly preserves chunk relative order across any number of partial merge passes while respecting `config.maxOpenFiles` and maintaining balanced $O(M \log_k M)$ disk I/O.

### 3.3 End-to-End `ExternalMergeSort.mergeSort` Stability

- Single-chunk path (`!csi.isMultipleChunks()`): `Collections.sort` (`distinct = false`) is already stable in Java, and `TreeSet` (`distinct = true`) already retains the first occurrence.
- Multi-chunk path (`csi.isMultipleChunks()`): `writeSortedChunks` sorts each chunk with `Collections.sort` (stable) and appends chunk files in input order; `mergeSortedChunks` preserves chunk order across partial and final merges. Thus `mergeSort` is end-to-end stable.

### 3.4 Contract Documentation

- Add concise Javadoc to `MergeSortedIterator` (class and constructors) documenting:
  - Ties between equal elements are broken by the iteration order of `iters`.
  - Under `distinct = true`, the first occurrence in that order is retained and subsequent equal elements are discarded.
  - Non-empty iterators are expected as a caller precondition (existing behavior preserved).
- Add concise Javadoc to `ExternalMergeSort.mergeSortedChunks` and `mergeSort` documenting stable ordering with respect to `sortedChunks` order (and input order for `mergeSort`, including multi-pass partial merges assuming `maxOpenFiles >= 2`), without overstating deduplication guarantees for the out-of-scope single-chunk `mergeSortedChunks` path.

---

## 4. Resolved Owner Decisions

1. **`ADJ-01` (Empty iterators / empty chunk files):** Leave existing empty-iterator/empty-chunk behavior unchanged (out of scope); document non-empty iterators as a caller precondition.
2. **`ADJ-02` (`distinct = true` tie-breaking):** Retain the **first** occurrence (earliest chunk/iterator, earliest within chunk) in `iters`/`sortedChunks`/input order and discard subsequent equal values.
3. **`ADJ-03` (Multi-pass partial merges):** Preserving `sortedChunks` relative order across multi-pass partial merges and end-to-end `mergeSort` is required; an order-preserving consecutive-window merge respecting `maxOpenFiles` and avoiding $O(M^2)$ I/O degradation is approved.

---

## 5. Acceptance Criteria & Verification Plan

1. **Direct `MergeSortedIterator` (`distinct = false`, both constructors):** Merging 3+ iterators containing `(key, sourceTag)` pairs compared only by `key` emits equal keys strictly in `iters` order across interleaved keys and multiple equal elements per iterator.
2. **Direct `MergeSortedIterator` (`distinct = true`, both constructors):** Merging iterators with equal keys emits exactly one element per distinct key, specifically the first occurrence from the earliest iterator in `iters`.
3. **Empty `iters` collection (both `MergeSortedIterator` constructors):** Passing an empty `Collection` to either constructor returns an iterator with `hasNext() == false` without throwing `IllegalArgumentException`.
4. **`ExternalMergeSort.mergeSortedChunks` (`distinct = false` and `distinct = true`, single-pass):** Merging sorted chunk files `[chunk0, chunk1, chunk2]` with equal keys emits `chunk0` before `chunk1` before `chunk2` (`distinct = false`) or retains `chunk0`'s element (`distinct = true`).
5. **`ExternalMergeSort.mergeSortedChunks` (multi-pass partial merge):** With `maxOpenFiles = 2` (and/or `3`) and `sortedChunks` containing more chunks than `maxOpenFiles` (e.g., 5 chunks), equal keys are still emitted strictly in original `[chunk0..chunk4]` order (`distinct = false`) or retain `chunk0`'s element (`distinct = true`).
6. **`ExternalMergeSort.mergeSort` (end-to-end, multi-chunk & multi-pass):** Sorting an input sequence of `(key, seqIndex)` pairs with small `chunkSize` and small `maxOpenFiles` preserves ascending `seqIndex` for all equal keys (`distinct = false`) and retains the minimum `seqIndex` (`distinct = true`).
7. **Build & existing tests:** `mvn -B -pl exmeso-core -am test` passes in the Docker `maven:3.9-eclipse-temurin-11` environment with Java 6 compilation intact and `ChunkSizeIteratorTest` unmodified.
