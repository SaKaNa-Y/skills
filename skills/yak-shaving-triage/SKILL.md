---
name: yak-shaving-triage
description: Guard engineering tasks against yak shaving. Capture independent observations in configured working records, assess related findings, and reconcile formal tracker work without diverting the active task.
metadata:
  author: sakana
  version: "2026.12.22"
---

# Yak Shaving Triage

Notice broadly. Solve the current problem. Preserve the rest.

Start with the engineering task, whether selected by the model or the user. A later invocation joins the current task. Stay active until the User Problem is complete or the user stops this skill. The User Problem is the currently authorized outcome and boundaries; its workflow owns necessary investigation, implementation and verification. Ordinary work needs silent checks, not recurring scope reports.

Use [Assess Findings](../assess-findings/SKILL.md), installed with `investigate-with-evidence`, for qualification, relationships and recommendations. Reuse existing assessments from Just or Explore. A missing dependency leaves the judgment pending while feasible main work continues.

## English output

`simple-english` is optional. If it is installed and readable, use it when
writing or revising English prose. Reuse instructions already loaded.
If it is unavailable, write clear English and complete the task normally.
Its absence does not require installation, an exception, or draft-only delivery.

Preserve meaning, uncertainty, requirement strength, domain terms, and requested
formats when style rules conflict. Keep the requested language. Preserve code,
identifiers, commands, original quotations, and historical evidence.

## 1. Establish capture and guard the next branch

When capturing a side finding, compare its outcome with the parent lookup before deciding whether to reuse a record. Inherit the parent history gate. When it opens, reuse a matching receipt or query for the side finding and pass the result to the coordinator. Follow the shared [relationship lookup, handoff and save rules](../assess-findings/references/records.md#use-the-relationship-map).

Read the [records contract](../assess-findings/references/records.md#resolve-the-destination-and-authority) to resolve the user-selected repository, project identity, save/commit authority and [Records v1 declaration](../assess-findings/references/records.md#check-the-collection) within the history gate. Reuse configuration. If the destination is missing, ask once while continuing the main task. If the contract or destination is unavailable, preserve unsaved observations with the blocker and continue feasible main work. Read prior findings only when the active task's history gates permit it. Setup is optional and is not invoked automatically.

When triaging a concrete project clue, consult the matched [project guidance](../assess-findings/references/records.md#read-project-guidance) within the main task’s history limits. Reuse guidance the coordinator already read.

Compare each concrete clue or contemplated task switch with the User Problem. With Just, use its declared batch: retain necessary investigation in that batch and save independent new outcomes for future work. Remaining side findings do not extend the batch or prevent its closure. Necessary investigation or repair remains with the main workflow at whatever depth it needs. Independent observations can be captured before final assessment; a suspicion without concrete evidence remains a note, not a confirmed finding. Use [discovery lenses](references/discovery-lenses.md) for a bounded check of an unresolved clue, or exploration explicitly requested by the user. Reuse already sufficient evidence.

Once history opens, [match the observation](../assess-findings/references/records.md#match-an-observation-before-registration) before assigning a number. Return deeper causes and missing cases to the original problem. At a [shared checkpoint](../assess-findings/references/record-checkpoints.md), save independent observations and their evidence in the configured record, or return an update to its coordinator. Keep separate facts, hypotheses, current assessment and implementation progress. Persist essential evidence before disposable cleanup. A record is not a formal issue: [issue capture](references/issue-capture.md) governs issue readiness, canonical reconciliation and tracker publication.

**Complete when:** each branch belongs to the main task, has a saved or explicitly pending observation, or is excluded for a stated evidence-based reason. Continue the main task.

## 2. Assess and reconcile without duplicate work

Use the shared [coordination method](../assess-findings/references/coordination.md). If it is missing, report the gap and leave unsupported judgments pending. The coordinator can handle each question directly or assign a bounded role. A discovery worker checks one concrete clue. An Assess owner judges the finding and its relationships. A reconciliation worker searches existing records and implementation coverage. These assignments have distinct questions and reuse existing results. None independently repairs the side problem or publishes it.

Before canonical tracker research, check [search eligibility](references/issue-capture.md#wait-for-search-eligibility). When eligible and independent search can proceed while the main task continues, use [background reconciliation](references/background-reconciliation.md). Otherwise perform a bounded search at a suitable checkpoint or retain it with a reason and next action. Closed gates apply to workers too. Revisit pending work on gate changes, resumption and completion.

Assess owns action value and suggested priority; Yak owns record identity, reconciliation disposition, report ordering and approved tracker publication. Return material search results and delivery coverage to the same assessor; revise affected judgments instead of rerunning the whole assessment. For confirmed findings request suggested priority through Assess, preserving its scale and limits. Related problems can share a cause while keeping separate acceptance boundaries.

Once the tracker gate opens, [check known PRs and search for missing links](../assess-findings/references/record-lifecycle.md#reconcile-delivery-on-access), including on report-only tasks. Within the permitted scope, use the verified product upstream for read-only investigation when no canonical tracker is configured. Return what upstream reports, what the implementation covers, and any remaining gap to the reporting owner. For an inconclusive search, give its scope or access limit. Keep the canonical destination pending when Tracker Guidance is missing.

**Complete when:** each eligible finding has an owner and result or a pending reason and next action, shared records reflect returned evidence, and ordinary side work has not displaced the User Problem.

## 3. Close and hand back

Report the main task's actual status, collect dispatched work and revisit pending findings. End unproductive canonical searches as Reconciliation Blocked with their limits. Present findings under the [outcome reporting contract](references/issue-capture.md#report-the-outcome), preserving confirmed defects, opportunities and unresolved observations separately. Show recorded paths and save/commit failures as well as canonical matches.

For formal tracker mutations, present exact drafts and obtain Tracker Write Approval under issue capture. Reused records need no mutation. Without canonical guidance, collect one destination question, then reconcile before proposing a write. An authorized record can retain evidence and a pending tracker draft without implying publication.

On pause or stop, stop dispatch and affected workers promptly, preserve checkpoints, and transfer or clean owned resources. Stopping Yak alone leaves the main workflow under its existing authority. Resume from recorded state and inherited evidence gates rather than repeating completed searches. Apply the record lifecycle when later evidence supports archive or reopening; PR merge alone does not settle acceptance.

**Complete when:** task status, every observation's assessment and persistence state, eligible reconciliation results or blockers, and every approved tracker mutation's actual result are clear and recoverable.

## Urgent findings

For credible security, data-loss or destructive risk, notify the user immediately, stop actions that would realize the risk and preserve sanitized evidence. Maintain independence gates and tracker publication requirements. Repair changes scope only when the user authorizes it.
