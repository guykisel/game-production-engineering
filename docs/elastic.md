---
tags: [Worked example, Capacity, Workspaces]
---

# When do a hundred new workers become useful?

> [!WARNING]
> **Generated draft · needs rewrite**

Do you need a hundred machines to start, or a hundred jobs to finish before a deadline? Time the first workspace sync and check whether the new machines all pull through the same network link.

A studio has 100 persistent workers and can start 100 more in the cloud. Suppose each new worker needs a complete 300 GB workspace. That’s **30 TB of workspace contents** to make available, using decimal units.

It needn’t mean 30 TB across the office connection. A prepared image or shared cache might already supply most of it. A newly changed toolchain might be absent from both.

If the burst lasts fifteen minutes and the first new worker becomes ready at minute twenty, it won’t serve the peak. It might still help drain the backlog. Check what happened to ordinary developer syncs during those twenty minutes too.

[A pool at capacity](capacity-ceiling.md) · [Distributed workers](game/distributed.md) · [Perforce topology](game/perforce.md) · [Already warm or available now?](workspace.md)

**Source trail:** [Where is the queue, and who can see it?](sources/capacity.md)

<!-- AUTHOR NOTES: Logical bytes are not billed egress. Prefer measurements of first usable results and the effect on existing users. -->
