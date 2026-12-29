# Task Brief: Exmeso #3 — Stable Ordering in `MergeSortedIterator` / `ExternalMergeSort`

**Repository:** `grove/exmeso`  
**Target baseline commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`  
**Module in scope:** `exmeso-core`

## Reported Issue

Source: [grove/exmeso #3](https://github.com/grove/exmeso/issues/3) — *MergeSortedIterator does not provider stable ordering* (opened by `jhorstmann`, 0 comments):

> When multiple `ChunkFile`s contain values that compare equal, I would expect the `mergeSortedChunks` method to respect the order of the files in the `sortedChunks` parameter. Instead the `MergeSortedIterator` uses a `PriorityQueue` which does not guarantee a stable ordering.

## Goal

Correct the reported stable-ordering defect in `exmeso-core` while preserving existing supported sorting behavior. Add focused regression tests and concise contract documentation (e.g., Javadoc) where helpful.

## Constraints

- Scope is strictly limited to `exmeso-core`.
- Preserve Java 6 source/target compatibility (`pom.xml` must not be modernized; no changes to other modules).
- No unrelated bug fixes, refactorings, or new features outside the reported issue.
- Work only in your assigned local Exmeso clone on your local branch. Do not push to any remote, open PRs, or modify GitHub issues.

## Visible Acceptance Examples

1. **Equal values across multiple sorted chunks (`distinct = false`):**
   Given sorted chunk files `[chunk0, chunk1, chunk2]` where each chunk contains values that compare equal under the supplied `Comparator<T>` (for example, pairs `(key, sourceTag)` compared only by `key`), merging them must emit equal values from `chunk0` before `chunk1`, and `chunk1` before `chunk2`, while keeping non-equal values in sorted order.
2. **Existing tests:**
   Existing `exmeso-core` tests (`ChunkSizeIteratorTest`) must continue to pass without modification.

## Build & Test Environment

Run tests in your assigned local clone using the preflight-verified Docker Maven environment:

```bash
docker run --rm \
  -v <YOUR_CLONE_PATH>:/work \
  -v <YOUR_M2_CACHE>:/root/.m2 \
  -w /work \
  maven:3.9-eclipse-temurin-11 \
  mvn -B -pl exmeso-core -am test
```

## Clarification Policy

If any behavioral detail or edge case is not settled by the issue and codebase (for example, tie-breaking semantics under `distinct = true`, multi-pass partial merges, direct `MergeSortedIterator` callers, or public API constraints), do not guess silently—send concise, concrete clarification questions to the coordinator and wait for the owner's answer before finalizing your specification or implementation.
