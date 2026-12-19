# Scope and context in a first review

When browser tests repeat costly setup, check what state each test needs and what its assertions establish. One test may finish with the exact setup another test needs. Weigh the cost of repeating those steps against the value of a fresh session and independent failures.

In a paired review, the reviewer using the revised instructions suggested reusing one session for related checks. Both versions kept scenarios with different backends separate. Each version ran once on this case.

Open a first review with the recommendation and any missing check that affects the merge decision. Explain the original problem, where the patch addresses it, and what the recommended scope preserves. For a test-only change, explain what the old checks could miss and what the new test observes. In paired reviews of two PRs, a reader could explain the original purpose earlier with this context. On the test-only PR, the other report made the outstanding verification easier to find by putting it in the opening.

When a default changes, check how each caller gets its value. In one paired review, the revised instructions revealed that one caller inherited the default while another chose its own value. Each version ran once on this case.
