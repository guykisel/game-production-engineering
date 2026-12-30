# Describing a game project

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/index.md)</span>

[Production vocabulary](#production-vocabulary) by task · [A–Z glossary](../glossary.md) for quick definitions · [Reference catalog](../concepts/index.md) for why each idea matters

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

## Start with a word or a problem

- **One word, different subjects.** Find the [agent](agent.md) in a log or the [pipeline](rendering.md#which-pipeline) behind a slowdown. If you know the term but not the field, try the [glossary](../glossary.md).
- **Several names for related things.** Compare [runner, worker, node and executor](worker.md#what-runs-the-work) before counting how many jobs can run. Compare [clean, fresh and cold](clean.md#what-did-you-reset) before repeating a build.
- **A number with several meanings.** Try [two devices and two saves](../concepts/coverage.md#two-devices-and-two-saves), then see how [one retry changes the pass rate](../game/test-reports.md#three-pass-rates-for-one-candidate).
- **A problem without a name.** [Start with what happened](../start.md) or [find an idea by what you need to do](../concepts/index.md).

## Production vocabulary

- **From an edit to a device:** [game](game.md "The project, the program, the session or the player experience?") · [change](change.md "An edit, a proposed merge or a change in player behavior?") · [file](file.md "What does “the same file” mean?") · [path](path.md "A location, a route through work or a player’s route?") · [tool](tool.md "Which program actually did the work?") · [target](target.md "A named output, destination platform or goal?") · [package](package.md "A dependency for development or a game for distribution?") · [version](version.md "Which identifier belongs to which object?") · [device](device.md "Which hardware did the test actually exercise?")
- **From a request to a result:** [service](service.md "Running software, a player offering or a promise to a team?") · [request](request.md "One user action can trigger several attempts.") · [node](node.md "A machine, a unit of work or part of a scene?") · [job](job.md "A definition, an execution or a task inside the game?") · [step](step.md "Which sequence does this step belong to?") · [check](check.md "The question, the run or the rule that blocks delivery?") · [result](result.md "What did the status actually establish?") · [record](record.md "The event, its stored description or a recording of play?") · [report](report.md "The observation, the file or the dashboard?")
- **Counting time and effort:** [team](team.md "Who contributes, who depends on the result and who can act?") · [work](work.md "Effort, machine consumption or items waiting?") · [start](start.md "Which event started the clock?")

## When people use the same word differently

Suppose a team is testing a warning before a bridge collapses. Follow the question that would change your next step.

| What you hear | What to ask next |
| --- | --- |
| “The [agent](agent.md "Did the job lose its connection, or did a character stop moving?") stopped.” | Did the automated job start? Is the game still running? |
| “It passed on a [clean machine](clean.md#what-did-you-reset "Replacing a worker can leave shared results and player records intact.").” | Did it reuse a [cached result](caches.md "Reusing a download and reusing a compiled file skip different work."), a saved game or an existing account? |
| “We built the right [target](platforms.md#which-target "Android tells you the platform. It doesn’t tell you which program was built.").” | Which program, for which device, with which settings? |
| “The [asset](assets.md#which-copy-of-the-sign "A correct source image can still produce the wrong picture on screen.") is there.” | Is it in the project, the package or the running game? Which [dependency](../concepts/build-graph.md#needed-when "Find out whether the importer, the running game or both need this file.") led you to it? |
| “The [pipeline](rendering.md#which-pipeline "A build delay and a late frame need different clocks.") is slow.” | Is the [performance problem](../game/client-performance.md#which-performance-changed "A delayed test report can hide perfectly normal frame times.") waiting for a new build or waiting for the next frame? |
| “The [integration test](../game/integration.md#what-was-integrated "A test can exercise two components before either change reaches the shared branch.") passed.” | Did the test use the real level and script together? Did both changes reach the same branch? |
| “It passed [validation](../concepts/verification.md#which-question-did-the-test-answer "Checking the cue exists won’t tell you whether players noticed it.").” | Did the tool check a rule or did players act on the warning? |
| “The [release](release.md#which-release "A build setting doesn’t put the game in anyone’s hands.") is in the test [environment](../game/internal-delivery.md#which-environment "Check whether resetting the test server would interrupt other players.").” | Which [versions](revisions.md#which-version "Two players can run the same client and load different content.") are on the client and server? Could they change during the session? |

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

- [Agent: build, coding, navigation, learning or telemetry](agent.md)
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
