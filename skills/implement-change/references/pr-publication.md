# Publish the PR with its evidence

Keep each screenshot or recording beside the claim it supports. Before linking
or uploading files, confirm authorization for the material, destination and
audience. Reuse approved links the intended readers can open. Anyone with
a public repository's attachment URL can view the file. If authorization is
unclear, withhold the affected files and ask only about the missing permission.

To create a GitHub PR, follow [step 5](../SKILL.md#5-deliver-and-write-back).
On non-GitHub platforms, use the host's supported method to create PRs.
For uploads and edits, use `gh` on GitHub.com and the host's supported method
elsewhere. Reserve browser uploads for an explicit user choice. Browsers can
still capture evidence and verify the published result.

## Choose the GitHub.com upload target

Identify the active account, base repository and head repository. For both
upload paths, target the verified base with `--repo "github.com/$base"`
and use `--body-file`. Verify the base and head branches before
`gh pr create --draft`. For edits, reread the matching PR, preserve
concurrent changes and use `gh pr edit "$number"`.

Honor an explicit attachment destination. Otherwise, prefer the base when the
account can push there. Editing a PR alone does not grant push access.
Check each proposed repository with
`gh api --hostname github.com "repos/$repo" --jq '{full_name, id, visibility, push: .permissions.push}'`.

### Base repository

With push access and a client that supports
[`--attach`](https://docs.github.com/en/github-cli/github-cli/attaching-files-with-github-cli),
pass one `--attach` per file. Match the paths in the body so `gh` replaces
each reference in place. Use `![description](./before.png)` for images and
`![](./before.webm)` in its own paragraph for videos.

### Source fork

If the base lacks push access, skip `--attach` for both create and edit.
Use the PR's source fork when direct upload is unavailable or the user
selects that fork. Match its full name to the verified head repository.
Confirm push access and the authorized audience on that fork.
Proceed without asking again if the existing authorization covers that
fork and those files.

GitHub stores the files as attachments outside Git. The fork's numeric ID
selects the attachment repository. Check that the current host and client
support this [CLI upload endpoint](https://github.com/cli/cli/blob/v2.99.0/internal/attachments/client.go#L112-L161).
For each approved file, supply its path, MIME type and the verified fork ID.

```sh
gh api --method POST https://uploads.github.com/user-attachments/assets \
  -f name="${file##*/}" -f content_type="$mime" -f repository_id="$fork_id" \
  -H 'Content-Type: application/octet-stream' --input "$file" --jq .url
```

Save each returned GitHub attachment URL with its file. Treat a missing
or invalid URL as an uncertain result. Replace the matching image path
or put the video URL alone in its paragraph. Submit the updated body to
the base repository without `--attach`.

## Verify and recover

If no authorized method works, keep the files and report the missing step.
A command can fail after creating a PR or uploading some files.
[Reconcile partial or uncertain results](external-action-recovery.md)
before retrying or switching upload methods. Complete only the missing work on the same PR.

Open the actual PR. Match its title, base and head (including revision) to
the handoff. Inspect any rendered tables and diagrams. Check that each image
appears under the right scenario and Before or After label. Play each
evidence clip through the action and outcome. A URL or poster frame cannot
confirm playback. Correct placement or upload errors within publication
authority and recheck. If access prevents inspection, return the PR link,
the unchecked item and the remaining verification to the caller.

After those checks succeed, remove only disposable copies created for this
task. Retain originals, files needed for a pending handoff or retry, and any
durable evidence required by the Working Record. For an authorized follow-up
that changes a claim, give the writer the new revision and evidence before
updating the same PR.
