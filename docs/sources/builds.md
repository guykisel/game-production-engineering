---
tags: [Reference, Builds, Content]
---

# What has to run again?

> [!WARNING]
> **Generated draft · needs rewrite**

A texture didn’t change, but the importer did. A different target can also require different compression settings. Who knows the texture needs rebuilding? If the new output is identical, who knows it’s safe to stop?

## Separate two decisions

Mokhov, Mitchell and Peyton Jones separate **scheduling** (in which order to visit tasks) from **rebuilding** (whether to run a task again). In [Build Systems à la Carte: Theory and Practice](https://www.microsoft.com/en-us/research/publication/build-systems-a-la-carte/), follow [Figure 3 and sections 4–5 (PDF)](https://www.microsoft.com/en-us/research/wp-content/uploads/2020/04/build-systems-jfp.pdf) to the [authors’ executable models](https://github.com/snowleopard/build/releases/tag/jfp-preprint). Figure 3 shows a changed source producing an unchanged object file. The build can stop propagating that change, an optimization called *early cutoff*.

## Follow an asset

- [Open 3D Engine’s Asset Builders](https://www.docs.o3de.org/docs/user-guide/assets/pipeline/asset-builders/) distinguish reading another source file from needing the output of another job. A source dependency can invalidate work. A job dependency can also constrain when work starts.
- [The Asset Build System of Far Cry 5](https://gdcvault.com/play/1025444/The-Asset-Build-System-of) (GDC 2018, PDF pages 42–54) walks through static and dynamic dependencies for a particle effect, then shows staged parallel evaluation.
- [BuildXL’s incremental scheduling notes](https://github.com/microsoft/BuildXL/blob/620c843ccee9439af3223de8b28f9899ec7b8de7/Documentation/Wiki/Advanced-Features/Incremental-Scheduling.md) describe an awkward case: the action was up to date, but its outputs weren’t materialized where the user now needs them.

**Try on paper:** draw the dependencies for an imported texture, its compression profile and the bundle containing it. Which edge is missing if changing only the profile leaves yesterday’s texture in the game?

## In the guide

- [Incremental builds](../game/incremental.md)
- [Build targets and dependency graphs](../concepts/build-graph.md)
- [Game content builds and cooks](../game/content-builds.md)
- [How much work is one build?](../game/fan-out.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
