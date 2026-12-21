# Choose cases that distinguish failures

Choose the simplest case that exposes the suspected error. Reuse evidence that already distinguishes it.

## Combinations and sequences

When a result depends on earlier operations, state what must hold at each observable checkpoint. Compare the orders that existing tests cover. For a single operation, look for combinations of input values that interact.

Use a fixed case if it exposes the fault. If several combinations or orders threaten the same rule, consider generating a small set that fills the gap. Check which inputs and states the rule covers. Keep distinct assertions for permitted exceptions and guarantees the rule misses.

For an optimization that must preserve results, a simple reference can help [compare implementations](test-effectiveness.md) on the same supported inputs. Justify the reference independently. A retired rule or a shared calculation under suspicion needs another source of expectations.

## Interfaces and round trips

An empty search can return `null` while the viewer’s fixture supplies `[]`. Compare the actual output with what the receiver accepts for the same case. If a gap remains, pass that output to the receiver and check the result.

For a round trip, specify what must survive and what can change. An exporter and reader can both mistake cents for dollars and still recover the original amount. If the format promises cents, check the exported amount against a known value or use an independent reader.

## Effects and retries

Could every observation pass while the promised effect is missing? A success message and list can both read an optimistic cache. For a saved change, check the same item through a path that can expose a failed write.

For an asynchronous result, use a bounded wait for the outcome of that action. Observe again without resubmitting. Stop on success or a definitive failure. On timeout, report the last state. Distinguish a test limit from a promised deadline and check the actual boundary when timing matters.

For idempotence, use the agreement to identify the same operation and its protected effects. Check the first effect, then replay under authorized test conditions and check for loss or duplication. If deduplication can discard separate work, try two distinct orders with the same customer and amount. Per-attempt logs can legitimately differ.
