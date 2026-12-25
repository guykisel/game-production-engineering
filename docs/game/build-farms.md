---
tags: [Explainer, Builds, Capacity]
defines: [build farm, build farms, eligible worker, eligible workers]
---

# Game build farms

> [!WARNING]
> **Generated draft · needs rewrite**

A build farm assigns [jobs](../terms/build.md) to [workers](../terms/worker.md). A worker might be a whole machine or one of several environments sharing it. A job might need a particular toolchain, target SDK, operating system or amount of memory. An **eligible worker** meets those requirements. It might still be busy.

Imagine ten workers. Eight can compile desktop code. The remaining two are the only ones set up to cook for a second target. When those two are busy, another cook waits even if all eight desktop workers are idle.

For a useful capacity chart, start with a waiting job. Count workers eligible to run it. Then separate time spent waiting for one from time spent preparing its workspace.

For sizing a pool, use the [workload](../terms/workload.md) of the jobs it can run rather than [team size](../terms/size.md).

[How much work is one build?](fan-out.md)

## Foundations

[Worker image updates](worker-images.md) · [Console labs](console-lab.md) · [Distributed farms](distributed.md) · [Perforce topology](perforce.md) · [What to measure](indicators.md)

[Queueing and utilization](../concepts/queueing.md) · [Critical path](../concepts/critical-path.md) · [Build caches](../concepts/cache.md)

## Further reading

- [Epic Horde build automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine)
- [Bazel trace profiles](https://bazel.build/advanced/performance/json-trace-profile)

## Worked examples

[Why the Mac pool takes all afternoon to catch up](../capacity-ceiling.md)

[Would another build worker save this playtest?](../workers.md) · [Why can a build queue grow before the farm is full?](../queue.md) · [Which work actually controls the finish time?](../path.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
