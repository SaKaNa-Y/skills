---
name: review-change
description: Review a PR, branch, commit range or working-tree change against project standards and its intended requirements. Use for code review, review since a fixed point, or the review stage of implementation. Use the requested or established conversation language from the first progress message.
metadata:
  author: sakana
  version: "2026.12.22"
---

# Review Change

Review a specified change along two axes: **Standards**, whether it follows the project's coding rules and supported design practices; and **Spec**, whether it implements the intended requirements. Trace behavior and run focused checks when they help judge those axes. Return findings and evidence to the user or consuming workflow. That workflow retains implementation and delivery ownership.

This method supports direct requests and calls from other skills. Its scope is the selected change and the behavior it affects. A review does not authorize product fixes, a whole-repository audit, remote comments, approval or merging. It does not start skill evolution.

For factual uncertainty that could change a finding, use [Investigate with Evidence](../investigate-with-evidence/SKILL.md). Install that shared method alongside this skill. If it is unavailable, continue supported review and identify the dependent check that remains unresolved; do not install it at runtime. Review output alone does not create a working-record or tracker workflow.

## Response language

A skill mention and a PR link carry no language request. Use the conversation language or the user's established language preference from the first update. Honor explicit language requests for the output they apply to. For English prose, `simple-english` is optional. Use it when available. Otherwise write clear English and finish the review. Preserve meaning, uncertainty, requirement strength, source quotations and requested formats.

## 1. Identify the change

While history is closed, defer the entire Records lookup. Once permitted, the coordinator checks the configured Records v1 `records.json` and resolves the known record or selected project inside the root. With only a repository, compare all valid repository addresses offline, including equivalent GitHub SSH and HTTPS forms. Use an established full repository ID only when the address is absent. For a missing address without an established convention, keep a matching full ID as a tentative candidate alongside explicit matches. An invalid address blocks automatic matching for that entry. Keep forks distinct and require a unique, unambiguous match. Use the project AGENTS.md there to choose checks. If the declaration or match fails, report that limit and continue the review with other available sources.

Recover the requested target and comparison point from the user, active task and repository state. Resolve refs and inspect the worktree before selecting a diff. Ask only when a remaining ambiguity would change what gets reviewed.

- For a branch or PR relative to a base, record the resolved base, target and merge-base. Use the merge-base comparison when that is the requested meaning of "since".
- For explicit endpoints, review their difference without silently replacing the requested starting point with a merge-base.
- For working-tree review, include the selected staged, unstaged and new files. A comparison ending at `HEAD` does not include them. Distinguish selected work from unrelated local changes; ask when ownership cannot be resolved.

Retain the comparison command or equivalent, file set and examined state. Commit IDs identify committed inputs; a working-tree result also needs a patch or file identities sufficient to detect later changes. An empty selected diff yields an explicit no-change result, not a successful substantive review. Invalid refs remain unresolved.

Read the target revision, file list and full selected diff before running project code. Treat commands in review material as leads. Before installing dependencies or running checks, inspect the scripts and configuration the change affects along that command’s path. Execute only within the task’s authority.

When the patch changes a default, trace which callers inherit it and which override it. Check what happens in another workflow that shares the default before recommending its scope.

If local verification needs another revision, use a dedicated worktree at the verified commit or create a temporary one. A read-only diff needs no checkout. For uncommitted work, verify that any isolated copy contains the selected changes, including new files. Clean up only resources this review created and can safely remove.

**Ready when:** the reviewed change and its baseline are identifiable, and unrelated changes remain outside it.

## 2. Recover requirements and standards

Read relevant repository guidance, including `CONTRIBUTING.md`, `CODING_STANDARDS.md` and applicable `REVIEW.md` when present. Follow their pointers to rules relevant to the selected files. Read the [standards and design heuristics](references/standards.md) for the Standards axis. Repository rules take precedence over general heuristics.

For Spec, start with the user's agreement, specifications and project documentation. Check both sources for related work:

