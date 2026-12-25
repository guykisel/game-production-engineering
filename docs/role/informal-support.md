---
tags: [Worked example, Collaboration, Operations, Measurement]
defines: [informal support, shadow IT, informal support network]
---

# Informal support networks and shadow IT

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/informal-support.md)</span>

A central build engineer might be the fourth person to help with a problem. By the time the request arrives, three people have already investigated it. If any of them solves it, the central team may never learn that the problem exists.

## One preview, four people helping

Suppose an animator can see a new turn animation in the editor but the device still plays the old one. Here’s one possible route through a studio. Each person can answer a different question.

| Person asked | What they establish | Time they spend helping |
| --- | --- | ---: |
| Another animator | The new turn plays in the shared scene, not just in the author’s private copy. | 10 min |
| The project’s tools engineer | The exporter wrote the new animation to the expected file. | 20 min |
| The project’s build engineer | The local packaging job included that file. The device received a different package. | 25 min |
| A central engineer | The shared delivery service resolved the preview label to an older package. | 5 min |

The central team saw one request that took five minutes to answer. **The helpers spent an hour between them.** That excludes the animator’s own effort. The table doesn’t tell us how long the animator waited or when the delivery service was fixed.

The central answer took five minutes partly because someone had already narrowed the question to two package IDs. Sending the original report straight to the central team might not have saved 55 minutes. A better first step might be to show the requested and installed IDs together on the device.

An [AI assistant can become the first stop](../ai-workflow.md#when-support-requests-disappear) in this network. A useful answer can save everyone time while leaving the tool owner unaware of a recurring problem.

## What a central queue misses

Imagine five projects encounter the same stale label. Four local engineers know to install by explicit package ID. The fifth asks for help. The central team sees a single report. Each project sees a local inconvenience. Nobody comparing only their own tickets can tell that five projects are compensating for the same behavior.

That changes the investment decision. A fix that saves one person an occasional lookup may look different if several projects maintain their own installers. First confirm they share the same fault. A [stale preview](../game/stale-content.md) can also come from a local override or an old export.

## When a workaround becomes infrastructure

**Informal support** is help outside the recorded support process. **Shadow IT** usually refers to technology used outside the responsible IT group’s knowledge, approval or oversight. Asking a teammate for help doesn’t make the conversation shadow IT. A project can also own a perfectly legitimate local tool without the central build team maintaining it.

Suppose someone writes a script that installs by package ID. Colleagues copy it. A year later it’s part of every animation review, but only one person knows which version handles the new device layout.

Ask who depends on it, where the maintained copy lives, what access it needs and what happens when it breaks. A project-specific tool might need a second maintainer and a test. Several copies compensating for a shared defect might justify changing the delivery service. Before removing the script, verify that its replacement covers the tasks people actually use it for.

## Share the finding without forwarding every request

Ask local helpers for a recent problem they solved without escalation. A useful summary might be:

> Three animation reviews this week needed a manual install. The package IDs disagreed each time. Installing the requested ID restored the preview. Does the shared label resolver have a record of those requests?

Keep the person asking for help informed about who owns the next check. Pass on the evidence and what’s already been ruled out. Send the eventual explanation back to the local helpers so they can retire obsolete advice. For a suspected widespread outage, [notify the service owner directly](../practice/incident.md) rather than requiring every intermediate handoff.

When estimating demand, count distinct affected tasks separately from help contacts. One task can involve four helpers. One shared incident can affect hundreds of tasks. Sample [work that never reached support](../practice/before-support.md) and ask helpers what other work the interruptions displaced. Don’t turn private conversations into an activity log.

[How local fixes can increase support demand](../concepts/capability-trap.md) · [Team Topologies](../concepts/team-topologies.md) · [Support capacity](operations.md) · [Hidden costs](../hidden-work.md) · [Research on peer help and local tools](../sources/tools.md#peer-help-and-local-tools)
