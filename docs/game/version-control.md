---
tags: [Explainer, Content, Workspaces]
---

# Game version control

> [!WARNING]
> **Generated draft · needs rewrite**

A game change can span scripts, a scene, imported art and settings that tell the engine how those files fit together. The version you want to recover is the *relationship* between those files.

For example, Unity stores an asset’s identifier in its `.meta` file. Move an image outside the editor and leave its metadata behind, and Unity can treat the image as a new asset. The image still looks right. The scene may have lost its reference.

Locking solves a different problem. If two edits to a scene can’t be merged, exclusive checkout can prevent a collision. It won’t tell you whether somebody forgot a file.

A useful test for a submission: can a second workspace open the changed scene from the submitted revision alone, with the documented tools installed?

[Reviewing tests stored in Blueprints](test-packaging.md)

## Foundations

[Git and P4 at the workstation](git-perforce.md) · [CI checkouts](ci-workspaces.md)

[Access and working sets](partners.md) · [Perforce topology](perforce.md)

[Version control](../concepts/version-control.md) · [Build targets and dependency graphs](../concepts/build-graph.md)

## Further reading

- [Unreal Editor checkout](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-source-control-in-the-unreal-editor)
- [Unity asset metadata](https://docs.unity3d.com/Manual/AssetMetadata.html)

## Worked examples

[When can someone new make their first verified change?](../onboarding.md) · [When does batching make failures harder to own?](../batch.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
