# Review findings and merge decisions

A reviewer can reproduce a real problem that predates a patch. Check whether it still prevents the outcome the author promised. A report can document a separate problem and its impact without making its repair a condition for this change.

When recommending a delay, explain what waiting for a fix or an acceptance check will accomplish. A known regression can leave the maintainer with a choice between its impact, recovery options and the cost of delaying the change.

In a paired review of one historical patch, the candidate kept two existing problems separate from the original repair. Both reviews still recommended waiting for a narrow regression. In a second, small exercise, both recognized that a pre-existing problem explicitly covered by the request still needed a fix. These observations apply to those cases. The source update adopts the scope and merge guidance.
