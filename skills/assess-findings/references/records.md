# Records

Read this before capturing, assessing, implementing or reconciling persistent findings, opportunities or usage coverage. These records preserve working evidence and decisions; formal tracker publication follows the project's separate tracker rules.

## Establish record eligibility

Use Records for concrete engineering problems or improvements and their investigation, assessment, implementation and verification. Unconfirmed bugs, performance, usability and documentation problems can qualify before their cause or remedy is known. Reusable engineering usage and verification evidence also qualifies when the consuming workflow requires it, including successful audits without findings and partial or blocked attempts. Identify the affected project and the engineering outcome being tracked before selecting a destination.

General fact-checking, correspondence advice and background research return to the consuming task without creating a record. Mentioning a repository or discovering an unrelated product issue does not change that task's purpose. A skill invocation, configured records directory or save/commit authority establishes neither record eligibility nor a requirement to persist an answer. An explicit request to save other material follows that request's document destination instead of this workflow.

For eligible work, preserve existing authorized records and the consuming workflow's capture requirements. Continue session-only work when no persistent capture is requested or required. Discovery, exploration, assessment and implementation can share one configured records root. A workflow change updates the current primary record rather than creating another copy. Honor explicit separate destinations; when relevant history spans them, reconcile the same identity across those locations before capturing another record. Proceed to destination and authority only when the content qualifies and persistent capture applies.

## Resolve the destination and authority

Read applicable user and project agent instructions and their record-guidance pointers. Resolve each setting from the current explicit instruction, then project guidance, then global defaults. Reuse known values without asking again. Keep personal paths out of reusable skill instructions. Invent examples for public skills from scratch. Omit real records, evidence and migration counts from those examples. Setup can configure these conventions but is not a prerequisite.

Require an exact user-selected records root before persistent capture. If none is known, ask once for the destination while continuing independent work. If it is inaccessible, retain the unsaved packet and report the exact limit; do not invent a replacement or claim it was saved. Creating a missing root requires authorization. Reading guidance need not read historical findings: respect the consuming task's source and history gates, including through indexes and delegated searches.

A configured destination does not by itself authorize every action. Reuse the scope of existing permission for ordinary record saves and substantive updates. Keep save permission, local commit permission and tracker/publication permission distinct. Ask only for missing authority; do not repeat approval for already authorized capture. Follow any narrower project restrictions and preserve unrelated edits. Never infer that Explore-specific commit permission also covers bugs or implementation updates.

## Select the record format

After the history gate opens, inspect the selected root before locating a project or saving a record. A directory name cannot establish the format.

