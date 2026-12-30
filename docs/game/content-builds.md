---
tags: [Explainer, Content]
defines: [cook, content build, cooking]
---

# Game content builds and cooks

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/content-builds.md)</span>

A [content build](../terms/build.md#what-did-build-mean "Here the inputs are assets. A successful compile doesn’t tell you which textures were included.") turns authored [assets](../terms/assets.md#which-copy-of-the-sign "The image exported to the project may already differ from the artist’s layered original.") into data the game can load. Unreal calls the platform conversion step *cooking*. Other engines draw the boundary between import, conversion and packaging differently.

Two decisions affect how a menu texture appears on a device:

- **Selection:** Is the texture reachable from the content selected for this build? Do any rules exclude it or substitute another asset?
- **Conversion:** Which dimensions, compression format and [mip levels](../terms/rendering.md) does this target need?

A missing texture and a blurry texture can start with the same source image. For the first, inspect the list of included assets. For the second, compare the converted texture with the target settings before asking for new art.

## Texture settings by engine

- **Godot:** Select the source image and inspect the compression mode in the [Import dock](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_images.html). Lossless and VRAM Compressed are different import choices.
- **Unity:** Compare the target device’s supported formats with [Unity’s texture format guide](https://docs.unity3d.com/6000.0/Documentation/Manual/texture-choose-format-by-platform.html). A format supported by the editor machine may be unavailable on the device.
- **Unreal Engine:** Check the target platform used for [cooking](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine). An iterative cook can reuse earlier output.

## Foundations

[Content selection](selection.md) · [Code and data](../terms/updates.md)

[Build targets and dependency graphs](../concepts/build-graph.md) · [Build caches](../concepts/cache.md)

## Further reading

- [Packaging stages](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project)
- [Unity import settings](https://docs.unity3d.com/Manual/AssetMetadata.html)

## Worked examples

[Platform-specific asset validation](../rule.md) · [Checks before a build](../preflight.md)

**Source trail:** [Incremental build decisions and dependencies](../sources/builds.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
