---
tags: [Reference, Builds, Workspaces]
defines: [cache, caches, compiler cache, build cache, dependency cache]
---

# Types of cache

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/caches.md)</span>

A cache stores results or data for reuse. The type of cache determines what gets reused and what still has to run.

A **cache** can mean the place storing results, the mechanism deciding whether to reuse one, or the copy itself. “The cache is down” might mean the service is unreachable. “[The cache is wrong](../game/stale-content.md#related-terms-stale-assets-and-wrong-variants "Even current files can show the wrong sign if the game chose another variant.")” might mean the lookup chose a perfectly good result for the wrong inputs.

| Kind of reuse | Example | Work a hit can avoid |
| --- | --- | --- |
| File revision | [P4 Proxy](../game/perforce.md) | Transferring a depot revision over a distant link |
| Dependency download | [NuGet package cache](https://learn.microsoft.com/en-us/nuget/consume-packages/managing-the-global-packages-and-cache-folders) | Fetching a package again |
| Compiler result | [ccache](https://ccache.dev/) | Recompiling a translation unit |
| Build action | [Bazel action cache](https://bazel.build/remote/caching) | Rerunning an action whose results are available |
| Derived game data | [Unreal DDC](../game/cache-operations.md) | Regenerating platform-specific data such as a processed texture |
| CI workspace contents | [GitHub Actions dependency caching](https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching) | Recreating selected directories on a fresh runner |

These overlap. A [CI](../concepts/ci.md) cache might transport a compiler cache. Restoring the archive successfully doesn’t tell you whether the compiler found a single usable result inside.

[Clean, fresh and cold](clean.md) describe different kinds of starting state.

**Local, shared and regional** describe where the data is available. **Memory, disk and object storage** describe where it’s kept. Neither tells you what makes an entry valid.

An [incremental build](../game/incremental.md) may skip a step because its output is still current. A release artifact you must retain shouldn’t exist only in an evictable cache.

When someone reports a hit, ask: **Which client asked for what, which layer answered, and which work didn’t run?** If you’re chasing [an old texture](../game/stale-content.md), first check that the device loaded the package you’re investigating.

[Build cache keys](../concepts/cache.md) · [Cache coverage](../cache-coverage.md) · [Cold workers](../elastic.md)

**Source trail:** [Interpreting cache hit rates](../sources/cache.md)

<!-- AUTHOR NOTES: Categories describe what gets reused, not mutually exclusive products. Distinguish restoring a directory from validating its contents. -->
