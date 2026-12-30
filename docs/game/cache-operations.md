---
tags: [Explainer, Workspaces, Content, Operations]
defines: [DDC, Derived Data Cache]
---

# Shared cache operation and diagnosis

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/cache-operations.md)</span>

The client may skip the [cache](../concepts/cache.md) or spend longer transferring the result than rebuilding it. The request log and transfer duration distinguish these cases.

Opening a level might involve a [Perforce proxy](perforce.md) serving source files, a [build cache](../concepts/cache.md) supplying compiler outputs and Unreal’s **Derived Data Cache (DDC)** supplying processed textures. Getting a hit in the first says nothing about the other two.

DDC can itself be a hierarchy. Unreal looks for the data in faster caches first. A shared hit can populate the [local cache](../terms/clean.md#what-did-you-reset "A fast second launch can be a local hit even when shared storage is unavailable."). If nothing has the result, the engine can generate it. An artist who opens the same level twice might see a fast second launch even if the shared cache never worked.

When testing a new writer, check [which other projects can read its outputs](../principles/change.md#limit-the-damage) before allowing it to populate shared storage.

Compare [the cost of serving a hit](../sources/investment.md#equipment-and-service-budgets) with the work it replaces.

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

**Source trail:** [Interpreting cache hit rates](../sources/cache.md)

<!-- AUTHOR NOTES: The three caches are independent examples, not a required stack. An expected local hit can legitimately eliminate all shared reads. Review against current engine behavior. -->
