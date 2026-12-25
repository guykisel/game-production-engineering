# Game Production Engineering

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/index.md)</span>

A reference for people who build, operate, improve or rely on the systems used to make games.

**Game production engineering** covers the tools, infrastructure, processes and services used to develop, test, deliver and maintain games. It includes [build engineering, test engineering, release engineering and release management](terms/roles.md).

Everyone at a studio has a [stake in how these systems work](practice/stakeholders.md), even if they never use the tools directly. [Users and customers](game/customers.md) often need different things from the same build. An artist uses the editor to preview a new animation. A playtest organizer needs a build that includes it by 2 p.m. If the build is late, a producer needs to know whether to reschedule the session.

[Working with production systems](working/index.md) · [Choosing a build](working/builds.md) · [Getting unblocked](working/blocked.md) · [Planning investments](working/investment.md)

Build engineers turn code and assets into a playable game. Test engineers design ways to check that it works. Release engineers make the process of delivering updates repeatable. Release managers coordinate what ships, when and to whom. Studios [divide these responsibilities](role/index.md) in different ways.

This site brings together terminology, engineering principles, industry practices, research and practical examples from game DevOps and related disciplines.

[Research library](sources/index.md) · [Studio case studies](sources/studios.md) · [Conference recordings](sources/index.md#conference-talks-and-recordings) · [Practical troubleshooting](cases.md#what-can-i-check-first)

[A–Z glossary](glossary.md) · [Concepts and when to use them](concepts/index.md) · [Frequently asked questions](start.md) · [Browse by topic](topics.md)

[General principles](principles/index.md) · [Production engineering roles](role/index.md) · [Writing a build engineer job description](role/hiring.md)

- [How a game team’s work comes together](coordination.md) · [How live game teams ship updates](sources/live-games.md)
- [How changes reach the rest of the team](game/internal-delivery.md) · [Integrating game changes](game/integration.md)
- [AI and the rest of the production workflow](ai-workflow.md) · [Playtest timing](agent-impact.md)
- [Planning time for investigation](role/mandate.md)
- [Build pipeline usability](game/pipeline-usability.md) · [Hidden costs of a working pipeline](hidden-work.md)
- [Unreported workflow problems](role/friction.md)

## Start with your situation

| Reader’s situation | Entry point |
| --- | --- |
| I made a change. Can someone else try it? | [Find the build that includes it](working/builds.md#is-my-change-in-the-build) |
| The playtest build is late. | [Decide whether to reschedule](working/blocked.md#when-to-reschedule-a-playtest) |
| We’re planning a new feature. | [Check what other teams will need](working/planning.md) |
| Can we tell players the fix is live? | [Confirm who can use it](working/release-notes.md) |
| Something broke. People are waiting. | [Coordinate the response](practice/incident.md) · [After recovery](practice/after.md) |
| I think something’s wrong. | [Find the delay](practice/investigate.md) · [Look up a symptom](cases.md#what-can-i-check-first) |
| I have data. Can I trust my conclusion? | [Check the evidence](practice/evidence.md) |
| I need help from another team. | [Who to involve](practice/stakeholders.md) · [What to say](practice/talk.md) |
| I can’t switch off. | [Work pressure](practice/pressure.md) · [Handing off for vacation](practice/cover.md) |
| Our prototype is going to real players. | [Rehearse a release](practice/launch.md) |
| We keep fixing the same problem. | [Bring it to planning](practice/raise.md) · [Cases for managers](sources/discipline.md#teaching-managers-about-operational-work) |
| What should we improve? | [Maturity matrix](maturity.md) · [Decision worksheet](decision.md) |

[Terminology](terms/index.md) · [Why definitions vary across teams](scope.md#why-pick-a-definition)

**Corrections and suggestions:** [Open a GitHub issue](https://github.com/guykisel/game-production-engineering/issues/new). A page link and a sentence are enough. Issues are public. Please leave out private details.

## Game production systems

[Technical foundations: code, content and execution](concepts/index.md#code-content-and-execution)

The same task can have different names and outputs across [engines and tools](scope.md#engine-and-tool-differences). For example, a Godot export can produce a resource pack without a runnable game.

| Topic | What it covers |
| --- | --- |
| [Game code builds](game/code-builds.md) | Editor, game and server targets |
| [Game content builds and cooks](game/content-builds.md) | Asset selection and conversion for a platform |
| [Game version control](game/version-control.md) | Revisions, asset identity and locking |
| [Game workspaces and derived data](game/workspaces.md) | Local inputs and generated files |
| [Packaging and installing a game](game/packaging.md) | From compiled code and cooked content to a device |
| [Game build farms](game/build-farms.md) | Workers, eligibility and capacity |
| [Integrating game changes](game/integration.md) | Checks across code and content |
| [Playtest builds](game/playtests.md) | The version and scenario a session needs |
| [Workflow observability](game/observability.md) | Reliability, performance, optimization and behavior |
| [Operating a game pipeline](game/operations.md) | [What still needs doing after the build is automated](service-behind.md) |

- [Work generated by a single build](game/fan-out.md): one [CI](concepts/ci.md) job can occupy a hundred cores.
- [Incremental builds](game/incremental.md) · [Multiprocessor builds](game/parallel-builds.md)
- [Types of cache](terms/caches.md) · [Shared cache operation and diagnosis](game/cache-operations.md)
- [Perforce P4: workspaces, shelves, streams and locking](topics.md#perforce-p4)
- Git and Perforce: [on a workstation](game/git-perforce.md) · [in CI](game/ci-workspaces.md) · [P4 client types](game/p4-clients.md)

## Automated game testing

[Testability](concepts/testability.md) covers test setup and observation of results.

- [Embedded and external game tests](game/test-packaging.md)
- [Account state in new player tests](game/new-player.md)
- [Console test lab capacity](game/console-lab.md)
- [Testing without a display or GPU](game/headless.md)
- [Matchmaking and session placement tests](game/matchmaking.md)
- [Multiplayer state on the server and clients](game/multiplayer-tests.md)
- [Testing latency, jitter and packet loss](game/network-tests.md)
- [Cloud GPU tests and player hardware](game/client-performance.md)

## Changing the tools and build system

- [Tool releases and installed versions](game/tool-releases.md)
- [Scale errors after an exporter update](tool-merge.md)
- [Updating a build worker image](game/worker-images.md)
- [Development and testing of the build system](game/build-system-sdlc.md)
- [Recovery when the build service is unavailable](rollback.md)

## Working across teams

- [Users of the production pipeline](game/customers.md) · [Roles and responsibilities](terms/roles.md) · [Measuring the service](game/indicators.md)
- [Network dependencies in game development](game/distributed-dependencies.md)
- [Distributed workers](game/distributed.md) · [Perforce topology](game/perforce.md) · [Toolchain distribution](game/toolchains.md)
- [Partner access](game/partners.md) · [External dependencies](game/supply-chain.md)
- [Package management for vendored dependencies](game/package-management.md)
- [Network requirements for offline builds and releases](game/offline-builds.md)

## Reaching the player

- [Choosing content for an artifact](game/selection.md) · [Platform and regional releases](game/releases.md) · [Getting updates onto devices](game/player-delivery.md)

## Reference catalog

[Laws and rules of thumb](concepts/index.md#laws-and-rules-of-thumb) · [Definitions and external sources](concepts/index.md) for established concepts such as [continuous integration](concepts/ci.md), [queueing](concepts/queueing.md) and [Little’s law](concepts/little.md).

## Worked examples

[Browse the cases](cases.md) for hypothetical situations where the details change the decision. The numbers are illustrative throughout.

- [Build queues during peak demand](capacity-ceiling.md)
- [We’re Just Moving the Bottleneck](bottleneck.md)
- [Failure rates when no builds run](shutdown.md)
- [Delayed builds and QA schedules](qa-shift.md)
- [Build farm savings and developer time](cost-cutting.md)

## Production systems and responsibilities

[The game studio as a factory](factory.md) · [Handoffs between production systems](arrows.md) · [The development pipeline as an internal service](service-behind.md)

Independent working draft. This guide does not speak for any employer.

<!-- AUTHOR NOTES: Keep this a map, not a prerequisite essay. -->