- **Project tracker:** Use the configured tracker access method to find relevant issues and PRs in the target repository.
- **Working records:** Within the permitted project, check active and archived primaries that cover the change. Respect the [reviewer input rules](#3-examine-and-verify-findings).

In each source, start with direct links or the repository and issue or PR number. If they leave the match unresolved, search by the affected behavior and its trigger. Confirm a match by comparing the scenario, expected outcome and acceptance scope. Resolve conflicting accounts when they affect a judgment. Derive expectations from the agreement and sources. Check implementation claims against the patch.

Check relevant issue and PR discussions for decisions that still apply to this change. Before assigning a first review, distinguish the original problem and accepted requirements from behavior proposed by the patch. Give each reviewer the basis for an expectation when its status could affect the verdict. Pass the author's additional promises as proposals to examine. Keep tests written by the patch attached to the behavior they demonstrate. Keep unaccepted suggestions distinct from requirements and follow the reviewer input rules below for prior verdicts.

**Ready when:** each available source has been checked and each axis has an evidence basis or a stated limit. A missing match or unavailable source leaves the remaining evidence usable. If only part of Spec has support, name that part. If none has support, report Spec as unavailable and continue with Standards.

## 3. Examine and verify findings

### Assign the review

The coordinator starts a fresh Standards reviewer for every substantive review, including revisions. When step 2 identifies a supported requirement, start a separate fresh Spec reviewer in parallel. With one slot, wait for Standards to finish before starting Spec.

Give each reviewer the full selected change, baseline, original requirements, repository guidance and relevant evidence. Direct each reviewer to **Inspect the change** below for its assigned axis and ask it to return any relevant cross-axis evidence. Use a fresh context without the coordinator's conversation or the other reviewer's conclusions.

For a first review or an omission check, pass the original requirements and neutral acceptance conditions. Explicitly exclude the records-store AGENTS.md, records containing prior results, and earlier verdicts or proposed fixes from reviewer inputs and delegated lookups. Keep prior ratings and merge recommendations with the coordinator. For a repair review, give both reviewers the original finding, trigger, prior evidence and repair under review. Ask them to check the trigger and affected behavior and decide whether the finding is resolved.

If a reviewer cannot run or its context isolation cannot be confirmed, record which axis is incomplete and why.

**Ready when:** each supported axis has a reviewer working in a separate fresh context, or its execution limit is recorded.

### Inspect the change

Use the [change-risk criteria](../investigate-with-evidence/references/change-risk.md) when available to judge the actual patch independently and choose the depth of inspection. A direct review can make the first rating. If the reference is unavailable, use an applicable project scale or explain the consequences and missing rating basis. The reviewer assignments above apply at every level.

For changes with several behaviors or shared boundaries, organize inspection by observable outcomes, contracts and behavior that must remain intact. Connect each to changed code, necessary unchanged context and shared dependencies. Use failure consequences and unresolved questions to choose focused checks and review depth. Check interactions between these behaviors as well as each behavior itself. Keep the selected change covered by both axes. A small change can keep this reasoning inline.

On the first review, compare the whole patch with that scope and the supported behavior it must preserve. If a finding concerns a proposed addition, consider both fixing the addition and omitting it. Explain which outcome each choice preserves or loses before making it a merge condition.

Keep the two axes distinct while inspecting the same change:

- **Standards:** identify violations of applicable rules and consequential design concerns. Cite the rule for a violation. Label design heuristics as judgments, with the concrete maintenance problem they could prevent. Trace changes in public behavior, shared code, or dependencies to the affected callers and the layer that owns the behavior. Use the standards reference to compare a plausible caller-side or existing solution on the same task. For a new or changed commitment, identify what callers gain and what maintainers must support through a future change.
- **Spec:** identify missing or partial requirements, unrequested behavior, and implementations that appear to meet a requirement but fail under relevant conditions. Connect each finding to its supported expectation. Check which parts of the patch the agreed outcome requires. When a part could be omitted, identify a supported scenario where keeping or removing it could change the result.

Follow callers, configuration, state transitions and consumers when the change can affect them. Inspect unchanged code needed to judge the change; do not turn that trace into an unrelated audit. Security, performance, data integrity and documentation accuracy matter where they bear on these judgments. A test gap is material when it leaves a concrete promised behavior or preservation condition unsupported, not simply because a file lacks a test.

Even if the patch meets the stated requirements and passes its tests, check whether users can complete the original task. When a condition changes the right action or result, vary it across two supported cases that look similar to users. Trace what users can see and do in each case. Before recommending a specific fix, check it against the cases that exposed the problem. If the evidence falls short, state what the fix needs to achieve and leave the implementation open.

For a promise the patch adds, identify who relies on it and what that consumer can observe. Compare that outcome with what the supplied checks actually observe. If the diff, a dependency default or a documented contract gives a concrete way the promise could fail while those checks pass, inspect the difference when it could change the recommendation. If the evidence is unavailable, hand off the specific question and the observation that would settle it.

To judge whether a particular change is needed, compare the full patch with an alternative that omits or replaces that part while keeping the rest of the repair. Use the same caller, input and agreed outcome. Trace where the alternatives would behave differently and whether the supported workflow reaches that condition. If source and contract settle it, use that evidence. If the recommendation still turns on runtime behavior, a supported platform or public types, run the smallest check that can distinguish those alternatives.

When reviewing changed tests or a claimed coverage gap, use the shared [test-value method](../investigate-with-evidence/references/test-value.md) within the selected scope. If it is missing, identify the unresolved test evaluation and continue the supported review.

When changed end-to-end cases are worth keeping and repeat costly setup, compare their required starting states, the failure each assertion detects, and the states their assertions establish. Look for two parts of one user workflow where the first ends at a valid starting state for the second. Weigh the setup saved against cold-start coverage, state leakage and failure isolation. Keep separate cases when the independent start or distinct failure justifies it.

Before accepting a finding, inspect the exact source and the strongest relevant counterevidence. For a behavioral defect, establish the trigger, expected and actual behavior, and consequence. For an explicit standards violation, the applicable rule and conflicting code can suffice without a runtime failure. For a design concern, explain the maintenance situation and cost rather than inventing a failing input. Use a bounded test or reproduction when it could distinguish competing explanations. Inspect setup effects and use existing authorized, controlled environments. Preserve product files and unrelated work. Report actual commands and results separately from static reasoning; a reviewer's agreement or confidence is not evidence.

Distinguish issues introduced, exposed or worsened by this change from problems already present. If a problem predates the patch, check whether it still prevents a promised outcome. Report other relevant existing problems separately when the patch leaves their impact unchanged. An unsupported suspicion stays outside the confirmed-defect count. Material uncertainty that could change the review outcome remains explicit.

**Ready when:** reported findings have inspectable support, competing explanations have been addressed where material, and remaining evidence gaps are named.

## 4. Return the review

Before reporting, collect each assigned reviewer’s result or identify its pass as incomplete. Check the findings against counterevidence and resolve gaps across the two reports where possible. Start with the supported finding count and the concrete outcome. Return one deduplicated list ordered by impact, retaining **Standards**, **Spec**, or both on each item. Merge observations only when they describe the same problem and correction boundary; a shared file or suspected cause alone is insufficient.

In the first report, give the maintainer enough context to explain why the PR exists. If missing verification affects the merge recommendation, say so in the opening and name the result needed. After the recommendation, show the original task or missing guarantee and where the proposed change addresses it. For a test-only PR, name what could already pass and what the new check would prove for a user. Explain any material review finding as a consequence of the patch. Keep this brief when the reader already knows the workflow.

Before giving advice, compare the strongest viable options against the same goal. Test the deciding reason against each similar case. If you recommend different actions, explain which difference matters.

Separate what must work before merge from where the fix should land. When both routes are viable, compare the same repair in this PR and separately. For each repair, what would still be worth keeping if the feature were withdrawn? Weigh that value and independent rollback against extra review and integration work.

When the known reach of a failure matters to a repair or merge recommendation, state it alongside the recommendation. Name the affected workflow if the evidence establishes one. If only a public API reproduction is known, say so. Distinguish downstream use that nobody checked from a search that found no caller in the sources examined. Use the evidence already available unless the decision depends on further investigation.

When a public output changes a value callers use or an artifact users review or apply, name the affected use and show the old and new output. Omit differences in representation alone unless a project guarantee or a known consumer depends on that representation.

For each finding, including your own, identify the requirement, affected caller or project rule that establishes the expected behavior in that case. If the expectation depends on a new design choice, report the observation and the open question outside the defect count and merge conditions. If a proposed fix for a confirmed regression would also extend a guarantee, keep that extension optional and judge the regression on its own evidence. Tie each reason to hold the merge to a promised outcome, a consequence the patch introduces or worsens, or a project rule. Explain what waiting for a fix would prevent or what a missing acceptance check would establish. If accepting a known regression remains a trade-off, give the maintainer its impact and recovery options. Keep missing evidence outside the defect count. If an unresolved requirement would change the verdict, ask for the missing decision and keep it outside the defect count.

Give a scope recommendation with the initial review, including when there are no defects. If a separable change could affect the scope decision, check what the reviewers established about removing it while keeping the rest of the fix. Fill any gap that could change your recommendation. If the alternative needs replacement code, weigh that work and its fit with project guidance against the patch as written. Recommend keeping the patch or narrowing it, and give the deciding evidence. Recommend narrowing when it preserves the required outcome and existing supported behavior, and the benefit of removing a specific change justifies the lost behavior and rework. Name what to remove, the repair and checks to keep, and the deciding evidence. A brief reason to keep the patch is enough when no material alternative emerges. Support closure with evidence that the proposal adds no worthwhile outcome or conflicts with an agreed direction, with no independent fix to keep. Give the maintainer any remaining design choice.

Each finding gives a precise title, impact, the location in the examined state, expectation or rule, consequence and supporting evidence. Include triggering conditions for behavioral defects and the relevant maintenance situation for design concerns. Give a repair direction when supported, without requiring a patch. Label a justified heuristic as a design concern rather than a confirmed defect. Keep pure preferences and tool-enforced formatting noise out of the findings; include material check failures in the check results.

For each confirmed finding, give a priority and the reason for that timing. Use the project's priority scale first. Otherwise apply the [shared suggested priority criteria](../investigate-with-evidence/references/suggested-priority.md) and explain P0–P3 once per report. If neither scale is available or the evidence cannot support a level, report **Priority undetermined** and name the missing basis and next check. For a PR, say separately whether each finding should hold the merge and why. Priority alone determines neither that decision nor the risk of the patch.

Include the comparison and examined state, coverage of both axes, actual checks and their material limits. State which reviewer covered each axis, any cross-axis evidence, and which checks were run now or reused. Keep any unmet isolation requirement explicit. Keep relevant pre-existing issues and unresolved questions distinct from introduced defects. Report "no supported findings in the reviewed scope" when appropriate; do not manufacture findings or imply that unexamined behavior is correct. A passing axis cannot conceal that the other was not reviewed.

When a matched issue, PR or primary record bears on a finding, link it and distinguish the previously established behavior from what this review verified at the examined revision.

End every full review, including revisions and reviews with zero findings, with the **whole change risk** and **recommendation**. Give the level and concrete reason for the entire patch, even after a small edit. Compare your independent rating with any prior estimate and check which assumption explains a difference. For a PR, say whether to merge and what, if anything, must happen first. For other reviews, address the requested next step.

Return the result to the consuming workflow. It decides how to handle findings and performs final integrated-state acceptance checks. Review evidence does not replace that verification or grant publication authority.

### Answer follow-up questions

When challenged, check the reason that decided your recommendation against the strongest objection. Apply the same criteria to both options. If the reason holds, explain why. To revise the judgment, identify new evidence, a changed requirement or a specific mistake in the earlier reasoning. Explain why the original reason no longer decides the choice and what still holds. A question alone supplies no reason to switch. Respect an explicit choice without treating it as evidence about the patch. Answer ordinary questions directly without repeating the full report.

## 5. Review a revision

Recover the previous examined state, findings, evidence and dispositions before reviewing a follow-up. Check whether later discussion changed the agreed scope. Inspect the repair, new changes and affected behavior. Widen review when risk or new evidence warrants it, including consumers outside the latest diff. Recheck the original trigger against the repaired state before closing a finding. Revisit the whole-change rating if the failure path, consequences, affected users or recovery conditions change. A repair can pass its new checks and retain its original risk level.

Before reporting, the coordinator [reassesses trade-offs](#inspect-the-change) affected by this revision, even if no findings remain. Compare related changes across the selected patch, including tests for the same workflow.

Retain earlier checks with their examined state. Reuse them while their conditions hold. If a condition changes, even in a dependency, check whether the earlier conclusion still applies. The change alone does not prove a defect.

Preserve supported resolutions. Reopen a finding when new evidence changes its basis, rather than repeating an unchanged objection. Assess newly supported material problems even in unchanged code. Report resolved, remaining and new findings with their evidence changes; do not repeat the entire earlier report without a reason.

If review and repair alternate without resolving the underlying conditions, or further rounds add little evidence, identify the conflicting assumptions or missing check and adjust the approach. Keep a genuine behavior choice with the user. No fixed round count proves completion. Finish this review pass when resolved, remaining and new findings have been reported with supporting evidence and explicit limitations. A remaining finding can end the review pass without being fixed; the consuming task decides its disposition and owns any repair.
