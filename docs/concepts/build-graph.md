---
tags: [Reference, Builds]
defines: [build graph, dependency graph, build target, dependency edge, target, targets]
---

# Build targets and dependency graphs

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/build-graph.md)</span>

A target names something to build. A dependency edge records a prerequisite. In a diagram, a [node](../terms/node.md#a-piece-of-work "A unit of scheduled work can move between machines.") can represent a target or a task. Check the legend before counting machines. A graph of declared dependencies can miss inputs that the tools actually read.

## Needed when?

A sound library is a dependency of the game. Should it be on the build machine, the player’s device or both?

- An [import tool](../terms/assets.md) might use the library to convert recordings. If the game plays the converted files without that library, the tool needs it and the player doesn’t.
- If the game loads the library [dynamically](../terms/libraries.md), the player needs a compatible copy when that code runs. A successful compile can miss its absence.
- The door in a scene might [refer to a recording](../terms/assets.md#identity-and-contents). Even with the library present, leaving the recording out of the package can silence the door.

Describe the relationship in a sentence: “The importer reads this recording during conversion.” That tells you which step to repeat after an edit and where to look for the file.

## Ordering work

A graph can [fan out](../game/fan-out.md) into many actions that are ready together, then converge on a step that needs all their outputs.

Some prerequisites live [outside the build graph](../game/distributed-dependencies.md), including the service that delivers the event to start the build.

## References

- [CMake, Buildsystem](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html)
- [Bazel, Actual and declared dependencies](https://bazel.build/concepts/dependencies)

## Used in

[Game version control](../game/version-control.md) · [Game code builds](../game/code-builds.md) · [Game content builds and cooks](../game/content-builds.md) · [Packaging and installing a game](../game/packaging.md) · [From source change to playable build](../artifact.md)

**Source trail:** [Incremental build decisions and dependencies](../sources/builds.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
