---
tags: [Explainer, Workspaces, Supply chain]
---

# Distributing the development toolchain

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/toolchains.md)</span>

Rebuilding an older branch may require an older [editor](../terms/engine.md). Opening the project in a newer editor can change project files.

One option is to keep permitted binaries, scripts, plugins and tools in version control alongside the inputs that select them. Another is to version a manifest and fetch the matching files from an [artifact](../terms/build.md) store. Either can give the developer a single sync-and-launch workflow.

[Epic’s UnrealGameSync guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-game-sync-reference-guide-for-unreal-engine) describes distributing the launcher’s updates and precompiled editor archives via Perforce. The editor archives can live outside the normal development stream. [Turnkey](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-turnkey-for-your-organization-in-unreal-engine) can obtain SDKs from a configured source, subject to the platform owner’s terms.

Try the old branch on a fresh, authorized machine. Record which steps needed a previously installed tool, a still-available download, an entitlement or a compatible host. An engineer’s warm [workspace](../terms/worker.md) can hide every one of those requirements.

[Network requirements for offline builds and releases](offline-builds.md) · [Releasing a tool to multiple games](tool-releases.md) · [Vendoring and pinning](../terms/toolchains.md) · [Reproducibility](../concepts/reproducibility.md) · [P4 topology](perforce.md)

<!-- AUTHOR NOTES: Contrast two projects with the same pinned versions and different distribution mechanisms. Never assume redistribution rights. -->
