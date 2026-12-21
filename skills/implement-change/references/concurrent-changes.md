# Check what can happen between steps

If an expensive mistake depends on shared state staying valid, name the promise and try an interruption between the check and the effect. Treat steps as indivisible only where the system guarantees it. A documented guarantee or a counterexample can settle the design question.

For example, a worker checks a lease before issuing a refund. Another worker takes over before the refund. Both can issue it. A guard on the final status update alone leaves the refund exposed. If only the current owner can issue refunds, even one refund by the former owner breaks the agreement. A promise about count alone leaves ownership unspecified.

## When a small model helps

Use a bounded model only if it resolves a remaining question. Explain who can act, under which conditions, at what point and with what result. Compare that rule with the agreement. Use an order that separates plausible readings. Identify facts the model omits.

If the decision depends on whether the model detects a particular fault and evidence is missing, use [test effectiveness](../../investigate-with-evidence/references/test-effectiveness.md). Check that the original can reach the relevant conditions. Remove one safeguard in a disposable copy, keep the same checks and bounds, then restore the control. If the intended failure never appears, check whether the changed path ran and could violate the rule.

## Verify the implementation

Locate the step that enforces the promise in code. Can the dangerous order occur there? If so and evidence is missing, reproduce it under controlled conditions where feasible. Inspect the protected effect for that operation. Explain what rules out an order or which effect remains unverified. A model result alone cannot establish implementation behavior.
