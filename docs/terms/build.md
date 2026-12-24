---
tags: [Reference, Builds, Delivery]
---

# Build, build run and artifact

> [!WARNING]
> **Generated draft · needs rewrite**

“Build” can mean **the work** or **what came out of it**. Even the work can have different boundaries.

- In [Unreal’s packaging guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project), **Build** compiles code. Cooking, staging and packaging are separate operations.
- In [Steamworks](https://partner.steamgames.com/doc/store/application/builds), a **build** represents the uploaded contents of one or more depots at a point in time.

Both uses make sense. A successful Unreal Build step doesn’t tell you whether there’s a Steam build available to install.

## Usage in this guide

| When the distinction matters | Use |
| --- | --- |
| One execution of the process, including a failed attempt | Build run |
| Compiling and linking code for a target | [Code build](../game/code-builds.md) |
| Preparing assets for a target | [Content build or cook](../game/content-builds.md) |
| A saved output, such as a binary, symbol file or archive | Artifact |
| The files assembled for distribution | [Package](../game/packaging.md) |
| The version actually present on a device | Installed version |

One run might produce several artifacts. A retry might produce a different package from the same source revision. For a [playtest](../game/playtests.md), “package 42 installed on all six devices” answers a question that “build passed” leaves open.
