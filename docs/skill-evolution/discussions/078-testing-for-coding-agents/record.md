# Check the behavior a passing test can miss

A task board promises to save the due date of a specific card. The success message and the board both read the same local cache. Both can look right after a failed write. A check that reads the saved card independently can detect that failure. If an existing test already does this, reuse it.

[Choose tests worth keeping](../../../../skills/investigate-with-evidence/references/test-value.md) now asks which error can escape the current assertions. It covers hidden dependencies, failure paths and the cost of recurring checks. A one-time check can still be enough. [Investigate with Evidence](../../../../skills/investigate-with-evidence/SKILL.md#choose-a-discriminating-check) also checks whether a retry or a smaller example still explains the original failure.

[Implement Change](../../../../skills/implement-change/SKILL.md#3-implement-and-integrate) uses early feedback to decide how much work can depend on an assumption. For a [requested suite](../../../../skills/implement-change/references/test-suites.md), check which cases the project command selects and how someone else can run them. A [recorded attempt](../../../../skills/assess-findings/references/record-fields.md#append-decisions-and-evidence) keeps the conditions of that run in the existing Check or its linked evidence.

In one local exercise, a root command ran an unrelated test. The package suite passed after a change to its inputs. Running the original acceptance test exposed a defect. Agents with both versions found it. A separate comparison of written responses showed more explicit checks of delivery and timeouts with the revised guidance. Each exercise ran once per version. These examples do not establish a general gain in reliability.

The source changes are investigation (`4e38f5c97c18`), test selection (`c82b8467bf86`), early verification (`56d1bd5d9bbe`), suite delivery (`c0e9d0e2b5c0`) and recorded attempts (`8db7e80304e8`).
