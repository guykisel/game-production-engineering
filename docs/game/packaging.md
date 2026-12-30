---
tags: [Explainer, Content, Delivery]
---

# Packaging and installing a game

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/packaging.md)</span>

A [packaged game](../terms/build.md#usage-in-this-guide "This is the output you can distribute. A device may still be running an older one.") brings together compatible [executables](../terms/compilation.md), [runtime libraries](../terms/libraries.md), configuration and content. Staging collects the files. Packaging arranges them for distribution. Installing puts a particular version on a device.

A successful package doesn’t guarantee a successful install. Suppose a new package is ready at 1:55. The test device still has yesterday’s install. At 2:00 somebody launches the game and sees a familiar title screen.

![Code and content follow separate paths into one package. The launched version depends on the installation.](../figures/package.svg)

Which version did they run? If [yesterday’s texture is still there](stale-content.md), check this before rebuilding. A package identifier recorded at launch answers a different question from the latest successful upload. If content updates separately, record the loaded content version too.

## Engine workflows

- **Godot:** The [export tutorial](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) describes presets and resource selection. The [command line tutorial](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html) distinguishes `--export-release` from `--export-pack`. The latter exports project data without a game executable.
- **Unity 6:** [Build profiles](https://docs.unity3d.com/6000.0/Documentation/Manual/build-profiles.html) can specify different scenes for the same platform. For a [command line build](https://docs.unity3d.com/6000.0/Documentation/Manual/build-command-line.html), record the profile or target passed to the editor. Without an explicit selection, a custom build script can start with the previous target’s settings.
- **Unreal Engine:** The [Project Launcher](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-project-launcher-in-unreal-engine) has separate packaging and deployment settings. A profile set to **Do Not Deploy** can finish packaging without updating a device. Epic’s [build operations tutorial](https://dev.epicgames.com/documentation/en-us/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine) shows how to inspect the generated `BuildCookRun` command.

## Foundations

[Release channels](releases.md) · [Player delivery](player-delivery.md)

[Build targets and dependency graphs](../concepts/build-graph.md) · [Continuous delivery and deployment](../concepts/cd.md)

## Further reading

- [Unreal build, cook, stage, package and deploy](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project)
- [Release engineering](https://sre.google/sre-book/release-engineering/)

## Worked examples

[From source change to playable build](../artifact.md) · [Release readiness and version compatibility](../release.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
