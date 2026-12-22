# Records v1 fields

Use this syntax after [matching the outcome](records.md#match-an-observation-before-registration). The [checkpoint procedure](record-checkpoints.md) covers evidence review, saving and verification. The examples are fictional.

## Start or resume

Use one `record.md` per independently resolvable outcome. Generate a lowercase UUID once. Preserve the source ID and record UUID on a move, reassignment or reopening. A display number, path or PR cannot replace either ID.

Start with one level-one title, then `## Current summary` with `ID` and `Assessment`. The [worked example](#seed-shelf-example) shows a complete active record. Use new IDs and actual evidence when writing.

Choose `confirmed`, `suspected`, `proposed`, `disproved` or `unknown` for the assessment. Move superseded instructions into history.

Preserve the original observation, Markdown and evidence across updates. If an assessment explanation holds the only copy of the initial sentence, retain that sentence in the earlier account before replacing it. Date the change of judgment and explain what changed. Keep the latest assessment in the summary.

Keep full descriptive Markdown separate from formal fields. Under a separate heading such as `## Initial observation`, quote each line of a simple example, including blank lines. A quoted link definition can change links elsewhere in the record. For arbitrary pasted Markdown, reference definitions or links that must remain verbatim, use a literal code fence longer than any run of its delimiter in the source. Keep navigable evidence links outside that fence. Before a repair that moves link targets, preserve a verbatim copy of any earlier description whose links could change. Preserve the content and any inner fences exactly. Begin a summary explanation with prose so a leading code span cannot become an attribute. Compare the recovered description with the source. Check the resolved targets of deliveries, checks and evidence links. Verify that sample headings, decisions, actions, results and relationships added no formal facts or graph edges. If the comparison fails, preserve the draft outside the primary until resolved.

## Write structured fields

Start each summary field, `Decision`, `Check` and `Shared result` in a top-level Markdown list item. Put the exact bold label first. Put the values and attributes in consecutive code spans immediately after the label. The first link or prose ends that sequence. Keep each summary field or decision in one paragraph.

Nest cases under their decision, results under their check and dispositions under their result. Start a result item with its status in a code span. Options can contain a nested list. Ordinary paragraphs, quotations, fenced examples and historical prose supply no structured fields.

Before saving, read each changed item as the reader will. Compare the recognized fields, scopes and effective decisions with the intended update. For example, the [pause](#append-decisions-and-evidence) must apply to `product-commit` until the matching resumption. A bold label in a paragraph can pass validation while the reader misses the limit.

## Edit the current summary

Update the assessment, priority and risk in place when they change. Preserve a material former judgment and its basis once in dated history.

Use the exact field `Risk`. The display column is called Change risk. Use `Priority` for the problem and `Risk` for the proposed or actual change. Put `suggested` before the priority or `chosen` for a user choice. Keep one of each field. Only `Next action` and `Delivery` can repeat in the summary.

After work starts, bind `Work` to the effective selected decision. Give the owner, portable execution location and last actual action. Retire the handoff when it ends. A PR alone cannot release the owner.

Use `Options` for actual alternatives in the summary. Add `recommend=no-change` to `Assessment` only for an explicit recommendation. Use `recommend-scope` to limit it to one scope. A recommendation leaves the decision open. For example, this assessment recommends keeping one part of the interface unchanged.

```markdown
- **Assessment** `confirmed` `recommend=no-change` `recommend-scope=labels` The sort is wrong. The labels match the catalog.
```

Keep each remaining instruction once in `Next action`. Mark an immediate instruction with `now`. Omit it when a pending decision or the review state supplies the whole next step. Replace or retire it on completion, cancellation or a change of plan. Use `after-merge` for a separate integration plan. Keep a pause and its resume condition with the decision. Report an unknown step as a gap. Keep routine suggestions separate from instructions.

Add a `Delivery` with its role (`fix`, `alternative`, `reproduction` or `reference`), ownership (`ours`, `external` or `unknown`), link and scope. Put the target link first. Use separate items for different PRs. Keep the link across pushes. Preserve dated delivery evidence and its source. With several fixes, keep each target's role, cases and review separate. The combined status may be uncertain. A single fix PR is the default merge condition for `after-merge`. Link additional required PRs in that instruction. With multiple fixes, name the required set explicitly or keep it unresolved. A reference link alone adds no condition. Reading a record grants no permission for live checks.

For `Archive`, give the original kind (`finding`, `improvement` or `exploration`), outcome (`resolved`, `unresolved`, `partial` or `unknown`), known `on` date and reason. Use this field only in the archive. When reopening, remove it from the summary and keep its substance in dated prose. For example, after verifying both cases on the integrated build, retire the completed Work and plans and add the following item.

```markdown
- **Archive** `finding` `resolved` `on=2001-04-14` The integrated calendar passed both ordering cases.
```

## Append decisions and evidence

Keep the summary above the event history. Use a level-two heading for each actual decision or execution day. If the day is unknown, use `## Undated`. Never infer the day from a commit or a file time. A new level-two heading ends the date and the group.

Give each decision a local ID. Start with a lowercase letter. Use lowercase letters, digits and hyphens. Apply the same spelling rules to case IDs and shared result names. Record the decision owner with `by` when known. Use `pending` for an open question without cases. Other choices are `selected`, `deferred`, `paused`, `resumed`, `rejected` and `stopped`. A replacement gets a new ID and names its predecessor with `replaces`. Give independent decisions distinct `scope` values. Keep the same scope on replacements. A rejected alternative cannot displace the selected change.

Define the complete agreed cases once under the decision. Keep tentative lists in prose. Count distinct verified cases on the selected target. Without an agreed set, leave coverage unknown. Nest only `Case` items under a decision. Keep any conditions in the decision paragraph. For a user limit, record a separate `paused` decision without cases. Use `scope=product-delivery` to keep changes local and uncommitted, `scope=product-commit` to withhold a commit or `scope=pr-changes` to protect a PR. For the last scope, link the same PR as its Delivery. A `resumed` decision replaces that hold without granting new authority. Keep the protected PR link on both entries.

```markdown
- **Decision** `paused` `id=hold` `scope=product-commit` `by=user` Keep the patch uncommitted.
- **Decision** `resumed` `id=resume` `scope=product-commit` `replaces=hold` `by=user` The hold ended.
```

Start a level-three heading with the phase in a code span. Use `baseline`, `patch`, `integrated` or `release`. For case coverage, add `for=<decision-id>` in a second code span. If a verified GitHub commit identifies the build, link the exact commit once in that heading. Use the full SHA in the URL. Otherwise, omit the commit and link the specific evidence in each Check. A moving branch or an old report cannot establish current coverage. Start a new group when the phase, decision or target changes. A new level-three heading ends the previous group.

Append one `Check` per attempt. Under each Check, write at least one inline result. Start with `passed`, `failed`, `blocked`, `skipped` or `untested`. Add either `covers` with comma-separated case IDs or `tool` with the diagnostic name. Keep earlier attempts when retesting. Save original reports as optional attachments. Where the repository reserves `raw/`, use `attachments/raw/` or the shared packet’s `raw/` directory. Link the relevant run, line range or entry. Never generate a second results file for Records or derive a missing result from an attachment.

Keep the conditions needed to repeat each attempt in the `Check` or its directly linked evidence. For a command, include the working directory relative to the project root, the command with material arguments and essential setup. For a manual check, give the relevant starting state and action. Link to a report that already gives these details instead of copying them. Omit secrets and flag missing details. Before a rerun, confirm that the command still applies and check its effects.

For a shared diagnostic from the same execution, keep the result under one Check. Add `share=<name>` to its `tool` row. In another record in that project, use a top-level `Shared result` item with the name in a code span. Add `for` only for a decision in the receiving record. A reference supplies context only. Never transfer case coverage or authorization. Similar dates, counts or tool names alone cannot establish a shared execution. For example, another primary that used the identical label check below can include this body item.

```markdown
- **Shared result** `label-run`
```

A failure count cannot settle review. When authorized evidence settles an exception, add a `Disposition` under that result. For example, `review=continue` needs a reason such as `pre-existing`, `by`, `on` and a comparison link. Use one of `review`, `merge`, `integration` or `release` with `continue` or `hold`. Leave an unresolved failure visible without a ruling. Preserve mandatory requirements. Reassess changes to the target, scope, evidence or policy. Never copy a sample judgment into a real account.

Record a documented skill contribution once where the evidence lives. Include the method, result or interruption and any known version. A shared audit belongs in its report. Linking that report from several records supplies no invocation count. A skill name or installation alone proves no use.

## Seed Shelf example

This fictional record shows an active repair after review. Both calendar cases passed on the revised patch. Label lint still failed. Only the review decision has a ruling. The integrated build remains untested. The example uses local evidence sections so it can be checked offline.

```markdown
# Seed packets appear in the wrong order

## Current summary

- **ID** `3ad6c55f-9e72-4caf-81fb-11d14ec1115c`
- **Assessment** `confirmed` The baseline lists May before April. See the [calendar](#baseline-calendar).
- **Options** Sort by month or keep the input order.
- **Priority** `suggested` `P2` The calendar gives the wrong planting order.
- **Risk** `Medium` The sort changes all saved lists. Equal months must keep their input order.
- **Work** `for=sort` Sam updated branch `seed-sort` after review and retested both cases.
- **Delivery** `fix` `ours` [Review copy](#revision) covers the calendar. Review remains open.
- **Next action** `after-merge` Repeat both cases on the integrated calendar.

## 2001-04-09

- **Decision** `pending` `id=order` Which order should the calendar use?

## 2001-04-10

- **Decision** `selected` `id=sort` `replaces=order` `by=user` Sort by sowing month and preserve ties.
  - **Case** `month` List April before May.
  - **Case** `ties` Keep the original order for equal months.

### `baseline` `for=sort`

- **Check** [Baseline calendar](#baseline-calendar)
  - `failed` `covers=month`
  - `passed` `covers=ties`

## 2001-04-11

### `patch` `for=sort`

- **Check** [First patch](#first-patch)
  - `passed` `covers=month`
  - `failed` `covers=ties`

## 2001-04-12

### `patch` `for=sort`

- **Check** [Revision](#revision)
  - `passed` `covers=month,ties`
  - `failed` `tool=label-lint` `errors=2` `share=label-run`
    - **Disposition** `review=continue` `pre-existing` `by=reviewer` `on=2001-04-12` [Label comparison](#label-comparison)

## Baseline calendar

In the offline catalog, open Calendar with May, April B, April A in that order. The baseline displayed May, April B, April A.

## First patch

With the same input in Calendar, the first patch showed April A, April B, May. Review found the extra alphabetical sort.

## Revision

The revised Calendar showed April B, April A, May for the original input. From `tools` under the project root, `python labels.py --catalog offline` reported two missing units.

## Label comparison

The baseline and the revision both lacked units on the same two labels. The reviewer allowed review to continue on this revision.
```
