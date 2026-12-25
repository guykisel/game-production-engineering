---
tags: [Worked example, Capacity, Builds]
---

# Build queues during peak demand

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/capacity-ceiling.md)</span>

A longer wait for a build can come from a queue even when the build itself runs at the same speed. Capacity depends on which workers can run the waiting job.

At 2 p.m. someone checks in a change. The PC package is ready five minutes later. The iOS build takes ten minutes. So why is it **3:10 p.m.** before both are ready?

![A 2 p.m. check-in finishes on PC at 2:05. The iOS job waits for a Mac until 3, then runs for ten minutes.](figures/after-lunch.svg)

## Where did the hour go?

The example farm has 40 workers. Only two Macs can run the iOS step. Each can run one job every ten minutes. The other 38 workers could be idle and that number wouldn’t change.

At 1 p.m. people get back from lunch and start checking in their work. For the next hour, **four** iOS jobs arrive every ten minutes. The Macs can start **two**. Six batches later, twelve jobs are still waiting.

Our check-in is in the next pair. Those twelve earlier jobs get the next six turns on the Macs. That’s the missing hour.

![Waiting jobs grow from zero to twelve between 1 and 2 p.m., stay at twelve until 3, then drain to zero by 5.](figures/backlog.svg)

At 2 p.m. arrivals drop to two every ten minutes. The queue stops growing. **It doesn’t shrink.** Each time two jobs start, two more take their place in line.

At 3 p.m. arrivals drop to one every ten minutes. Now each turn clears one job from the backlog. It takes until **5 p.m.** to catch up from a rush that ended at two.

## Who actually has to wait?

If the release needs both results, it waits. That’s a [fan-in](game/fan-out.md). If someone just wants to try the PC version, could they get it at 2:05?

To check this explanation on a real farm, plot requests, starts and finishes by [eligible worker pool](game/build-farms.md). Separate queue time from run time. If the Macs were free while jobs waited, look upstream at dependencies and scheduling instead.

[Early detection of packaging errors](build-will-catch-it.md) · [The queue arithmetic](concepts/lindley.md) · [Waiting below capacity](concepts/queueing.md) · [Moving the bottleneck](bottleneck.md) · [Apple’s Xcode requirements](https://developer.apple.com/xcode/system-requirements)

**Source trail:** [Build farm capacity and waiting time](sources/capacity.md)

<!-- AUTHOR NOTES: Synthetic synchronized batches, FIFO, no retries or cancellations. At each ten-minute boundary finish previous work, admit the next batch, then start up to two jobs. The chart samples just before each new batch. -->
