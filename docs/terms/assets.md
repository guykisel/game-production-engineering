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

## Which copy of the sign?

A painter fixes a warning sign. The scene still shows the old lettering. Ask each person to show the asset they checked:

1. **Artist:** the layered painting or the exported image? Open the export independently. Saving the painting might not have updated it.
2. **Editor:** which image did the [importer](https://docs.unity3d.com/6000.0/Documentation/Manual/AssetDatabase.html) process? Compare the imported result and settings with the export.
3. **Build team:** which [target variant](../game/content-builds.md) went into the package? A lower resolution can make small lettering illegible even when it’s current.
4. **Tester:** which texture did the [material](rendering.md#one-painted-sign) use on that particular sign? A package can contain both versions.

If the export itself is old, rebuilding the game from that export won’t recover the edit. If only one device shows the old sign, preserve [what it loaded](../game/stale-content.md) before replacing anything.

## References

- [Unity 6: Asset metadata](https://docs.unity3d.com/6000.0/Documentation/Manual/AssetMetadata.html)
- [Godot: Import process](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/import_process.html)
- [Godot: Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)
