---
tags: [Worked example, Collaboration, Delivery, Verification]
---

# Scale errors after an exporter update

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/tool-merge.md)</span>

A clean source merge does not establish that two tools agree on units. A difference between meters and centimeters can change an animation’s scale by a factor of 100.

A tools team ships an animation exporter **as source**. Each game team merges updates with its own customizations, builds the result and distributes it to artists.

One project needs distances in meters. Its local writer divides the exporter’s centimeter values by 100. A two-meter movement comes out correctly.

The next upstream release standardizes distances in meters earlier in the export. The local writer lives in a different file. The merge completes without a conflict. The tool compiles.

| Version | Value reaching the writer | Distance written |
| --- | ---: | ---: |
| Old exporter with project conversion | 200 cm | 2 m |
| New exporter without project conversion | 2 m | 2 m |
| New exporter with old project conversion | 2 m | 0.02 m |

Neither team’s tests of its own version necessarily exercise the combination. A two-meter reference animation exported by the **merged tool** and loaded into the target game would expose it.

## Which revision do we support?

Record the upstream revision, the project revision containing the merge and the executable actually used. When a bug arrives, try the same input with the upstream and project variants. That’s a faster starting point than asking whether the project is “on 2.4.”

Source delivery lets a team change the tool without waiting for the supplier. The recurring cost is checking those changes against future releases. If the same customization keeps breaking, consider agreeing on a supported extension point with explicit units.

[Git merge](https://git-scm.com/docs/git-merge) · [P4 integrate](https://help.perforce.com/helix-core/server-apps/cmdref/current/Content/CmdRef/p4_integrate.html) · [Tool releases and installed versions](game/tool-releases.md) · [Integrating changes](game/integration.md)

**Source trail:** [Testing and adoption of development tools](sources/tools.md)

<!-- AUTHOR NOTES: Invented data contract. No particular engine’s units implied. A textual merge does not establish behavioral compatibility. -->
