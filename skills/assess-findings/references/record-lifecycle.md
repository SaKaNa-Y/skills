# Delivery and record lifecycle

Apply the [history and collection checks](records.md#check-the-collection) before reading records.
Respect the caller's tracker access and [write authority](records.md#resolve-the-destination-and-authority).
A status lookup grants no permission to change a record or a PR.

## Reconcile delivery on access

When resuming a record, recommending implementation or updating delivery, check known PRs if tracker access permits.
Reuse fresh evidence from this task. When links are missing, bound the search by verified repository identities.
Use issue references, distinctive behavior, known branches or commits, or a configured author identity.
Compare each plausible PR with the actual scope.

Keep the delivery link, role, ownership and covered cases. Authorship alone cannot establish coverage.
A third-party fix can resolve the behavior without becoming our contribution.
Distinguish issue closure, PR merge and the verified user outcome.

Use a fresh provider observation or an authorized dated snapshot. Label snapshots with their dates.
Report no match only within the searched scope. If access is unavailable, keep the status unknown or last known.
Reconcile missing links on the next permitted access. No background monitor runs.

## Archive, reopen or delete

Follow transferred work to the surviving record. Recover the [agreed outcome and any scope changes](scope-comparison.md#establish-the-comparison). For every required case, cite the applicable verification or state the gap. Apply the latest user decision first.

| Condition | Action |
| --- | --- |
| The user asks to resume the outcome | Reopen the record and state the requested scope and next check. |
| The user explicitly stopped pursuing the outcome | Archive with the decision, reason and remaining failures. A repeat of a known failure leaves that decision in force. |
| A required case still fails or lacks verification | Update the original and name the next check. Reopen it if it was archived as resolved. A closed PR, rejected design or deferral leaves the goal open. |
| Every required case passes | Archive as resolved after accounting for any independent follow-up. A merge or a warning alone supplies no verification. |

**Independent follow-up.** Reuse the related account or capture the lead under the workflow’s eligibility rules. An unselected idea can stay in its batch. Explain why the original outcome holds without that work. Verify links in both directions and [record each borrowing decision once](records.md#use-the-relationship-map).

**Move or reopen.** Record the reason and category. Move the whole directory to `<project>/archive/<number>-<short-name>/` or back to the active category. Apply the [navigation rules](records.md#classify-work-and-maintain-the-overviews) and [archive presentation](record-presentation.md#current-summary). Follow the [Archive field rules](record-fields.md#edit-the-current-summary). Record a user request, regression, revert or new evidence that prompted reopening.

**Delete only on explicit instruction.** Check inbound references and repair links needed by other records before deletion.

For any authorized move, reopening or deletion, choose the full procedure at the [save checkpoint](record-checkpoints.md). Verify that the affected history, links and totals agree with the decision.
