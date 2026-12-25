---
tags: [Reference, Builds, Operations, Measurement]
---

# Interpreting cache hit rates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/cache.md)</span>

A successful [cache](../terms/caches.md) restore identifies a transfer. Its effect on compile time depends on whether the tools could use the restored files.

## Three caches in one game

In [Fast Iteration for Far Cry 4](https://gdcvault.com/play/1021976/Fast-Iteration-for-Far-Cry) (GDC 2015), compare PDF page 18 (compiled objects), 34–35 (transformed assets) and 58 (parts of packages delivered on demand). Then read [the Far Cry 5 deck](https://gdcvault.com/play/1025444/The-Asset-Build-System-of) (GDC 2018), page 63. The team explicitly weighs building against computing the key and downloading the result.

## Follow a real report into code

1. [Godot issue 104843](https://github.com/godotengine/godot/issues/104843) reports a cache failure on a fork. [An earlier change](https://github.com/godotengine/godot/pull/104316) had already dealt with the cache directory being absent.
2. [The subsequent fix](https://github.com/godotengine/godot/pull/104803) switched to the restore action’s own output. Compare the [restore logic](https://github.com/godotengine/godot/blob/1d0a6fe97e8e19781f4915dafa6f745f795ce73e/.github/actions/godot-cache-restore/action.yml), [save logic](https://github.com/godotengine/godot/blob/1d0a6fe97e8e19781f4915dafa6f745f795ce73e/.github/actions/godot-cache-save/action.yml) and [purge script](https://github.com/godotengine/godot/blob/1d0a6fe97e8e19781f4915dafa6f745f795ce73e/misc/scripts/purge_cache.py). The workflow can restore files from more than one cache and prune them before saving.
3. A separate [Godot change](https://github.com/godotengine/godot/pull/53828) removed two optimizations. The author reported little benefit and possible correctness problems. That’s a reason to check both outcomes, not a benchmark for other projects.

## Look inside the restored directory

[FASTBuild’s troubleshooting guide](https://github.com/fastbuild/fastbuild/blob/82bbba166a05f5f78c2586a0104c5a9e313419ff/Code/Tools/FBuild/Documentation/docs/troubleshooting/cache.html) breaks down object cache keys and separates retrieval from decompression. [BuildXL’s two-phase lookup](https://github.com/microsoft/BuildXL/blob/620c843ccee9439af3223de8b28f9899ec7b8de7/Documentation/Wiki/Advanced-Features/Two-Phase-Cache-Lookup.md) accounts for inputs discovered while running a task. Its [miss analysis](https://github.com/microsoft/BuildXL/blob/620c843ccee9439af3223de8b28f9899ec7b8de7/Documentation/Wiki/Advanced-Features/Cache-Miss-Analysis.md) compares the inputs behind fingerprints. Knowing two hashes differ doesn’t tell you which file changed.

The [Remote Execution API](https://github.com/bazelbuild/remote-apis/blob/034bc9824afeab094f450f8696e9fb133881f918/build/bazel/remote/execution/v2/remote_execution.proto) separates the action result lookup from content storage. In a system using those interfaces, time both. None of these tools is implied to be part of Godot’s workflow.

**Question:** On a fresh worker, how many useful outputs arrived, how many were recomputed and which ones delayed the result?

## In the guide

- [Shared cache operation and diagnosis](../game/cache-operations.md)
- [Cache hit rate and client coverage](../cache-coverage.md)
- [When a cache hit costs more than a miss](../slow-hit.md)
- [Types of cache](../terms/caches.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
