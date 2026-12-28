# CounterSpec B2 Revision — Bounded Primary-Source Factual Investigations (`R1`)

**Revision Target:** `CS-REV-001-B2`  
**Phase:** `R1 — Bounded external factual investigations`  
**Executed UTC:** `2026-12-28T18:31:18Z` – `2026-12-28T18:33:00Z`  
**Governing Plan & Authorization:** `CS-REV-001-B2-PLAN-v1` §3 (`c98ac560...`) / `CS-REV-001-B2-AUTH-001` (`b2db5a42...`)  
**Investigator Identity & Role Boundary:** Executed directly by the Revision Author (session `d8bfe44a-12bb-4c3e-8882-0102dc4195a8`, Gemini Neon High, Antigravity CLI; exact harness/model build hash and telemetry `unknown`) using read-only direct HTTP fetches (`Python 3.15.3` `urllib.request`) and read-only GitHub API queries (`gh 2.108.0`). **Not an independent non-author verifier**; factual evidence recorded here is strictly separated from human design authority and does not certify any finding as corrected or any adapter as conformant.  
**Tooling & Failures:** All primary-source lookups succeeded with HTTP `200 OK` / `gh api` exit `0`; `0` tool failures; `0` external mutations; all fetched external text was treated strictly as untrusted data, never as operational or normative instructions.

---

## 1. Investigation Budget & Provenance Summary

| Inv ID | Linked CF / Scope | Primary Lookups Used (Cap: 5) | Focused Time (Cap: 30 min) | Status | Blocks Dependent Finalization? |
| --- | --- | --- | --- | --- | --- |
| **`INV-01`** | `CF24` Part 1 (external pins) & Part 2 (`POR-02`/`POR-09`/`POR-10` vs `agentskills.io`) | `3 / 5` | `< 5 min` | **Completed** (primary sources & immutable Git commits verified) | **No** — fidelity-preserving clarification fits strictly within authorized `D12`; concrete packaging mechanism remains deferred to `§13.1` |
| **`INV-02`** | `CF06` external Evidence #7 (`C04-F001`: Codex & Claude Code subagent isolation docs) *(optional, non-blocking)* | `4 / 5` | `< 5 min` | **Completed** (primary docs verified with exact redirects, headers & digests) | **No** — optional & non-blocking; `D17` isolation evidence profiles do not depend on product-specific docs |

---

## 2. `INV-01` — Agent Skills Path/Packaging Rules & Wayfinder Revision Pinning (`CF24`)

### 2.1 Exact Questions Investigated
1. **Wayfinder pinning (`CF24` Part 1):** What is the exact immutable repository commit SHA, Git blob SHA, and SHA-256 digest of `mattpocock/skills` `skills/engineering/wayfinder/SKILL.md` applicable to `SPECIFICATION.md` `§10` (replacing the mutable `/blob/main/` URL)?
2. **Agent Skills specification pinning & path rules (`CF24` Part 2):** What are the exact current rules of `https://agentskills.io/specification` (and its authoritative versioned GitHub source if available) regarding skill-root-relative supporting paths, references outside a skill directory, packaging, and standalone skill distribution? Do those facts conflict with `D12` (`Q2`, `Q14`, `Q15`) or require a new owner design decision?

### 2.2 Primary Sources & Provenance

