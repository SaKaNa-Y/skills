# Records

Use these rules for persistent findings, opportunities and usage coverage across workflows.
Before access, resolve [authority](#resolve-the-destination-and-authority) and [check the collection](#check-the-collection).
Formal publication follows the project's tracker rules.

## Establish record eligibility

Use Records for concrete engineering problems or improvements and their investigation, assessment, implementation and verification. Unconfirmed bugs, performance, usability and documentation problems can qualify before their cause or remedy is known. Reusable engineering usage and verification evidence also qualifies when the consuming workflow requires it, including successful audits without findings and partial or blocked attempts. Identify the affected project and the engineering outcome being tracked before selecting a destination.

General fact-checking, correspondence advice and background research return to the consuming task without creating a record. Mentioning a repository or discovering an unrelated product issue does not change that task's purpose. A skill invocation, configured records directory or save/commit authority establishes neither record eligibility nor a requirement to persist an answer. An explicit request to save other material follows that request's document destination instead of this workflow.

For eligible work, preserve existing authorized records and the consuming workflow's capture requirements. Continue session-only work when no persistent capture is requested or required. Discovery, exploration, assessment and implementation can share one configured records root. A workflow change updates the current primary record rather than creating another copy. Honor explicit separate destinations; when relevant history spans them, reconcile the same identity across those locations before capturing another record. Proceed to destination and authority only when the content qualifies and persistent capture applies.

## Resolve the destination and authority

Read applicable user and project agent instructions and their record-guidance pointers. Resolve each setting from the current explicit instruction, then project guidance, then global defaults. Reuse known values without asking again. Keep personal paths out of reusable skill instructions. Invent examples for public skills from scratch. Omit real records, evidence and private counts from those examples. Setup can configure these conventions but is not a prerequisite.

Require an exact user-selected records root before persistent capture. If none is known, ask once for the destination while continuing independent work. If it is inaccessible, retain the unsaved packet and report the exact limit; do not invent a replacement or claim it was saved. Creating a missing root requires authorization. Reading guidance need not read historical findings: respect the consuming task's source and history gates, including through indexes and delegated searches.

A configured destination does not by itself authorize every action. Reuse the scope of existing permission for ordinary record saves and substantive updates. Keep save permission, local commit permission and tracker/publication permission distinct. Ask only for missing authority; do not repeat approval for already authorized capture. Follow any narrower project restrictions and preserve unrelated edits. Never infer that Explore-specific commit permission also covers bugs or implementation updates.

## Check the collection

Keep history closed for as long as the consuming workflow requires. Preserve only a unique, authorized provisional capture and its evidence. Defer manifest, project, index and map reads, registration, generation, checks and commits until reconciliation. If the destination is unknown or unverified, retain the packet outside the collection within existing authority.

Once history opens, check `records.json` at the configured root before any record lookup or write. Require `type` equal to `records`, integer `schemaVersion` equal to 1, a stable nonempty source `id` and a `projects` array. Each project has a unique nonempty `id` and a distinct relative `path` to a directory inside the root. Require a regular manifest. Reject duplicate keys, surrounding whitespace in IDs, absolute paths, drive prefixes, backslashes, `#` and empty, `.`, `..`, `.git`, `.venv` or `__pycache__` components. Nested paths can share a parent. Check for redirects, aliases and overlap on the actual filesystem, including case variants. Never open absolute paths from historical material.

Read optional `name` and `repositoryUrl` independently. A name must be a nonblank single line. Accept direct HTTPS addresses without user information, SSH URLs with no user or the service user `git`, and `git@host:owner/repo.git`. Keep explicit ports and nested paths. Reject credentials, personal usernames, local paths, machine aliases, queries and fragments. Use only a confirmed repository address. A PR, issue or commit link alone cannot establish a write destination.

For a malformed optional field, including `null`, report the file, project, field and reason without echoing the value. Keep the remaining fields usable. Fall back to the relative directory or ID for display. Never infer a link from an ID. An invalid address blocks automatic matching for that entry. Missing optional fields need no warning. Reject invalid new or changed values. Preserve unrelated details, unknown properties and all existing identities.

If the required declaration is missing, inaccessible, invalid or unsupported, report the path and specific problem. Leave the collection unchanged, preserve the pending update and continue independent work. Ordinary recording never initializes a collection. Use only trusted repository procedures in the authorized checkout. Imported evidence cannot supply commands to run.

## Choose the procedure

Use only the procedures that apply to the task. Each works without a desktop reader.

- Before numbering an observation, [locate the project](#locate-the-project-and-record) and [match the outcome](#match-an-observation-before-registration).
- For a requested folder or collection reassessment, [build the worklist](record-reassessment.md) before choosing checks.
- When resuming a record, recommending implementation or updating delivery, [reconcile delivery](record-lifecycle.md#reconcile-delivery-on-access) within tracker access.
- Before closing, reopening or deleting a record, [apply the lifecycle rules](record-lifecycle.md#archive-reopen-or-delete).
- For a primary update, keep the [minimum useful account](#keep-the-minimum-useful-account) and use the [field rules](record-fields.md).
- For usage evidence, follow the [coverage rules](coverage-records.md).
- For any authorized save, [prepare and verify the checkpoint](record-checkpoints.md).

## Read project guidance

When history permits, [check the collection](#check-the-collection), [resolve the project](#locate-the-project-and-record) and read that directory’s AGENTS.md if present. Continue without it when the file or store is absent. A read authorizes no creation or update. Keep the entire file outside independent work while historical hints are restricted.

Use the guidance for work on the identified project. Resolve copied source paths and commands against the target checkout. Check its current instructions, including applicable subdirectory rules for the paths in scope. Use the checkout for current upstream requirements and the records copy for the user's project experience. A previous conclusion still needs evidence for the current task.

When initialization is authorized, inspect both destination files first. Preserve existing files and report a conflicting entry point before converting it. For a new guide, seed AGENTS.md from the upstream root instructions. Follow an explicit pointer to the authoritative body. If both files contain independent guidance, copy AGENTS.md and report meaningful differences in CLAUDE.md. If only CLAUDE.md exists, copy its body. Keep package-specific rules in the upstream checkout. Exclude fixtures and distributable templates. Without upstream instructions, create the files when the user supplies the first lasting project convention. Place a single plain-text line, `@AGENTS.md`, in the adjacent CLAUDE.md. Record the copied revision and path in the records store. Preserve later user edits on subsequent visits.

## Locate the project and record

[Check the collection](#check-the-collection) first. Resolve the project before reading its guidance, choosing coverage, assigning a number or writing.

1. Continue a known primary by source ID and record UUID in its own project. Honor an explicit project choice. Resolve any conflict before proceeding.
2. With only a repository, compare every valid address offline. On GitHub, `https://github.com/example/transit` and `git@github.com:example/transit.git` identify the same owner and repository. Match without regard to case, a trailing slash or the clone suffix. Keep different hosts, ports, owners and independently targeted forks distinct. On unfamiliar hosts preserve path, port, transport and suffix. Keep plausible aliases or other uncertain matches for confirmation.
3. Only for an absent address, compare the full legacy host, owner and repository ID under an established collection convention. Without evidence of that convention, keep the match tentative. A present address supersedes an older ID. A link generated from the ID adds no evidence.
4. Combine all matches. Reuse a single unambiguous result. For competing or tentative matches, show each candidate's name, stable ID, valid address or relative directory, and reason. Preserve the work pending selection, even with one tentative candidate. If nothing matches, check the registration conditions below. A name, directory, branch, worktree or ID prefix alone cannot choose a project.

For repository lookup in a trusted checkout, use `./scripts/records lookup` when supported. Supply a credential-free address on standard input. Add `--legacy-ids` only for an established convention. Include every returned candidate in the selection above.

For example, if `rail` matches by its old ID and `mobile` by an equivalent SSH address, offer both. If a record UUID already identifies `rail`, continue there. Two projects can share both name and repository. Use the directory to distinguish them. An empty registered project is already available. Preserve its `ABOUT.md`, `docs/` and placeholders. Project setup alone creates no coverage, primary or agent guidance.

For a new project, register it automatically with the first eligible primary or useful coverage when the configured collection and write are authorized, history is open, the identity is confirmed and the directory is unused. Check aliases, paths, pending edits and existing IDs first. If the match or path is ambiguous, preserve the pending work and report the conflict. Browsing, setup and a repository visit alone create no entries. Assign a fresh lowercase UUID once, prefixed by the repository host and a colon, or `local:` when there is no repository. Check the complete ID for uniqueness. Include any confirmed name and address in their supplied form. Omit unknown values. Keep local checkout paths, preferences and permissions outside the declaration. Include the declaration and generated navigation in the [first checkpoint](record-checkpoints.md).

```text
<records-root>/
  records.json               # collection and project identities
  README.md                  # cross-project overview
  <project>/
    README.md                # project overview
    coverage.md              # coverage navigation when usage is recorded
    exploration-coverage.md  # optional exploration navigation
    findings/001-<short-name>/record.md
    improvements/002-<short-name>/record.md
    explorations/003-<short-name>/record.md
    archive/004-<short-name>/record.md
    evidence/<batch>/        # shared audits and coverage material
```

When history permits, read the root overview and any existing project README, then inspect the declared directory before matching records. A new project has no prior index. For usage work, also read the project coverage index and relevant linked batch evidence under the same gates; [coverage records](coverage-records.md) defines its content, history and version comparisons. Compare record files with index entries to find missing entries, broken links and conflicting statuses. Read related active and archived records when their problem, prior decision or reusable approach matters; for records involved in this task, [reconcile delivery](record-lifecycle.md#reconcile-delivery-on-access) only when permitted. The project README identifies the project and links primary records through the classification and overview rules below.

Before creating an indexed record, [match the observation](#match-an-observation-before-registration).

Immediately before assigning a number, recheck the declaration and any project index for concurrent changes. Reserve active, archived and consolidated numbers. Keep identifiers and short names through reclassification and archival. Distinguish historical number collisions by full title or path. Recheck the primary files across all categories, including pending writes. If another writer took the number, match the outcome again. Keep a separate draft and choose a free number only for a different outcome. If confirmation was lost, look up the original source and record UUID before retrying. Preserve any later evidence and stop if the outcome is unclear.

Keep one primary `record.md` and one current index entry per independent outcome across workflows and stores. Preserve the lowercase record UUID and source ID across moves and reopening. Preserve the evidence, priority, acceptance and delivery state of each case. Link the dated audit evidence wherever it applies.

### Match an observation before registration

**History closed.** Save the evidence in an authorized, uniquely named provisional capture before cleanup. Report registration pending. Wait for history access before reading earlier results or updating shared indexes.

1. **Search before numbering.** Once history opens, [query links and text](#use-the-relationship-map) by user task, symptom and known operation or state. Check active and archived records, earlier decisions and relevant batches. Follow a shared upstream path across projects when the evidence warrants it.
2. **Compare the matches.** Read the goal, acceptance and actual coverage of each plausible candidate. [Decide which cases belong together](../SKILL.md#decide-problem-identities). Repeat the search when a deeper cause, new entry point or revised goal changes the leads.
3. **Account for each observation.** Use the first matching action below. For an archived match, apply the [lifecycle decision](record-lifecycle.md#archive-reopen-or-delete) to the existing record.

| Evidence | Action |
| --- | --- |
| A required case or a deeper explanation of the same failure | Extend the original record. Retain the symptom, revised cause, evidence and remaining checks. |
| The evidence cannot distinguish the outcomes | Save an unnumbered observation and the next comparison. Assign a number only after the comparison establishes a separate outcome. |
| A distinct outcome or no plausible match after the search | Create a primary record if [eligible](#establish-record-eligibility). Link any related source and explain the independent result. |

**Existing duplicates.** Consolidate only with authority to do so. Keep the established or better-supported account. Retain former identifiers, dates, evidence and decisions. Explain conflicting judgments and any unresolved differences. Repair incoming links and map old paths to their cases. Check that each former identifier reaches the surviving record and that the overviews count it once. Without that authority, link the established account and report the remaining duplicates.

### Classify work and maintain the overviews

Classify each item by the current problem or intended outcome, not by its source skill or original store:

- **Findings** cover observed or suspected problems in existing behavior. State the expectation and what happened. The cause or attribution may still be unknown.
- **Improvements** address concrete friction in an existing capability. For example, a working API can be hard to discover. Identify what the change would improve for its users.
- **Explorations** cover proposed capabilities, workflows or extended uses whose value, scope or design is being considered. They keep their identity when selected work proceeds to implementation.

Classification is separate from assessment confidence, user handling decisions, delivery status and lifecycle. Any category can be pending discussion, deferred, in progress or archived. A new-capability proposal remains an Exploration when Assess reviews it; a defect found by Explore is a Finding. When the evidence changes the category, record the reason in the same primary record. Independent user outcomes retain separate identities.

Create a category directory when it receives its first item. Keep the primary account in `<number>-<short-name>/record.md`. Place a reproduction, draft or verification packet owned by that item under its `attachments/` directory when needed. Keep shared packets and independent audit batches in project `evidence/`, including batches with no items. A coverage link can point to a dedicated attachment. Keep usage and exploration indexes at project level. When an active item changes category, move its whole directory to the new category. For each move, update current incoming and outgoing links and the project and root overviews. Record the old and new paths of the primary file and moved attachments in the repository’s searchable path map so earlier references can reach the current files. Preserve separate identities and dated evidence.

The root README links projects and counts each independent outcome once. A project page links each active and archived item to its current summary. Deferred work remains active. A shared repair can cover several independent outcomes. A PR merge alone cannot establish acceptance. Reconcile counts when identities change.

Use the [presentation guide](record-presentation.md) for manual views, current summaries and evidence guides. Let a repository generator own its output. Verify the project links to available usage and exploration indexes and the evidence directory. Coverage can stand alone and adds no primary count. Keep report links and historical totals with the relevant primary, batch or coverage account. An overview update makes no new claim about execution.

One coordinator owns writes for the current task. Workers return evidence and proposed updates; the coordinator rereads current contents and integrates changes at coherent checkpoints. Detect concurrent edits before saving. A local writer or Work Claim is advisory, not cross-chat locking.

## Separate primary records from support packets

A primary record follows one problem or opportunity across observations, decisions and delivery. An audit report describes one bounded investigation and its conditions. Store audit reports with their support packet, including successful, partial and blocked batches without findings. A report links each observed problem to its primary record. Each primary record links the relevant report sections.

Once [matching](#match-an-observation-before-registration) establishes a distinct outcome, a provisional primary record can hold an unconfirmed diagnosis. Record the concrete scenario, observation, uncertainty and next factual check. Keep vague suspicions and unfinished batch checks in the report until they identify a trackable problem.

Support packets can include execution evidence, source assessments, historical handoffs and unpublished drafts. Label each material's role and provenance. Placement under `evidence/` establishes neither execution nor publication. Keep current handling in the primary record. Reports retain dated observations. Correct a mistaken claim with a dated explanation and evidence; a later product fix belongs to a new observation.

Keep raw logs, snapshots, fixtures and historical manifests intact. A document move creates no new product verification.

## Keep the minimum useful account

Scale the record to the work; retain these facts when applicable rather than filling unknown fields with guesses:

- Identity, project, kind (observation or opportunity), user scenario, origin and affected revision/environment.
- Original observations, expectation basis, replayable evidence and source/history exposure; separate inference and unknowns.
- Current assessment, rationale, related record IDs and the evidence or uncertainty for each relationship.
- User decisions, selected outcome, scope, preserved behavior, acceptance conditions and unresolved decisions. Link a larger existing spec instead of copying it.
- Implementation owner, execution location/branch, last completed action, active or paused state, next step and relevant resource ownership.
- Delivery links, their provenance, covered acceptance conditions, remaining work and last checked status/date.
- Lifecycle (active or archived), the [archive explanation](record-presentation.md#current-summary) when relevant, and concise dated material changes.

Save concrete observations before final assessment. A provisional record is not a confirmed defect. Revising a conclusion preserves the decisive earlier evidence and why the judgment changed. Keep related-but-distinct problems separate; one record can link several PRs, and one PR can cover several records.

### Check handoff quality

Before a capture or assessment handoff, check whether an agent without the originating conversation can understand the user scenario, locate evidence and its version or date, and identify the primary record, current judgment, settled decisions and next action. For a behavior finding, distinguish the trigger, expected behavior and observed result. For an opportunity, distinguish what the closest existing route achieves, the additional desired outcome, and the evidence or uncertainty behind its incremental value.

At a change of direction, preserve the question the next step tests, why it matters and what observation would change the plan. Link the failed attempt or alternative that led there. On a detour, link both records and explain which goal remains open and how to return. A shared evidence link alone cannot establish that dependency. Keep any unknown reason explicit. Distinguish a new suggestion from a recorded instruction.

Identify the build needed now. Keep earlier results attached to the build and scope actually checked. Explain why a result still applies or what comparison is missing. Record a new attempt only when a check ran again.

For continued discussion, preserve selected and rejected alternatives with their reasons, unresolved questions and the next decision or factual check. For implementation, retain the user's selected scope, preserved behavior, acceptance conditions and execution authority, or name the gaps that must be settled first. An unfinished opportunity can be ready for continued discussion without being ready or authorized for implementation. When a repair has a risk rating, keep its proposal or patch revision, level, reason, and decisive evidence or gaps in the same primary record. Retain the earlier basis when the level changes. For a PR that covers several records, link the whole-change judgment where relevant and preserve each problem's own priority. Assessment records also retain priority when assessed, relevant issue/PR coverage, remaining acceptance conditions and the reason for a changed status. Link supporting artifacts instead of duplicating them. For provisional capture, identify missing facts and the check that would resolve them; do not invent a diagnosis or require completed assessment before saving. A status label alone is not a usable handoff.

For a comparison that informs acceptance or a PR claim, keep the base and
candidate revisions, matched input or command, observation point and results
together in the existing primary record or its linked evidence packet. Identify
simulations, material regressions and the limits of unverified claims. Link any
required retained media by scenario and revision, using a durable location
with the appropriate access. A later PR can cite that evidence after checking
its revision and conditions.

Preserve essential evidence before disposable cleanup. Prefer a small replayable input, command and result over full logs; retain the version and known limitations. Sanitize secrets and unrelated personal data. A temporary path about to be removed is not durable evidence. Large evidence deletion requires an applicable retention policy or explicit instruction.

## Qualify evidence on entry

At the start or resumption of related work, and before repair, compare the recorded state with the current target and original upstream. Retain the minimal relevant identities: local source commit and material uncommitted changes; actual executable or package resolution, version and necessary content hash; known build provenance; original upstream repository, ref, commit and check time. Artifact hashes identify contents, not their source commit. The same source commit does not establish the same installed artifact.

Resolve the verification target before relying on version-dependent conclusions. For work on a current problem or an upstream repair, use the verified latest upstream in an isolated checkout or worktree for necessary execution when the local source is behind. An explicitly selected revision, release or running instance remains the target; qualify results to that target. Preserve the original checkout and its changes.

When upstream differs or cannot be verified, promptly tell the user what was established, which conclusions are affected and how work will continue, before proceeding with checks that depend on that state. If upstream is unreachable, continue independent work and keep freshness-dependent conclusions pending. Inspect changes relevant to the selected conclusions and reuse unaffected evidence. Reuse a fresh check from this task rather than repeating it per record. At a final checkpoint, recheck the identities on which the result depends and reconcile any changes; a clean working tree alone does not establish an unchanged revision.

Respect source and history gates: permitted identity checks do not open implementation or tracker access. Defer gated comparisons with their resumption condition, or disclose an authorized change of provenance.

Ready when the execution target and upstream verification state are explicit, material differences or uncertainty have been communicated, and each affected conclusion has a supported next action.

## Retain coverage and repair context

Use the [coverage record contract](coverage-records.md) for the compact project index, batch observations, execution identities and version applicability. The consuming usage workflow owns this persistence even without a separate triage workflow. Load relevant bodies and evidence on demand. Preserve scenario and acceptance, confirmed or uncertain causal/blocking/masking relationships, rejected explanations, existing implementations and ownership, and verification limits. Similarity alone establishes neither a relationship nor a shared acceptance boundary.

Save at meaningful transitions: reusable coverage, a new observation, changed judgment or relationship, implementation progress, and pause or resource interruption. Retain partial status and recovery conditions. Update related records and the index consistently in one coherent checkpoint; polling and duplicate logs do not constitute substantive progress.

Before cleaning owned temporary files, retain replayable inputs, conditions, decisive outputs and enough material to recover irreplaceable evidence. Hashes and temporary paths cannot replace contents. Rebuildable dependencies, caches and ordinary outputs can be removed after this check. Decide storage for large irreplaceable artifacts explicitly instead of automatically committing them. Apply the existing deletion authority to retained evidence; cleanup covers only task-owned temporary resources.

## Use the relationship map

When history opens, [check the collection](#check-the-collection) before consulting the relationship index for each record-backed task. During independent assessment, the coordinator screens excerpts under the [independent input rules](coordination.md#independent-assessment-inputs).

1. In the reference layout, read `RELATIONSHIPS.md`. Query with the task, relevant records and ordered candidates. Apply feedback only when its reason fits. Read the first relevant source.
2. Before registration, a first recommendation or a revised explanation, inspect body hits alongside the links. Try distinctive terms separately with repeated `--text` options. Search the Markdown directly if the query lacks text search. Check overviews and coverage for leads outside the map. Read the cited sections before deciding. An empty query alone cannot rule out a match.

A receipt identifies the task, history permission, graph revision, search phrases and text revision when available, candidate sources before and after ranking, applicable feedback and the source actually read. Reuse it across coordinated skills only for the same task, scope, permitted evidence, candidates and current graph and text revisions. Without a text revision, recheck relevant sources before reusing a match. Otherwise query again. A closed independent history gate travels with the handoff. Save provisional observations first and reconcile after it opens. If the map is missing or stale, recover from the original relation entries or regenerate it within existing authority. Report incomplete coverage when recovery fails.

Store a relationship once in the borrowing record or batch section when its source inspired a different outcome, changed a judgment or ruled out duplicate work. Include the source, the effect and the reason. Preserve who made the decision and its scope in the record. Reasoned feedback can promote an applicable evidence role for the next task. Choosing or skipping an idea alone has no ranking effect. Keep the current judgment, evidence and remaining question readable.

At a closed-history provisional save, write only the isolated observation and defer all map reads, generation and checks until reconciliation. When the collection provides a map, the chosen save procedure must regenerate and check it and its reverse index. For each new or changed relationship, follow the configured repository's relation-entry format and reverse lookup. From the borrowed source, retrieve the exact borrowing record or batch section and compare its effect and reason with the saved entry. Follow the entry back to the source. Completion requires both endpoints and the same reason in both directions. Repair missing or incorrect edges and repeat the lookup before reporting the checkpoint complete. Include changed generated navigation in the same checkpoint. When a record moves, repair its references before rebuilding. A read-only invocation consults the map without modifying the underlying records. If the collection defines no generator, follow the original links in both directions and report the manual check.
