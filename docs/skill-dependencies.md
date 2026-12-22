# Skill dependencies

To see what an installed skill needs, start with its own `SKILL.md`. The
`metadata.dependencies` string points to `references/dependencies.json` in
that copy. The file describes the direct uses of other skills for the version
in the header. You can inspect the file and its evidence offline without the
original repository or any of the providers.

This convention belongs to this collection. The [installation guide](guide.md#quick-start)
groups the skills to select for a task, including indirect requirements.
Reading a declaration grants no access, installs nothing and leaves each
skill's invocation policy in force.

## What changes with the task

| Work | Method | If the method is unavailable |
| --- | --- | --- |
| [Review an implementation](../skills/implement-change/SKILL.md#4-review-and-verify-the-actual-result) | Optional `review-change` | Review inline and report the limit. |
| Compare the behavior of two revisions | Optional comparison method from `write-pr` | Compare the same input, operation and observation point. |
| [Draft or revise a PR title or description](../skills/implement-change/SKILL.md#5-deliver-and-write-back) | Required writing method from `write-pr` | Return the facts and leave writing pending. Local verification still counts. |
| [Write the English PR text](../skills/write-pr/references/pr-writing.md#prepare-the-draft) | Required external `simple-english` | Return factual changes in the conversation language and leave existing PR text intact. |
| [Browse Records in English](../skills/browse-records/SKILL.md#english-output) | Optional `simple-english` | Write clear English and finish the requested view. |

The [implementation declaration](../skills/implement-change/references/dependencies.json)
keeps both uses of `write-pr`. Its own optional use of `simple-english` applies
to other prose. Follow the [writing declaration](../skills/write-pr/references/dependencies.json)
to see why the PR text needs English writing support. A comparison alone
never takes that path.

## Declaration format

Put a string under the existing `metadata` mapping in the header.

```yaml
metadata:
  author: sakana
  version: "2026.12.22"
  dependencies: references/dependencies.json
```

The UTF-8 JSON file has an integer `schemaVersion` of 1 and a `dependencies`
array. Use an empty array for a skill with no direct dependencies. Keep one
entry per distinct use. For example, a fictional calendar skill might include
this printing rule.

```json
{
  "schemaVersion": 1,
  "dependencies": [
    {
      "name": "page-layout",
      "provider": {"repository": "https://example.org/calendar", "path": "skills/page-layout"},
      "required": true,
      "when": "Printing a calendar",
      "unavailable": "Leave printing pending. Preview remains available.",
      "evidence": {
        "file": "SKILL.md",
        "quote": "Use page-layout to print a calendar."
      }
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `name` | Target skill name from its header, in kebab case. |
| `provider` | When known, name the source repository URL and the skill directory relative to its root. Omit this object if only the name is known. |
| `required` | Boolean. With `true`, the specified step needs this method to finish. With `false`, the caller can finish using its fallback. |
| `when` | Short text describing when the step applies. Omit for unconditional use. A reader interprets the condition. |
| `unavailable` | The fallback or the specific work that remains pending. |
| `evidence` | `file` names the caller's `SKILL.md` or a Markdown reference inside that skill. `quote` is a unique passage from that file. Match the Markdown source after collapsing whitespace runs to single spaces. |

Keep field names unique. Use relative paths with forward slashes. Read the
declaration and its evidence only inside the selected skill. Treat provider
details and quoted links as evidence, never as permission to open other files
or fetch a repository.

## Read a dependency path

1. Check the instruction in the selected copy. For older or third-party
   copies without a declaration, read explicit instructions in the entry,
   required references and available installation guidance. If a declaration
   is unreadable, unsupported or conflicts with its passage, describe the gap
   and preserve the available instructions.
2. Match an explicit provider by repository, directory and name within the
   permitted sources. A name alone gives candidates, even if only one is
   installed. Keep independent same-name definitions separate. Several agent
   paths to one copy still represent one copy.
3. Keep the requirement visible when a provider is missing. Report an
   incomplete check separately if a relevant location was inaccessible.
   Preserve any visible candidates. Only a confirmed match can extend the
   path or count as a confirmed dependent.
4. Follow each applicable step with its own condition and evidence. Keep
   optional routes optional. Derive reverse relationships from the same
   steps. Stop expanding a definition already on that path.

## Maintain the declarations

Declare an edge where the caller explicitly uses another skill or one of its
methods. A shared file link, example, installation bundle or independent
companion alone gives no such instruction. For instance, Just Use It calls
Assess Findings, which calls Investigate with Evidence for factual gaps.
Installing all three leaves Just with one direct assessment provider.

Check changed instructions against the [installation recipes](guide.md#combine-skills)
and update the [skill version](agents/skill-metadata.md). Run the declaration
tests and [full repository checks](agents/validation.md).

```bash
python3 -B -m unittest discover -s tests -p 'test_skill_dependencies.py' -v
```

The tests check the repository's header layout, declarations and local
passages. They exercise selected branches, an isolated copy, legacy text and
fictional provider inventories. Review the meaning and completeness of the
instructions separately. To check an installer, install one skill into a
disposable project, disable access to the source, then compare the copied
header, declaration and evidence with the selected version.
