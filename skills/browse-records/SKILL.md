---
name: browse-records
description: Browse working records, their recorded status, and the evidence behind each item.
disable-model-invocation: true
metadata:
  author: sakana
  version: "2026.12.22"
  dependencies: references/dependencies.json
---

# Browse Records

Show a read-only view of the current records at the configured root when the user explicitly invokes this viewer. A general status question or another workflow finishing does not activate it. The records remain authoritative; this view helps the user locate and understand them without reassessing or maintaining them.

## English output

`simple-english` is optional. If it is installed and readable, use it when
writing or revising English prose. Reuse instructions already loaded.
If it is unavailable, write clear English and complete the task normally.
Its absence does not require installation, an exception, or draft-only delivery.

Preserve meaning, uncertainty, requirement strength, domain terms, and requested
formats when style rules conflict. Keep the requested language. Preserve code,
identifiers, commands, original quotations, and historical evidence.

## Resolve the view

Respect the active workflow's history gate. With history closed, defer all record reads and report that limit. Otherwise use the current explicit instruction, applicable project guidance, then global configuration to locate the records root. Reuse a known location. If unknown or inaccessible, identify the missing location or access. Do not create a store.

Read `records.json` first. Require `type` equal to `records`, integer `schemaVersion` equal to 1, a stable nonempty source `id` and a `projects` array. Require unique nonempty project IDs and distinct relative directory paths inside the root. Require a regular manifest and IDs without surrounding whitespace. Reject duplicate keys, overlapping or aliased directories, redirects, absolute or drive-prefixed paths, `#`, backslashes and empty, `.`, `..`, `.git`, `.venv` or `__pycache__` components. Check actual directories, including nested paths. A missing, unsupported or invalid required declaration stops the view. Report the path and cause. Never infer a collection from filenames.

Read optional `name` and `repositoryUrl` independently. Show a nonblank single-line name or the relative path. Show only a direct credential-free HTTPS or SSH repository address, including `git@host:owner/repo.git`. Reject personal usernames, aliases, checkout paths, page links, queries and fragments. Report each invalid field by project and reason, hiding its value. A missing field needs no warning. Preserve usable fields.

Use the known record's project or the explicit choice. Resolve conflicts first. Otherwise compare repository addresses offline. On GitHub match the full owner and repository ignoring case, a trailing slash, clone suffix and standard HTTPS versus SSH spelling. Keep forks separate. On other hosts preserve the path, port and transport. Only if the address is absent, include a complete host, owner and repository ID match under an established convention. Without an established convention, include a plausible complete ID as a tentative candidate. An invalid address disables both matches. Never generate a link from an ID.

Use a unique, unambiguous match. For competing or tentative matches, show each name, stable ID, reason and address. Use relative directories when addresses cannot distinguish namesakes. Wait for selection before expanding one project. A name, branch, directory or host prefix alone cannot select it. Leave the collection unchanged, including missing and empty projects.

Default to the current or clearly identified project. When no project is identified, show the root's project directory and recorded summaries instead of expanding every project. Within a project, show active Findings, Improvements and Explorations separately, with archived counts and a link to archived records. Honor explicit category, item, group and lifecycle scope; “only Improvements” selects the recorded Improvements. Keep lifecycle scope separate: a category or keyword filter retains the active-only default unless the user asks to include archived items. On follow-up, retain applicable scope and replace only the dimensions the user changes; an explicit whole-group request selects its recorded members.

Count only `<declared-project>/<findings|improvements|explorations|archive>/<item>/record.md` as primaries. Evidence and attachments can contain complete snapshots. Never open absolute paths found in old material. Read the applicable overview and compare its entries with the project record files. Follow primary-record sections for the requested items, displayed status and relevant filter fields. Inspect enough of unindexed candidate records to distinguish an omitted identity from supporting material. Evidence files and audit reports are not automatically additional items. Read lengthy evidence and history only when requested or needed to explain a material conflict.

## Read Records v1

Read summary fields, `Decision`, `Check` and `Shared result` only from top-level list items. Require the exact bold label first. Read only the consecutive code spans after it as values and attributes. Follow cases under decisions, results under checks and dispositions under results. A result starts with its status in a code span.

Ignore examples and quotes. If a current field such as `Risk` appears only in ordinary prose, flag the missing field and link the text. Show any apparent restriction separately when its scope is unclear.

Identify each primary by source ID and lowercase record UUID. Flag missing or duplicate IDs, missing summaries and malformed fields. Qualify affected totals. Read `Current summary` for the assessment, options, handoff, deliveries and plans. Keep pending questions, recommendations and explicit limits separate. Defaults and earlier accounts cannot fill a missing current field. Follow explicit historical citations when needed.

Resolve `replaces` within each decision scope. A `product-delivery` pause blocks product commits, pushes and new PRs. A `product-commit` pause leaves the product changes uncommitted. A `pr-changes` pause protects the PR linked in both the decision and its `Delivery`.

For these limits, `resumed` must replace the matching `paused` decision. For `pr-changes`, both decisions must link the same PR. If the chain conflicts, report the conflict and keep the original restriction visible. A valid resumption ends only that hold and grants no new authority.

