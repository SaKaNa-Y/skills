---
name: implement-change
description: Implement an agreed change from findings, a spec, tickets or a concrete request; verify the result, prepare a draft PR and update authorized working records. Use only when the user explicitly selects this skill.
disable-model-invocation: true
metadata:
  author: sakana
  version: "2026.12.22"
---

# Implement Change

Use this skill only when the user explicitly selects it by name. A request to implement, verify or deliver a change does not activate it by itself. Once selected, keep it active for the same implementation task and its direct follow-ups. A separate task requires a new explicit selection.

Deliver the selected outcome through code, evidence and a Draft PR, with progress written back to existing authorized Records. Honor a narrower requested endpoint such as local changes or a commit. Merging PRs, deploying and releasing are outside this workflow.

An agreed request needs no prior discovery run. Reuse any existing assessment.

- For factual gaps that could change the implementation, use [Investigate with Evidence](../investigate-with-evidence/SKILL.md).
- When source records or configured history exist, read the Assess Findings [records contract](../assess-findings/references/records.md#resolve-the-destination-and-authority).
- Before assigning work, read the [coordination method](../assess-findings/references/coordination.md). If it is missing, keep supported work with the current owner.

Report any missing method and leave the affected checks, lookups or saves pending. Continue only work supported by the available evidence.

## English output

For PR titles and descriptions, use the required writing method in [step 5](#5-deliver-and-write-back).
For other English prose, `simple-english` is optional. If it is installed and readable, use it when
writing or revising English prose. Reuse instructions already loaded.
If it is unavailable, write clear English and complete the task normally.
Its absence does not require installation, an exception, or draft-only delivery.

Preserve meaning, uncertainty, requirement strength, domain terms, and requested
formats when style rules conflict. Keep the requested language. Preserve code,
identifiers, commands, original quotations, and historical evidence.

## 1. Recover the agreement and current work

Query when recovering a record-backed agreement to identify shared repairs and independent acceptance conditions. At delivery recheck changed scope, evidence or graph state and write back each verified outcome. Follow the shared [relationship lookup, handoff and save rules](../assess-findings/references/records.md#use-the-relationship-map).

Read applicable repository instructions, the requested record/issue/spec and relevant decisions. Inspect current code, worktree changes and related PR state. Reuse sufficient prior research, checking its revision and material assumptions. The Implementation Agreement states the selected outcome, scope, preserved behavior, observable acceptance and remaining decisions. A small fix may need only its reproduction, expected result and regression boundary; link a larger spec rather than copying it.

If a specific test defines acceptance, keep the agreed version as the reference. Prefer running it against the integrated change. Respect protected files. For authorized maintenance, show that the revised test preserves the inputs, user actions, observations and failures the original must detect. A changed expectation needs a revised agreement.

After recovering the agreement, read the matched [project guidance](../assess-findings/references/records.md#read-project-guidance) before choosing verification scenarios. This also applies to direct repair requests.

Before editing, apply [evidence freshness and target selection](../assess-findings/references/records.md#qualify-evidence-on-entry), including for direct repair requests without a record. For prior findings, restore the scenario, impact, acceptance, related evidence and uncertainty, rejected explanations and existing work. State which evidence remains usable, what needs refresh and what this repair will validate. Load related records by demonstrated relevance rather than copying the entire history.

Before editing, use the proposed mechanism to identify affected behavior. If the repair adds a declaration that others rely on, identify who reads it and what they can expect to observe. Include that consequence in acceptance. In a fictional seed catalog, a filter button reports whether a filter is active. Check what a screen reader announces after the user applies and clears the filter.

When changing a shared transformation, comparator, cache or derived state, trace how relevant inputs are created, transformed, updated and consumed again. Use those paths to identify preservation conditions and discriminating checks in the existing agreement. Stop at the paths needed to establish the change's impact; a local wording edit needs only proportionate inspection.

When the repair takes shape, use the [change-risk criteria](../investigate-with-evidence/references/change-risk.md) when available to choose checks before editing. Recheck the assumptions behind an earlier proposal rating or make the first assessment here. Identify a failure the checks must distinguish. If the criteria are unavailable, use an applicable project scale or explain the consequences and missing rating basis.

Investigate factual gaps. Ask the user only about unresolved behavior or scope decisions that block correct implementation. A positive Assess recommendation alone is not authorization to select new product behavior. A direct, sufficiently clear implementation request can supply the agreement without a record or a new spec.

Check relevant claims, branches, commits and PRs before starting duplicate work. If a matching PR already exists, reconcile its coverage and continue the authorized work there when appropriate. Distinguish others' related work from this task's deliverables. Keep unavailable remote evidence explicit.

**Ready when:** the outcome, affected behavior and checks are actionable, current work is accounted for, and material unresolved decisions are named rather than silently chosen.

## 2. Claim and plan proportionately

For recorded work, use the [shared summary rules](../assess-findings/references/record-fields.md#edit-the-current-summary) at start, transfer and delivery. Save the owner, execution location/branch, last known progress and next action under existing record authority. Reread before writing the claim. If another owner is active or its state is uncertain, resolve continuation, collaboration or handoff before overlapping edits. Age alone does not release ownership. Inspect available task/process/branch state; ask for direction only when the conflict cannot be resolved from evidence and existing authority. Claims are advisory, not a distributed lock.

For an interrupted task, recover the last action, evidence, pending checks and owned resources; confirm the former executor stopped affected actions before transfer. If a side-effecting request has no reliable result, use [external-action recovery](references/external-action-recovery.md) before repeating it, including when the current session continues after a timeout. Preserve unrelated user changes. Use an isolated checkout when needed for parallel writable work, following repository and host rules; do not reset or clean an existing checkout to obtain isolation.

Keep small or tightly coupled changes with one executor. For larger work, split by independently demonstrable results and genuine dependency edges, not simply by file or technical layer. A broad migration may need expand, migrate and contract stages. Dispatch only ready work and also check shared-file, interface, environment and service conflicts: absence of a graph edge does not prove safe concurrency.

Before expanding parallel implementation, account for contributions awaiting integration, review or verification and who will resolve them. If returns accumulate faster than those checks can finish, prioritize that pending work and reduce new dispatch until verification can keep pace. Keep unaffected work moving. Apply this to actual coordination pressure; small tasks need no separate queue or fixed worker quota.

Read [roles and handoffs](references/roles.md) when delegating or integrating multiple contributions. Retain scope, shared-record writing and final delivery under one coordinator. No fixed team size is required.

**Ready when:** ownership is clear and each active unit has an outcome, allowed changes, dependencies, acceptance and an executor; blocked units have a next condition.

## 3. Implement and integrate

Size the next step by what your checks cover, how reliably they catch mistakes and how soon they return a result. If later work depends on an uncertain assumption, prefer a quick check that can expose the error. With weak feedback, take a smaller verifiable step. Continue independent work. For costly errors that depend on shared state, [check possible interruptions](references/concurrent-changes.md) before committing to a design.

Follow the repository's design and validation conventions. When choosing tests or building a requested suite, use the shared [test-value method](../investigate-with-evidence/references/test-value.md). For a new capability, check the agreed outcome and preservation conditions. Low-impact wording edits need proportionate checks, not artificial tests.

Before reusing a build or validation entry point, identify the executable that will run and its startup or persistent write effects. When those effects are uncertain, use the [investigation setup method](../investigate-with-evidence/SKILL.md#choose-a-discriminating-check). Wait for the build that produces a required artifact before running it; independent work can continue. A separate checkout does not isolate shared build outputs or user-level installation state.

For a defect without reliable baseline evidence, prefer a safe, inexpensive reproduction before editing. An existing test or manual check can suffice. If the original unexpectedly passes, check the trigger, executed path and assertion. Compare the same case on the integrated repair.

For a new or extended suite, [choose the setup and exercise uncertain shared steps](references/test-suites.md) before expanding dependent cases.

Workers return changes, inspected code state, actual checks, new evidence and remaining limits. Integrate dependency-ready contributions while preserving unrelated work. Resolve conflicts against the agreement, then validate the integrated state. If new evidence changes a shared assumption, update the record and affected owners before they continue dependent work.

For a requested suite, [verify the command, selected cases and project instructions](references/test-suites.md#verify-the-command) against the integrated version.

When the repair changes mechanism or intervention layer, revisit the affected paths and preservation checks. Update the rating and validation plan when their assumptions change.

Handle in-scope defects discovered during implementation. Preserve independently actionable side findings through co-active Yak or the authorized working-record method without silently adding their repair to the task. For record-backed work, when a deeper cause changes the repair, [match the observation](../assess-findings/references/records.md#match-an-observation-before-registration) again. Update the original record for every unmet case. Return genuinely new product scope to the user.

**Complete when:** the agreed implementation is integrated, affected assumptions are reconciled, and remaining limitations or blockers are explicit.

## 4. Review and verify the actual result

Keep three questions distinct: does the change implement the agreement, does it follow repository standards, and does the behavior work under the tested conditions? Use [Review Change](../review-change/SKILL.md) when available for the Standards and Spec review of the selected change. Give it the agreement, examined state and relevant guidance; it returns evidence and findings for this workflow to handle. It does not replace execution. If unavailable, perform proportionate review inline and state that the shared method did not run. Activate explicit-only alternatives only when the user selects them.

For behavior comparisons, use the [comparison evidence method](../write-pr/references/comparison-evidence.md) when available.
Otherwise compare the base and integrated revision with the same input, operation and observation point.
Check the acceptance case and nearby behavior that shares the changed path.
Report the revisions, observed results, setup differences and any unsupported claims.
Keep completed local checks valid even if PR writing remains pending.
When drafting a PR, give the writer the comparison and its limits, including publishable media when the claim needs it.

When repairing runnable commands or configuration examples, use the [documentation verification example](references/documentation-verification.md) to check the edited document from its stated starting conditions.

Choose independent review or verification when complexity, risk or hidden author assumptions justify it and delegation is available. Give a verifier the acceptance conditions, delivered artifacts, setup and safety constraints, not a preferred verdict. Inline checks remain valid where proportionate but are not labeled independent.

Record each meaningful review finding's disposition: repair a supported in-scope issue, explain evidence against an unsupported claim, or return a scope-changing choice to the user. Recheck affected behavior after repairs or integration changes. Bind evidence to the examined code state and environment; an earlier worker branch passing does not establish that the final integrated result passed. Missing execution access remains an explicit verification limit.

For follow-up reviews, use [Review Change's revision method](../review-change/SKILL.md#5-review-a-revision) when available. Otherwise, review inline: retain finding dispositions and examined revisions, recheck changed or affected behavior and unresolved findings, and widen for risk or new evidence. If inline review rounds add little evidence or undo earlier fixes, resolve the cause before continuing. In either path, the implementation owner handles findings and scope decisions; completing a review pass does not mean its findings are fixed.

**Complete when:** material findings are resolved or explicitly pending, and the final change has proportionate evidence for its acceptance and preserved behavior without claiming unrun checks.

## 5. Deliver and write back

Inspect the final diff, target branch, existing PR and applicable commit conventions. Whenever drafting or revising a PR title or description, including direct follow-ups and single-field edits, read and apply the [Write PR method](../write-pr/references/pr-writing.md). Supply the agreed scope, base and head, current PR text, relevant issues and Records, verification evidence and the final patch risk. Apply its required English-writing dependency and its rules for incomplete evidence. If the method is unavailable, return the factual handoff and identify the pending writing step. A local or commit-only endpoint needs this method only when PR text is requested.

Keep useful adjacent work and excluded matches in authorized Records. When shortening an account for the author, preserve the supported scenario and its limits.

Within the user's implementation request and authorization, commit and create
a Draft PR or update the matching PR without creating a duplicate. Preserve
an existing PR's draft/ready state unless a change is authorized.

Create GitHub PRs only with `gh pr create --draft`, with or without attachments.
Never use a GitHub connector to create a PR, even as a fallback.
If `gh` is unavailable or lacks PR creation permission, report the blocker and leave creation pending.

For PRs with attachments, use the [publication guide](references/pr-publication.md)
to choose the upload target before publishing and verify the result afterward.
For every published PR, check the actual title, base, head revision and
rendered body against the handoff.
Attach the PR to the current task when the host requires it. Never merge it as part of this skill.

When delivering a new or extended suite, [hand off the verified command](references/test-suites.md#hand-off-the-run) and any coverage gaps.

Report the actual patch's risk with its reason, the decisive checks and any gap that affects the requested endpoint. Reconcile differences from the initial estimate using evidence from the integrated change. For recorded work, include this judgment in the same writeback.

For recorded work, [append each verification attempt](../assess-findings/references/record-fields.md#append-decisions-and-evidence) before saving. Keep the target, covered cases and unresolved failures with that attempt.

Write the actual PR link, provenance, coverage, checked state/date, final-state verification evidence, changed relationships or affected conclusions, and remaining work to each affected existing record under its recording authority. Changes to a formal issue or spec follow that source's own authorization; a direct implementation request does not require creating a record. Update claims and next actions for each required case. Apply the [archive criteria](../assess-findings/references/record-lifecycle.md#archive-reopen-or-delete) before closing follow-up. Use the [shared checkpoint](../assess-findings/references/record-checkpoints.md) for authorized updates. Keep code and record commits in their respective repositories. Keep publishing and local writeback as separate outcomes. A failed writeback does not undo a successful publish. When the external result is uncertain, use [external-action recovery](references/external-action-recovery.md) to reconcile it before retrying; retain the specific pending action and its evidence.

Clean or transfer only task-owned resources, preserving required evidence and unfinished work. Return the actual delivery link or local result, relevant verification, record paths and any blockers. Do not mark the change fully delivered while a required PR or record update remains pending.
