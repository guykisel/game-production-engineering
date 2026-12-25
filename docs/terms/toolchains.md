---
tags: [Reference, Workspaces, Builds]
defines: [vendoring, pinning, provisioning, bootstrapping, self-contained workspace]
---

# Vendoring, pinning and provisioning

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/toolchains.md)</span>

A project can specify the exact [compiler](compilation.md) it needs without storing a copy, or store three compilers without telling you which one to use.

| Term | What it settles |
| --- | --- |
| Pinning | Which version or immutable revision is required? |
| Vendoring | Which dependencies do we keep as part of our managed project inputs? |
| Resolution | Which set of versions satisfies the declared requirements? |
| Provisioning | How do those versions reach a usable environment? |
| Bootstrapping | What needs to work first to set up everything else? |

We use **self-contained [workspace](worker.md)** relative to a task. Running a prebuilt editor and compiling a console target require different inputs. State what must already be on the host.

[Package management](../game/package-management.md) · [What vendoring doesn’t cover](../game/offline-builds.md) · [Re-vendoring a tool](../game/tool-releases.md) · [Hermeticity and reproducibility](../concepts/reproducibility.md) · [Toolchain distribution](../game/toolchains.md) · [Epic: Turnkey file sources](https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-turnkey-for-your-organization-in-unreal-engine)

**Source trail:** [Lock files and reproducible builds](../sources/dependencies.md)

<!-- AUTHOR NOTES: Test the difference with an unavailable dependency on a historical branch. -->