Read the event date from the level-two `YYYY-MM-DD` heading. `Undated` means unknown. Flag structured decisions outside those sections and exclude them from current decisions. For each `Check`, read the phase, optional `for` decision and optional pinned commit from the current level-three heading. A new heading at the same or higher level ends that context. Count only the inline results under that attempt. Follow `covers` to the agreed cases of that decision. Keep `tool` diagnostics separate. A report, shared result or shared PR adds no case credit. A `Disposition` applies only to its result, stage and target. Report missing or conflicting references. An unpinned attempt cannot establish coverage on the current head.

Show `Work` as last reported progress. Keep `Next action` instructions marked `now` separate from `after-merge` plans. Keep each fix, role and recorded review separate. A single fix PR supplies the default merge condition. Include all additional required PRs in the instruction. A reference alone supplies no condition. With several fixes, use the stated set or report the ambiguity. A retest becomes due only when the recorded evidence confirms all required merges. Preserve explicit holds. Show missing instructions as unknown. A routine suggestion to await review cannot fill the recorded next action column. Read only the saved evidence. Never run a validator, synchronize a PR or write a file while browsing.

## Preserve record meaning

A Problem Identity is the recorded problem or opportunity and its acceptance boundary. One primary follows each independent outcome. Multiple cases, evidence files, locations or PRs can concern that outcome. Follow former identifiers to the surviving record and count it once. Show its recorded cases and any unmet conditions. A shared PR alone does not combine independent outcomes. Use established links and recorded relationships; show ambiguous identity or a broken primary link as a limitation instead of silently merging or dropping it.

Keep these dimensions separate:

- **Category:** Read the category from the current record and its project entry. If they disagree, report the conflict. For a former path, follow the recorded mapping to the surviving primary.
- **Assessment:** the recorded judgment, confidence, rationale and suggested priority where present.
- **Handling and lifecycle:** decisions, selection, deferral, implementation, verification, delivery and active/archived status. An assessed item may still await selection; deferred does not mean archived, and a shared PR does not give every member the same outcome.

Display conflicting index/body values with links to both. A clearly dated superseding section can identify the recorded current account; unexplained disagreement remains visible. Report missing entries or fields as missing. Totals affected by ambiguous identities or incomplete access are qualified, not presented as reconciled counts.

State the local source being viewed and the relevant recorded dates or versions. Reading a record today does not refresh its evidence or PR state. Keep delivery status labelled as recorded, with its checked date when available. This workflow performs no remote refresh, pull, record edit, commit, push, tracker mutation or experiment. Requests for reassessment or maintenance belong to their owning workflow under the user's separate scope.

## Order and filter

Preserve project-index order within each category by default. Support requested sorting by recorded priority, dated substantive update or handling state, keeping source order for ties. Keep unknown values visibly unknown and after known values for a requested sort; file modification time is not a substantive-update date. State a chosen sort direction when the user leaves it unspecified.

Apply requested filters for project, category, recorded assessment, handling/lifecycle, recorded priority, keyword, or linked issue/PR/repair group. Combine dimensions with AND and alternatives within a dimension with OR. Inspect relevant primary-record content for these fields rather than searching only overview titles. Use only recorded group membership.

Keep “unassessed” distinct from “assessed, awaiting selection.” Interpret “unfinished” as active/not archived unless context specifies a narrower meaning, and state that interpretation. Report active filters and matched versus inspected identity counts. If unreadable records could match, show that coverage limit rather than reporting a definitive zero. Preserve all matches; for a long view, state paging coverage and how to reach the remainder instead of silently selecting a top few.

## Present and finish

Use the conversation for the default view:

1. State scope, source and freshness limits. Put material conflicts, missing entries and count limitations before totals.
2. Show qualified totals and separate category tables with **Item | Recorded assessment | Change risk | Handling status | Recorded next action**. Link each item to its current primary file or section. Keep issue/PR links with handling. When a recorded relationship changes the submission decision, include the reason to group or separate items, or identify a discussion-only link. If the user asks about a relationship the records leave open, say it is unassessed. Include priority when recorded. Show the recorded change risk with the proposal or patch it applies to. Preserve unrated or missing values. Provide the archived-record entry point for the selected scope.
3. For requested archived items, show the category at archival, whether the accepted problem was resolved, why it was archived and its related delivery. Expand requested details rather than inserting full evidence into every row.

A focused item detail contains its scenario and impact, assessment with basis/date/version, handling and delivery, decision-changing unknowns, next action and acceptance, plus original record/evidence links. Keep consequential contrary evidence or conflicts visible in that detail. Full logs, long reproduction procedures and history are optional on request. A group view shows shared work and each member's own assessment, handling and acceptance.

Treat tables as comparable rows, not a mandatory shape for a single short answer. Avoid a combined completion percentage across different kinds of work. Interactive artifacts are an optional presentation request, not the default; any requested artifact is a labelled source snapshot, never a second canonical record store. The conversation itself needs no saved summary file.

Before finishing, check that each displayed item and field maps to the inspected original record, counts use the same scope as filters, links resolve, and unknowns/conflicts remain visible. State any incomplete coverage. Completion means a faithful view with traceable sources, not repaired records or freshly verified product status.

When showing relationships, read the configured central relationship map and follow its source and reverse links to the primary records. Keep the viewer read-only.
