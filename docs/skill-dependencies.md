# Skill dependencies

Start with the step you want to complete in the installed `SKILL.md`.
Follow its links to the Markdown instructions for that step. Check when
the method applies and what you can still finish without it. The
[installation recipes](guide.md#combine-skills) group skills for common tasks.

## What changes with the task

[Implement Change](../skills/implement-change/SKILL.md) uses two methods
from the same skill.

- For [behavior comparisons](../skills/implement-change/SKILL.md#4-review-and-verify-the-actual-result),
  the comparison method is optional. You can still compare the revisions
  with the same input, operation and observation point.
- To [draft or revise a PR title or description](../skills/implement-change/SKILL.md#5-deliver-and-write-back),
  follow the [Write PR method](../skills/write-pr/references/pr-writing.md#prepare-the-draft).
  It requires `simple-english` for the English PR text. If that skill is
  missing, return the facts and leave the text unchanged. Completed local
  checks still count.

[Browse Records](../skills/browse-records/SKILL.md#english-output) can finish
an English response without `simple-english`. Its own instructions make that
support optional.

## Read a dependency path

Follow each step in the copy you are using. For example,
[Just Use It](../skills/just-use-it/SKILL.md) calls
[Assess Findings](../skills/assess-findings/SKILL.md) to evaluate findings.
Assess Findings uses Investigate with Evidence when a fact could change
the judgment. That makes the investigation an indirect dependency of
the audit for that decision.

A relative link can identify a specific method. A name alone may match
several skills. If the wording or source is unclear, keep the possible
matches with the original passage. A suggested next task, example or
installation recipe alone does not establish a dependency.

## Write a dependency instruction

In the step that uses another skill, name the method, link to its instructions
when known and state when it applies. If it is missing, say which work
remains pending or how to finish without it. Put details for a specialized
branch in the Markdown reference that the step tells the reader to open.
Keep each method's [invocation policy](guide.md#invoke-skills) and the
task's permissions intact.
