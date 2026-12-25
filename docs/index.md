# Game Production Engineering

> [!WARNING]
> **Generated draft · needs rewrite**

A field guide to **game DevOps and game production engineering** for people who make, test and deliver games, and those who work alongside them.

The goal is to collect what practitioners can broadly agree on, explain where practices differ and untangle terms like [build](terms/build.md) that mean different things across tools and teams. [How the guide works and why we choose local definitions](scope.md#why-pick-a-definition)

[A–Z glossary](glossary.md) · [Concepts and when to use them](concepts/index.md) · [Find a problem](start.md)

[What does a game production engineer do?](role/index.md) · [Writing a job description](role/hiring.md)

- **Evaluating AI tools?** [When does faster coding mean earlier feedback from players?](agent-impact.md)
- **Leading an engineering team?** [Agree on what to investigate before a problem becomes urgent.](role/mandate.md)
- **Working on the pipeline?** [Find the work people are doing to keep it running.](role/friction.md)

## Start with your situation

| Reader’s situation | Entry point |
| --- | --- |
| Something broke. People are waiting. | [Coordinate the response](practice/incident.md) · [After recovery](practice/after.md) |
| I think something’s wrong. | [Find the delay](practice/investigate.md) · [Look up a symptom](cases.md#what-can-i-check-first) |
| I have data. Can I trust my conclusion? | [Check the evidence](practice/evidence.md) |
| I need help from another team. | [Who to involve](practice/stakeholders.md) · [What to say](practice/talk.md) |
| I can’t switch off. | [Work pressure](practice/pressure.md) · [Handing off for vacation](practice/cover.md) |
| Our prototype is going to real players. | [Rehearse a release](practice/launch.md) |
| What should we improve? | [Maturity matrix](maturity.md) · [Decision worksheet](decision.md) |

[More reader situations](start.md) · [Browse by topic](topics.md) · [Terminology](terms/index.md) · [Source trails](sources/index.md)

**Found a mistake or have a suggestion?** [Open a GitHub issue](https://github.com/guykisel/game-production-engineering/issues/new). A page link and a sentence are enough. Issues are public. Please leave out private details.

## Game production systems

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
| [Operating a game pipeline](game/operations.md) | Reliability, ownership and deadlines |

- [How much work is one build?](game/fan-out.md) One CI job, a hundred busy cores.
- [Incremental builds](game/incremental.md) · [Multiprocessor builds](game/parallel-builds.md)
- [Which cache?](terms/caches.md) · [Why don’t you set up a cache?](game/cache-operations.md)
- Git and Perforce: [on a workstation](game/git-perforce.md) · [in CI](game/ci-workspaces.md) · [P4 client types](game/p4-clients.md)

## Automated game testing

[Testability](concepts/testability.md): can the game, services and tools set up the situation and tell us what happened?

- [Do I have to rebuild the game to change the test?](game/test-packaging.md)
- [New Player Experience: where do we get fresh accounts?](game/new-player.md)
- [The pipeline is in the cloud. Where’s the console?](game/console-lab.md)
- [What can we test without a GPU?](game/headless.md)
- [Can we get these two clients into the same match?](game/matchmaking.md)
- [The door opened. For which player?](game/multiplayer-tests.md)
- [Testing latency, jitter and packet loss](game/network-tests.md)
- [What can a cloud GPU tell us about player performance?](game/client-performance.md)

## Changing the tools and build system

- [We released the tool. Who has it?](game/tool-releases.md)
- [When a game team merges a tool update with its own changes](tool-merge.md)
- [What does it take to update a build worker?](game/worker-images.md)
- [Who builds the build system?](game/build-system-sdlc.md)
- [The rollback job needs the build server that just broke](rollback.md)

## Working across teams

- [Who uses the pipeline?](game/customers.md) · [Roles and responsibilities](terms/roles.md) · [Measuring the service](game/indicators.md)
- [The game runs offline. Does the studio?](game/distributed-dependencies.md)
- [Distributed workers](game/distributed.md) · [Perforce topology](game/perforce.md) · [Toolchain distribution](game/toolchains.md)
- [Partner access](game/partners.md) · [External dependencies](game/supply-chain.md)
- [We vendored it. Who’s managing the package?](game/package-management.md)
- [We vendored everything. Can we ship without internet access?](game/offline-builds.md)

## Reaching the player

- [Choosing content for an artifact](game/selection.md) · [Platform and regional releases](game/releases.md) · [Getting updates onto devices](game/player-delivery.md)

## Reference catalog

[Laws and rules of thumb](concepts/index.md#laws-and-rules-of-thumb) · [Definitions and external sources](concepts/index.md) for established concepts such as [continuous integration](concepts/ci.md), [queueing](concepts/queueing.md) and [Little’s law](concepts/little.md).

## Worked examples

[Browse the cases](cases.md) for hypothetical situations where the details change the decision. The numbers are illustrative throughout.

- [Why is the build so slow after lunch?](capacity-ceiling.md)
- [We’re Just Moving the Bottleneck](bottleneck.md)
- [How to eliminate build failures](shutdown.md)
- [The QA shift started. Where’s the build?](qa-shift.md)
- [What’s the return on cutting the build farm budget?](cost-cutting.md)

## Viewpoints

[The Game Studio as a Factory](factory.md) · [The Arrows Between the Boxes](arrows.md) · [The Live Service Behind Your Live Service Game](service-behind.md)

Independent working draft. This guide does not speak for any employer.

<!-- AUTHOR NOTES: Keep this a map, not a prerequisite essay. -->
