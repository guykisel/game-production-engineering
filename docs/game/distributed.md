---
tags: [Explainer, Capacity, Collaboration]
---

# Distributed development and build farms

> [!WARNING]
> **Generated draft · needs rewrite**

“Move the build to the cloud” leaves out where the files start and where the result has to go. Trace one change from the person making it to the device running it.

| Worker location | Question to measure |
| --- | --- |
| On premises | How long does a remote artist wait for a preview over the actual connection? |
| Cloud | How much of a fresh worker’s setup crosses the link to the studio? |
| Hybrid | Which inputs are already near the worker eligible for this target? |

A fast office LAN says little about a partner’s path through a VPN. Test a cold sync and a typical incremental edit separately. Include distribution back to the user.

Time zones change the workload too. Overlapping workdays can create peaks. A quiet period at one site might be another site’s playtest window. Plot demand in a common time zone, then annotate local deadlines.

[AWS Games Industry Lens](https://docs.aws.amazon.com/wellarchitected/latest/games-industry-lens/cloud-game-development-cgd.html) · [Dependencies across services](distributed-dependencies.md) · [Shared cache performance](../slow-hit.md) · [Worker startup](../elastic.md) · [A handoff across time zones](../handoff.md) · [Partner access](partners.md)

<!-- AUTHOR NOTES: Avoid treating geography as a proxy for measured connection quality. Check actual user paths. -->
