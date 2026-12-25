---
tags: [Worked example, Capacity, Workspaces]
---

# Startup costs for temporary build workers

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/elastic.md)</span>

A new machine contributes capacity once it can run the required work. Provisioning, downloads and setup can consume most of a short peak in demand.

A studio has 100 persistent workers and can start 100 more in the cloud. Suppose each new worker needs a complete 300 GB workspace. That’s **30 TB of workspace contents** to make available, using decimal units.

It needn’t mean 30 TB across the office connection. A prepared image or shared cache might already supply most of it. A newly changed toolchain might be absent from both.

If the burst lasts fifteen minutes and the first new worker becomes ready at minute twenty, it won’t serve the peak. It might still help drain the backlog. Check what happened to ordinary developer syncs during those twenty minutes too.

[A pool at capacity](capacity-ceiling.md) · [Distributed workers](game/distributed.md) · [Perforce topology](game/perforce.md) · [Worker readiness and setup time](workspace.md)

**Source trail:** [Build farm capacity and waiting time](sources/capacity.md)

<!-- AUTHOR NOTES: Logical bytes are not billed egress. Prefer measurements of first usable results and the effect on existing users. -->
