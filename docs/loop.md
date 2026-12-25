---
tags: [Worked example, Playtesting, Measurement]
---

# Time to useful feedback

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/loop.md)</span>

A feedback loop ends when someone can act on the result. A completed job can still leave the person waiting for a notification or an explanation.

Suppose a check fails at 10:04. The person who can fix it sees the alert at 10:21. They learn which target failed at 10:33.

That’s 29 minutes **after** the check finished. Seventeen went into getting the result to the right person and twelve into working out what it meant.

Try putting the target and failing asset in the notification. Then ask when the recipient knew what to do next. A timestamp for opening the message can’t tell you that.

[Follow the team through a change to its alerts](decision.md#a-completed-round) and see what it investigated next.

## Background

[Playtest builds](game/playtests.md) · [Operating a game pipeline](game/operations.md) · [Distributed traces](concepts/traces.md)

## Related questions

- [How do you follow a change across tools?](trace.md)
- [When does a failure become actionable?](diagnosis.md)
- [When is waiting actually expensive?](attention.md)

<!-- AUTHOR NOTES · Mechanism · proposed, not copy
When did someone learn enough to change course?

- Distinguish editing, waiting, computation, delivery, noticing, understanding and action. Work backwards from the decision, not forwards from CI start.
- Track the first actionable answer separately from the final verified outcome. An early rejection can be useful without proving the repair.
- Synthetic: A check turns red at 10:04. The right person sees it at 10:21 and learns which target failed at 10:33. A faster check may not remove those 29 minutes.
- Push back: Work may overlap another useful task; elapsed delay is not active labor. A vague early warning can add distraction.
- Check: Find the first time an informed person could act. Was more evidence needed, or did it already exist somewhere else?
- Figure idea: A timeline with separate marks for reported, seen and understood. Mark unknowns explicitly.

Source leads (verify before citing):
- DevEx author interview (2023): Surveys and observations complement system data. Practitioner discussion.
  https://newsletter.pragmaticengineer.com/p/developer-productivity-a-new-framework
- SRE Workbook · Data Processing Pipelines (2018): End-to-end measurement; a data record is not a creative experiment.
  https://sre.google/workbook/data-processing/
-->
