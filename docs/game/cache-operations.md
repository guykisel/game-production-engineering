---
tags: [Explainer, Workspaces, Content, Operations]
defines: [DDC, Derived Data Cache]
---

# Why don’t you set up a cache?

> [!WARNING]
> **Generated draft · needs rewrite**

Are we repeating expensive conversions, or waiting for results that already exist? Check whether the client queried the shared store and how long the transfer took. If the wait is in the transfer, a closer copy might help more than [another kind of cache](../terms/caches.md).

Opening a level might involve a [Perforce proxy](perforce.md) serving source files, a [build cache](../concepts/cache.md) supplying compiler outputs and Unreal’s **Derived Data Cache (DDC)** supplying processed textures. Getting a hit in the first says nothing about the other two.

DDC can itself be a hierarchy. Unreal looks for the data in faster caches first. A shared hit can populate the local cache. If nothing has the result, the engine can generate it. An artist who opens the same level twice might see a fast second launch even if the shared cache never worked.

## Follow one texture from producer to consumer

| Question | What to check |
| --- | --- |
| Did the cook produce what the editor needs? | Compare the target, settings, inputs and key. Confirm the result was actually written. |
| Can this consumer use it? | Check the effective configuration, network path, authentication and permitted operations for this client. An interactive editor and an unattended job may use different identities. |
| Is it available here? | Check the selected region, replication delay, storage pressure and eviction. A nearby endpoint might not have the object yet. |
| Was reuse faster? | Compare lookup, transfer and unpacking with local generation. Then measure when the level became usable. |

[Epic’s DDC guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-derived-data-cache-in-unreal-engine) distinguishes local or trusted-network Zen storage from authenticated Cloud DDC. It also describes checking `LogDerivedDataCache` for the backends the editor actually selected.

## What keeps it working?

Track the path from each supported site, workstation configuration and worker image. Include cold starts and warm repeats. Recheck after engine upgrades, image changes and credential rotations. Have someone follow up when an expected client population disappears or starts rebuilding everything locally.

[When the hit rate gets better and builds get worse](../cache-coverage.md) · [When a hit costs more than a miss](../slow-hit.md) · [Safe reuse](../cache.md)

**Source trail:** [Where did the cache hit go?](../sources/cache.md)

<!-- AUTHOR NOTES: The three caches are independent examples, not a required stack. An expected local hit can legitimately eliminate all shared reads. Review against current engine behavior. -->
