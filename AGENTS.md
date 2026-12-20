## Agent skills

### Write instructions

When writing or revising skills, their references or agent instructions, use the installed `writing-for-agents` skill if available.
For skills, also read its `SKILL-MECHANICS.md`. If unavailable, check invocation policy, conditional references and completion criteria directly.

### Skill metadata

When adding or changing a skill or its supporting files, follow the [metadata policy](docs/agents/skill-metadata.md) for author and date-version updates.

### Repository validation

When changing public Markdown, file paths, headings, or the reference checker, follow [repository validation](docs/agents/validation.md) before reporting completion. Check the complete candidate tree, including unchanged reference sources.

### Evolution records

For skill evolution, renames, retirement, and history migration, follow the [repository history policy](docs/agents/evolution-history.md). Detailed history stays local; selected summaries are tracked after publication review. Execution environments and migration quarantine stay ignored.

### Issue tracker

Issues and specs are tracked in GitHub Issues using the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the five canonical triage labels without overrides. See `docs/agents/triage-labels.md`.

### Domain docs

This repo uses the single-context layout: root `CONTEXT.md` and `docs/adr/`. See `docs/agents/domain.md`.
