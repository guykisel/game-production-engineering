---
tags: [Explainer, Workspaces]
defines: [derived data]
---

# Game workspaces and derived data

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/workspaces.md)</span>

Two [workspaces](../terms/worker.md) at the same [revision](../terms/revisions.md) can take very different amounts of time to open a level. One may already have platform-specific [shader data](../terms/rendering.md). The other may have to fetch or generate it.

It helps to separate three kinds of files:

- **Authored inputs:** the material, its textures and import settings.
- **Derived data:** intermediate results the tools can recreate from known inputs.
- **Local edits:** changes that exist only in this workspace.

A directory name like `Cache` isn’t proof that every file inside is disposable. To test whether the project is complete, try a fresh workspace alongside the working one. Keep the original intact.

[Shared cache operation and diagnosis](cache-operations.md)

## Foundations

[CI workspaces](ci-workspaces.md) · [P4 client types](p4-clients.md)

[Distributing the toolchain](toolchains.md) · [Vendoring and pinning](../terms/toolchains.md)

[Version control](../concepts/version-control.md) · [Build caches](../concepts/cache.md)

## Further reading

- [Unreal Derived Data Cache](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-derived-data-cache-in-unreal-engine)
- [Unity asset metadata](https://docs.unity3d.com/Manual/AssetMetadata.html)

## Worked examples

[Worker readiness and setup time](../workspace.md) · [Time to the first verified change](../onboarding.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
