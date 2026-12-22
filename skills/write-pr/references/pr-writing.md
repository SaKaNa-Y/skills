# Write a pull request

The PR title and description must be in English, whatever language the user,
issue or Working Record uses. Apply this method to new text and revisions.
Use this template and its writing rules. Use the target repository to establish
facts. Read its contribution guide and PR template for concrete validation,
compatibility and rollout requirements. Check stale instructions against current
project guidance or tooling. Put applicable requirements and gaps beside the
claims they affect. Keep this title style and body template.

## Prepare the draft

1. Identify the intended base and head. Read the full candidate diff, relevant
   implementation and tests, and the existing PR text when revising it. Check
   the actual PR base and compare committed changes with `git diff base...head`
   (use the parent branch for a stack). Account separately for local changes,
   including new files intended for the PR. Consult Git history when a revert
   or overlapping commits obscure what survives in the diff.
   Read generated files, lockfiles and snapshots to the depth their effect
   warrants. A dependency resolution or changed expected output can be the
   change under review. Trace entry points and callers as far as each claim
   about their behavior requires.
2. Recover the actual use case, problem, acceptance conditions and relevant
   issue scope. Use the agreement, issue and applicable Working Records.
   For direct record access, respect the history gate and require a valid
   Records v1 `records.json` with a unique project match inside the root.
   Use the known record or explicit project. Otherwise compare all valid
   repository addresses offline, including equivalent GitHub SSH and HTTPS
   forms. Use an established full repository ID only for an absent address.
   For a missing address without that convention, retain a matching full ID
   as a tentative candidate alongside explicit matches. Resolve uncertainty
   before using project guidance. An invalid address disables matching for
   that entry. Keep forks separate.
   If access or identity is unresolved, report that limit to the caller
   and use the available handoff and other evidence.
   If essential author intent is still unknown after checking these sources, ask
   a focused question before finalizing. Never infer personal experience.
3. Match each material claim to the code or observation that supports it.
   Keep required failure conditions separate from optional triggers. Describe
   a cause only when established. A reproduction setup or a workaround can
   help demonstrate the issue without explaining its cause. Use the
   [comparison evidence method](comparison-evidence.md) to select or qualify
   evidence. Carry final user requirements into the claims they affect.
   Omit the patch author's model and tools, including when a project template
   requests them. Omit a fixed sign-off. Mention human review only when
   confirmed for this revision.
4. Before writing or editing any English PR text, load and apply the installed
   `simple-english/SKILL.md`. Reuse its instructions if already loaded. Preserve
   the author’s meaning, uncertainty, identifiers, literal output and the required
   PR format. If the skill is unavailable, complete the factual checks and
   return a change list in the conversation language. Leave the existing
   English text intact and report what is needed to resume writing.

## Title

Use `<type>(<scope>)!?: <imperative summary>`. Select the type from the main
purpose of the whole PR. Use `feat`, `fix`, `refactor`, `perf`, `docs`,
`test`, `deps`, `build`, `ci`, `chore` or `revert` as appropriate. Choose
the project's existing package, module or feature name as the scope. Omit the scope
when the change has no clear one. Add `!` for a breaking change. Start the
subject with a lowercase imperative verb, omit the final period and aim for
72 characters or fewer without losing essential meaning.

For a behavior change, name the observable result and the triggering action
when it distinguishes this change. A fix that requires a larger refactor
still takes `fix` when the fix is the main reason to merge it. A fictional seed catalog uses
`fix(catalog): keep packet weights when editing a seed name`.

## Description template

Keep these three top-level sections in this order. Include a closing line
before Summary only when the issue meets the closing rule below.

```markdown
## Summary

<One or two sentences about the scenario and problem or need.>
<A comparison sketch or diagram when it makes the change easier to see.>

## Evidence

- **Before:** <Observed baseline or attributed report and verification limit.>
  **After:** <Action, observation point and actual result on the PR version.>

## Merge Danger

**Door:** <One-way or Two-way, with the reason.>

**Blast Radius:** <Who or what is exposed, and to what consequence.>

**Change Risk:** <Applicable whole-patch rating and its basis, or the gap.>
```

### Summary and breaking changes

Write for a reviewer who has not seen the conversation. Open a fix with the
action and conditions that triggered the problem, its observable effect and
the correction. Open a feature with a concrete use case, the previous
limitation and the new capability. For other work, explain the practical
need. Include implementation details only when they help assess correctness,
scope or a tradeoff. Mention a rejected option only when its cost or constraint
explains the final choice. For a stacked PR, name the parent PR and what this
layer adds in one sentence.

Choose the form that makes the old and new behavior easiest to compare.
If two parallel lines show the changed rule more clearly than prose, use or
retain a two-line diff sketch in Summary. Let the opening prose explain the
user-visible effect. Use prose alone when the comparison is just as clear.

| Question | Form |
| --- | --- |
| What changed for the same input, or at one point in an existing structure or rule? | A short diff sketch |
| Which step runs next, under what condition, and where do paths meet? | A flowchart |
| How do modules, components, responsibilities or calls fit together? | A shallow annotated tree |
| How do several rules together determine the result for any input? | Pseudocode |

