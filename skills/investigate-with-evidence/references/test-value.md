# Choose tests worth keeping

Use this method when choosing verification during implementation, reviewing changed tests, or assessing a repair whose test coverage or cost affects the recommendation. Stay within the consuming task's scope. Reuse its accepted requirements, inspected tests and applicable results; a new caller does not need a new assessment.

## Identify the protection and existing evidence

Name the observable behavior or contract, a supported triggering condition, and the relevant error a check must detect. Trace the input through the supported entry point when reachability matters. A contract can justify a test before any reported failure. A reproduced bug supplies useful evidence, but does not by itself require a new test file or case.

Inspect nearby assertions and applicable runs. Which failures can they detect? Derive the expected result from the agreement, a contract or an independent example. If two readings differ, pick an input that separates them. A discount for orders over 100 leaves an order of exactly 100 at full price. Copying the production calculation into the assertion can hide the same mistake on both sides.

If a new test disagrees with the application, compare the promise with the actual input, setup, action and observation before editing either. Correct a mistaken test within the agreement and edit permissions. If the application violates the promise, preserve the failing case for the repair. Resolve available evidence first. Ask only about a remaining product choice that blocks the decision.

Include reachable failures that change the promised result, prohibited effects or recovery options. Check the resulting state and what the user can do next. Group errors with the same guarantees.

For gaps that remain, use the relevant guidance.

- [Which cases expose the error?](test-cases.md) Use for rule scope, input combinations, equivalent results, operation order, interfaces and observable effects, including delays and retries.
- [Which conditions can change the result?](test-conditions.md) Use for shared state, host settings, external services or browser input.

## Choose the smallest sufficient verification

Respect required repository gates. For the remaining question, choose among these options:

- Reuse existing checks or trustworthy results when they cover the relevant behavior at the examined state.
- Extend an existing test when a supported condition is missing and fits its behavior and setup.
- Add a test when it protects a distinct outcome or boundary that existing tests cannot express clearly.
- Use a one-time reproduction, inspection or manual check when it supplies sufficient evidence and a durable test would add disproportionate setup or maintenance cost. Preserve the result and its limits in the task's existing evidence account.

When a reminder or investigation reveals a hidden dependency or a recurring manual check, confirm the rule and its scope. Could a future change break it without a test failing? Include the risk of losing that knowledge in the value of a lasting check.

Balance the added protection against fixtures, mocks, dependencies, runtime, flakiness and maintenance. If a harness costs too much, seek a cheaper check or state the remaining gap. Keep broader infrastructure proposals separate.

Use the same criteria before retaining, replacing or removing tests. A duplicate pass adds little. A precise assertion on a snapshot, constant, empty result or mock call can protect a required format, default or boundary. Check whether it rejects a valid change for an incidental reason.

If detection still matters and remains uncertain, use [test effectiveness](test-effectiveness.md). Reuse a relevant failure on the known defect and a pass on its valid repair.

## Choose end-to-end journeys

For a requested suite without a journey list, trace user goals from supported entry points, docs, examples and tests through state changes to observable outcomes. Group equivalent paths. Match each agreed critical outcome to the shortlist and existing evidence. Distinguish covered, explicitly deferred and missing outcomes.

For each proposed journey, identify the promise it protects, what users lose if it breaks and which failure a cheaper check misses. Resolve scope from the request and project decisions. If a remaining choice blocks delivery, recommend a scope to the user and ask.

Keep recurring end-to-end checks when the protection justifies their cost. A single run can verify a repair. Honor required checks and user priorities. Among remaining gaps, prioritize serious losses that are hard to reverse. Preserve all agreed cases.

## Carry the decision forward

Return the selected check or test change, the behavior it protects, its incremental value or sufficient existing coverage, and material limits. Keep this in the consuming task's existing reasoning or evidence; a small change needs only a brief explanation. Reading this reference creates no separate report, approval step, universal test phase or authority to rewrite unrelated tests. Revisit the decision when requirements, implementation, coverage or costs change, rather than repeating it at each workflow handoff.
