---
tags: [Worked example, Capacity]
---

# Queue delays below full utilization

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/queue.md)</span>

A job waits if all eligible workers are busy when it arrives. Average utilization over a day can hide these intervals.

On a single cook worker, jobs take 30 minutes on average. Under the single-server model below, increasing utilization from 75% to 90% raises mean time from submission to completion from **two hours to five**. The worker hasn’t slowed down.

Jobs sometimes arrive together. Idle time yesterday can’t help with a burst today. As spare capacity shrinks, the worker takes longer to catch up.

For contrast, a fixed 27-minute job arriving exactly every 30 minutes also gives 90% utilization. Nobody waits. Check the arrival pattern before turning the curve into a staffing target.

![Mean time including waiting is 60, 120 and 300 minutes at 50%, 75% and 90% utilization in this model.](figures/queue.svg)

For sustained demand at or above capacity, the steady-state calculation no longer applies. [Follow a two-Mac pool through a busy morning](capacity-ceiling.md).

## Background

[Game build farms](game/build-farms.md) · [Queueing and utilization](concepts/queueing.md)

## Related questions

- [Can a faster build leave throughput unchanged?](flow.md)
- [Would another build worker save this playtest?](workers.md)
- [Why does recovery keep displacing prevention?](toil.md)

<!-- AUTHOR NOTES · Model · proposed, not copy
When is unused capacity worth paying for?

- Under variable arrivals and service times, bursts have to wait even if long-run mean demand is below capacity. Averages can hide a saturated specialist pool.
- Single-server M/M/1 only: independent Poisson arrivals, exponential service, stable utilization ρ below one, no abandonment. Mean total time = mean service time ÷ (1 − ρ).
- Synthetic: With 30-minute mean service, at 50%, 75% and 90% utilization total means are 60, 120 and 300 minutes. Subtract 30 for queue-only time.
- Push back: Perfectly staggered fixed jobs can wait zero at 90%. Multiple workers, priorities, cancellation and caches require different models.
- Check: Measure arrival bursts, eligible slots, wait by target and service variability. Is demand still rising when the queue is empty?

Source leads (verify before citing):
- Larson & Odoni · Urban Operations Research §4.6.1: Single-server model and steady state, not a production forecast.
  https://web.mit.edu/urban_or_book/www/book/chapter4/4.6.1.html
- Google SRE · Addressing Cascading Failures (2016): Overload, retries and feedback. Apply to build queues by analogy.
  https://sre.google/sre-book/addressing-cascading-failures/
-->
