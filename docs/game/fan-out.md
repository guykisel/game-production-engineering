---
tags: [Explainer, Builds, Capacity]
defines: [fan-out, fan-in]
---

# How much work is one build?

> [!WARNING]
> **Generated draft · needs rewrite**

Are we estimating how long the job will take or how much of the farm it will occupy? A hundred simultaneous compiles look expensive in CPU-hours. One serial link at the end can still decide when you get the result.

The CI dashboard says one job is running. The worker pool says a hundred cores are busy. Both can be right.

If you’ve operated a service where one request calls many backends, you’ve seen **fan-out**. When the caller needs every response, it waits for the last one. That’s the **fan-in**. A native build can do this inside a single CI job.

![One target fans out to 1,200 compile actions. Up to 100 run at a time. The linker needs all the object files.](../figures/fan-out.svg)

## How ten CPU-hours fit into six minutes

Suppose a clean build has 1,200 independent compile actions. Each uses one core for 30 seconds. That’s 36,000 CPU-seconds, or **ten CPU-hours**.

| Available cores | Waves of work | Elapsed compile time |
| ---: | ---: | ---: |
| 10 | 120 | 60 minutes |
| 50 | 24 | 12 minutes |
| 100 | 12 | 6 minutes |

That’s an idealized compile step, not a six-minute build. We assumed equal durations, enough memory and no scheduling or transfer overhead. Linking still takes time. One slow compile can leave the linker waiting while other cores sit idle.

## Where to look

A pipeline can fan out across platforms, then each target can fan out again into compiler processes. [MSVC’s `/MP` documentation](https://learn.microsoft.com/en-us/cpp/build/reference/mp-build-with-multiple-processes?view=msvc-170) describes how project-level and file-level parallelism interact.

Count **requests**, **actions ready to run** and **actions actually running** separately. A one-line change to a shared header can invalidate many cached results. An edit to one implementation file might need just one recompile. Both show up as one check-in.

[Dean and Barroso: The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) · [Multiprocessor builds](parallel-builds.md) · [Build graphs](../concepts/build-graph.md) · [Build farms](build-farms.md) · [The last platform to finish](../capacity-ceiling.md) · [Amdahl’s law](../concepts/amdahls-law.md)

**Source trail:** [What has to run again?](../sources/builds.md) · [Where is the queue, and who can see it?](../sources/capacity.md)

<!-- AUTHOR NOTES: Synthetic scale, not a benchmark. The diagram shows one target and a single link step. Distinguish graph width from actual concurrency and CPU time from elapsed time. -->
