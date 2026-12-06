# Scope and context in a first review

When browser tests repeat costly setup, check what state each test needs and what its assertions establish. One test may finish with the exact setup another test needs. Weigh the cost of repeating those steps against the value of a fresh session and independent failures.

In one paired first review, two tests sent the same chat prompt and waited for the reply. The revised review suggested checking the streamed reply and then clearing it in the same session. Both reviews kept the live and static scenarios separate because they exercise different backends. Each version ran once on this case.

Open a first review with the recommendation and any missing check that affects the merge decision. Explain the original problem, where the patch addresses it, and what the recommended scope preserves. For a test-only change, explain what the old checks could miss and what the new test observes. In paired reviews of two PRs, a reader could explain the original purpose earlier with this context. On the test-only PR, the other report made the outstanding verification easier to find by putting it in the opening.

When a default changes, check how each caller gets its value. In one paired review, the revised instructions led the reviewer to a code generator that inherited the editor setting. A migration command shared the file writer but chose its own editor. This explained why the default belonged in the creation workflow. Each version ran once on this PR.
