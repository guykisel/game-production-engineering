---
tags: [Explainer, Content]
defines: [cook, content build, cooking]
---

# Game content builds and cooks

> **AI-generated draft** · Human edits and rewrites welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/content-builds.md)

A content build turns authored assets into data the game can load. Unreal calls the platform conversion step *cooking*. Other engines draw the boundary between import, conversion and packaging differently.

Take a texture used by a menu. Two decisions affect what arrives on the device:

- **Selection:** Is the texture reachable from the content selected for this build? Do any rules exclude it or substitute another asset?
- **Conversion:** Which dimensions, compression format and mip levels does this target need?

A missing texture and a blurry texture can start with the same source image. For the first, inspect the list of included assets. For the second, compare the cooked output with the target settings before asking for new art.

## Foundations

[Content selection](selection.md) · [Code and data](../terms/updates.md)

[Build targets and dependency graphs](../concepts/build-graph.md) · [Build caches](../concepts/cache.md)

## Further reading

- [Unreal cooking options](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine)
- [Packaging stages](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project)
- [Unity import settings](https://docs.unity3d.com/Manual/AssetMetadata.html)

## Worked examples

[Platform-specific asset validation](../rule.md) · [Checks before a build](../preflight.md)

**Source trail:** [Incremental build decisions and dependencies](../sources/builds.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
