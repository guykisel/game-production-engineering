---
tags: [Reference, Builds, Workspaces]
defines: [hermeticity, reproducibility, reproducible builds]
---

# Hermetic and reproducible builds

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/reproducibility.md)</span>

A **hermetic build** uses only declared inputs. A **reproducible build** lets another party produce the same specified files, byte for byte, from the same source, build environment and instructions.

A compiler that consults an undeclared system library can happen to give identical results on two similar machines. Conversely, a build isolated from external files might still write records in a different order depending on thread scheduling.

A team may be able to produce a working patch for an older release without recreating its exact files.

[Bazel: Hermeticity](https://bazel.build/basics/hermeticity) · [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/) · [Offline delivery](../game/offline-builds.md) · [Toolchain distribution](../game/toolchains.md)

<!-- AUTHOR NOTES: Avoid treating a successful historical launch as a byte-level comparison. -->