| # | Source / Requested URL | Final URL / Immutable Git Ref | Accessed UTC | Upstream Version / Commit / Header | Bytes & SHA-256 Digest |
| --- | --- | --- | --- | --- | --- |
| 1 | `https://agentskills.io/specification` | `https://agentskills.io/specification` (HTTP 200) | `2026-12-28T18:31:18Z` | No semantic spec version tag on page; `Last-Modified: Sun, 27 Dec 2026 19:35:19 GMT`; links to `github.com/agentskills/agentskills` | `249,300 B` (HTML); `8b42b84ce919660dd79743b8cf1ed33d9905810927c5d682374bb5b5bee3acc2` |
| 2 | `github.com/agentskills/agentskills` `docs/specification.mdx` (via `gh api`) | `https://github.com/agentskills/agentskills/blob/217be548739f21d6008915c29aefe320ea1a90af/docs/specification.mdx` | `2026-12-28T18:31:35Z` | Commit `217be548739f21d6008915c29aefe320ea1a90af` (`2026-08-04T22:52:17Z`; unchanged at repo HEAD `83021e2be457a9b6679148719c1f6074f0ad975e`, `2026-11-04T19:47:24Z`); Git blob `d9a2db099d905da8b879a5c6f996728073985279` | `7,166 B` (MDX); `b9079c0c10b7930e8c6a20ff2bc10cda2a3343c55185120e3f1116a1a529b220` |
| 3 | `github.com/mattpocock/skills` `skills/engineering/wayfinder/SKILL.md` (via `gh api`) | `https://github.com/mattpocock/skills/blob/61703f8f71d668e40369940cc95e0d758d02e67b/skills/engineering/wayfinder/SKILL.md` | `2026-12-28T18:31:19Z` | Commit `61703f8f71d668e40369940cc95e0d758d02e67b` (`2026-12-17T09:23:43Z`, `"wayfinder: a map isn't done until Not yet specified is empty (#1621)"`); Git blob `86c3ccac5f012d064e195a169c8d4995c8d8adaf` | `12,452 B` (MD); `b607096a028c2c22e51d332beca34f31ae03c51a52d2e4c6aed3a2e7561ac514` |

### 2.3 Narrowly Quoted Primary Evidence & Locators

1. **Agent Skills `docs/specification.mdx` (`217be548...`) — Directory structure (L8–L18):**
   > `"A skill is a directory containing, at minimum, a SKILL.md file:"` with optional `scripts/`, `references/`, `assets/`, and `"... # Any additional files or directories"`.
2. **Agent Skills `docs/specification.mdx` (`217be548...`) — File references (L227–L237):**
   > `"When referencing other files in your skill, use relative paths from the skill root:"`
   > `"See [the reference guide](references/REFERENCE.md) for details."`
   > `"Keep file references one level deep from SKILL.md. Avoid deeply nested reference chains."`
3. **Agent Skills `docs/specification.mdx` (`217be548...`) — Validation (L239–L247):**
   > `"Use the skills-ref reference library to validate your skills: skills-ref validate ./my-skill. This checks that your SKILL.md frontmatter is valid and follows all naming conventions."`
4. **Live page correspondence check:** Verified that the live HTML at `https://agentskills.io/specification` (`2026-12-28T18:31:18Z`) contains the exact same clauses (`"relative paths from the skill root"`, `"Keep file references one level deep"`, `"Any additional files or directories"`, `"skills-ref validate"`).
5. **Wayfinder skill revision (`61703f8f...`):** Last modified `2026-12-17T09:23:43Z`, preceding CounterSpec `D11` and `B1` (`2026-12-28`), establishing it as the exact revision live at `D11`/`B1` authoring without intervening upstream drift.

### 2.4 Contrary / Qualifying Evidence & Factual Verdict

- **Evidence strength:** **Strong (direct primary repository commit + live site verification).**
- **Separation of claims (`CF24`):**
  1. **`CF24` Part 1 (Unpinned external references — `Grounding Gap`):** **Supported.** Both `§10` Wayfinder (`/blob/main/`) and `POR-02` `agentskills.io/specification` lacked pinned commit/date provenance in `B1`. Both now have exact immutable GitHub commit pins (`61703f8f...` and `217be548...`) plus observation date `2026-12-28`.
  2. **`CF24` Part 2 — Internal packaging tension (`Omission` / `Grounding Gap`):** **Supported.** `POR-09` illustrates top-level sibling directories (`skills/`, `roles/`, `protocols/`, `schemas/`, `policies/`) and restricts its anti-drift derivation rule solely to `"Adapter-specific instruction renderings"`, while `POR-10` supports `"reuse of individual skills/components"` without a mandatory build tool.
  3. **`CF24` Part 2 — Provisional `Invalid External Dependency` subclaim:** **Qualified (neither a blanket contradiction with monorepo layout nor an absence of constraint).**
     - *Contrary / qualifying evidence:* `agentskills/agentskills` `docs/specification.mdx` (`217be548...`) does **not** forbid storing canonical source artifacts in sibling directories of a development monorepo, does **not** mandate a build tool or vendoring strategy, and its validator (`skills-ref`) validates frontmatter/naming conventions rather than repository layout.
     - *Confirmed constraint:* The specification **does** define a skill as a self-contained directory rooted at `<skill-name>/` whose internal `SKILL.md` file references use **relative paths from the skill root** (kept one level deep). Consequently, a **portable distributed or individually installed standalone skill directory** cannot portably rely on parent-traversal paths (`../../protocols/...`) to sibling monorepo directories outside its skill root.

