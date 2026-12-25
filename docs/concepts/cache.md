---
tags: [Reference, Builds]
---

# Build caches

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/cache.md)</span>

A [build cache](../terms/caches.md) associates a [key](../terms/invalidation.md) with previously computed outputs. Reuse is correct only when matching keys imply interchangeable results for the consumer. A missing input in the key can produce a false hit.

## References

- [Bazel, Remote caching](https://bazel.build/remote/caching)
- [Bazel, Dependencies](https://bazel.build/concepts/dependencies)

## Used in

[Kinds of cache](../terms/caches.md) · [Incremental builds](../game/incremental.md) · [Operating a cache hierarchy](../game/cache-operations.md) · [Cache coverage](../cache-coverage.md)

[Game content builds and cooks](../game/content-builds.md) · [Game workspaces and derived data](../game/workspaces.md) · [Game build farms](../game/build-farms.md) · [Worker readiness and setup time](../workspace.md) · [Conditions for artifact reuse](../cache.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
