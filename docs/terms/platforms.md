---
tags: [Reference, Builds, Workspaces]
defines: [build system, toolchain, SDK, software development kit, platform, target platform, host platform, cross-compilation, build configuration]
---

# Build systems, toolchains and target platforms

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/platforms.md)</span>

A **platform** is the hardware and software environment a program is made to run on. A **build system** works out which steps to run to produce the requested [target](../concepts/build-graph.md). A **toolchain** is the set of tools that perform the work, such as a [compiler](compilation.md), [linker](libraries.md) and packaging tools.

## SDK and toolchain

A **software development kit (SDK)** supplies tools, libraries, interfaces or other development material for a particular platform or service. An SDK can include a toolchain. Installing an SDK doesn’t guarantee the build used it. If two versions are installed, check which tools the build selected before replacing either one.

## Building an Android game on Windows

| Choice | Example | What it determines |
| --- | --- | --- |
| Host platform | Windows on an x86-64 processor | Which tools the build machine can run. |
| Target platform | Android on a 64-bit Arm device | Which system the output must run on. |
| Build target | Game client | Which program or other output to produce. |
| Build configuration | Development | Which options to use, such as optimization or diagnostic features. |

**Cross-compilation** means running a compiler on one platform to produce code for another. In this example the compiler must run on Windows, but the native library it produces must work on the Android device. Android’s Native Development Kit (NDK) supplies tools for building native code.

## Which target?

“Which target failed?” The build engineer might answer “the dedicated server.” The tester might answer “60 frames per second on the minimum supported phone.” One names a program the team tried to build. The other names a [performance goal](game-loop.md#time-for-one-frame) for a program that already runs.

Even a successful [build target](../concepts/build-graph.md) needn’t leave a file to install. For example, [CMake’s custom target](https://cmake.org/cmake/help/latest/command/add_custom_target.html) can run a command with no required output file. A team could use one to check a list of textures.

## Configuration names depend on the build system

Unreal separates the target type, such as Editor or Game, from the configuration, such as Development or Shipping. Shipping normally removes some profiling tools. If the editor works but a player build doesn’t, first check which of these choices changed. A configuration named Shipping doesn’t mean the build has [release approval](../game/releases.md).

[Distributing tools](../game/toolchains.md) · [Choosing versions](toolchains.md) · [Game code builds](../game/code-builds.md)

## References

- [CMake: Buildsystem and targets](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html)
- [CMake: Toolchains and cross-compiling](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html)
- [Android SDK command-line tools](https://developer.android.com/tools)
- [Android NDK concepts](https://developer.android.com/ndk/guides/concepts)
- [Unreal Engine: Build configurations reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-configurations-reference-for-unreal-engine)
