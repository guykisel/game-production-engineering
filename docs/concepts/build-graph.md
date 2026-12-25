---
tags: [Reference, Builds]
defines: [build graph, dependency graph, build target, dependency edge, target, targets]
---

# Build targets and dependency graphs

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/build-graph.md)</span>

A target names something to build. A dependency edge records a prerequisite. A graph of declared dependencies can miss inputs that the tools actually read.

A graph can [fan out](../game/fan-out.md) into many actions that are ready together, then converge on a step that needs all their outputs.

Some prerequisites live [outside the build graph](../game/distributed-dependencies.md), including the service that delivers the event to start the build.

## References

- [CMake, Buildsystem](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html)
- [Bazel, Actual and declared dependencies](https://bazel.build/concepts/dependencies)

## Used in

[Game version control](../game/version-control.md) · [Game code builds](../game/code-builds.md) · [Game content builds and cooks](../game/content-builds.md) · [Packaging and installing a game](../game/packaging.md) · [From source change to playable build](../artifact.md)

**Source trail:** [Incremental build decisions and dependencies](../sources/builds.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
