---
tags: [Explainer, Builds, Capacity]
defines: [multiprocessor builds]
---

# Multiprocessor builds

> [!WARNING]
> **Generated draft · needs rewrite**

A build machine has 32 cores. You allow eight projects to build concurrently. Each project can launch eight compiler processes. How many processes did you just allow?

Up to **64 compiler processes**, if enough files are ready. [MSBuild’s project parallelism and MSVC’s `/MP` option](https://learn.microsoft.com/en-us/cpp/build/reference/mp-build-with-multiple-processes?view=msvc-170) operate at different levels. A CI worker running two such jobs adds another multiplier.

Parallel compilation can turn idle cores into shorter waits. It can also run out of memory before it runs out of work. At a hypothetical 1.5 GiB of private memory per active compiler, 64 simultaneous compilers would need 96 GiB before counting anything else.

## What changed when you raised the limit?

- **Cores still idle:** Check whether enough actions are ready. A generated header might hold up every file that includes it.
- **More CPU, later finish:** Check peak memory, paging and disk contention. Some tools, such as [Ninja](https://ninja-build.org/manual.html#ref_pool), can limit expensive link steps separately.
- **Intermittent failures:** Look for missing dependency edges or two actions writing the same file. A serial build can hide both.

Time a clean build, a small edit and a busy worker running multiple jobs. The fastest setting for one clean build might make everyone else’s feedback slower.

[Fan-out](fan-out.md) · [Amdahl’s law](../concepts/amdahls-law.md) · [Incremental builds](incremental.md) · [Worker capacity](build-farms.md)

<!-- AUTHOR NOTES: Illustrative concurrency ceiling, not a recommended switch combination. Compiler memory and ready parallelism vary by source and configuration. -->
