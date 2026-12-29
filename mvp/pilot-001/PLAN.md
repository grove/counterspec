# CounterSpec Comparative Pilot 001 — plan

**Date:** 2026-12-29  
**ID:** CS-PILOT-001  
**Frozen CounterSpec MVP:** [`0d7c2771e3e2e493a0b79b0bd81c3b5628ff34d8`](https://github.com/grove/counterspec/tree/0d7c2771e3e2e493a0b79b0bd81c3b5628ff34d8/mvp) ([smoke-test report](https://github.com/grove/counterspec/blob/0d7c2771e3e2e493a0b79b0bd81c3b5628ff34d8/mvp/examples/envcheck/REPORT.md))  
**Records branch:** `pilot/comparative-001`, based on the frozen MVP commit.  
**Status:** Plan established; task recommended, not yet owner-selected or authorized for execution.

## Question and scope

Does CounterSpec's bounded specification-review workflow help a developer deliver a better implementation than a competent ordinary single coding-agent workflow, with less specification-related rework at acceptable total cost? One real task, two independently built candidates, one comparative report. This is an exploratory product experiment, not a benchmark, statistical efficacy claim, B2 validation or production release. The smoke test proved runnable workflow and identified a correction regression, not comparative value. Freeze the MVP skills throughout the experiment.

## Recommended real task (subject to owner approval and preflight)

[grove/exmeso #3 — MergeSortedIterator does not provider stable ordering](https://github.com/grove/exmeso/issues/3). The open issue reports that merging sorted chunk files containing comparator-equal values should respect the order of the supplied files. This is a genuine historical user-reported bug in a small Java external merge-sort library, with an observable behavioral contract and a bounded core-module change. The initial goal is to correct the reported stable-ordering behavior and preserve existing supported sorting behavior, adding regression tests and concise contract documentation where needed; no modernization, unrelated bug fixes or new features.

Candidate baseline: [`e9ff70161658acd6bf9b71844d95a8922159f333`](https://github.com/grove/exmeso/tree/e9ff70161658acd6bf9b71844d95a8922159f333) (observed `master` head). Its Maven parent targets Java 6 and the core module uses JUnit 4.11. Test the unchanged core build in a disposable checkout (e.g. `mvn -pl exmeso-core -am test` with a compatible JDK and Maven); record real tool versions, existing failures and reproducibility. Preflight has not been run. Allow up to 30 minutes of shared setup; if the baseline cannot be exercised without substantial unrelated work, stop and ask the owner to select a different task before either arm starts. Do not modernize an old project to rescue the experiment or treat the setup cost as a treatment effect.

## Before seeing either result

- Owner approves the task, repository access, bounded execution and time/cost tradeoff; no writes to the target repository's default branch or remote are authorized by this plan. Use separate disposable local clones and local branches; retain patch/commit identities. No deployment, issue changes or PRs until separately approved.
- Freeze a concise neutral initial request (based on the genuine issue, not artificially seeded defects), issue text/discussion, exact target commit, common project instructions, visible acceptance examples and permitted context/tools. Both arms get identical starting materials. Keep the plan's evaluator guidance, smoke-test findings, other arm outputs and private acceptance checks out of the product agents' input. The treatment-only agent gets the pinned CounterSpec skills/mandates.
- Owner defines intended behavior and material exclusions before dispatch and seals a small separate acceptance matrix/reference checks (including regressions). Do not give hidden tests/answers to agents; the public task and visible checks must suffice for a competent agent to ask about unresolved intent. Record private reference identity locally; do not publish its content during the run. No large corpus or new infrastructure. An owner or fresh evaluator is independent of both implementation sessions.
- Run arms in parallel if the owner can answer questions separately, otherwise select order by a coin flip and record it; no cross-arm notes, diffs, tests, findings, shared agent memory, or access to the other workspace. Same harness, main model/effort, environment and dependency versions. If impossible, disclose or stop rather than pretending independence.

## Two workflows

| Baseline A (competent ordinary development) | CounterSpec B (frozen MVP) |
| --- | --- |
| Fresh Gemini Neon Medium main session reads the request and repo, clarifies material intent, drafts/assesses a plan, performs one ordinary specification self-review, implements and tests, and conducts ordinary code self-review within the budget. No CounterSpec skills or delegated specialist review. | Fresh Gemini Neon Medium main session runs the pinned review skill: three fresh read-only critics (one Neon Medium, two Helium Medium), seal initial outputs, independent Helium Medium adjudication; human intent answers as required, minimal corrections, fresh eligible verifier (Neon or Helium Medium) and at most one bounded follow-up. Then implement and test with normal code self-review. |

Both main agents may ask questions during any stage and use normal repo tools/tests. The owner replies only to actual questions, separately and consistently against pre-frozen intent; do not relay one arm's discoveries to the other. If a genuinely new material preference arises, record the changed intent, pause rather than silently biasing an arm, and either re-freeze before restarting both or report the comparison as compromised. No manufactured consensus, provisional unapproved material behavior, or unreported blockers. Model diversity alone is not independence.

## Resource boundary

- Same planned allowance per arm: up to 45 aggregate agent-session minutes for specification work (including delegated review, adjudication and correction verification; sum dispatch-to-return durations as an imperfect proxy where available), 45 minutes elapsed for that phase, plus 75 minutes elapsed for implementation, tests and ordinary code review. Record actual elapsed and aggregate session time, human time separately, all model/effort and reported token/cost data. Count setup/evaluation overhead separately. Shared setup is not credited to either arm. High effort and extra rounds are out of scope.
- This is a pragmatic time budget, not an enforceable equal-token or equal-dollar experiment. Stop new calls near the limit, cancel/stop work safely at the limit where supported, record any overrun/incomplete outcome. Neither arm gets extra rescue time; preserve partial evidence. Do not infer telemetry or build a budget enforcement system. Parallel review can reduce wall time while increasing computation; report both, including unknowns. Fairness means matched starting input, ordinary competent comparator, common allowances and transparent actual resource use, not a claim of identical actual spend.
- Use normal owner response time; pause work awaiting answers, log wait separately from active work, and limit calendar interruption honestly. One targeted CounterSpec follow-up is a maximum, not required.

## Independent comparison

Freeze both candidate commits and time/effort records before evaluation. Present the evaluator with neutral labels and the same owner intent, private acceptance checks, original baseline and candidate code; withhold arm identity, review history and cost until correctness grading is recorded (acknowledge that diffs or tests may reveal identity). Run identical existing and independent acceptance/regression checks in equivalent environments. Evaluate intent fidelity, omitted/out-of-scope behaviors, material defects and regressions; distinguish observed failures from hypotheses, untested cases and unknowns. No self-generated test count or self-assessed finding substitutes for this evaluation. Only after grading join workflow records and compare rework, substantive verified corrections, duplicate/unsupported findings and human interaction.

| Primary outcomes | Secondary/explanatory outcomes |
| --- | --- |
| Independently satisfactory delivered behavior; material defects/regressions; specification-related implementation rework; end-to-end time and observed cost/human effort. | Grounded actionable findings, duplicates, unsupported claims, decisions asked/resolved, correction verification and repair regressions; ordinary tests, actual model/config and limitations. |

Record concrete observations and comparable units; attribute rework to specification defects only with documented evidence (e.g. correction after implementation, changed test/contract due to clarification), count pre-implementation corrections separately. Do not equate finding volume with value. Record missing telemetry as unknown. If both deliver equally satisfactory behavior, compare time, human friction and cost; if one materially better, describe the actual defect avoided or remaining and its resource tradeoff. If baseline is better, say so. If both blocked, evidence incomplete or costs unobservable, avoid false certainty. No numerical composite score, new process gate or broad generalization.

## Handoff and next decision

Use a single concise `mvp/pilot-001/REPORT.md` on the records branch after execution, with input identities, anonymized comparison/independent results, run artifacts or patch references, model and effort actuals, budget/overruns, metrics, design limitations (one task, shared model family/harness, imperfect blinding, unknown cost) and a recommendation: simplify, iterate, continue, or stop. Preserve minimal actual evidence; do not publish private reference answers or third-party materials without approval. Only reopen deferred design questions #35–#40 if a concrete reproducible failure or practical blocker warrants a minimal remedy with owner approval.

Protect CounterSpec `main` (`735fe2edecf25eab42434453e74aaa6bcdc985ff`), `revision/run-001-b2` (`0d5f1b65ce5288f58a03a6b2c26c88406a1e67da`), `review/run-002-b2` (`4db079b3691bca9027052a386141447d92d6aa7f`) and `mvp/experimental-v0.1` (`0d7c2771e3e2e493a0b79b0bd81c3b5628ff34d8`). No B3, policy changes, gate evaluation, risk acceptance, architectural expansion, merges or force-pushes. The Wayfinder map stays open for the actual pilot and owner decision. Task candidate and resources require owner confirmation before execution; no separate heavy authorization ritual.