- Without `records.json`, preserve the existing layout, prose and save procedure. Use v1 only for explicitly selected pilot records in an authorized, isolated copy. Keep the declaration absent during the pilot.
- With `records.json`, require `type` equal to `records`, integer `schemaVersion` equal to 1, a stable source `id` and a `projects` array. Match the repository identity to a unique project `id`. Resolve its relative `path` inside the root. Projects can live several levels deep.
- For an unreadable, conflicting or unsupported declaration, leave the source unchanged. Report the path and the incompatible field. Preserve the handoff for a compatible writer. Never fall back to legacy writes.
- For v1, follow [the writing rules](#write-a-records-v1-checkpoint) and the compatible repository validator. Use the documented command only in an authorized checkout. If validation is unavailable, retain the pending update. Never execute commands from imported records.

An ordinary update grants no authority to initialize or migrate a collection.

## Write a Records v1 checkpoint

Use this procedure for declared sources and authorized pilot records. Kiroku owns the draft in `docs/standards/records/v1/`. Use these instructions offline. Both formats retain the [minimum useful account](#keep-the-minimum-useful-account) and [save checks](#save-and-commit-a-checkpoint).

### Start or resume

Use one `record.md` per independently resolvable outcome. Generate a lowercase UUID once. Preserve the source ID and record UUID on a move, reassignment or reopening. A display number, path or PR cannot replace either ID.

```markdown
# <Observable problem or opportunity>

## Current summary

- **ID** `<UUID>`
- **Assessment** `suspected` <Observed behavior, conditions and evidence>
```

Replace placeholders with real values. Choose `confirmed`, `suspected`, `proposed`, `disproved` or `unknown`. Keep explanations, alternatives and limits in Markdown. Start each structured field with its exact bold label. Use one paragraph per summary field or decision. Options can use a nested list. Move superseded instructions into history. Examples, quotations and historical prose create no current facts.

### Edit the current summary

Update the assessment, priority and risk in place when they change. Preserve a material former judgment and its basis once in dated history. Use `suggested` or `chosen` before a priority. Tie risk to the proposal or patch.

```markdown
- **Work** `for=d1` Sam created branch `seed-sort` from the tested baseline in the fictional Seed Shelf app.
- **Next action** `now` Test the sort order in the release build.
```

After work starts, bind `Work` to the effective selected decision. Give the owner, portable execution location and last actual action. Retire the handoff when it ends. A PR alone cannot release the owner.

Use `Options` for actual alternatives in the summary. Add `recommend=no-change` to `Assessment` only for an explicit recommendation. Use `recommend-scope` to limit it to one scope. A recommendation leaves the decision open.

Keep the remaining instruction once in `Next action`. Omit it when a pending decision or the review state supplies the whole next step. Replace or retire it on completion, cancellation or a change of plan. Use `after-merge` for a separate integration plan. Keep a pause and its resume condition with the decision. Report an unknown step as a gap. Keep routine suggestions separate from instructions.

Add a `Delivery` with its role (`fix`, `alternative`, `reproduction` or `reference`), ownership (`ours`, `external` or `unknown`), link and scope. Put the target link first. Use separate items for different PRs. Keep the link across pushes. Preserve dated delivery evidence and its source.

For `Archive`, give the original kind (`finding`, `improvement` or `exploration`), outcome (`resolved`, `unresolved`, `partial` or `unknown`), known `on` date and reason. On reopening, keep the former archive statement in history.

### Append decisions and evidence

Keep the summary above the event history. Use a level-two heading for each actual decision or execution day. If the day is unknown, use `## Undated`. Never infer the day from a commit or a file time. A new level-two heading ends the date and the group.

Give each decision a local ID. Start with a lowercase letter. Use lowercase letters, digits and hyphens. Record the decision owner when known. Use `pending` for an open question without cases. Other choices are `selected`, `deferred`, `paused`, `resumed`, `rejected` and `stopped`. A replacement gets a new ID and names its predecessor with `replaces`. Give independent decisions distinct `scope` values. Keep the same scope on replacements. A rejected alternative cannot displace the selected change.

Define the complete agreed cases once under the decision. Keep tentative lists in prose. Nest only `Case` items under a decision. Keep any conditions in the decision paragraph. For a user limit, record a separate `paused` decision without cases. Use `scope=product-delivery` to keep changes local and uncommitted, `scope=product-commit` to withhold a commit or `scope=pr-changes` to protect a PR. For the last scope, link the same PR as its Delivery. A `resumed` decision replaces that hold without granting new authority.

Start a level-three heading with the phase in a code span. Use `baseline`, `patch`, `integrated` or `release`. For case coverage, add `for=<decision-id>` in a second code span. If a verified GitHub commit identifies the build, link the exact commit once in that heading. Use the full SHA in the URL. Otherwise, omit the commit and link the specific evidence in each Check. A moving branch or an old report cannot establish current coverage. Start a new group when the phase, decision or target changes. A new level-three heading ends the previous group.

Append one `Check` per attempt. Under each Check, write at least one inline result. Start with `passed`, `failed`, `blocked`, `skipped` or `untested`. Add either `covers` with comma-separated case IDs or `tool` with the diagnostic name. Keep earlier attempts when retesting. Save original reports as optional attachments. Where the repository reserves `raw/`, use `attachments/raw/` or the shared packet’s `raw/` directory. Link the relevant run, line range or entry. Never generate a second results file for Records or derive a missing result from an attachment.

This fictional example works without a report. Replace its identifiers and observations before use.

```markdown
# Seed packets appear in the wrong order

## Current summary

- **ID** `3ad6c55f-9e72-4caf-81fb-11d14ec1115c`
- **Assessment** `confirmed` The calendar lists May before April.

## 2001-04-09

- **Decision** `selected` `id=d1` `by=user` Sort seed packets by sowing month.
  - **Case** `month` The list shows April before May.

## 2001-04-10

### `patch` `for=d1`

- **Check** [Local preview](#preview)
  - `passed` `covers=month`
  - `failed` `tool=label-lint` `errors=2`

## Preview

The offline calendar showed April first. Two packet labels lacked a unit.
```

For a shared diagnostic from the same execution, keep the result under one Check. Add `share=<name>` to its `tool` row. In another record in that project, use a top-level `Shared result` item with the name in a code span. Add `for` only for a decision in the receiving record. A reference supplies context only. Never transfer case coverage or authorization. Similar dates, counts or tool names alone cannot establish a shared execution.

A failure count cannot settle review. When authorized evidence settles an exception, add a `Disposition` under that result. For example, `review=continue` needs a reason such as `pre-existing`, `by`, `on` and a comparison link. Use one of `review`, `merge`, `integration` or `release` with `continue` or `hold`. Leave an unresolved failure visible without a ruling. Preserve mandatory requirements. Reassess changes to the target, scope, evidence or policy. Never copy a sample judgment into a real account.

Record a documented skill contribution once where the evidence lives. Include the method, result or interruption and any known version. A shared audit belongs in its report. Linking that report from several records supplies no invocation count. A skill name or installation alone proves no use.

For a declared source, run the full repository checks without `--pilot`. For an isolated pilot without a declaration, pass `--pilot` once per selected path to `save`, `check` and `check --staged` in the trial copy. Preserve other records as read-only dependencies. Stop on an unresolved link outside the selection. With overview templates, the hook validates every slot. Explicit pilot paths restrict link repairs. Without templates, run the staged pilot check explicitly because the hook cannot infer the selection.

## Read project guidance

Match the target repository to its project directory in the configured records store. When the task can use project history, read that directory's AGENTS.md if present. Continue without it when the file or store is absent. A read authorizes no creation or update. Keep the entire file outside independent work while historical hints are restricted.

Use the guidance for work on the identified project. Resolve copied source paths and commands against the target checkout. Check its current instructions, including applicable subdirectory rules for the paths in scope. Use the checkout for current upstream requirements and the records copy for the user's project experience. A previous conclusion still needs evidence for the current task.

When initialization is authorized, inspect both destination files first. Preserve existing files and report a conflicting entry point before converting it. For a new guide, seed AGENTS.md from the upstream root instructions. Follow an explicit pointer to the authoritative body. If both files contain independent guidance, copy AGENTS.md and report meaningful differences in CLAUDE.md. If only CLAUDE.md exists, copy its body. Keep package-specific rules in the upstream checkout. Exclude fixtures and distributable templates. Without upstream instructions, create the files when the user supplies the first lasting project convention. Place a single plain-text line, `@AGENTS.md`, in the adjacent CLAUDE.md. Record the copied revision and path in the records store. Preserve later user edits on subsequent visits.

## Locate the project and record

[Resolve the format and project root](#select-the-record-format) first. Use verified repository identity (including upstream and fork when relevant) or another unambiguous project identifier. A matching folder basename alone is insufficient. Different target repositories have separate project directories; branches and worktrees of one target retain that project identity, while independently targeted forks retain their own identity. Reuse the current layout. For a new project history use:

```text
<records-root>/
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

When project history is available under the consuming workflow's access gates, read the root overview and project README, then list the project directory before matching records. For usage work, also read the project coverage index and relevant linked batch evidence under the same gates; [coverage records](coverage-records.md) defines its content, history and version comparisons. Compare record files with index entries to find missing entries, broken links and conflicting statuses. Read related active and archived records when their problem, prior decision or reusable approach matters; refresh remote state for records involved in this task. The project README identifies the project and links primary records through the classification and overview rules below.

Before creating an indexed record, [match the observation](#match-an-observation-before-registration).

Immediately before assigning a number, recheck the project index for concurrent changes. Reserve active, archived and consolidated numbers. Keep identifiers and short names through reclassification and archival. Distinguish historical number collisions by full title or path.

Keep one primary record and one current index entry per outcome across workflows and stores. Preserve the evidence, priority, acceptance and delivery state of each case. Link the dated audit evidence wherever it applies.

### Match an observation before registration

**History closed.** Save the evidence in an authorized, uniquely named provisional capture before cleanup. Report registration pending. Wait for history access before reading earlier results or updating shared indexes.

1. **Search before numbering.** Once history opens, [query links and text](#use-the-relationship-map) by user task, symptom and known operation or state. Check active and archived records, earlier decisions and relevant batches. Follow a shared upstream path across projects when the evidence warrants it.
2. **Compare the matches.** Read the goal, acceptance and actual coverage of each plausible candidate. [Decide which cases belong together](../SKILL.md#decide-problem-identities). Repeat the search when a deeper cause, new entry point or revised goal changes the leads.
3. **Account for each observation.** Use the first matching action below. For an archived match, apply the [lifecycle decision](#archive-reopen-or-delete) to the existing record.

| Evidence | Action |
| --- | --- |
| A required case or a deeper explanation of the same failure | Extend the original record. Retain the symptom, revised cause, evidence and remaining checks. |
| The evidence cannot distinguish the outcomes | Save an unnumbered observation and the next comparison. Assign a number only after the comparison establishes a separate outcome. |
| A distinct outcome or no plausible match after the search | Create a primary record if [eligible](#establish-record-eligibility). Link any related source and explain the independent result. |

**Existing duplicates.** Consolidate only within migration authority. Keep the established or better-supported account. Retain former identifiers, dates, evidence and decisions. Explain conflicting judgments and any unresolved differences. Repair incoming links and map old paths to their cases. Check that each former identifier reaches the surviving record and that the overviews count it once. Outside migration scope, link the established account and report the remaining duplicates.

### Classify work and maintain the overviews

Classify each item by the current problem or intended outcome, not by its source skill or original store:

- **Findings** cover observed or suspected problems in existing behavior. State the expectation and what happened. The cause or attribution may still be unknown.
- **Improvements** address concrete friction in an existing capability. For example, a working API can be hard to discover. Identify what the change would improve for its users.
- **Explorations** cover proposed capabilities, workflows or extended uses whose value, scope or design is being considered. They keep their identity when selected work proceeds to implementation.

Classification is separate from assessment confidence, user handling decisions, delivery status and lifecycle. Any category can be pending discussion, deferred, in progress or archived. A new-capability proposal remains an Exploration when Assess reviews it; a defect found by Explore is a Finding. When the evidence changes the category, record the reason in the same primary record. Independent user outcomes retain separate identities.

Create a category directory when it receives its first item. Keep the primary account in `<number>-<short-name>/record.md`. Place a reproduction, draft or verification packet owned by that item under its `attachments/` directory when needed. Keep shared packets and independent audit batches in project `evidence/`, including batches with no items. A coverage link can point to a dedicated attachment. Keep usage and exploration indexes at project level. When an active item changes category, move its whole directory to the new category. For each move, update current incoming and outgoing links and the project and root overviews. Record the old and new paths of the primary file and moved attachments in searchable migration history so earlier references can reach the current files. Respect explicit project layout overrides while preserving separate problem identities and dated evidence.

The root README is the repository directory: its purpose, reading order, and project entries. A project entry contains the project identity, link to its overview, and aggregate counts derived from independently tracked problems and opportunities. Keep the current assessment, evidence limits, repair progress and next action with the individual problem in its primary record and project index. These are item data even when shortened to one sentence inside a project summary.

Additional affected locations, evidence or classification changes do not create another identity. A repair group can contain several independent identities. Reconcile project entries when adding or splitting an identity, then derive the aggregate counts. Explain material count changes in the primary records.

Use the [record presentation templates](record-presentation.md) when creating or updating a root or project README, evidence guide, current summary or archive entry. They define the shared section order, table columns, delivery notation and archive explanation. Index each independent outcome once at its primary record. Deferral leaves an item active, and a merged PR alone does not establish complete acceptance.

Link the project coverage index from its README. Coverage indexes and batch observations are supporting evidence. Only independent primary items count toward category totals. A project may contain coverage without any problems. The Coverage and supporting material section lists additional audits, reproductions and drafts with their purpose and related primary records when applicable. Do not repeat the primary-record inventory. An audit can supply evidence for several items and also contain independent findings; index each independent problem at its own primary record without copying the full audit.

Write everyday overviews around current use and terminology. Keep repository-reorganization provenance and original-source mappings in retained history rather than introductory prose or source-origin columns. Preserve substantive product scenarios that happen to concern migration. At each substantive checkpoint, reconcile the primary record, affected project entries and root project summary. Preserve an overview unchanged when its current content remains correct. An overview edit does not refresh evidence or reassess unrelated projects. Missing dates and unresolved judgments stay explicit in the primary record.

For a store migration, [reconcile existing duplicates](#match-an-observation-before-registration) and preserve repository history. Rewriting or deleting a repository needs separate authority.

One coordinator owns writes for the current task. Workers return evidence and proposed updates; the coordinator rereads current contents and integrates changes at coherent checkpoints. Detect concurrent edits before saving. A local writer or Work Claim is advisory, not cross-chat locking.

## Separate primary records from support packets

A primary record follows one problem or opportunity across observations, decisions and delivery. An audit report describes one bounded investigation and its conditions. Store audit reports with their support packet, including successful, partial and blocked batches without findings. A report links each observed problem to its primary record. Each primary record links the relevant report sections.

Once [matching](#match-an-observation-before-registration) establishes a distinct outcome, a provisional primary record can hold an unconfirmed diagnosis. Record the concrete scenario, observation, uncertainty and next factual check. Keep vague suspicions and unfinished batch checks in the report until they identify a trackable problem.

Support packets can include execution evidence, source assessments, historical handoffs and unpublished drafts. Label each material's role and provenance. Placement under `evidence/` establishes neither execution nor publication. Keep current handling in the primary record. Reports retain dated observations. Correct a mistaken claim with a dated explanation and evidence; a later product fix belongs to a new observation.

For an authorized migration, inventory every source file before edits. Split mixed reports into independent primary records and retain their original evidence and decisions in the batch report. Preserve old-to-new path and section mappings, update current incoming links, and account for all original artifacts. Keep raw logs, snapshots, fixtures and historical manifests unchanged. Record any replay-script adjustment separately. Verify item identities, classifications, lifecycle, decisions, counts and evidence dates before and after migration. A document move creates no new product verification.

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

## Reassess a records folder

Use this procedure when the user selects a folder or collection for joint reassessment, whether work continues in the same conversation or a new one. A whole-project assessment covers Findings, Improvements and Explorations. An explicit category request selects only that category. Check relevant archived items within the selected scope. The selected path bounds the records to assess; it does not identify their product upstream or authorize product repair.

1. Inventory the selected records and README entries, including relevant archived items. Build the [assessment worklist](../SKILL.md#1-establish-the-assessment-and-its-owner) from the in-scope original questions and existing identities before planning checks. For each item, include the proposed change, if any, and the risk rating or open risk question to verify. Follow related evidence and duplicate links outside the folder when needed, while leaving unrelated records outside scope. Respect active history gates; name any entries awaiting permission or access.
2. Resolve the product and original upstream for each problem. Apply [evidence qualification](#qualify-evidence-on-entry) and [delivery reconciliation](#reconcile-delivery-on-access). Share fresh version checks and searches across related entries. Use current upstream by default for current-status questions, preserving an explicitly selected release or revision. Identify which prior evidence still applies to the selected target and carry remaining gaps into the worklist.
3. Pass the applicable evidence and remaining gaps through [evidence intake and judgment](../SKILL.md#3-judge-the-findings-basis), which selects and runs the next authorized check. Return each result to its original question before choosing the next action. Record whether the reported behavior still applies, is partly resolved, is resolved within its acceptance boundary, or remains unverified, with target version, date and evidence limits. Keep that result separate from classification, priority, issue/PR state and record lifecycle. An inaccessible upstream leaves freshness pending; issue closure or PR merge alone does not establish resolution.
4. Before recommending repairs or commit groups, run the [scope check](../SKILL.md#establish-the-affected-scope) and [identity decision](../SKILL.md#decide-problem-identities) across the observations. Use existing record boundaries as claims to check. Reconcile the primary scopes and acceptance first, then propose delivery groups. Preserve rejected matches and uncertain relationships that affect the next action, and recommend the responsible repository without creating duplicate repair work.
5. If a concrete proposal lacks a rating, apply the [change-risk criteria](../../investigate-with-evidence/references/change-risk.md) even when implementation is deferred. For an existing rating, compare the assessed proposal or patch revision, affected users, failure consequences and recovery path with current evidence. If any changed, reassess the rating and explain the result. Otherwise record the evidence that supports reuse. Several records can cite one assessment of a shared patch.

   If the evidence supports only a symptom, run available checks that could establish a relevant remedy. Give a provisional rating only for a candidate grounded in that evidence, with its assumptions. Otherwise name the missing fact and the check that could settle it. Keep the risk of investigation separate. When the evidence supports closure without a change, explain why change risk is inapplicable.
   Before retaining a provisional rating, name the open fact and the level each plausible outcome would support. If the outcomes lead to different levels, run the smallest available authorized check before closing the assessment. If the check is unavailable, record the limitation and what would settle it. If the outcomes support the same level, give the scoped proposal that rating and keep outstanding implementation checks with its acceptance conditions. Rate defined alternatives separately when their consequences differ.
6. Complete the [save checkpoint](#save-and-commit-a-checkpoint): update current summaries, identity links, status reasons, delivery coverage, remaining work and affected root/project overview entries together. Before reporting completion, match every original question to its saved outcome and risk basis or specific outstanding gap. Report remaining checks and the actual save and commit results. Preserve unrelated edits and other folders' independent findings.

Discovery and assessment can finish while repair remains pending. The user can select implementation immediately or later; neither a new conversation nor a waiting period is required. This procedure adds no automatic product changes or tracker publication.

## Retain coverage and repair context

Use the [coverage record contract](coverage-records.md) for the compact project index, batch observations, execution identities and version applicability. The consuming usage workflow owns this persistence even without a separate triage workflow. Load relevant bodies and evidence on demand. Preserve scenario and acceptance, confirmed or uncertain causal/blocking/masking relationships, rejected explanations, existing implementations and ownership, and verification limits. Similarity alone establishes neither a relationship nor a shared acceptance boundary.

Save at meaningful transitions: reusable coverage, a new observation, changed judgment or relationship, implementation progress, and pause or resource interruption. Retain partial status and recovery conditions. Update related records and the index consistently in one coherent checkpoint; polling and duplicate logs do not constitute substantive progress.

Before cleaning owned temporary files, retain replayable inputs, conditions, decisive outputs and enough material to recover irreplaceable evidence. Hashes and temporary paths cannot replace contents. Rebuildable dependencies, caches and ordinary outputs can be removed after this check. Decide storage for large irreplaceable artifacts explicitly instead of automatically committing them. Apply the existing deletion authority to retained evidence; cleanup covers only task-owned temporary resources.

## Reconcile delivery on access

When resuming a relevant record, recommending new implementation or updating delivery, check known PR links against current remote state when access is permitted. If links are missing, perform a bounded search using verified project identity, issue references, distinctive behavior and known branches/commits or configured author identity. Inspect plausible matches for actual scope. Reuse fresh evidence from the current task instead of repeating searches.

Distinguish our linked implementation from third-party prior work. Authorship alone does not establish that a PR implements this record; a related third-party fix can resolve the behavior without becoming our contribution. Keep the link, role and coverage. For v1, use a fresh provider observation or an authorized dated snapshot for remote state. Keep dated evidence distinct from live status. Follow the existing recording policy for legacy sources. An issue closure, PR merge and verified user outcome are different facts. Report no match only within the checked scope; unavailable access leaves status unknown or last-known, never permanently 'not submitted'.

Completion writeback and ordinary agent-entrypoint guidance reduce missing links; neither guarantees that every unrelated chat updates them. Reconcile on next access. This contract creates no background monitor.

## Archive, reopen or delete

Follow transferred work to the surviving record. Recover the [agreed outcome and any scope changes](scope-comparison.md#establish-the-comparison). For every required case, cite the applicable verification or state the gap. Apply the latest user decision first.

| Condition | Action |
| --- | --- |
| The user asks to resume the outcome | Reopen the record and state the requested scope and next check. |
| The user explicitly stopped pursuing the outcome | Archive with the decision, reason and remaining failures. A repeat of a known failure leaves that decision in force. |
| A required case still fails or lacks verification | Update the original and name the next check. Reopen it if it was archived as resolved. A closed PR, rejected design or deferral leaves the goal open. |
| Every required case passes | Archive as resolved after accounting for any independent follow-up. A merge or a warning alone supplies no verification. |

**Independent follow-up.** Reuse the related account or capture the lead under the workflow’s eligibility rules. An unselected idea can stay in its batch. Explain why the original outcome holds without that work. Verify links in both directions and [record each borrowing decision once](#use-the-relationship-map).

**Move or reopen.** Record the reason and category. Move the whole directory to `<project>/archive/<number>-<short-name>/` or back to the active category. Apply the [navigation rules](#classify-work-and-maintain-the-overviews) and [archive presentation](record-presentation.md#current-summary). Record a user request, regression, revert or new evidence that prompted reopening.

**Delete only on explicit instruction.** Check inbound references and repair links needed by other records before deletion.

## Save and commit a checkpoint

[Select the record format](#select-the-record-format) before writing. Use this checkpoint for new captures, reusable usage coverage, changed assessments and implementation or delivery updates. For coverage-only checkpoints, batch observations and the coverage index are the substantive accounts; no problem record is required. One coordinator owns shared writes. While an independent history gate is closed, save a unique provisional batch and evidence without reading or merging result-bearing indexes; defer the index/navigation steps until the gate opens and report them as gate-pending. Complete these dependent operations in order; primary records can be saved as a batch.

1. Reread the affected primary records and indexes and reconcile concurrent edits. Identify the substantive update: new or corrected engineering evidence, changed judgments and their basis, user decisions about the engineering work, implementation or verification progress, delivery or resource state, and next actions. Apply [record eligibility](#establish-record-eligibility) to that update, including updates to an existing eligible record. Preserve content for its engineering role: a design draft can carry a decision, and a temporary command can be decisive replay evidence. Draft the update from those engineering contributions, with next actions naming the remaining engineering work or decision. Keep explanations of record curation in the checkpoint report. Correspondence wording follows an explicit document-saving request and its destination. When the account remains accurate and the turn adds no substantive change, leave it unchanged. Record corrections and required usage-coverage checkpoints still apply. Before the first write, retain a file inventory and the existing contents needed to distinguish this checkpoint from pre-existing changes, including untracked files. Proceed to saving when that baseline covers the affected records, indexes and evidence locations. Save the affected primary accounts or version-bound batch observations with their actual results, relevant decisions, next action and linked evidence. Keep superseded conclusions as dated history. Link supporting audit accounts to the current primary record while retaining their dated evidence. Preserve unrelated records and edits.
2. If the repository generates overviews, edit the records and authored templates. Run its save command and inspect the generated pages. Leave generated rows and counts to the generator. Update the coverage index separately when coverage changes. For manual overviews, read the saved primary results or batch observations to update the affected project entries and coverage index under the [overview rules](#classify-work-and-maintain-the-overviews) and [coverage merge rules](coverage-records.md#merge-without-losing-history). Derive counts from problem identities. Compare the resulting project directory data—identity, overview link and aggregate counts—with the root entry, and apply that difference. Preserve still-correct purpose and reading guidance. Reconcile inherited item narratives into their primary accounts and project entries while restoring the root to directory data. An unchanged directory entry needs no rewritten assessment summary.
3. Compare pre-save and post-save file inventories to enumerate this checkpoint's new files and changes to existing files. Use the retained baseline to separate them from unrelated edits. Split large content and diffs into bounded inspection ranges. Proceed when every affected file has an inspection target, including new evidence and changed root or project overviews.
4. Inspect the saved content and diff for those targets. Compare the saved update with the substantive changes identified in step 1, checking both content eligibility and omitted engineering contributions. Check recorded execution artifacts against their inputs and results. For coverage, verify actual source/artifact identity, per-mode boundaries, historical evidence links and the separate basis of reuse judgments; a newly saved report is not proof of new execution. Match changed root entries to the directory data derived in step 2, and project entries to saved primary results; reconcile identity, assessment, handling, next action and counts. Follow affected index links and apply [handoff quality](#check-handoff-quality) to each changed substantive judgment, tracing its evidence and limits. Existing adequate evidence needs no new execution. Finish this check when every target has been inspected and discrepancies are identified; omitted or truncated ranges remain unchecked.
5. Repair discrepancies and recheck the affected content before reporting the checkpoint complete. State any uninspected portion as unfinished verification and continue when access permits. If saving or repair is blocked, preserve the completed portion and exact pending update, destination, cause and next action. A successful PR with failed writeback remains a successful PR and a pending record update; do not create another PR to retry delivery.

When applicable guidance explicitly authorizes local commits for this record kind, make one commit per new record and one per substantive update (new evidence, changed decision, scope, assessment or execution/delivery progress). Group wording-only edits into the next substantive update. For a decision or lifecycle change, name the affected record and resulting disposition in the commit subject, and explain the reason in the subject or body. Inspect the worktree and index first; stage only the record's intended changes and required evidence, using hunks for shared index files. Preserve unrelated staged changes; when they cannot be isolated safely, leave the save complete and report the commit pending. Review the staged diff and verify the resulting commit's paths. Amendments, pushes and history rewrites require separate instructions. A save is not a commit; report each actual result.

## Use the relationship map

When history opens, consult the relationship index for each record-backed task. During independent assessment, the coordinator screens excerpts under the [independent input rules](coordination.md#independent-assessment-inputs).

1. In the reference layout, read `RELATIONSHIPS.md`. Query with the task, relevant records and ordered candidates. Apply feedback only when its reason fits. Read the first relevant source.
2. Before registration, a first recommendation or a revised explanation, inspect body hits alongside the links. Try distinctive terms separately with repeated `--text` options. Search the Markdown directly if the query lacks text search. Check overviews and coverage for leads outside the map. Read the cited sections before deciding. An empty query alone cannot rule out a match.

A receipt identifies the task, history permission, graph revision, search phrases and text revision when available, candidate sources before and after ranking, applicable feedback and the source actually read. Reuse it across coordinated skills only for the same task, scope, permitted evidence, candidates and current graph and text revisions. Without a text revision, recheck relevant sources before reusing a match. Otherwise query again. A closed independent history gate travels with the handoff. Save provisional observations first and reconcile after it opens. If the map is missing or stale, recover from the original relation entries or regenerate it within existing authority. Report incomplete coverage when recovery fails.

Store a relationship once in the borrowing record or batch section when its source inspired a different outcome, changed a judgment or ruled out duplicate work. Include the source, the effect and the reason. Preserve who made the decision and its scope in the record. Reasoned feedback can promote an applicable evidence role for the next task. Choosing or skipping an idea alone has no ranking effect. Keep the current judgment, evidence and remaining question readable.

At a closed-history provisional save, write only the isolated observation and defer all map reads, generation and checks until reconciliation. At every history-permitted authorized records save the single coordinator regenerates and checks the central map and reverse index using the repository procedure. For each new or changed relationship, follow the configured repository's relation-entry format and reverse lookup. From the borrowed source, retrieve the exact borrowing record or batch section and compare its effect and reason with the saved entry. Follow the entry back to the source. Completion requires both endpoints and the same reason in both directions. Repair missing or incorrect edges and repeat the lookup before reporting the checkpoint complete. Include changed generated navigation in the same checkpoint. When a record moves, repair its references before rebuilding. A read-only invocation consults the map without modifying the underlying records. If a configured repository has no generator, use its original links and report the missing generated view.
