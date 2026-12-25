---
tags: [Worked example, Content, Capacity]
---

# Time cost of a cache hit

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/slow-hit.md)</span>

A [cache hit](terms/clean.md) saves elapsed time only when lookup, transfer and unpacking take less time than the work they replace on the relevant path.

A texture takes four seconds to generate locally. A shared [cache](terms/caches.md) has the correct result. It’s 60 MB on the wire.

Suppose lookup and unpacking together take half a second. Nothing overlaps. Both sites get a hit.

| Effective transfer rate | Transfer time | Ready to use |
| --- | ---: | ---: |
| 100 MB/s | 0.6 seconds | 1.1 seconds |
| 10 MB/s | 6 seconds | 6.5 seconds |

At the second site, even a quick miss followed by four seconds of local work could win. To beat local generation here, the transfer has to finish in less than 3.5 seconds. That takes a little over **17 MB/s**.

Would you disable the shared cache at that site? Check the expensive assets first. A shader that takes minutes to generate and milliseconds to transfer could easily reverse the decision. Check what else needs the local CPU, too.

Finally, time the task the user cares about. If something else kept the level from opening for thirty seconds, neither texture path determined the finish time.

[Cache operations](game/cache-operations.md) · [Critical path](path.md) · [Epic on shared DDC and slow connections](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-derived-data-cache-in-unreal-engine)

**Source trail:** [Interpreting cache hit rates](sources/cache.md)

<!-- AUTHOR NOTES: Synthetic decimal MB and effective throughput. The miss comparison assumes a cheap negative lookup, not a timeout. -->
