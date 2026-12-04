# Compare the base and candidate

Start with what the final diff changes. Identify the direct acceptance case and
the nearby behavior that shares the changed path and could regress. Select the
smallest observation that distinguishes the outcomes. A type check can establish
a type contract, lint can establish a lint rule, and a test can establish what
its assertions exercised. A snapshot edit alone establishes an expectation.

Implementation verifies the integrated revision. When writing the PR, reuse
applicable results from that revision and attributable baseline evidence.
If a material claim lacks support, run a focused check when feasible within
the task's scope. If support is still missing, narrow the claim and identify
the outstanding observation in Evidence. Apply project requirements when deciding if the gap blocks delivery.

## Establish the comparison

Use the same operation, input and observation point on the actual base and
candidate. Identify the revisions and any meaningful setup differences.
If a new regression test was run against the base, say so. Label a simulated
baseline or an attributed report with its source and limits. For CLI or build
behavior, quote the decisive excerpt from actual output, including the exit
status when it changes the meaning. Mark redactions and omissions.

For speed or cost claims, repeat both measurements under the same workload.
Keep units, run count and meaningful variation with the result. Describe
a single run as a single observation. If the
optimization could affect what users receive, compare output quality on those
inputs using the same acceptance criterion. Report gains and material losses.
If only speed or cost was measured, limit the claim accordingly.

## Capture visible behavior

Capture comparable states on the actual base and PR revision. Match the
fixture, viewport, crop, theme, locale and point at which the UI is ready when
they affect the comparison. Select representative affected surfaces. A still
can show layout or a final state. If timing, focus movement or a transition
is the claim, record from before the action through the visible outcome using
available project or browser capture tools. Inspect what each capture shows.

Pair media by scenario, then by revision. Write alt text that describes the
visible result in each image. If a capture is missing, distinguish a feature
absent on the base from a state that nobody captured. State which conclusion
remains unverified. Check the body, images, logs and the full length of clips for
sensitive material before handoff. Follow the project's disclosure process
for restricted evidence and use a safe excerpt or a qualified claim in the PR.
Merging a fix does not itself authorize disclosure.
