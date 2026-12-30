---
tags: [Reference, Workspaces, Builds, Measurement]
defines: [clean, clean working tree, clean build, fresh workspace, clean worker, fresh worker, cold worker, cold cache, warm cache, cache hit, shared cache]
---

# Clean builds, fresh workers and cold caches

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/clean.md)</span>

Removing old outputs, replacing a worker and clearing a [cache](caches.md) affect different parts of the build environment.

A **clean working tree** can mean Git reports no changes. [Git status](https://git-scm.com/docs/git-status) normally omits ignored files. The directory can still contain gigabytes of generated content. [Git clean](https://git-scm.com/docs/git-clean) targets untracked files, not edits to tracked files. `git clean --dry-run -d` previews candidates, including directories, without deleting them. Ignored files are normally left alone.

A build tool has a different boundary. In [Microsoft’s MSBuild example](https://learn.microsoft.com/en-us/visualstudio/msbuild/how-to-clean-a-build?view=visualstudio), the project defines a Clean target that removes a particular directory. The name doesn’t say what happens outside it.

## What did you reset?

| Wording here | What changed | What might still be there |
| --- | --- | --- |
| Clean build | Removed the previous outputs for the named targets | Intermediate files outside the clean rule or a compiler cache |
| [Fresh workspace](worker.md) | Started from a new working directory | Machine-wide tools, settings and downloaded packages |
| Fresh worker | Started a new execution environment from a named image | Everything baked into that image, plus shared services |
| Cold cache | No usable entries for this work at the named layer | Useful entries at other layers |

A **shared cache** lets more than one consumer reuse results. A **cache hit** means a lookup found a result. A warm cache has relevant results available. None of that tells you whether the result is correct or faster to fetch than to rebuild.

A [CI](../concepts/ci.md) job can start on a fresh worker, build into an empty directory and get every compiler output from a shared cache. That’s great for a fast turnaround. It’s a poor way to rule out a bad entry in that cache.

For a bug report, try “new workspace, same worker, local cache empty, shared cache enabled.” If someone says “cold worker,” ask what the machine still had to fetch or generate.

## A clean test of what?

Suppose the tutorial doesn’t appear on a newly installed game. A fresh worker made the package and the device has no previous install. Before rebuilding, try an authorized [unused test account](../game/new-player.md#what-has-to-be-fresh "The server can remember a completed tutorial after every local file is gone.") on the same setup. If the tutorial appears, compare the two accounts’ progression records. That result gives you a reason to investigate account state. It doesn’t identify which flag controls the tutorial.

For a suspected [bad cache entry](../game/stale-content.md), keep the original result and compare the same inputs with reuse disabled at the suspect layer. Replacing the machine, account and cache together might make the symptom disappear without telling you why.

[Release inputs that must survive cache eviction](../sources/release.md)

[Yesterday’s texture is still in the game](../game/stale-content.md) · [Types of cache](caches.md) · [Incremental builds](../game/incremental.md) · [Worker readiness](../workspace.md)

<!-- AUTHOR NOTES: Local descriptions, not guarantees about a tool's clean command. State which outputs and cache layers were reset. -->
