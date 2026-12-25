---
tags: [Explainer, Collaboration, Operations]
---

# Planning time for investigation

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/mandate.md)</span>

An investigation can have an agreed time limit and expected result before the cause or the fix is known. The result may be a measurement, a decision or evidence that further work is unnecessary.

A manager needs to know what will ship. An engineer needs room to find out why an artist spends half an hour checking a lighting change. They can agree to investigate without committing to a fix.

If the same urgent request keeps taking that time, [trace what displaced the investigation](../concepts/capability-trap.md). Completing the recovery doesn’t complete the investigation.

[Compare investment options before committing to a fix](../working/investment.md)

## An agreement for one planning cycle

| Agree on | Example |
| --- | --- |
| Outcome | A lighting artist can judge a change on target hardware during the same working session. |
| Time | Spend up to half a day observing attempts and trying one reversible improvement. Keep scheduled support separate. |
| Authority | Inspect approved records and try a local change with the artist. Bring shared configuration changes back to the owners. |
| Escalation | Come back sooner if a release is at risk, another team’s time is needed or a commitment would move. |
| Evidence | Show a before and after, demonstrate a newly repeatable task or explain why the suspected fix won’t help. |
| Stop | If the delay is a one-off or the proposed change wouldn’t remove it, stop and return the time. |

## What does the manager get back?

> We watched two attempts. The preview took four minutes. Most of the wait was getting a device and navigating back to the room. We tried an existing checkpoint and the artist reached the room immediately. We’re leaving the preview renderer alone. We still need to check device availability on other shifts.

That’s a useful result even if nobody wrote code. It also doesn’t justify a studio-wide hardware purchase.

At the review, compare the value of what you learned with the work you deferred. If you can name neither, narrow the question next time. If the same investigation keeps recurring, give it an owner and a place in the plan.

[Raise a recurring problem](../practice/raise.md) · [Follow the original observation](../practice/investigate.md) · [When the team absorbs a failure](friction.md) · [Plan the support load](operations.md) · [Record a decision](../decision.md)
