---
tags: [Reference, Content, Workspaces]
defines: [asset, assets, source asset, asset import, importer, metadata, asset reference, asset identifier]
---

# Assets, import settings and references

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/assets.md)</span>

An **asset** is a piece of content a project uses, such as a sound, image, animation or [scene](engine.md). A **source asset** is the input to a particular workflow. The artist’s layered painting might produce a PNG file that becomes the game project’s source image.

An **importer** reads that source and makes data the engine can use. **Metadata** describes the asset or how to handle it. For example, the same image might be imported as a color image or as data describing surface directions. Changing the settings can change the result without changing a pixel in the source.

## Identity and contents

A sign in a scene can store an **asset reference** instead of a copy of its image. The reference tells the engine which asset to find. An **asset identifier** can remain the same across many edits. It answers “which image?” rather than “which version of the image?”

- **Unity:** a `.meta` file holds the asset’s identifier and import settings. If you restore only the image and Unity assigns a new identifier, the original reference may still be broken.
- **Godot:** a neighboring `.import` file records import settings. Godot keeps generated resources under `res://.godot/imported/`. The settings and the generated results have different roles in [version control](../game/version-control.md).

A valid reference in the editor doesn’t guarantee that the [packaging rules](../game/selection.md) include the asset. If the image is present but blurry, check how the [texture](rendering.md) was converted and displayed.

[Authored inputs and derived data](../game/workspaces.md) · [Content builds and cooks](../game/content-builds.md)

## References

- [Unity 6: Asset metadata](https://docs.unity3d.com/6000.0/Documentation/Manual/AssetMetadata.html)
- [Godot: Import process](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html)
- [Godot: Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)
