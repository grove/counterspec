# CounterSpec Adjudication — `pilot-001/arm-b`

## 1. Adjudication Metadata

- **Adjudicator role:** Independent, fresh, read-only CounterSpec non-author adjudicator (`mvp/skills/adjudicate/SKILL.md`)
- **Adjudicator session ID:** `266ec212-3398-4583-892f-7b72b3ed4e74`
- **Target frozen brief:** `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md`
  - **Frozen SHA-256:** `29a05c1a9c9422f40d6db3a0199344107e4d9b75e7ed3c9e1436ddd4511ec444`
  - **Baseline commit:** `e9ff70161658acd6bf9b71844d95a8922159f333`
- **Authorized inputs read:**
  - `/Users/grove/projects/counterspec/mvp/skills/adjudicate/SKILL.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/BRIEF.frozen.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/PUBLIC_BRIEF.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/reviews/manifest.md`
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/reviews/critic-1-intent.md` (`C1-01`..`C1-03`)
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/reviews/critic-2-consistency.md` (`C2-01`..`C2-04`)
  - `/Users/grove/projects/counterspec/mvp/pilot-001/arm-b/reviews/critic-3-implementability.md` (`C3-01`..`C3-04`)
  - Read-only source inspection in `/Users/grove/projects/cs-pilot-001/arm-b/exmeso-core`:
    - `src/main/java/org/geirove/exmeso/MergeSortedIterator.java`
    - `src/main/java/org/geirove/exmeso/ExternalMergeSort.java`
