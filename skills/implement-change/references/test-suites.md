# Build on the project’s test suite

## Choose the setup

Start with the agreed outcomes and any explicit tool choice. Can the project’s runner drive the supported entry point, observe the result and run in the target environment? Reuse suitable tests, commands, fixtures, helpers and CI integration.

For missing coverage, extend or add a case. For missing setup, check configuration, fixtures and dependencies first. A component test can cover the button while a browser journey needs a persisted order. Look for an existing browser integration before choosing the smallest compatible addition within scope. Keep useful coverage.

## Exercise shared steps

If several journeys depend on unproven setup or actions, choose a priority journey that exercises them. For example, start from known data and use the normal command to place an order through sign-in and checkout. Reuse an applicable run or focus on the one uncertain step. Proceed with dependent cases once the shared steps have evidence.

Read the example’s setup, helpers and assertions before copying it. Could a declined order satisfy the same assertion as a successful one? Reuse what applies and vary the input or observation that distinguishes the next promise.

## Verify the command

Run the project command from the intended directory or reuse reliable evidence for the same revision and conditions. Check the cases actually selected and each outcome. A successful exit with an empty selection, an unrelated pass or a skipped case leaves the intended behavior unverified.

For a reusable suite, start at the project’s usual entry point. Can someone find the command, starting directory, setup and scope without this conversation? Reuse a current script or guide. If the route is missing or stale and documentation is in scope, fix the nearest maintained instruction or link and verify the route before review. Otherwise report the gap.

## Hand off the run

Give the starting directory, prerequisites and a command the recipient can copy. Prefer one existing command after setup. Preserve necessary stages and report any unverified cases.
