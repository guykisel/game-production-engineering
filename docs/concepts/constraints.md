---
tags: [Reference, Capacity]
defines: [bottleneck, bottlenecks, constraint]
---

# Bottlenecks and constraints

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/constraints.md)</span>

A **bottleneck** limits the rate at which a particular flow can finish. A **constraint** can also be a rule or a scarce opportunity, such as a single weekly review window.

For a simple sequence of independent stations, every item must pass through each station once. Sustained output can’t exceed the lowest station capacity. It can be lower if arrivals are sparse, work is blocked or items have to be redone.

The [critical path](critical-path.md) asks when one result can finish. A bottleneck asks how many results can finish over time. The answers can point to different work.

[Build platform responsibilities](../sources/discipline.md)

[Theory of constraints](https://en.wikipedia.org/wiki/Theory_of_constraints) · [Bottlenecks in production](https://en.wikipedia.org/wiki/Bottleneck_%28production%29) · [We’re Just Moving the Bottleneck](../bottleneck.md)

<!-- AUTHOR NOTES: The minimum-capacity example assumes a serial path with enough independent work. Shared resources, revisits and batching complicate it. -->
