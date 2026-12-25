---
tags: [Explainer, Builds]
---

# Game code builds

> [!WARNING]
> **Generated draft · needs rewrite**

A native game [code build](../terms/build.md) compiles and links code for a particular target, platform and configuration. One revision can produce an editor module, a standalone game and a dedicated server. They needn’t contain the same code.

In Unreal, for example, the Editor target extends the editor. The Game target runs against cooked data. Development and Shipping are configurations, a separate choice from the target.

Suppose a gameplay module starts calling a helper that only exists in the editor. The editor build can still pass. The standalone game may fail to link.

When someone reports that “the build passed,” ask for the target name alongside the revision.

[Should we spend a week speeding up C++ builds?](profiling-builds.md) · [How much work is one build?](fan-out.md)

## Foundations

[Incremental builds](incremental.md) · [Multiprocessor builds](parallel-builds.md)

[Build targets and dependency graphs](../concepts/build-graph.md) · [Version control](../concepts/version-control.md)

## Further reading

- [Unreal Build Tool targets](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-build-tool-target-reference)
- [Build configurations](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-configurations-reference-for-unreal-engine)
- [Modules and dependencies](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-build-tool-in-unreal-engine)

## Worked examples

[Which work actually controls the finish time?](../path.md) · [When is it safe to reuse an artifact?](../cache.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
