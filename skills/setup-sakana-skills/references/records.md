# Configure Records

Use when a supported consumer needs persistent observations, opportunities, assessments or implementation progress. Install Assess Findings with Investigate with Evidence for those consumers. The authoritative runtime contract is [Records](../../assess-findings/references/records.md); Setup does not duplicate its algorithms.

When history permits, [verify Records v1](../../assess-findings/references/records.md#check-the-collection) at the chosen root. If the required declaration is missing or invalid, report the exact gap and leave the collection unchanged. Apply the [project matching rules](../../assess-findings/references/records.md#locate-the-project-and-record) before using project guidance. Preserve a confirmed project ID when several entries share a repository. Keep a missing or malformed detail separate from an invalid declaration. From each installed consumer, follow the [procedures it needs](../../assess-findings/references/records.md#choose-the-procedure). For a writer, include the [fields](../../assess-findings/references/record-fields.md) and [checkpoint](../../assess-findings/references/record-checkpoints.md). Resolve them from the same active installation or selected checkout. Do not assume the source checkout matches an installed copy.

When history permits, identify the relationship map, query command, generator, save commands and required checks. Record how to invoke each from the root. Identify which rules they cover. For every uncovered rule, point to the installed [manual checks](../../assess-findings/references/record-checkpoints.md#manual-checks). This includes all rules when no validator exists. A failed or unavailable required check remains a blocker.

Setup creates no project entries. A writer can [register a project](../../assess-findings/references/records.md#locate-the-project-and-record) with its first eligible update.

Prepare a guidance document with the exact choices the user has made:

- Records root and project identity; upstream/fork when relevant.
- Stable source and project IDs, declared project path and valid details if present, evidence and coverage indexes, and overview ownership.
- Which record kinds may be saved or updated during ordinary work.
- Whether local commits are authorized for those kinds: one per new record or substantive update, wording changes grouped. State that amendments and pushes require separate instructions.
- The canonical tracker guidance pointer, separately from records.
- Verified PR search repositories and known authors or explicit implementation provenance, with missing identities left unknown.
- The installed shared-record contract's actual path, verified to exist for the selected client.

Put reusable defaults in the approved user-level guidance, project-specific identity and overrides in project guidance. Resolve each field as current instruction, project override, then global default. Preserve explicit authority restrictions; a location override alone does not grant commit or publication permission.

An entrypoint can use this form after substituting the approved guidance path:

```markdown
### Records

Before capturing findings, resuming recorded work, starting implementation or preparing a PR, read the records guidance at <approved guidance path>. When history permits, verify Records v1 before reading or writing the collection. Reuse relevant records and check existing ownership and delivery state within the task's history-access boundaries. After material decisions or delivery, update the original record with evidence and PR coverage under its save and commit authority. Independent audits defer historical findings until their gate opens.
```

Resolve the actual path in the proposed text; do not leave the placeholder in user configuration. One pointer may serve ordinary chats without requiring an explicit skill invocation, but it is guidance rather than a guaranteed event hook. No background synchronization is configured.
