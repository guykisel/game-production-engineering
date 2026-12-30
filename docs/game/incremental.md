---
tags: [Explainer, Builds, Content]
defines: [incremental build, incremental builds, incremental compilation]
---

# Incremental builds

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/incremental.md)</span>

**Incremental builds** reuse previous work and update outputs affected by a change. A dialogue edit may require new subtitles, a localization table and a package index while leaving textures unchanged.

For reuse of a result from a different build, see [build caches](../concepts/cache.md). For concurrent work, see [parallel builds](parallel-builds.md).

[How builds discover dependencies and invalidate outputs](../terms/invalidation.md)

## Related mechanisms

| Related term | What changes |
| --- | --- |
| Incremental compilation | Recompile affected units of code. A unit can be larger than the edited file. |
| [Cache hit](../terms/clean.md) | A lookup finds a previous result. [Retrieving it](../slow-hit.md) still takes time. |
| [Parallel build](parallel-builds.md) | Independent actions can run at the same time, even on a clean build. |

A fresh [workspace](../terms/worker.md) can reuse a shared cache. A warm incremental build can skip work without contacting one. A [clean build](../terms/clean.md#what-did-you-reset "Ask which outputs were removed and which cache entries the build could still use.") may clear local outputs without clearing the shared cache.

## Incremental compilation by engine

- **Godot engine source.** Godot uses [SCons](https://docs.godotengine.org/en/stable/engine_details/development/compiling/introduction_to_the_buildsystem.html). The [SCons dependency guide](https://scons.org/doc/production/HTML/scons-user/ch06.html) explains how it determines which targets need rebuilding. Godot’s single compilation unit option groups source files. This concerns compiling the engine, not importing project assets.
- **Unity scripts.** [Assembly definitions](https://docs.unity3d.com/6000.0/Documentation/Manual/assembly-definitions-intro.html) separate C# scripts into assemblies. Editing one script can make Unity recompile other scripts in the same assembly and in assemblies that depend on it. See [script compilation](code-builds.md#script-compilation). The [incremental player build pipeline](https://docs.unity3d.com/2022.3/Documentation/Manual/incremental-build-pipeline.html) handles other work, including assets. A changed build callback can require a [clean build](../terms/clean.md).
- **Unreal Engine C++.** The [Unreal Build Tool settings](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-configuration-for-unreal-engine) describe `bUseUBTMakefiles` for reusing target information and `bUseAdaptiveUnityBuild` for excluding files under active development from groups compiled together. Here “unity” means combining source files. [Iterative cooking](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine) is a separate option for content.

[C++ profiling examples](profiling-builds.md#profiling-the-compiler) · [CppCast: C++ Build Insights](https://cppcast.com/cpp-build-insights/) (podcast listing, MSVC build performance)

## Checking for stale output

Compare the result with a fresh build of the same revision. Include a deleted file, a settings-only change and a tool update. A build that scans only the remaining files may leave behind an old subtitle. If both paths reuse the same suspect cache entry, matching results provide little evidence about that entry.

[Unreal Fest sessions on cooking and build times](../sources/unreal-fest.md#where-does-the-build-time-go)

[Game code builds](code-builds.md) · [Content builds](content-builds.md)

[MSBuild’s incremental build documentation](https://learn.microsoft.com/en-us/visualstudio/msbuild/incremental-builds?view=visualstudio) explains timestamp checks and the limits of tracking the current input list. [Build graphs](../concepts/build-graph.md) · [CI workspaces](ci-workspaces.md) · [Cache correctness](../cache.md)

**Source trail:** [Build dependencies and engine documentation](../sources/builds.md)

<!-- AUTHOR NOTES: Correctness of incremental deletion and selective reuse depends on the build system. Don’t imply every build system uses timestamps. -->
