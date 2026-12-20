# Require a declared Records v1 collection

Supporting mixed collections makes every reader and writer decide which records follow which rules. We chose one format for browsing, writing and validation. A collection must declare Records v1 in `records.json`. This ends support for undeclared collections and partial trials.

If the declaration is missing, invalid or unsupported, the skill reports the problem and leaves the collection unchanged. It keeps any pending update for the user. Routine work never starts a conversion. The choice of format leaves the [save procedure](0013-separate-record-evidence-from-save-operations.md) specific to each repository.

## Preserve history

An earlier instruction can expire. A current overview shows a missing value as unknown or unrecorded. It keeps explicit evidence links and omits automatic links to the earlier account in empty cells. The original evidence, earlier decisions and path mappings remain available when someone needs to trace a record.

## First use of a project

In an authorized collection, register a confirmed project with its first eligible primary or coverage account. An uncertain identity or conflicting path leaves the update pending. Include registration and navigation in that same authorized commit. Browsing and setup leave the collection untouched.

## Validation

Use the collection's own tools. A missing or failed required check blocks completion. For a collection that defines no automated validator, the writer checks the complete candidate manually and identifies what it verified. This keeps the shared contract usable offline.
