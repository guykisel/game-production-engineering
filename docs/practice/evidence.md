---
tags: [Explainer, Measurement, Verification]
---

# Checking data before drawing conclusions

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/evidence.md)</span>

Check what one row represents and which events are missing. A 90% pass rate for individual checks may describe a different result from the pass rate for changes.

[Percentiles and averages](../terms/distributions.md) · [How a measurement gets recorded](../terms/signals.md)

## I have a table of results

Pick one row and follow it back to the work. Is it a change, an attempt, a target or a whole session? Look at the earliest and latest records, missing values, duplicates and a few unusually fast and slow cases. Plot individual observations in time order before summarizing them.

Suppose a report has ten rows: nine passes and one failure. Eight passes are targets for one change. The ninth is another change. The failure is a third change. If every required target ran and had to pass, **two of three changes passed**, even though nine of ten target checks did.

Both answers can be useful. Which question led you to open the report?

## Is this the right data?

Suppose the decision is whether to keep a 2 p.m. playtest slot. Start with the session calendar, including cancellations. For each intended session, can you establish whether the requested change was [playable on the required devices](../game/assessment.md) by 2 p.m.?

Pick a session you know was missed. Find it in the report. Now pick one that went well. If the report only contains successful uploads, it may be excellent for measuring upload duration and useless for counting missed sessions.

## What could change my mind?

Write the claim as a prediction. “The new workers made builds faster” predicts an improvement for comparable builds using those workers.

- Split by target and [workload](../mix.md). Did the mix change?
- Put failures, cancellations and timeouts back alongside completed runs. Did the slowest work disappear?
- Check dates. Did the improvement start before the rollout? Did workers that didn’t change improve too?
- Ask someone affected to show you a counterexample. Check what else changed, such as a warmer cache or a smaller set of tests.

If you can only show that the times fell after the rollout, say that. Keep the causal explanation provisional.

## Is data enough?

Suppose both teams agree there’s time for one more test. QA wants to verify save compatibility. Design wants to know whether the new tutorial works. The clock can tell you that both won’t fit. It can’t tell you which uncertainty the team should accept.

Ask who could be harmed, which obligations are non-negotiable, whether the choice is reversible and [who can make the call](stakeholders.md). If no plausible measurement would change the decision, stop collecting numbers and explain the trade-off.

[Exploratory data analysis at NIST](https://www.itl.nist.gov/div898/handbook/eda/section1/eda11.htm) · [Goal–Question–Metric](../concepts/measurement.md) · [Decision worksheet](../decision.md)