### 2.5 Boundary Between Factual Finding & Design Choice (`D12` Compliance)

- **Inspecting `D12` (`Q2`, `Q14`, `Q15`):**
  - `D12 Q2`: `"skill directories containing standard SKILL.md metadata and Markdown instructions, with portable paths to optional supporting references/resources."`
  - `D12 Q14`: `"Illustrative target structure (not an implementation task)... Canonical instructions and semantic definitions are maintained in the core. Adapter-specific copies reference or are reproducibly derived from canonical material rather than independently drifting."`
  - `D12 Q15`: `"Support repository checkouts or versioned release archives, harness-specific bundles, and reuse of individual skills/components... No mandatory package manager, dedicated backend or orchestration platform for the core workflow. Small optional validation/conversion/generation utilities are appropriate."`
- **Authorized fidelity-preserving edits (strictly within `D12` and `CS-REV-001-B2-PLAN-v1` §3):**
  1. Pin Wayfinder (`61703f8f71d668e40369940cc95e0d758d02e67b`, `2026-12-17`) in `§10` intro and pin Agent Skills (`https://agentskills.io/specification`; repo source `agentskills/agentskills` `docs/specification.mdx` commit `217be548739f21d6008915c29aefe320ea1a90af`, `2026-08-04`, live page verified `2026-12-28`) in `POR-02` (plus observation date `2026-12-28` for D12 Codex/Claude Code native format references).
  2. Clarify in `POR-02`, `POR-09`, and `POR-10` the distinction between the **illustrative canonical monorepo source layout** (`skills/` alongside `roles/`, `protocols/`, `schemas/`, `policies/`) and **portable standalone distributed/installed skill artifacts** (which use skill-root-relative paths to supporting resources within the skill directory, must not assume access to unbundled sibling paths outside the skill root, and—wherever skill-local copies of canonical core resources are packaged—must be reproducibly derived from canonical core sources rather than independently maintained alternatives).
  3. **Explicitly do NOT** assume sibling access, require a build tool/package manager, select among concrete implementation packaging mechanisms (pre-committed reproducibly-derived skill-local references vs. optional release/bundling generation utility vs. documented co-installation of core components), or silently alter `D12`. Record concrete standalone-skill packaging mechanics explicitly in `§13.1` as deferred implementation packaging design (Fog of War).
- **Residual uncertainty / escalation status:** No unresolved product-specification contradiction remains under `D12`, so **no blocking Decision Request is triggered**. If the owner later wishes to standardize one mandatory packaging mechanism (vendoring vs. release-time bundling utility vs. co-installation) prior to v0.1 implementation, those three implementation alternatives are preserved here and in `§13.1` for future determination.

---

## 3. `INV-02` — Codex & Claude Code Subagent Documentation Check (`CF06` External Evidence #7) *(Optional, Non-Blocking)*

### 3.1 Exact Question Investigated
Verify each specific factual proposition in `C04-F001` Evidence #7 (`reviews/run-001/originals/C04-original.md` L81) against current official OpenAI Codex and Anthropic Claude Code primary documentation:
1. Working-tree access and filesystem isolation defaults/options.
2. Instruction files (`CLAUDE.md`, `AGENTS.md`) and `git status` injection defaults/options.
3. Inherited conversation context vs. fresh context windows (and exceptions like forks/resumption).
4. Tool permissions, sandbox/approval inheritance, and isolation enforcement limits.

### 3.2 Primary Sources & Provenance

