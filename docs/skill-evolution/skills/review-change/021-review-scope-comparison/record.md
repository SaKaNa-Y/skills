# Scope decisions on a first review

A first review can reproduce a defect in an interaction the patch introduces. Before making its repair a merge condition, trace the expectation to the original problem or an accepted requirement. Give independent reviewers that context so they can consider both repairing the interaction and omitting it.

Compare the full patch with a version that omits the disputed part while keeping the rest of the repair. Use the same caller and input. For a public option, compare what the existing interface lets the caller do and what behavior the new option commits maintainers to supporting. Recommend narrowing when the benefit warrants the behavior lost and the rework involved.

In blind first reviews of two patches, the revised skill prompted reviewers to compare the results with and without an optional change. One review favored keeping the change. The other favored a narrower patch but missed a defect found by the previous version. In a third case, both versions identified a smaller supported interface. Each version ran once per case.
