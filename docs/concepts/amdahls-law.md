---
tags: [Model, Capacity, Builds]
---

# Amdahl’s law

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/amdahls-law.md)</span>

Amdahl’s law bounds the speedup of a fixed workload. Even removing one step entirely leaves the time spent on the other steps.

Suppose a 30-minute build spends 12 minutes compiling and 18 minutes doing other work. Nothing overlaps. The workload and the other steps stay the same.

| Compile speedup | Compile time | Total time | Overall speedup |
| --- | ---: | ---: | ---: |
| None | 12 min | 30 min | 1× |
| 2× | 6 min | 24 min | 1.25× |
| 4× | 3 min | 21 min | 1.43× |
| Instant | 0 min | 18 min | 1.67× |

If fraction *p* of the original elapsed time gets *s* times faster, the overall speedup is **1 / ((1 − p) + p / s)**.

For parallel builds, don’t substitute a share of total CPU time for *p*. A compile that finishes while the cook is still running may save [no elapsed time at all](../path.md). Freeing a worker may still help [other jobs](../bottleneck.md).

[Amdahl’s 1967 paper](https://doi.org/10.1145/1465482.1465560) · [Formula and derivation](https://en.wikipedia.org/wiki/Amdahl%27s_law) · [No Silver Bullet](no-silver-bullet.md)

<!-- AUTHOR NOTES: Fixed workload and additive times. Instant is an upper bound, not a performance claim. -->
