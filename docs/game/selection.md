---
tags: [Explainer, Content, Delivery]
---

# Selecting content for an artifact

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/selection.md)</span>

The same workspace might contain a live level, the next patch, a preview for a partner and an experimental character. A [source revision](../terms/revisions.md#which-version "Two packages can select different assets from the same revision.") identifies the inputs. It doesn’t specify which of them belong in a particular package.

For a hypothetical public patch:

| Content | Decision |
| --- | --- |
| Texture shared by the live and experimental levels | Required by the live level |
| Future event audio approved for preloading | Deliver now, enable later |
| Unannounced character with no distribution approval | Leave out of the player download |
| Tool used only to generate an atlas | Keep on the build side |

Disabling an encounter doesn’t remove its assets from a package. Check the final [manifest](../terms/serialization.md) against the intended audience, including [indirect dependencies](../concepts/build-graph.md#needed-when "A level can pull in a texture through a material even if nobody listed the texture separately.") and substitutions. Compare an upgraded installation with a clean one: a file omitted from the new package may still be present from an earlier install.

Selection rules depend on the engine. A [Godot export preset](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) can include selected scenes and their dependencies. A [Unity build profile](https://docs.unity3d.com/6000.0/Documentation/Manual/build-profiles.html) can specify its own scene list. Neither list alone inventories the files a player actually receives.

[Epic: cooking and chunks](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine) · [Provenance](../concepts/provenance.md) · [Target rules](../rule.md) · [Patch size](../patch-size.md)

**Source trail:** [Rebuilding and updating earlier releases](../sources/release.md)

<!-- AUTHOR NOTES: Use invented content only. Selection, confidentiality and permission to distribute are different from technical reachability. -->