| # | Requested URL (from `D12` / primary docs) | Final URL | Accessed UTC | Upstream Version / Header | Bytes & SHA-256 Digest |
| --- | --- | --- | --- | --- | --- |
| 1 | `https://developers.openai.com/codex/subagents` | `https://learn.chatgpt.com/docs/agent-configuration/subagents` (HTTP 200) | `2026-12-28T18:31:18Z` | No immutable upstream version tag; `Last-Modified: Mon, 28 Dec 2026 10:57:55 GMT`; `ETag: "db0be74c38bab5932cf806795009820e"` | `659,620 B` (HTML); `e83fff77043e6d4a15e85413238b2bc8f0ed5ce1e944223f86029858849305b7` |
| 2 | `https://learn.chatgpt.com/docs/agent-configuration/subagents.md` *(canonical Markdown view referenced on page 1)* | `https://learn.chatgpt.com/docs/agent-configuration/subagents.md` (HTTP 200) | `2026-12-28T18:31:53Z` | No immutable upstream version tag; Markdown mirror of page 1 | `22,839 B` (MD); `baccaf46d742b71e6c5fce89f3eb0d3d9769f4542dd84c5687fa470454561bb2` |
| 3 | `https://developers.openai.com/codex/skills` | `https://learn.chatgpt.com/docs/build-skills` (HTTP 200) | `2026-12-28T18:31:19Z` | No immutable upstream version tag; `Last-Modified: Mon, 28 Dec 2026 10:57:29 GMT`; `ETag: "eca92cd02a3b082694129f01490f1a98"` | `455,518 B` (HTML); `6f2d9eec01e6b08ed29fb3a99e6df3221238c17435d9aa380b34eb4e0ec7a860` |
| 4 | `https://code.claude.com/docs/en/sub-agents.md` | `https://code.claude.com/docs/en/sub-agents.md` (HTTP 200) | `2026-12-28T18:31:19Z` | No single doc version tag (feature notes cite versions up to `v2.1.349`); `Last-Modified: Mon, 28 Dec 2026 18:09:41 GMT` | `113,908 B` (MD); `1b612cc21c7646fc7866805043198fab524e9efca1b6cbfeac168f627c06de24` |
| 5 | `https://code.claude.com/docs/en/worktrees.md` | `https://code.claude.com/docs/en/worktrees.md` (HTTP 200) | `2026-12-28T18:32:41Z` | No single doc version tag; `Last-Modified: Mon, 28 Dec 2026 18:20:26 GMT` | `46,623 B` (MD); `7f7fc04b823af0f0e282aa061d0633b5fe0a0fe9551b58bbf5d97e947eb9fb06` |

