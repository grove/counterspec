# Specification: Exmeso #3 — Stable Ordering in `MergeSortedIterator` / `ExternalMergeSort`

**Status:** Finalized (owner clarifications incorporated)  
**Target Module:** `exmeso-core` (Java 6 source/target compatibility preserved)  
**Baseline Commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`

## Problem Summary

1. **`MergeSortedIterator` tie-breaking is unstable:**  
   `MergeSortedIterator` uses a `java.util.PriorityQueue` directly over input iterators. `PriorityQueue` does not guarantee FIFO/insertion-order tie-breaking when two iterators compare equal (`compare == 0`). Equal values across multiple `ChunkFile`s (or arbitrary `CloseableIterator<T>`s) can therefore be emitted out of input order.

2. **`ExternalMergeSort.partialSubMerge` reorders chunks on multi-pass merges:**  
   When `sortedChunks.size() > config.maxOpenFiles`, `partialSubMerge` merges `headList = sortedChunks.subList(0, chunksToMerge)` and appends the merged file to the **end** of `result` (after `tailList`). On subsequent merge passes, equal elements from earlier chunks (`headList`) are ordered *after* equal elements from later chunks (`tailList`), violating `sortedChunks` order even with a stable `MergeSortedIterator`.

## Confirmed Behavioral Contract

1. **`MergeSortedIterator` stability (both public constructors):**
   - Preserve all existing public constructor and method signatures with strict backward compatibility.
   - Break ties when iterators compare equal using the iteration order of the `iters` collection passed to the constructor.
   - When `distinct == false`: equal values from earlier iterators are emitted before equal values from later iterators, while preserving within-iterator order.
   - When `distinct == true`: the first comparator-equal value (from the earliest iterator, earliest within that iterator) is emitted and subsequent comparator-equal values are discarded.
   - Do not alter unrelated pre-existing edge-case behavior (e.g., empty-iterator/empty-chunk handling).

2. **`ExternalMergeSort` stability (single-pass, multi-pass, and end-to-end `mergeSort`):**
   - `mergeSortedChunks(List<File> sortedChunks)` preserves the relative order of `sortedChunks` across single-pass and multi-pass partial merges (`sortedChunks.size() > maxOpenFiles`), for both `distinct = false` and `distinct = true`.
   - `mergeSort(Iterator<T> values)` is end-to-end stable across single-chunk (in-memory `Collections.sort` / `TreeSet`) and multi-chunk (single-pass and multi-pass external merge) paths.

## Implementation Plan

### 1. `MergeSortedIterator.java`
- Add private static `Entry<I>` holding `final I iter` and `final int order` (0-based index from `iters` iteration order).
- Delegate the 3-arg constructor to the 4-arg constructor with `icomparator = null`.
- Construct `PriorityQueue<Entry<I>>` with `Math.max(1, iters.size())` and an internal `Comparator<Entry<I>>` that compares `e1.iter` and `e2.iter` via `icomparator` (if non-null) or `((Comparable<? super I>) e1.iter).compareTo(e2.iter)`, breaking `0` ties by `e1.order` vs `e2.order` using Java 6 comparison (`e1.order < e2.order ? -1 : (e1.order > e2.order ? 1 : 0)`).
- Enqueue `new Entry<I>(iter, order++)` for every `iter` in `iters`.
- In `readNext()`, poll `Entry<I>`, read `entry.iter.next()`, and if `entry.iter.hasNext()`, re-add the same `entry` (preserving `entry.order`).
- Add concise class/constructor Javadoc describing stable tie-breaking semantics for `distinct = false` and `distinct = true`.

### 2. `ExternalMergeSort.java`
- In `partialSubMerge(List<File> sortedChunks)`:
  - Place `mergeSubList(headList)` at index `0` of `result`, followed by `tailList`:
    ```java
    List<File> result = new ArrayList<File>(1 + tailList.size());
    result.add(mergeSubList(headList));
    result.addAll(tailList);
    ```
- Add concise Javadoc to `mergeSortedChunks` and `mergeSort` documenting stable tie-breaking semantics.

## Regression Tests (`exmeso-core`)

Keep `ChunkSizeIteratorTest` unchanged and add:
1. `MergeSortedIteratorTest`:
   - Stable ordering across >= 3 iterators (`distinct = false`) for both constructors (`Comparable` natural ordering and explicit `Comparator<I>`).
   - Interleaved equal and non-equal keys across multiple iterators (including repeated equal keys within the same iterator).
   - `distinct = true` first-wins tie-breaking for both constructors.
   - Empty `iters` collection handled cleanly and `close()` closes all iterators.
2. `ExternalMergeSortStabilityTest` (with a lightweight test `Serializer` for `(key, tag)` pairs):
   - `mergeSortedChunks` with `[chunk0, chunk1, chunk2]` (`distinct = false` and `distinct = true`).
   - Multi-pass partial merge (`sortedChunks.size() > maxOpenFiles`, e.g., 6 chunks with `maxOpenFiles = 3`) for both `distinct = false` and `distinct = true`, verifying stability across multiple partial merge passes.
   - End-to-end `mergeSort(Iterator<T>)` for single-chunk and multi-chunk (including multi-pass) with both `distinct = false` and `distinct = true`.

## Self-Review Summary

- Verified Java 6 compatibility (no `Integer.compare`, no diamond operator, no lambdas).
- Verified no public API signatures changed and scope is strictly `exmeso-core`.
- Verified `ExternalMergeSort.mergeSort` single-chunk path (`Collections.sort` / `TreeSet`) and `writeInternalSortedChunk` (`Collections.sort`) already match the confirmed contract.
- Removed out-of-scope empty-iterator skipping per owner clarification.
