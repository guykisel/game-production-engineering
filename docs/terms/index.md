# Describing a game project

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/index.md)</span>

[A–Z glossary](../glossary.md) for quick definitions · [Reference catalog](../concepts/index.md) for why each idea matters

“An indie game in beta” tells you surprisingly little about the build it needs tomorrow. Start with whichever detail changes the decision. These are conventions for this guide, not an industry standard.

| Dimension | Example description | Where the distinction matters |
| --- | --- | --- |
| [Connectivity](connectivity.md) | Offline campaign, online co-op | Can a playtest run without the backend? |
| [Operating model](operations.md) | Seasonal live service | Who checks a change between client releases? |
| [Team size](size.md) | 38 regular contributors this quarter | How many people need a working editor? |
| [Studio and portfolio](studio.md) | Two released games and a prototype | Would a shared build tool pay off? |
| [Production phase](phase.md) | Expansion in pre-production | Are we testing an idea or repeating a process? |
| [Release and support](release.md) | Base game released, previous platform in maintenance | Which versions must still work? |
| [Workload](workload.md) | Four target platforms, one shared cook worker | Which jobs compete for the same resources? |

All seven descriptions could apply to **one hypothetical project at the same time**. For a question about a build queue, the last row may be enough.

## Code, content and execution

- [Game engine, editor and runtime](engine.md)
- [Source code, compilation and object files](compilation.md)
- [Linking, libraries and loading](libraries.md)
- [Build systems, toolchains and target platforms](platforms.md)
- [Assets, import settings and references](assets.md)
- [Serialization, file formats and manifests](serialization.md)
- [Textures, materials and shaders](rendering.md)
- [Commands, processes and exit codes](execution.md)
- [Revisions, branches and changelists](revisions.md)
- [Game clients, servers and replication](client-server.md)
- [Test cases, suites and levels of testing](tests.md)

## Perforce P4

- [Perforce P4 depots, workspace views and paths](p4-paths.md)
- [P4V, pending changes and shelved files](p4-shelves.md)
- [P4 streams, imports and integration](p4-streams.md)
- [P4 file types, typemaps and locking](p4-types.md)
- [Perforce P4 sync, have revisions and local files](p4-sync.md)

## Computers, files and networks

- [CPU cores, memory and storage](resources.md)
- [I/O, bandwidth and transfer time](io.md)
- [File systems, paths and permissions](files.md)
- [Archives, compression and file checks](archives.md)
- [Network addresses, requests and timeouts](network.md)
- [Physical hosts, virtual machines and containers](virtualization.md)

## Game execution, automation and measurement

- [Game loops, frame time and streaming](game-loop.md)
- [Dependency discovery and invalidation](invalidation.md)
- [APIs, webhooks and build triggers](automation.md)
- [Test oracles, assertions and test doubles](test-evidence.md)
- [Logs, events and metrics](signals.md)
- [Distributions, averages and percentiles](distributions.md)
- [Interfaces, state and concurrent changes](interfaces.md)

## Find a term

- [Build, local and remote builds, CI jobs, artifacts and packages](build.md)
- [Game DevOps and game production engineering](../scope.md)
- [Build engineer and related roles](../terms/roles.md)
- [Workers, executors, runners and workspaces](worker.md)
- [Types of cache](caches.md)
- [Clean builds, fresh workers and cold caches](clean.md)
- [Linter, formatter, autofix and gate](lint.md)
- [Build failure, rejection and escape](../terms/failure.md)
- [Vendoring, pinning and provisioning](../terms/toolchains.md)
- [Code, content and data-only updates](../terms/updates.md)
- [Download, install and patch sizes](../terms/downloads.md)
- [AAA, AA, indie, team and headcount](size.md)
- [Live service, GaaS, LiveOps, updates and premium games](operations.md)
- [Offline, online-only, multiplayer and always-online](connectivity.md)
- [Studio, publisher, co-development and portfolio](studio.md)
- [R&D, exploration, prototype, vertical slice and production](phase.md)
- [Alpha, beta, early access, launch, maintenance and retirement](release.md)
- [Game size, build size and scale](workload.md)

Related terms appear together so you can see where their meanings overlap. When a source uses a different definition, keep its wording and explain the difference.
