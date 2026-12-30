# Reference catalog

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/index.md)</span>

Find an idea by what you need to do. For a quick definition, use the [A–Z glossary](../glossary.md). Jump to [production vocabulary](#production-vocabulary), [time and capacity](#time-and-capacity), [delivery](#software-delivery), [measurement](#evidence-and-measurement), [operations](#operations-and-economics), [project terms](#project-and-pipeline-terms) or [papers, talks and code](#source-trails).

## Code, content and execution

- [Game engine, editor and runtime](../terms/engine.md): What changes between pressing Play and starting an installed game?
- [Source code, compilation and object files](../terms/compilation.md): How can one header change make hundreds of files compile again?
- [Linking, libraries and loading](../terms/libraries.md): Why can a game compile but fail to link or launch?
- [Build systems, toolchains and target platforms](../terms/platforms.md): What does the build machine need to make a game for another device?
- [Assets, import settings and references](../terms/assets.md): Why can a scene lose a texture that still opens in the editor?
- [Serialization, file formats and manifests](../terms/serialization.md): What does it mean for an old save to load correctly?
- [Textures, materials and shaders](../terms/rendering.md): Why does a small visual change generate so much build work?
- [Commands, processes and exit codes](../terms/execution.md): Why can the same command work in a terminal but fail on a worker?
- [Revisions, branches and changelists](../terms/revisions.md): What exactly did someone mean by “the latest version”?
- [Game clients, servers and replication](../terms/client-server.md): Why might two people in the same match see different things?
- [Test cases, suites and levels of testing](../terms/tests.md): What does a passing test tell you about the playable game?

## Perforce P4

- [Perforce P4 depots, workspace views and paths](../terms/p4-paths.md): Where should a file appear on this machine?
- [P4V, pending changes and shelved files](../terms/p4-shelves.md): Which version can a teammate or a build worker retrieve?
- [P4 streams, imports and integration](../terms/p4-streams.md): Why can a team use a file but not change it in this stream?
- [P4 file types, typemaps and locking](../terms/p4-types.md): Can two people edit the same asset at once?
- [Perforce P4 sync, have revisions and local files](../terms/p4-sync.md): How can a worker be up to date and still lack a file?

## Computers, files and networks

- [CPU cores, memory and storage](../terms/resources.md): Why might idle cores coexist with a slow build?
- [I/O, bandwidth and transfer time](../terms/io.md): Why can syncing thousands of small files take longer than one large download?
- [File systems, paths and permissions](../terms/files.md): Why does a file open locally but disappear on another worker?
- [Archives, compression and file checks](../terms/archives.md): What can two different archive checksums tell you?
- [Network addresses, requests and timeouts](../terms/network.md): Which part of a connection succeeded before a download failed?
- [Physical hosts, virtual machines and containers](../terms/virtualization.md): What does a fresh build worker actually start with?

## Game execution, automation and measurement

- [Game loops, frame time and streaming](../terms/game-loop.md): Why can a game pause even when its average frame rate looks fine?
- [Dependency discovery and invalidation](../terms/invalidation.md): How does a build decide what must run again?
- [APIs, webhooks and build triggers](../terms/automation.md): When does a submitted change become a job?
- [Test oracles, assertions and test doubles](../terms/test-evidence.md): How does a test know what result to expect?
- [Logs, events and metrics](../terms/signals.md): What can the team learn from a missing record?
- [Distributions, averages and percentiles](../terms/distributions.md): How can most builds finish quickly while a few take all morning?
- [Interfaces, state and concurrent changes](../terms/interfaces.md): What can two tools safely assume about each other?

## Laws and rules of thumb

[General principles of game production engineering](../principles/index.md) distinguishes design recommendations from rules of thumb, models and implementation techniques.

- **[XY problem](xy-problem.md).** Someone asks how to make a fix work without explaining the original problem. Ask what they want to happen before helping them clear the cache.
- **[Familiar solutions and other traps](traps.md).** An old fix can crowd out better options. Read this when every delay seems to call for more hardware.
- **[Preparedness paradox](preparedness.md).** Good preparation can make a risk look exaggerated. Use a rehearsal to show what protection you bought.
- **[Conway’s law](conways-law.md).** Software boundaries can reflect who talks to whom. Look here when a change keeps getting stuck between teams.
- **[Brooks’s law](brooks-law.md).** Adding people to a late software project can delay it further. Check who will teach them and what work they can take over.
- **[Lehman’s laws of software evolution](software-evolution.md).** Keeping software useful can require changing it. Check whether the next upgrade is actually harder.
- **[No Silver Bullet](no-silver-bullet.md).** Some difficulty belongs to the problem itself. Ask what decisions will remain after a new tool automates the work.

## Time and capacity

- **[Critical path](critical-path.md).** The longest chain of prerequisites sets a lower bound on finish time. Check it before speeding up a task that already finishes early.
- **[Bottlenecks and constraints](constraints.md).** One limited resource can cap output. Find it before adding capacity elsewhere.
- **[Amdahl’s law](amdahls-law.md).** Work left unchanged limits the total speedup. Estimate the best possible gain before investing in faster compilation.
- **[Queueing and utilization](queueing.md).** Waiting can grow sharply as spare capacity shrinks. Check the model’s assumptions before applying its numbers to your farm.
- **[Lindley’s recursion](lindley.md).** Unfinished work carries over. Idle time doesn’t. Use arrivals and available capacity to work out when a backlog will clear.
- **[Little’s law](little.md).** In a stable system, average work in progress equals throughput times average time in the system. Check whether your counts and timings cover the same jobs.

## Software delivery

- **[Version control](version-control.md).** A revision identifies a recorded state. Start here when two people say they tested the same change.
- **[Build targets and dependency graphs](build-graph.md).** A target depends on inputs. Look for missing links when an edit doesn’t trigger a rebuild.
- **[Build caches](cache.md).** A cache reuses earlier results. Find out what has to match before trusting a hit.
- **[Continuous integration](ci.md).** People merge frequently and verify the combined result. Check how often changes actually meet on the main branch.
- **[Continuous delivery and deployment](cd.md).** Being ready to release differs from releasing automatically. Clarify which one “CD” means before choosing a release process.
- **[Hermetic and reproducible builds](reproducibility.md).** Controlling inputs and getting identical outputs are separate promises. Check which one failed when two machines disagree.
- **[Provenance](provenance.md).** A record of how something was made helps trace a shipped file back to its sources and tools.

## Evidence and measurement

- **[Goal, question, metric](measurement.md).** Start with the decision you need to make. Use it to choose what to measure.
- **[Goodhart’s law](goodharts-law.md).** A score can lose meaning when people optimize for it. Check what disappeared when the dashboard improved.
- **[Simpson’s paradox](mix.md).** The overall trend can reverse the trend in each group. Split builds by workload before claiming a speedup.
- **[Coverage](coverage.md).** Both devices and both save formats appear. Did anyone try the oldest save on the handheld?
- **[Precision and recall](precision.md).** How many alerts were right? How many real problems did you catch? Ask both before changing a gate.
- **[Static analysis](static.md).** Check code or data without running the game. Use it for problems you can spot before a build.
- **[Distributed traces](traces.md).** Follow one request across services. See where time went between the build finishing and the device updating.
- **[Testability](testability.md).** A test needs to set up the right conditions and observe what happened. Check which ability is missing before adding another test runner.
- **[Verification and validation](verification.md).** Meeting a requirement doesn’t guarantee it meets a player’s need. Check both when the test passes but the player misses the cue.

## Operations and economics

- **[Team Topologies](team-topologies.md).** Distinguish joint design work, temporary help and routine use of a shared service. Check which tasks still depend on a conversation.
- **[Enabling systems](enabling-systems.md).** The tools used to make and support a game need maintenance too. Ask who keeps them working after launch.
- **[Service level objectives](slo.md).** Define a target for a result users care about. Decide which sessions count before measuring playtest readiness.
- **[Capability traps and the Ops death spiral](capability-trap.md).** Investigate why the same emergency keeps displacing the work that might prevent it.
- **[Operational toil](toil.md).** Repeated manual recovery can consume time without improving the service. Identify which calls keep coming back.
- **[Marginal analysis](marginal.md).** Compare the benefit and cost of the next change. Past savings don’t tell you whether another week is worthwhile.
- **[Economies of scale](scale.md).** More volume can lower average cost. Include coordination and support when deciding whether to share infrastructure.
- **[Unit cost and cost transfer](unit-cost.md).** Say what you’re paying for and who pays. Check whether a cheaper build adds work for QA.

## Project and pipeline terms

- [Builds and artifacts](../terms/build.md): distinguish the command, the job and the files it produced when someone says “the build passed.”
- [Agent](../terms/agent.md): distinguish the tool requesting a test, the process running it, the character in the game and the collector reporting results.
- [Workers and workspaces](../terms/worker.md): separate machines, job slots and directories before counting capacity.
- [Caches](../terms/caches.md): find out which work a hit saves. A downloaded dependency can still need compiling.
- [Clean builds](../terms/clean.md): specify what to remove before asking someone to start fresh.
- [Linting and formatting](../terms/lint.md): reporting, fixing and blocking are separate choices when introducing a rule.
- [Failures and escapes](../terms/failure.md): tell a correct rejection from a broken check before counting red jobs.
- [Toolchains](../terms/toolchains.md): choosing a version doesn’t install it. Trace what supplies a new machine.
- [Updates](../terms/updates.md): a content change can alter behavior. Check what an old client can handle.
- [Downloads and patches](../terms/downloads.md): compare transfer size with the space needed during installation.
- [Roles](../terms/roles.md): a title doesn’t settle who builds the tool and who operates it.
- [Studio and portfolio](../terms/studio.md): distinguish a project from the organizations sharing its systems.
- [Team size](../terms/size.md): count the people whose work matters to the estimate instead of relying on “AAA” or “indie.”
- [Workload](../terms/workload.md): game size alone won’t tell you how much work the farm handles.
- [Connectivity](../terms/connectivity.md): name what can work offline before deciding how to test it.
- [Operating model](../terms/operations.md): what will the team keep doing for players after release?
- [Production phase](../terms/phase.md): a prototype and a release candidate need different evidence.
- [Release stages](../terms/release.md): ask who can play and what support they expect when a team says “beta.”

## Production vocabulary

### From an edit to a device

- [Game](../terms/game.md) · The project, the program, the session or the player experience?
- [Change](../terms/change.md) · An edit, a proposed merge or a change in player behavior?
- [File](../terms/file.md) · What does “the same file” mean?
- [Path](../terms/path.md) · A location, a route through work or a player’s route?
- [Tool](../terms/tool.md) · Which program actually did the work?
- [Target](../terms/target.md) · A named output, destination platform or goal?
- [Package](../terms/package.md) · A dependency for development or a game for distribution?
- [Version](../terms/version.md) · Which identifier belongs to which object?
- [Device](../terms/device.md) · Which hardware did the test actually exercise?

### From a request to a result

- [Service](../terms/service.md) · Running software, a player offering or a promise to a team?
- [Request](../terms/request.md) · One user action can trigger several attempts.
- [Node](../terms/node.md) · A machine, a unit of work or part of a scene?
- [Job](../terms/job.md) · A definition, an execution or a task inside the game?
- [Step](../terms/step.md) · Which sequence does this step belong to?
- [Check](../terms/check.md) · The question, the run or the rule that blocks delivery?
- [Result](../terms/result.md) · What did the status actually establish?
- [Record](../terms/record.md) · The event, its stored description or a recording of play?
- [Report](../terms/report.md) · The observation, the file or the dashboard?

### Counting time and effort

- [Team](../terms/team.md) · Who contributes, who depends on the result and who can act?
- [Work](../terms/work.md) · Effort, machine consumption or items waiting?
- [Start](../terms/start.md) · Which event started the clock?

## Source trails

### Building and shipping

- [Builds](../sources/builds.md): examine what triggers a rebuild when a small edit causes a long wait.
- [Cache hits](../sources/cache.md): check the population behind a changing hit rate.
- [Workers](../sources/workers.md): see how an image update can change tests without changing game code.
- [Dependencies](../sources/dependencies.md): check what a lock file leaves out when recreating an environment.
- [Release](../sources/release.md): trace old files and versions when evaluating a patch.

### Testing games

- [Lint](../sources/lint.md): find examples of checks that can catch content problems before packaging.
- [Test observations](../sources/tests.md): compare what a client and server can see before trusting a pass.
- [Test reports and retries](../sources/test-reports.md): distinguish a missing result from a passing retry.
- [Accounts](../sources/accounts.md): distinguish a new login from a fresh player profile.
- [Matchmaking](../sources/matchmaking.md): locate the gap between selecting players and joining a game.
- [Multiplayer tests](../sources/multiplayer.md): decide when the extra cost of a second client buys useful evidence.
- [Visual comparisons](../sources/visual.md): choose which differences between frames warrant investigation.

### Running the service

- [Capacity](../sources/capacity.md): locate a wait that doesn’t appear in the job log.
- [Measurement](../sources/measurement.md): check what would justify investing in a faster workflow.
- [Build failures](../sources/failures.md): distinguish matching symptoms from evidence of a common cause.
- [Agents](../sources/agents.md): distinguish a benchmark pass from a change someone could use.
- [Tools](../sources/tools.md): look for evidence that a tool works for its intended users.
- [Judgment and incidents](../sources/people.md): separate studied effects from useful metaphors when explaining a failure.
- [Capability reviews](../sources/maturity.md): find evidence to check a claim about what a workflow can do.

### People and writing

- [Job titles](../sources/jobs.md): compare similar titles across employers before writing a posting.
- [Unreal Fest](../sources/unreal-fest.md): recordings and slides on build engineering and automation.
- [Live game studios](../sources/live-games.md): compare production, release and support practices.
- [Game studios](../sources/studios.md): how project and studio differences affect investment in tools.
- [Staffing and investment](../sources/investment.md): compare headcount, time allocation and infrastructure budgets.
- [The discipline](../sources/discipline.md): see how project work and support duties can share a job description.
- [Practitioner essays](../sources/judgment.md): weigh competing advice about complexity, risk and who gets credit.
- [Writing with agents](../sources/writing.md): check for plausible prose that goes beyond the sources.

[Project and pipeline terminology](../terms/index.md) · [Worked examples](../cases.md) · [Start with your situation](../start.md)

<!-- AUTHOR NOTES: A catalog entry is enough when a good explanation already exists elsewhere. -->
