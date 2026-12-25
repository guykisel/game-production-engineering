---
tags: [Viewpoint, Systems, Collaboration]
---

# The Arrows Between the Boxes

> [!WARNING]
> **Generated draft · needs rewrite**

An artist asks why builds are slow. The compiler takes five minutes. Most of the wait is a clean sync. The scheduler requests a clean worker because the editor submits every preview as a full package job.

In this example, the incremental path already exists. Nobody connected it to the button the artist uses.

The compiler team could halve compile time. Someone else could add an incremental preview option, provided it gives the artist the evidence they need. It wouldn’t replace a clean release build.

For each handoff, ask what the next person or tool receives, what information gets lost and who can tell whether the result was useful. You don’t have to own every system to follow the work through it.

An incremental preview is a shortcut. That’s the point. The artist can check the lighting without waiting for a release package. Someone still has to check that the lighting data makes it into the release.

The same question comes up when a team [vendors a dependency](game/package-management.md) or [skips rendering in a test](game/headless.md): **What did we stop doing here, and where, if anywhere, does it still need to happen?**

[Tracing distributed dependencies](game/distributed-dependencies.md) · [Conway’s law](concepts/conways-law.md) · [Roles](terms/roles.md) · [Enabling systems](concepts/enabling-systems.md) · [Who uses the pipeline?](game/customers.md) · [Tanya Reilly on organizational glue](https://www.noidea.dog/glue)

**Source trail:** [Who tests the tools, and who uses them?](sources/tools.md)

<!-- AUTHOR NOTES: Keep this an argument for following an outcome across teams, not an argument that everyone should be a generalist. -->
