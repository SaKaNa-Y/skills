# Assess suggested priority

Priority recommends how urgently to address a finding; severity describes its impact. Use the project's applicable priority scale when available and identify it. Otherwise use this fallback, label the result **Suggested priority**, and briefly state the scale once per report:

| Priority | Meaning |
| --- | --- |
| P0 | Respond immediately: major harm is occurring or imminent and requires immediate containment or action. |
| P1 | Fix ahead of routine work: a critical user path is severely blocked with no acceptable alternative. |
| P2 | Schedule work: the affected task and response goal justify addressing the finding in routine planned work. |
| P3 | Defer: the assessed product goal and trade-offs support leaving the finding outside planned work for now. |

Before assigning a level, identify whose task is affected, the obstruction or cost under the trigger conditions, and why the response goal supports the proposed timing. Judge scope, recurrence, urgency, and alternatives available to those users together. For P2, state the positive reason to schedule work; bounded impact or absence of P1 urgency alone does not establish it. For P3, explain the deferral trade-off without reducing the stated impact on affected users. A workaround does not make ongoing major harm routine. Labels such as accessibility or documentation do not determine priority, and missing evidence does not establish low impact. An unverified security suspicion does not establish P0. These levels imply no fixed repair deadline.

Return the level, its scale, a short evidence-based reason, and material limits with the existing assessment. If a missing fact prevents a defensible level, return **Priority undetermined**, name that fact and the next check; retain the observation's classification. If the remaining dependency is a product goal or scheduling choice, identify the owner and decision needed rather than requesting another reproduction. When the classification itself is unresolved, a follow-up's urgency is not a confirmed bug priority. Preserve immediate warnings for credible harm while further assessment is pending.
