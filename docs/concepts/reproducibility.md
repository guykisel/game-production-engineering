---
tags: [Reference, Builds, Workspaces]
defines: [hermeticity, reproducibility, reproducible builds]
---

# Hermetic and reproducible builds

> [!WARNING]
> **Generated draft · needs rewrite**

**Hermeticity** concerns isolation from undeclared inputs. **Reproducibility**, in the Reproducible Builds project’s definition, means other parties can recreate bit-for-bit identical specified artifacts given the same source, build environment and instructions.

A compiler that consults an undeclared system library can happen to give identical results on two similar machines. Conversely, a build isolated from external files might still write records in a different order depending on thread scheduling.

“Can we make a working patch for last year’s branch?” is a useful, separate question. Name the outcome you need before comparing results.

[Bazel: Hermeticity](https://bazel.build/basics/hermeticity) · [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/) · [Offline delivery](../game/offline-builds.md) · [Toolchain distribution](../game/toolchains.md)

<!-- AUTHOR NOTES: Avoid treating a successful historical launch as a byte-level comparison. -->
