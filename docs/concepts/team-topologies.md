---
tags: [Reference, Collaboration, Systems]
defines: [Team Topologies, Team API, team cognitive load]
---

# Team Topologies

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/team-topologies.md)</span>

**Team Topologies** is Matthew Skelton and Manuel Pais’s framework for organizing teams around the flow of work. It distinguishes what a team is responsible for from how it interacts with another team. A useful starting point is a routine task that unexpectedly requires several people.

Suppose animators can request a device preview themselves. Every time, a project build engineer looks up the right package and sends back its ID. The shared service sees an automated install. The animators experience a wait for a person.

## Four team types

The [authors’ descriptions](https://teamtopologies.com/key-concepts) concern responsibilities. These game examples are illustrative, not suggested departments.

| Type | Example responsibility |
| --- | --- |
| Stream-aligned | A group takes movement changes from design through playable evaluation and follows up on how they work in the game. |
| Platform | A group provides build and device delivery as an internal product that several projects can use. A platform can involve multiple teams. |
| Enabling | Specialists help a project learn to diagnose stale previews until it can investigate without them. |
| Complicated subsystem | Specialists maintain an animation compression system that requires deep knowledge of numerical methods and runtime constraints. |

A central group needn’t provide a platform. An embedded engineer needn’t be doing enabling work. Look at what others depend on them for. Teaching someone how to identify a package once differs from selecting every package on their behalf.

## Three ways teams interact

The same preview workflow may need all three at different times:

- **Collaboration:** The project and delivery teams work together for a limited period to discover what “latest playable” means when several branches publish at once.
- **X-as-a-Service:** The project requests a package for a particular branch and target. The service returns the resolved ID and installs it without a meeting or a manual lookup.
- **Facilitating:** A specialist walks the project through comparing requested and installed IDs. On the next mismatch, someone on the project can perform the check.

If the lookup still needs a person, find out why. The project may need to make a creative choice between two candidates. Or the service may already know the answer and fail to display it. Only the second problem is solved by exposing the ID.

## Check who has to understand what

**Team cognitive load** concerns how much a team has to keep in mind to do its work. If every animator has to understand cache invalidation, branch naming and device storage just to select a preview, moving instructions into a wiki may leave most of that burden intact.

Follow a recent request through the [informal support network](../role/informal-support.md). Which decisions needed local knowledge? Which details did people repeatedly look up or translate? Does the next project have to learn the same internals?

A **Team API** describes how others can work with a team. For example:

> For a normal preview, select the branch and target in the editor. If the device loads another package, send both IDs and the attempt link to delivery support. For a scheduled review at risk, use the incident route. The project lead decides whether an older candidate is acceptable.

Test that description with a recent arrival. Can they get a preview and reach the right person when it fails? Compare the [time and help required](../practice/before-support.md) before and after a change. Fewer requests to the central team could mean the workflow improved or the project took on more support.

[Conway’s law](conways-law.md) · [Shared and local tools](../sharing.md) · [Sources and case study](../sources/tools.md#team-topologies-and-platforms)
