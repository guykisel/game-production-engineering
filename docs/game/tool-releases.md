---
tags: [Explainer, Workspaces, Delivery, Operations]
---

# Tool releases and installed versions

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/tool-releases.md)</span>

Publishing an update, distributing it and confirming which version ran are separate events.

For example, a tools team fixes a crash in an animation [exporter](../terms/tool.md "Check the executable the editor selected, not just the version available for download."). Version 2.4 passes its tests. To release it, someone copies the new files into each game team’s Perforce depot and submits a changelist. That’s **re-[vendoring](../terms/toolchains.md)** the tool.

On Friday, someone reports the same crash. Did the fix work?

| Project | What’s in Perforce | What actually ran |
| --- | --- | --- |
| Orchard | 2.4 in the main stream | 2.3 from a local editor preference |
| Harbor | 2.4 in the main stream | 2.4 with the project’s old configuration |
| Summit | 2.3 on a stabilization branch | 2.3, deliberately pinned until after release |

All three projects synced successfully. Only one ran the new exporter. Even there, the tools team needs to know whether it tested that configuration.

## What if the tool ships as source?

The tools team publishes a revision. The game team merges it with its customizations, builds a project-specific version and decides when to roll it out. Two projects can adopt the same upstream revision and run different code. [A clean merge can even apply a conversion twice](../tool-merge.md).

## What should be consistent?

The exporter might ship in Perforce, a command-line tool through a package manager and a launcher through its own updater. [UnrealGameSync](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-game-sync-reference-guide-for-unreal-engine) even combines an installer with updates from Perforce.

Whatever the delivery mechanism, can the person investigating a problem find:

- The running version, where it came from and which configuration took precedence?
- The project and editor versions it was tested with?
- Who can update it, and how to get back to a compatible version if the update fails?

A versioned copy alongside a game can be exactly what a release branch needs. If copying it to ten projects is the painful part, automate preparing the per-project changes without taking away each team’s choice of when to adopt them.

[Defaults and overrides](../principles/defaults.md) · [Vendoring and pinning](../terms/toolchains.md) · [Toolchain distribution](toolchains.md) · [The build system’s lifecycle](build-system-sdlc.md) · [Rollback](../rollback.md)

**Source trail:** [Testing and adoption of development tools](../sources/tools.md)

<!-- AUTHOR NOTES: Fictional projects. Distinguish publication, project adoption, workspace update and actual invocation. A configuration diagnostic should identify sources without disclosing secrets. -->
