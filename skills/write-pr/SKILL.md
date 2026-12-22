---
name: write-pr
description: Draft or revise an English pull request title and description when explicitly selected.
disable-model-invocation: true
metadata:
  author: sakana
  version: "2026.12.22"
  dependencies: references/dependencies.json
---

# Write PR

Use this entry point when the user explicitly selects `write-pr`. Follow the
[PR writing instructions](references/pr-writing.md). Return the requested text
to the caller. The caller owns publication and updates to Working Records.

The same instructions are a required part of `implement-change` whenever
that workflow writes or revises a PR title or description.
