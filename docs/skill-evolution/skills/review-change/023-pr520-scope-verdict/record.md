# Decide whether to narrow a patch

A patch can meet the original requirement both with and without a change to a settings control. The old control may write the same preference while the new one also exposes its state to assistive technology. A reviewer can reasonably recommend keeping both the new control and the test that covers the preference.

Before delivering the first review, the coordinator checks the strongest plausible reason to narrow the patch. If the two reviewers leave that comparison open and it could change the recommendation, the coordinator checks it directly. The report gives one recommendation and the consequence that decided it.

Two focused exercises started with completed reviewer reports. One used a toolbar preference change. The other used a constructed export change with a documented file format. They tested the coordinator's handoff. Each case ran once per draft. The first draft recommended reworking the toolbar control to match nearby controls. The revised instructions prompted the coordinator to weigh the cost of reproducing switch semantics and to keep the existing patch. Both drafts identified the unrelated file format change and recommended removing it. These exercises did not compare the revised method with the original skill.
