---
tags: [Explainer, Content, Delivery]
---

# Selecting content for an artifact

> **AI-generated draft** · Human edits and rewrites welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/selection.md)

The same workspace might contain a live level, the next patch, a preview for a partner and an experimental character. A source revision identifies the inputs. It doesn’t specify which of them belong in a particular package.

For a hypothetical public patch:

| Content | Decision |
| --- | --- |
| Texture shared by the live and experimental levels | Required by the live level |
| Future event audio approved for preloading | Deliver now, enable later |
| Unannounced character with no distribution approval | Leave out of the player download |
| Tool used only to generate an atlas | Keep on the build side |

Disabling an encounter doesn’t remove its assets from a package. Check the final manifest against the intended audience, including indirect dependencies and substitutions. Compare an upgraded installation with a clean one: a file omitted from the new package may still be present from an earlier install.

[Epic: cooking and chunks](https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine) · [Provenance](../concepts/provenance.md) · [Target rules](../rule.md) · [Patch size](../patch-size.md)

**Source trail:** [Rebuilding and updating earlier releases](../sources/release.md)

<!-- AUTHOR NOTES: Use invented content only. Selection, confidentiality and permission to distribute are different from technical reachability. -->
