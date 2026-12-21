# Check what a test depends on

Use project fixtures, tools and applicable runs. Isolate only the conditions that can change the conclusion.

## Shared state

Give independent cases a known starting state through fixtures, distinct data or a reliable reset. Share read-only data and keep intentional sequences together. If order matters unexpectedly, try the case alone or vary the order.

For overlapping runs, trace writes from setup through cleanup. One worker can delete data another still needs. Scope changes and cleanup to each case. If necessary, sequence only the conflicting operations. Preserve deliberate contention within a scenario.

## Environment and services

If a host setting, installed tool or service affects the result, identify what the test actually reads. Control incidental inputs through the project setup. Preserve settings the product must honor.

For an unverified third-party action, inspect project support and the provider’s documented test modes. A simulated callback can test the receiver while leaving delivery unverified. Use a suitable mode only within existing authority and isolation limits. Otherwise name the missing evidence.

## Browser interaction

For an agreed browser journey or a claim about user interaction, exercise the rendered control in a browser with the relevant input. Calling a handler or DOM `click()` leaves pointer reachability unverified. State what a narrower check covers and what remains open.

Could a valid layout or style change redirect the action? Scope repeated `Save` buttons to the intended row by a stable user-facing distinction or a project test ID. Verify the result for that row. Keep checks for position, appearance or wording when the agreement requires them.
