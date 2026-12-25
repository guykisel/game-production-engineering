---
tags: [Explainer, Capacity, Collaboration]
---

# Distributed development and build farms

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/distributed.md)</span>

A remote build moves work between machines. Its cost includes moving the inputs and results between locations.

| Worker location | Question to measure |
| --- | --- |
| On premises | How long does a remote artist wait for a preview over the actual connection? |
| Cloud | How much of a fresh worker’s setup crosses the link to the studio? |
| Hybrid | Which inputs are already near the worker eligible for this target? |

A fast office LAN says little about a partner’s path through a VPN. Test a cold sync and a typical incremental edit separately. Include distribution back to the user.

Time zones change the workload too. Overlapping workdays can create peaks. A quiet period at one site might be another site’s playtest window. Plot demand in a common time zone, then annotate local deadlines.

[AWS Games Industry Lens](https://docs.aws.amazon.com/wellarchitected/latest/games-industry-lens/cloud-game-development-cgd.html) · [Dependencies across services](distributed-dependencies.md) · [Shared cache performance](../slow-hit.md) · [Worker startup](../elastic.md) · [A handoff across time zones](../handoff.md) · [Partner access](partners.md)

<!-- AUTHOR NOTES: Avoid treating geography as a proxy for measured connection quality. Check actual user paths. -->
