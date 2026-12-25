# A–Z glossary

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/glossary.md)</span>

These are the meanings used in this guide. Follow a term for examples and other uses. To find an idea by the problem it solves, try the [reference catalog](concepts/index.md).

[A–C](#ac) · [D–H](#dh) · [I–P](#ip) · [Q–S](#qs) · [T–Z](#tz)

## A–C

- **[Agent](terms/worker.md).** In Jenkins, software connecting a node to the controller. An [AI agent](agent-feedback.md) can instead be the one requesting the work.
- **[Artifact](terms/build.md).** A file or set of files a job produces and keeps, such as a package or test report.
- **[Bottleneck](concepts/constraints.md).** The part of a system that limits how much useful work gets through.
- **[Build](terms/build.md).** The act of making software, a run of a job, or the result someone installs. Ask which.
- **[Build engineer](terms/roles.md).** Someone who works on how changes become usable builds. The boundaries vary by team.
- **[Cache](terms/caches.md).** Stored data or results kept for reuse.
- **[CD](concepts/cd.md).** Continuous delivery (ready to release) or continuous deployment (release automatically after checks pass).
- **[CI](concepts/ci.md).** Continuous integration. Merge changes frequently and check that they work together.
- **[Clean build](terms/clean.md).** A build that starts without selected old outputs. It can still use a cache.
- **[Cold cache](terms/clean.md).** A cache without the entries this work needs.
- **[Cook](game/content-builds.md).** Convert game assets into forms the target platform can use.
- **[Critical path](concepts/critical-path.md).** A longest chain of tasks that have to finish in order, measured by time.

## D–H

- **[Data-only update](terms/updates.md).** Changes data or content without replacing the executable. Behavior can still change.
- **[Dependency](concepts/build-graph.md).** Something else a task or output needs.
- **[DevOps](scope.md).** Practices that connect software development and operations.
- **[Download size](terms/downloads.md).** Data transferred to a device. It can differ from the space needed to install the game.
- **[Early access](terms/release.md).** Making a game available to players while development continues toward a fuller release.
- **[Escape](terms/failure.md).** A defect that made it past a named checkpoint.
- **[Executor](terms/worker.md).** In Jenkins, a slot for running work on a node.
- **[False negative](terms/failure.md).** A check misses a problem it was meant to catch.
- **[False positive](terms/failure.md).** A check reports a problem that isn’t there.
- **[Flaky test](flaky.md).** A test with inconsistent results under apparently identical conditions. The cause may be in the game.
- **[Gate](terms/lint.md).** A check or decision that can stop work from moving to the next step.
- **[Hermetic build](concepts/reproducibility.md).** A build isolated from inputs it didn’t declare.

## I–P

- **[Idempotent](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2).** Repeating the same request has the same intended effect as making it once. Responses and logs can differ. See [retries](role/retries.md).
- **[Inconclusive run](terms/failure.md).** A run that couldn’t establish whether the candidate passed or failed.
- **[Incremental build](game/incremental.md).** Reuse earlier work and rebuild what a change affects.
- **[Job](terms/build.md).** A unit of work assigned to an automation system.
- **[Kit](game/playtests.md).** Here, a device used to develop or test a game on a target platform.
- **[Linter](terms/lint.md).** A tool that checks files against rules and reports possible problems.
- **[LiveOps](terms/operations.md).** Work to keep a released game running and changing for players.
- **[Mainline](concepts/ci.md).** The shared line of development where changes come together.
- **[Median](role/math.md).** The middle value after sorting. For an even count, this guide averages the middle pair.
- **[Offline-capable](terms/connectivity.md).** The stated activity can work without a network connection under the stated conditions.
- **[Package](game/packaging.md).** Files put together for distribution or installation.
- **[Patch](terms/downloads.md).** An update to an existing installation.
- **[Pinning](terms/toolchains.md).** Selecting a specific version of a dependency instead of letting it change freely.
- **[Playtest](playtest.md).** A session where people play a game to learn something about it.
- **[Precision](concepts/precision.md).** Of all the things flagged, the fraction correctly flagged.
- **[Preparedness paradox](concepts/preparedness.md).** Successful preparation can make the original warning look exaggerated.
- **[Production engineering](role/index.md).** Building, running and improving the systems people use to make, test and deliver games.
- **[Provenance](concepts/provenance.md).** A record of where something came from and how it was made.
- **[Provisioning](terms/toolchains.md).** Making the tools and resources needed for a task available where it runs.

## Q–S

- **[Queue time](concepts/queueing.md).** Time spent waiting to start work.
- **[Recall](concepts/precision.md).** Of all the real problems in scope, the fraction found.
- **[Reproducible build](concepts/reproducibility.md).** Others can recreate the specified outputs byte for byte from the same sources, environment and instructions.
- **[Runner](terms/worker.md).** A system that picks up and runs automation jobs. Exact usage varies by tool.
- **[SLI](concepts/slo.md).** Service level indicator. A measure of the service delivered, such as the share of builds ready on time.
- **[SLO](concepts/slo.md).** Service level objective. A target for an indicator over a stated period.
- **[SRE](role/operations.md).** Site reliability engineering. Applying software engineering to running reliable services.
- **[Stakeholder](practice/stakeholders.md).** Someone with an interest in the outcome, whether or not they can approve a change.
- **[Static analysis](concepts/static.md).** Checking code or data without running the program being checked.

## T–Z

- **[Target](concepts/build-graph.md).** Something the build system can make. In “target hardware,” the device the game must run on.
- **[Throughput](concepts/little.md).** Work completed per unit of time.
- **[Toil](concepts/toil.md).** Repetitive operational work that leaves little lasting improvement.
- **[Trace](concepts/traces.md).** A record of the steps involved in handling one request.
- **[Validation](concepts/verification.md).** Checking whether the result meets the intended need.
- **[Vendoring](terms/toolchains.md).** Keeping a copy of a dependency with the project.
- **[Verification](concepts/verification.md).** Checking whether specified requirements were met.
- **[Vertical slice](terms/phase.md).** A small section of a game built to show how the pieces work together at the intended quality.
- **[Worker](terms/worker.md).** An environment or process that carries out work.
- **[Workload](terms/workload.md).** The amount and mix of work a system handles.
- **[Workspace](terms/worker.md).** The files or mappings used for a task. Some tools use the word for editor settings instead.
- **[XY problem](concepts/xy-problem.md).** Asking for help with an attempted solution without explaining the original problem.
