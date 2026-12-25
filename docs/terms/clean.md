---
tags: [Reference, Workspaces, Builds, Measurement]
defines: [clean build, fresh workspace, clean worker, fresh worker, cold worker, cold cache, warm cache, cache hit, shared cache]
---

# Clean builds, fresh workers and cold caches

> [!WARNING]
> **Generated draft · needs rewrite**

“Try a clean build.” Which state do you suspect?

| Wording here | What changed | What might still be there |
| --- | --- | --- |
| Clean build | Removed the previous outputs for the named targets | Intermediate files outside the clean rule or a compiler cache |
| Fresh workspace | Started from a new working directory | Machine-wide tools, settings and downloaded packages |
| Fresh worker | Started another machine or instance from a named image | Everything baked into that image, plus shared services |
| Cold cache | No usable entries for this work at the named layer | Useful entries at other layers |

A **shared cache** lets more than one consumer reuse results. A **cache hit** means a lookup found a result. A warm cache has relevant results available. None of that tells you whether the result is correct or faster to fetch than to rebuild.

A CI job can start on a fresh worker, build into an empty directory and get every compiler output from a shared cache. That’s great for a fast turnaround. It’s a poor way to rule out a bad entry in that cache.

For a bug report, try “new workspace, same worker, local cache empty, shared cache enabled.” If someone says “cold worker,” ask what the machine still had to fetch or generate.

[MSBuild Clean example](https://learn.microsoft.com/en-us/visualstudio/msbuild/how-to-clean-a-build?view=visualstudio) · [Which cache?](caches.md) · [Incremental builds](../game/incremental.md) · [Worker readiness](../workspace.md)

<!-- AUTHOR NOTES: Local descriptions, not guarantees about a tool's clean command. State which outputs and cache layers were reset. -->