Label illustrative inputs and outputs as examples. Put the visual beside the
claim it explains. For two views, use the same participants and level of
detail, and mark the step that changed. A short before/after table can show
how responsibilities moved across modules. If a working preview, PR build
or API example already reaches the changed behavior, check that it targets
this revision and give the reviewer a direct way to try it.

For a confirmed breaking change, add `### Breaking change` under Summary,
immediately after the opening prose. Identify the old and new contracts,
affected consumers and actionable migration steps. A migration diff can
serve as the Summary visual. If there is no direct migration, state the
available choices and their consequences. Put observed migration results in
Evidence and rollback conditions in Door.

### Evidence

Keep one bullet per comparison, with After on the continuation line under
Before as shown in the template. Describe the operation, when or where the result
was observed, and the actual result. Compare the same input and operation
when possible. For example, state which packet weight the test read back after
saving the new name. A passing assertion about saved data supports that behavior only.

If only the new version was tested, identify the source of the old behavior
and say that the baseline was not run. If the prior behavior has no verified
source, say it was not verified. For a feature, describe what happened when
the user tried the operation previously if that is known. Distinguish prior
results from checks performed on the current revision. Include a relevant
failed or unrun check when it limits a claim.

Include a real command when it helps reproduce the check, a specific CI job
or artifact link when it helps inspect the result, or a screenshot or clip
when visible behavior matters. Place each result or attachment under its
corresponding Before or After. Give the shortest steps when a hidden setting,
fixture or action is needed to see the result. A try-it link alone establishes
no observation. Report measured regressions that affect the review alongside
gains, even when tests pass. Omit unrelated checks and debugging history.

### Merge Danger and Working Records

- **Door:** Use One-way or Two-way and explain what a revert can restore.
  Account for persisted data and external effects. When recovery depends on
  timing, name the step that changes the answer.
- **Blast Radius:** Name the affected users, callers, data or workflows in a
  word or short phrase. Add a concrete consequence and any condition that
  materially limits the reach. For a material failure path, name its guard
  and supporting check or gap. Distinguish a merge blocker from a condition
  that must be met before enabling the change.
- **Change Risk:** Use the assessment for the whole candidate patch. Read
  the applicable primary Working Record or the implementation handoff,
  including the rated revision or proposal, failure path, reach, recovery
  conditions and decisive evidence. Use the project's change-risk scale when defined. Otherwise use the
  shared change-risk scale. Finding priority (such as P2) concerns
  scheduling and cannot supply this rating.

Check whether an older assessment still applies to the final diff. Reuse a
supported rating when the evidence still establishes its basis. A change in
scope, shared callers, persistence or recovery can require a fresh judgment.
When a fresh rating is needed, use the project scale first. If neither
a current assessment nor a project scale is available, use the
[shared change-risk criteria](../../investigate-with-evidence/references/change-risk.md).
If material facts are missing, pursue an authorized check that could settle them.

If the criteria are unavailable or evidence is insufficient, explain the
consequences and the missing basis. A discussion draft can proceed with
`Not yet rated for the final patch` and the next check. If the user needs
a final rating, leave that rating pending until its basis is available.
Formal record updates belong to the assessment or implementation workflow.

### Issue references

Verify the issue identity and its current scope against the complete change.
For a PR targeting the default branch that resolves the whole issue, put
`Closes #N` on its own line before Summary. Use a qualified repository
reference for a cross-repository issue. Judge each issue separately and use
one closing line per fully resolved issue that qualifies. For a non-default target, use a plain
reference and reconsider closure in the PR targeting the default branch.

For partial coverage, cite the issue in Summary and say which scope is fixed
and which remains open. Avoid wording such as `partially fixes #N`, which
contains a closing keyword. For a related issue or PR, cite it next to the
claim it explains only if it helps assess the change, a dependency,
compatibility, evidence or risk. Omit incidental matches.

## Revise and deliver

Respect the requested edit scope. For existing PRs, compare the current title
and body with the full candidate diff and preserve accurate author wording,
visuals and evidence. When the requested description contains non-English
prose, translate that prose into English while preserving its meaning and
quoted evidence. After a follow-up changes the scope, behavior, risk, issue
coverage, verification or media, revise the affected claims against the new
head.
Recheck the title, Summary, Evidence, all three Merge Danger fields and
closing lines. If part of a fix is withdrawn, narrow any broad title, remove
stale After claims, and replace an obsolete closing line with the remaining
issue scope. If the request covers only one field, flag any material stale
claim in another field to the caller.

Read the result once as a reviewer. Keep only material that helps explain the
need, assess correctness or evaluate risk. Return the requested English
title, description or revision and surface any material blocker separately.
For local media, hand the publisher the files and their exact positions in
the body (scenario and Before or After). Distinguish pending uploads from
usable URLs. Keep needed copies available through publication and verification.
For an authorized attachment publisher, include the [publication guide](../../implement-change/references/pr-publication.md)
when available. Otherwise hand off the same files and placement instructions without the guide.
