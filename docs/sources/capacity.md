---
tags: [Reference, Capacity, Measurement, Operations]
---

# Where is the queue, and who can see it?

> [!WARNING]
> **Generated draft · needs rewrite**

A developer waited an hour. The average CPU chart never reached 80%. Was the work waiting for CPU time, a particular device or even a chance to enter the queue?

## Look at the resource, then the time window

[Brendan Gregg’s USE method](https://www.brendangregg.com/usemethod.html) distinguishes **utilization**, **saturation** and **errors** for each resource. Look for his example of five-minute averages hiding brief periods of full utilization. A second way to hide saturation is averaging machines that can do a job with machines that can’t.

[Bazel’s build performance guide](https://bazel.build/advanced/performance/build-performance-breakdown) separates time spent driving the graph from work executed elsewhere. Look for the discussion of remote queue times. A client CPU profile can’t account for every minute a request spends on a remote worker.

[Larson and Odoni’s queueing relationships](https://web.mit.edu/urban_or_book/www/book/chapter4/4.4.html) connect average population, rate and time. For a growing backlog, keep the counts by interval. The arrival rate during a rush needn’t equal the completion rate.

## What else joins the queue?

[AWS on timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) describes multiplication across layers. With three **total attempts** at each of five nested levels, one request could trigger 243 calls at the bottom. That’s an upper-bound example, not a typical build.

[AWS on fallback](https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/) describes traffic moving from a failing cache to a database. For a game pipeline, ask what happens when a shared cache disappears and every worker starts generating data locally. Can the fallback handle all the users who need it at the same time?

## In the guide

- [Why is the build so slow after lunch?](../capacity-ceiling.md)
- [Queue overload and Lindley’s equation](../concepts/lindley.md)
- [How much work is one build?](../game/fan-out.md)
- [When do a hundred new workers become useful?](../elastic.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
