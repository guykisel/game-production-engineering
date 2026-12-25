---
tags: [Reference, Builds]
defines: [build graph, dependency graph, build target, dependency edge, target, targets]
---

# Build targets and dependency graphs

> [!WARNING]
> **Generated draft · needs rewrite**

A target names something to build. A dependency edge records a prerequisite. A graph of declared dependencies can miss inputs that the tools actually read.

A graph can [fan out](../game/fan-out.md) into many actions that are ready together, then converge on a step that needs all their outputs.

Some prerequisites live [outside the build graph](../game/distributed-dependencies.md), including the service that delivers the event to start the build.

## References

- [CMake, Buildsystem](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html)
- [Bazel, Actual and declared dependencies](https://bazel.build/concepts/dependencies)

## Used in

[Game version control](../game/version-control.md) · [Game code builds](../game/code-builds.md) · [Game content builds and cooks](../game/content-builds.md) · [Packaging and installing a game](../game/packaging.md) · [What has to happen before a change is playable?](../artifact.md)

**Source trail:** [What has to run again?](../sources/builds.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