- **Eligibility & harness limitations:**
  - Read-only adjudication; no builds, tests, or Docker Maven runs were executed.
  - Modules outside `exmeso-core` (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`) were not inspected.
  - All three critics and this adjudicator ran under the same orchestrator harness. No owner clarification replies or external issue comments were present in the authorized inputs.
  - Every original critic finding ID (`C1-01`..`C1-03`, `C2-01`..`C2-04`, `C3-01`..`C3-04`) is preserved traceably in the table below.

---

## 2. Actionable Findings Table

| Adj ID | Source IDs | Category | Claim & evidence / counterexample | Consequence | Proposed minimal repair or human question | Outcome | Dissent / Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ADJ-01` | `C1-01, C2-01, C3-01` | Decision question | `BRIEF.frozen.md` §3.1.2 instructs wrapping each input iterator `I` unconditionally without specifying whether `!iter.hasNext()` entries are skipped, while §4.1 explicitly leaves empty-iterator / empty-chunk-file handling open. Verified in code: `MergeSortedIterator.java` lines 23 and 33 insert all `iters` without checking `hasNext()`, and lines 44–45 / 58–59 call `iter.next()` unconditionally after `pq.poll()`; `ExternalMergeSort.java` line 322 (`readNext()`) sets `this.next = iter.hasNext() ? iter.next() : null;` and line 344 (`ChunkFile.compareTo`) runs `comparator.compare(next, o.next)`. Passing `[emptyChunk, chunk1]` throws `NullPointerException` for standard comparators; passing a single empty iterator throws `NoSuchElementException`. Section 5 has no acceptance test for empty iterators/chunks. | Implementers will diverge between skipping empty iterators (changing existing behavior without owner approval) and preserving crashes on empty chunks/iterators. | **Owner question:** Should `MergeSortedIterator` skip input iterators where `!iter.hasNext()` when populating the internal `PriorityQueue` (while still closing every iterator in `iters` inside `close()`), or preserve the existing non-empty iterator precondition and document it in Javadoc? | `Needs human intent` | Unanimous across all 3 critics. Minor line-number correction: `C2-01` cited `ExternalMergeSort.java` lines 299/322 and `C3-01` cited line 336; actual lines in baseline commit are 322 (`readNext`) and 344 (`compareTo`). Substance fully verified. |
| `ADJ-02` | `C1-03, C2-02` (§4.2), `C3-02` | Decision question | `BRIEF.frozen.md` commits to "retain first occurrence" tie-breaking under `distinct = true` as mandatory requirements/tests (§3.1.5, §5.2, §5.3, §5.5), while §4.2 simultaneously flags that exact intent as unconfirmed. `PUBLIC_BRIEF.md` (Clarification Policy) explicitly lists *"tie-breaking semantics under `distinct = true`"* as a detail requiring owner confirmation. Verified in code: `ExternalMergeSort.java` line 59 sets `private boolean distinct = true;` as the default mode, and line 169 (`TreeSet`) retains the first occurrence in single-chunk `mergeSort`. | Building against §3.1.5 / §5.2 / §5.3 / §5.5 before owner confirmation risks implementing the wrong deduplication semantics (first-wins vs. last-wins) for the default `ExternalMergeSort` configuration, causing rework of code, Javadoc, and tests. | **Owner question:** When `distinct = true` and multiple elements compare equal under `Comparator<T>`, should `MergeSortedIterator` and `ExternalMergeSort` retain the **first** occurrence in `iters` / `sortedChunks` / input order (matching single-chunk `TreeSet`), or the **last** occurrence? | `Needs human intent` | Unanimous across all 3 critics. `C2-02` bundled §4.2 and §4.3 together; split traceably into `ADJ-02` (§4.2) and `ADJ-03` (§4.3). |
| `ADJ-03` | `C1-02, C2-02` (§4.3), `C3-03` | Decision question | `BRIEF.frozen.md` §3.2.3 prescribes a concrete prefix-prepend partial-merge implementation (`result = [mergeSubList(headList), ...tailList]`) while §4.3 simultaneously leaves both order preservation and the prepend strategy unconfirmed vs. a balanced pass-by-pass merge. Verified in `ExternalMergeSort.java` lines 255–281: `partialSubMerge` computes `chunksToMerge = Math.min(Math.max(2, chunks - config.maxOpenFiles), config.maxOpenFiles)` and currently appends `mergeSubList(headList)` after `tailList`. Prepending the merged file back to index `0` causes the growing index-0 file to be re-read and re-written on every subsequent pass ($O(M^2)$ I/O when $M \gg \text{maxOpenFiles}$). `PUBLIC_BRIEF.md` explicitly cites *"multi-pass partial merges"* as a detail requiring owner confirmation. | Implementers face a conflict between shipping $O(M^2)$ disk I/O per §3.2.3 or deviating to implement a balanced adjacent-window merge without owner approval. | **Owner question:** For multi-pass partial merges (`sortedChunks.size() > config.maxOpenFiles`), is preserving `sortedChunks` order required, and if so, is the minimal prefix-prepend strategy (`result = [mergeSubList(headList), ...tailList]`, $O(M^2)$ I/O) acceptable, or must `partialMerge` use a balanced order-preserving merge (e.g., merging consecutive windows of size `maxOpenFiles` per pass)? | `Needs human intent` | Unanimous across all 3 critics. |
| `ADJ-04` | `C3-04` | Supported defect | `BRIEF.frozen.md` §3.1.2 prescribes wrapping iterators in an entry-backed `PriorityQueue` with a comparator, without specifying `Math.max(1, iters.size())` for `initialCapacity`, and §5 lacks an empty-`iters` regression test. Verified in `MergeSortedIterator.java`: the 3-arg constructor (line 23) currently uses `new PriorityQueue<I>(iters)` (which accepts an empty collection), while the 4-arg constructor (lines 31–32) explicitly guards `int initialSize = Math.max(1, iters.size());`. In Java 6, `new PriorityQueue(0, comparator)` throws `IllegalArgumentException`. Furthermore, `ExternalMergeSort.mergeSortedChunks(Collections.<File>emptyList())` routes through the `else` branch of `mergeSortedChunksNoPartialMerge` (lines 225–237) into the 3-arg constructor. | Refactoring the 3-arg constructor to pass `iters.size()` directly breaks empty-collection construction with `IllegalArgumentException`, regressing existing supported behavior. | In §3.1.2, explicitly require `int initialSize = Math.max(1, iters.size());` for **both** constructors. In §5, add a regression check verifying that both constructors return an iterator with `hasNext() == false` when given an empty `Collection`. | `Accept for repair` | Raised solely by Critic 3; verified directly in source. Pure compatibility safeguard within authorized intent. |
| `ADJ-05` | `C2-03` | Supported defect | `BRIEF.frozen.md` §3.1.2 replaces `new PriorityQueue<I>(iters)` with an entry comparator that always falls back to `((Comparable<I>) a.iter).compareTo(b.iter)` when `icomparator == null`. Standard Java `PriorityQueue(Collection)` inspects whether the input collection is a `SortedSet` or `PriorityQueue` and reuses its comparator if present. | A caller passing a `SortedSet<I>` (e.g., `TreeSet` with custom comparator) or `PriorityQueue<I>` to the 3-arg constructor would silently change primary ordering or throw `ClassCastException` if `I` does not implement `Comparable<I>`. | In §3.1.2, either preserve `PriorityQueue(Collection)` comparator inheritance when `icomparator == null` (checking `iters instanceof SortedSet` / `iters instanceof PriorityQueue`), or explicitly document in §3.1.2 and Javadoc that the 3-arg constructor always uses `I`'s natural ordering (`Comparable<I>`) per the existing inline comment on line 23 (`// NOTE: C must implement Comparable<C>`). | `Accept for repair` | Raised as a formal finding by Critic 2 and also noted as a limitation by Critic 3 (§3). Preserving comparator lookup is strictly more backwards-compatible; clarifying the contract explicitly removes the hidden behavior change without expanding scope. |
| `ADJ-06` | `C2-04` | Supported defect | `BRIEF.frozen.md` §3.2.3 states *"guaranteeing strict chunk-order preservation across any number of partial merge passes"* without qualifying the pre-existing precondition `config.maxOpenFiles >= 2`. Verified in `ExternalMergeSort.java` lines 239–260: when `maxOpenFiles == 1` and `chunks >= 2`, `chunksToMerge = Math.min(Math.max(2, chunks - 1), 1) = 1`, so `result.size()` never shrinks and `partialMerge` loops indefinitely. | Overstates termination guarantees in the brief (and risks misleading Javadoc). Actual validation/fixing of `maxOpenFiles < 2` is a pre-existing issue outside task scope. | Qualify §3.2.3 (and any added Javadoc) with the precondition `(assuming config.maxOpenFiles >= 2)` without expanding implementation scope to reject or fix `maxOpenFiles < 2`. | `Accept for repair` | Raised as a formal finding by Critic 2; also noted by Critic 1 (§3) as pre-existing / out of scope. Smallest safe fix is wording qualification only. |

---

## 3. Summary of Proposed Minimal Brief Edits

The following minimal edits apply **only** to `Accept for repair` items (`ADJ-04`, `ADJ-05`, `ADJ-06`) within authorized intent. No edits are proposed for `Needs human intent` items until the owner replies.

1. **§3.1.2 (`ADJ-04` — Java 6 `PriorityQueue` capacity):** Add:
   > Initialize the internal `PriorityQueue` with `initialSize = Math.max(1, iters.size())` in **both** constructors (preserving Java 6 compatibility when `iters` is empty, since `PriorityQueue(0, comparator)` throws `IllegalArgumentException`).
2. **§5 (`ADJ-04` — empty-`iters` acceptance check):** Add an acceptance check confirming that both `MergeSortedIterator` constructors return an iterator with `hasNext() == false` (and no `IllegalArgumentException`) when passed an empty `Collection`.
3. **§3.1.2 (`ADJ-05` — 3-arg constructor `SortedSet`/`PriorityQueue` comparator behavior):** Clarify the fallback when `icomparator == null` so the brief does not silently alter existing `PriorityQueue(Collection)` semantics: either note that `SortedSet`/`PriorityQueue` comparator inheritance is preserved when `icomparator == null`, or explicitly document that the 3-arg constructor requires `Comparable<I>` natural ordering matching the existing inline comment.
4. **§3.2.3 (`ADJ-06` — `maxOpenFiles >= 2` precondition):** Qualify the parenthetical note to read:
   > *(assuming `config.maxOpenFiles >= 2`; input validation for `maxOpenFiles < 2` is pre-existing and out of scope).*

---

## 4. Unresolved Blockers & Human Decisions Required

### Blocking (must be answered by the owner before affected build/test work is finalized)

1. **`ADJ-01` (`C1-01, C2-01, C3-01`) — Empty iterators / empty chunk files (§4.1):**
   - Should `MergeSortedIterator` skip input iterators with `!iter.hasNext()` when populating the `PriorityQueue` (while still closing all `iters` in `close()`), or leave empty-iterator behavior unchanged and document non-empty iterators as a caller precondition?
2. **`ADJ-02` (`C1-03, C2-02, C3-02`) — `distinct = true` tie-breaking semantics (§4.2):**
   - Because `distinct = true` is the default in `ExternalMergeSort`, confirm whether equal-key deduplication should retain the **first** occurrence (earliest iterator/chunk, earliest position within it; matches single-chunk `TreeSet`) or the **last** occurrence.
3. **`ADJ-03` (`C1-02, C2-02, C3-03`) — Multi-pass partial merge strategy (§4.3):**
   - Confirm whether preserving `sortedChunks` order across multi-pass partial merges (`sortedChunks.size() > config.maxOpenFiles`) is required, and if so, whether the minimal $O(M^2)$ I/O prefix-prepend strategy (`result = [mergeSubList(headList), ...tailList]`) is acceptable or whether a balanced order-preserving merge is required.

### Non-blocking / Out-of-scope Notes

- **Single-chunk `distinct = true` in `mergeSortedChunksNoPartialMerge`:** Explicitly marked out of scope in `BRIEF.frozen.md` §2. When adding Javadoc under §3.4, do not overstate deduplication guarantees for the 1-chunk path.
- **`maxOpenFiles < 2` infinite loop in `partialSubMerge`:** Pre-existing behavior; not introduced by this task. Handled via wording qualification in `ADJ-06` rather than scope expansion.
- **Uninspected sibling modules (`exmeso-jackson`, `exmeso-kryo`, `exmeso-msgpack`):** Callers outside `exmeso-core` were not inspected; any downstream assumptions about empty chunks, `SortedSet` inputs, or `distinct = true` tie-breaking remain unverified.
