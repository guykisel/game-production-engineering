---
tags: [Worked example, Capacity, Measurement]
---

# Changes in the limiting stage of a pipeline

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/bottleneck.md)</span>

Increasing capacity at one stage can raise output until a different stage limits it.

For a [throughput diagram](delivery.md#pipeline-throughput-in-one-hour), count how many changes finish the last required check in an hour.

For example, every candidate needs one cook and one device test. The stages use different machines and can work on different candidates at the same time. There’s plenty of work and no retries.

![Before: the cook limits output to four candidates per hour. After: devices limit it to six. Moving a wait alone leaves the limit at four.](figures/bottleneck.svg)

The cook used to finish four candidates an hour. Now it can finish eight. The devices can test six. **The bottleneck moved and the line can finish 50% more work.** Speeding up the cook again won’t raise that limit.

Now try a different “fix.” Admit jobs to the cook queue only when a worker is free. The queue disappears from the dashboard. People spend the same time waiting to submit. The line still finishes four an hour.

Count tested candidates over the same busy period. Start the clock when someone needs the result, not when a particular tool first sees the request. If only three candidates arrive an hour, check [latency as well as throughput](flow.md).

[When one platform holds up the rest](capacity-ceiling.md) · [Bottlenecks and constraints](concepts/constraints.md) · [Amdahl’s law](concepts/amdahls-law.md) · [Critical path](path.md) · [Goodhart’s law](concepts/goodharts-law.md) · [No Silver Bullet](concepts/no-silver-bullet.md)

<!-- AUTHOR NOTES: Check that the illustration shows capacities, not processing times. No claim of a measured speedup. Preserve the counterexample with unchanged throughput and shifted wait. -->
