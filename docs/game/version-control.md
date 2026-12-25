---
tags: [Explainer, Content, Workspaces]
---

# Game version control

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/version-control.md)</span>

A game change can span scripts, a [scene](../terms/engine.md), [imported art](../terms/assets.md) and settings that tell the engine how those files fit together. The version you want to recover is the *relationship* between those files.

For example, Unity stores an asset’s identifier in its `.meta` file. Move an image outside the editor and leave its metadata behind, and Unity can treat the image as a new asset. The image still looks right. The scene may have lost its reference.

In P4, if a new asset is missing from the pending change, check whether the team’s [P4IGNORE rules](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/P4IGNORE.html) excluded it during add or reconcile. Ignore rules for adding files and [workspace mappings for syncing them](../terms/p4-paths.md) serve different purposes.

Locking solves a different problem. If two edits to a scene can’t be merged, [exclusive checkout](../terms/p4-types.md) can prevent a collision. It won’t tell you whether somebody forgot a file.

A useful test for a submission: can a second [workspace](../terms/worker.md) open the changed scene from the submitted revision alone, with the documented tools installed?

[Reviewing tests stored in Blueprints](test-packaging.md)

## Foundations

[Git and P4 at the workstation](git-perforce.md) · [CI checkouts](ci-workspaces.md)

[Access and working sets](partners.md) · [Perforce topology](perforce.md)

[Version control](../concepts/version-control.md) · [Build targets and dependency graphs](../concepts/build-graph.md)

## Further reading

- [Unreal Editor checkout](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-source-control-in-the-unreal-editor)
- [Unity asset metadata](https://docs.unity3d.com/Manual/AssetMetadata.html)

## Worked examples

[Time to the first verified change](../onboarding.md) · [Batch size and failure diagnosis](../batch.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
