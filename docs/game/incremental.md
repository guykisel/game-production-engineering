---
tags: [Explainer, Builds, Content]
defines: [incremental build, incremental builds]
---

# Incremental builds

> [!WARNING]
> **Generated draft · needs rewrite**

You changed one line of dialogue. Why rebuild every texture?

An **incremental build** uses previous state to decide which work still needs doing. The hard part is knowing everything that change affects. You might need to regenerate subtitles, a localization table and a package index while leaving the textures alone.

## Three different shortcuts

| Question | Mechanism |
| --- | --- |
| Is the existing output still current? | Skip the action using dependency and freshness information |
| Has someone already made the result I need? | Retrieve a matching [cached result](../terms/caches.md) |
| Can I do the remaining work at the same time? | Run [independent actions in parallel](parallel-builds.md) |

A fresh workspace can hit a shared cache. A warm incremental build can skip work without contacting one. Say which state you kept when you call a [build “clean”](../terms/clean.md).

## The edit that breaks the shortcut

Delete the last line in a dialogue file. Does the old subtitle disappear from the package? Now remove the entire file. If the build only walks the inputs that still exist, it may never notice what needs removing.

Compare the upgraded output with a fresh build of the same revision. Include a settings-only change and a tool upgrade. If the clean path reuses the same suspect cache entry, it isn’t an independent check.

[MSBuild’s incremental build documentation](https://learn.microsoft.com/en-us/visualstudio/msbuild/incremental-builds?view=visualstudio) explains timestamp checks and the limits of tracking the current input list. [Build graphs](../concepts/build-graph.md) · [CI workspaces](ci-workspaces.md) · [Cache correctness](../cache.md)

**Source trail:** [What has to run again?](../sources/builds.md)

<!-- AUTHOR NOTES: Correctness of incremental deletion and selective reuse depends on the build system. Don’t imply every build system uses timestamps. -->
