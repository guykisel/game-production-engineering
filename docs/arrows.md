---
tags: [Explainer, Systems, Collaboration]
---

# Handoffs between production systems

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/arrows.md)</span>

A production workflow can span several tools and teams. A delay in one tool can result from a decision made by another.

For example, an editor sends every lighting preview to the scheduler as a full package job. The scheduler requests a clean worker. Most of the delay comes from fetching a fresh copy of the project. Compilation takes five minutes.

Connecting the editor to an existing [incremental build](game/incremental.md) can reduce the wait for a preview. The release process still needs to verify the packaged lighting data.

Similar boundaries apply to [vendored dependencies](game/package-management.md) and [tests without rendering](game/headless.md). Omitting a step from one workflow can move its cost or its checks elsewhere.

[How the team coordinates a change](coordination.md) · [Tracing distributed dependencies](game/distributed-dependencies.md) · [Conway’s law](concepts/conways-law.md) · [Roles](terms/roles.md) · [Enabling systems](concepts/enabling-systems.md) · [Users of the production pipeline](game/customers.md) · [Tanya Reilly on organizational glue](https://www.noidea.dog/glue)

**Source trail:** [Testing and adoption of development tools](sources/tools.md)

<!-- AUTHOR NOTES: Keep this an argument for following an outcome across teams, not an argument that everyone should be a generalist. -->
