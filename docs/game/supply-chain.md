---
tags: [Explainer, Supply chain, Collaboration]
---

# Third-party plugins, assets and services

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/supply-chain.md)</span>

A supplier can finish its contract years before the last game update that includes its work. Track what’s still shipping, not just who’s still on the project.

| Dependency | What to find out before an upgrade |
| --- | --- |
| Binary plugin | Which engine, host and target combinations have compatible binaries? |
| Audio middleware | Does the authoring tool still produce banks the older runtime can load? |
| Purchased asset | Which variants include it, and what uses does the agreement cover? |
| Hosted service | Which clients depend on the existing interface, and until when? |

[Epic’s plugin documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine/plugins-in-unreal-engine) illustrates why checking just a library version can be insufficient: a plugin can contain code and data.

For a proposed engine upgrade, draw two paths. Which components have to change? Who can supply, verify and approve each change? The longest wait may sit outside the studio even when the code change is small.

[Managing vendored packages](package-management.md) · [Dependencies behind a service](offline-builds.md) · [Provenance](../concepts/provenance.md) · [Critical path](../concepts/critical-path.md) · [Time zones](../handoff.md)

<!-- AUTHOR NOTES: A compatibility check and a rights decision require different evidence. Do not infer license conditions from availability. -->
