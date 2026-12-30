---
tags: [Worked example, Measurement, Operations]
---

# Cache hit rate and client coverage

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/cache-coverage.md)</span>

The hit rate measures requests that reached the cache. It can rise when clients with frequent misses stop sending requests.

A shared cache reports a jump from 80% hits to 90%. The build team says the new worker image made every clean cook slower.

Suppose the new image omitted the shared cache configuration. Workers still finish their jobs by regenerating the missing data. The cache server never hears from them.

| Shared cache activity | Before | After |
| --- | ---: | ---: |
| Editor hits / requests | 810 / 900 | 810 / 900 |
| Worker hits / requests | 70 / 200 | 0 / 0 |
| Server hit rate | 880 / 1,100 = 80% | 810 / 900 = 90% |

The workers’ hit rate is **undefined**, not zero. They made no requests. The server’s number improved because it lost the clients with the lower hit rate.

## What would have caught it?

Count [eligible clean cooks](concepts/coverage.md#which-coverage-report-do-you-have "A cache server can’t count clients that never contacted it.") at the scheduler. For each worker image, ask how many of those cooks used the expected backend. Compare regeneration time and time to a usable package. Distinguish a lookup that missed from one that failed or never happened.

No shared reads can also be good news. Maybe a newly prewarmed local cache served every request. Check which path supplied the data before trying to drive traffic back to the server.

[Operating a DDC](game/cache-operations.md) · [Workload mix](mix.md) · [The shutdown test](shutdown.md)

**Source trail:** [Interpreting cache hit rates](sources/cache.md)

<!-- AUTHOR NOTES: Synthetic server-side request counts. Fewer hits do not by themselves establish latency or the cause of a slowdown. -->
