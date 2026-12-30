---
tags: [Reference, Builds, Measurement]
defines: [target]
---

# Target

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/target.md)</span>

“The target is missing” could mean the build system can’t find a named task or the lab has no suitable device. Look at the verb and the tool reporting the problem.

| What you’re doing | What target means here |
| --- | --- |
| Building a target | A named item in a [build graph](../concepts/build-graph.md), such as a game client. A [CMake custom target](https://cmake.org/cmake/help/latest/command/add_custom_target.html) can run commands without a required output file. |
| Building for a target | The [platform](platforms.md#building-an-android-game-on-windows) the output must support. The host running the compiler can differ. |
| Running on target | Exercising the result on the intended [hardware](device.md) rather than only in an editor. |
| Meeting a target | Reaching a stated goal, such as a [frame budget](game-loop.md#time-for-one-frame) under specified conditions. |

In [Unreal](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-configurations-reference-for-unreal-engine), Game and Editor are target types. Development and Shipping are configurations. “Shipping passed” still leaves the program, platform and test unspecified.
