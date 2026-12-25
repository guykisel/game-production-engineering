---
tags: [Reference, Builds]
---

# Build caches

> [!WARNING]
> **Generated draft · needs rewrite**

A build cache associates a key with previously computed outputs. Reuse is correct only when matching keys imply interchangeable results for the consumer. A missing input in the key can produce a false hit.

## References

- [Bazel, Remote caching](https://bazel.build/remote/caching)
- [Bazel, Dependencies](https://bazel.build/concepts/dependencies)

## Used in

[Kinds of cache](../terms/caches.md) · [Incremental builds](../game/incremental.md) · [Operating a cache hierarchy](../game/cache-operations.md) · [Cache coverage](../cache-coverage.md)

[Game content builds and cooks](../game/content-builds.md) · [Game workspaces and derived data](../game/workspaces.md) · [Game build farms](../game/build-farms.md) · [When is a worker actually ready?](../workspace.md) · [When is it safe to reuse an artifact?](../cache.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