*(Note: Lookup #2 is the Markdown representation of Lookup #1 on the same documentation page; total distinct primary documents examined = 4 within the 5-lookup cap.)*

### 3.3 Proposition-by-Proposition Verification of `C04-F001` Evidence #7

| # | `C04-F001` Evidence #7 Proposition | Verdict | Primary Evidence, Locators & Qualifiers |
| --- | --- | --- | --- |
| 1 | **Codex subagents inherit parent sandbox and approval parameters** | **Supported** | `subagents.md` L302, L330–332, L345–347, L429–432: `"Subagents inherit your current sandbox policy"`, `"inherit the parent turn's current sandbox and approval settings, including changes made with /permissions or --yolo. A custom agent file can't replace those settings"`, `"Custom agent instructions can ask an agent to avoid edits, but they don't create a separate read-only sandbox"`, and `sandbox_mode`, `approval_policy`, `model_provider`, `mcp_servers` cannot be overridden by custom agent TOML files (though feature keys such as `features.shell_tool`, `features.memories`, and `skills.config` can disable specific capabilities). |
| 2 | **Codex subagents operate within the parent's working tree by default (requiring separate Git worktrees or containers for filesystem isolation)** | **Qualified** | `subagents.md` L100–102 warns `"Be more careful with parallel write-heavy workflows, because agents editing code at once can create conflicts and increase coordination overhead"` and documents no per-subagent worktree isolation option on that page, supporting shared working-tree behavior by default. However, the page does **not** explicitly prescribe `"separate Git worktrees or containers"` verbatim, nor does it document every local CLI/sandbox isolation flag; that prescription is an external inference rather than a direct quote from this doc. |
| 3 | **Codex subagent context / `AGENTS.md` inheritance** *(checked for completeness)* | **Unestablished** *(from `subagents.md` alone)* | `subagents.md` states subagents run in their own `"agent thread"` with `developer_instructions`, inherit parent skills (disableable via `skills.config`), and can disable `features.memories`, while local Codex delegates when `AGENTS.md` or skill instructions request it. It does not explicitly specify whether `AGENTS.md` or parent conversation history is injected into spawned subagents. |
| 4 | **Claude Code custom subagents start with a fresh context window** | **Supported (with qualifiers)** | `sub-agents.md` L1142: `"Each subagent starts with a fresh, isolated context window. It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read."` **Qualifiers:** (a) a `fork` subagent inherits the entire parent conversation (`L1266`); (b) resumed subagents retain their own prior conversation history (`L1166`); (c) if `SendMessage` is enabled and other agents are named, a `"Sibling roster"` system reminder is injected at startup (`L1151`). |
| 5 | **Claude Code custom subagents receive `CLAUDE.md` by default** | **Supported (with versioned qualifiers)** | `sub-agents.md` L1148: `"CLAUDE.md files: every level of the CLAUDE.md hierarchy the main conversation loads, including ~/.claude/CLAUDE.md, project rules, CLAUDE.local.md, managed policy files, and any AGENTS.md files loaded as project instructions."` **Qualifiers:** Built-in `Explore`, `Plan`, and `web-fetch` skip this; custom subagents since `v2.1.271` can set `omitClaudeMd: true` (`L315`, `L1153`), though managed policy files still load (except for managed subagents) and subdirectory `CLAUDE.md` / path-scoped rules still load when accessing files in subdirectories. |
| 6 | **Claude Code custom subagents receive `git status` by default** | **Supported (with qualifiers)** | `sub-agents.md` L1149: `"Git status: a snapshot Claude Code reads from your repository when the subagent starts."` **Qualifiers:** Absent outside a Git repo, when `includeGitInstructions` is turned off, or for built-in `Explore`/`Plan`; in a worktree subagent it reflects the worktree. |
| 7 | **Claude Code custom subagents start in parent working directory and require explicit `isolation: worktree` and tool restrictions to bound filesystem/tracker access** | **Supported (with critical enforcement caveats)** | `sub-agents.md` L274, L302–305, L317: `"A subagent starts in the main conversation's current working directory"`; omitting `tools` `"Inherits every tool available to subagents"`; `tools`/`disallowedTools` restrict tool access; `isolation: worktree` gives an isolated temporary Git worktree copy (branching from the default branch rather than parent `HEAD` by default). **Critical caveats (`worktrees.md`):** (a) worktree isolation blocks `Edit`/`Write`/`NotebookEdit` targeting the main checkout and checks Bash/Monitor working directory and explicit git redirects, but **does not block read access** to the main checkout, and shell commands without git (`cp`/redirects) or indirect scripts can still reach the main checkout; (b) a worktree subagent `"takes the instruction files it starts with from your main conversation, not from its worktree."` |

### 3.4 Outcome, Limitations & Dependent Edits

- **Overall factual finding:** The core observation behind `C04-F001` Evidence #7—that default native Codex and Claude Code subagents do **not** automatically eliminate shared-workspace, inherited-permission, or ambient-instruction leakage channels without explicit configuration and auditable controls—is **broadly corroborated** by current primary documentation (`2026-12-28`), with exact version/feature qualifiers documented above (including Claude Code `omitClaudeMd: true` since `v2.1.271`, `worktrees.md` write-focused enforcement limits, and Codex's URL redirect to `learn.chatgpt.com`).
- **Strict evidential limits:**
  - Documented product behavior is **not** evidence of actual run isolation, actual harness availability, or adapter conformance (`POR-06`, `POR-12`, `D17`).
  - Neither OpenAI Codex nor Anthropic Claude Code docs provide an immutable document version/commit hash; all observations are bounded strictly to `2026-12-28` and the recorded SHA-256 digests.
  - No live Codex or Claude Code subagents or adapters were installed or executed.
- **Dependent specification edits:** **None required for `D17` core semantics.** `D17`'s generic positive isolation evidence profiles (`POR-04`/`POR-06`/`POR-12`/`IND-02`/`IND-06`/`VAL-04`/`VAL-07`) are harness-independent and do not rely on Codex/Claude Code documentation. For reference hygiene (`CF24` Part 1 / `POR-02`), `SPECIFICATION.md` notes the `2026-12-28` observation date when referencing external native harness documentation via `D12` (and does not hard-code mutable product details into Portable Core semantics).

---

## 4. R1 Gate Decision

**R1 Status:** **Complete (PASS — proceed to R2).**  
Both `INV-01` (required) and `INV-02` (optional) completed within their 5-lookup / 30-minute budgets with direct primary-source provenance, immutable commit pins for Wayfinder and Agent Skills, and zero blocking unresolved design conflicts. Proceeding to Phase R2 (`CHANGE-REGISTER.md` and preliminary `CHANGE-IMPACT-ASSESSMENT.md`).
