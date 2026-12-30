# A–Z glossary

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/glossary.md)</span>

These are the meanings used in this guide. Follow a term for examples and [other uses](terms/index.md#when-people-use-the-same-word-differently "Start with what someone said and find the question that separates the meanings."). To find an idea by the problem it solves, try the [reference catalog](concepts/index.md).

[A–C](#ac) · [D–H](#dh) · [I–P](#ip) · [Q–S](#qs) · [T–Z](#tz)

## A–C

- **[Abstraction](terms/interfaces.md).** A way to use a capability without needing all its implementation details.
- **[Agent](terms/agent.md "The program connected to Jenkins and the character crossing the bridge can both be agents.").** In Jenkins, software connecting a node to the controller. An [AI agent](agent-feedback.md) can instead be the one requesting the work.
- **[API](terms/automation.md).** Application programming interface. The way software can request work or information from other software.
- **[Archive](terms/archives.md).** A file that collects files and information about them, sometimes with compression.
- **[Artifact](terms/build.md).** A file or set of files a job produces and keeps, such as a package or test report.
- **[Assertion](terms/test-evidence.md).** A check that a particular condition holds.
- **[Asset](terms/assets.md).** A piece of project content, such as a sound, image or animation.
- **[Asset reference](terms/assets.md).** Information that lets the engine find another asset without copying it into the referring file.
- **[Bandwidth](terms/io.md).** How much data a connection can carry per unit of time.
- **[Blast radius](principles/change.md#limit-the-damage).** How far the effects of a failure can spread.
- **[Bottleneck](concepts/constraints.md).** The part of a system that limits how much useful work gets through.
- **[Branch](terms/revisions.md).** A line of development. Its tip can change while a build is running.
- **[Build](terms/build.md).** The act of making software, a run of a job, or the result someone installs. Ask which.
- **[Build configuration](terms/platforms.md).** Options for making a target, such as which diagnostic features to include.
- **[Build engineer](terms/roles.md).** Someone who works on how changes become usable builds. The boundaries vary by team.
- **[Build system](terms/platforms.md).** Software that determines the steps needed to produce a requested output.
- **[Byte](terms/io.md).** Eight bits. A transfer rate in bytes per second differs by a factor of eight from the rate in bits per second.
- **[Cache](terms/caches.md).** Stored data or results kept for reuse.
- **[Cache key](terms/invalidation.md).** An identifier used to look up a previously computed result.
- **[CD](concepts/cd.md).** Continuous delivery (ready to release) or continuous deployment (usually automatic deployment to production). Specify the destination for [internal builds](game/internal-delivery.md).
- **[Changelist](terms/revisions.md).** In Perforce P4, a group of changes that may be pending or submitted.
- **[Checksum](terms/archives.md).** A value calculated from data to help detect changes.
- **[CI](concepts/ci.md).** Continuous integration. Merge changes frequently and check that they work together.
- **[Clean build](terms/clean.md).** A build that starts without selected old outputs. It can still use a cache.
- **[Client](terms/client-server.md).** A program that uses a service, such as the game a player runs to join a match.
- **[Client view](terms/p4-paths.md).** In P4, the mapping between depot paths and workspace paths.
- **[Cold cache](terms/clean.md).** A cache without the entries this work needs.
- **[Command line](terms/execution.md).** The program name and arguments given to a tool.
- **[Commit](terms/revisions.md).** In Git, a recorded snapshot with history information. It can exist only on your machine.
- **[Compiler](terms/compilation.md).** A tool that translates code into another form.
- **[Compression](terms/archives.md).** Encoding data to use less space.
- **[Concurrency](terms/interfaces.md).** Operations overlapping in time, not necessarily executing simultaneously.
- **[Container](terms/virtualization.md).** An isolated environment for running processes, typically sharing a host kernel.
- **[Contention](terms/resources.md).** Competition for a limited resource, such as memory or disk access.
- **[Cook](game/content-builds.md).** Convert game assets into forms the target platform can use.
- **[Coupling](terms/interfaces.md).** How much one part of a system depends on another.
- **[Coverage](concepts/coverage.md).** How much of a named set the checks reached. Every device can appear without every upgrade being tested.
- **[CPU](terms/resources.md).** Central processing unit. Executes instructions on one or more cores.
- **[Critical path](concepts/critical-path.md).** A longest chain of tasks that have to finish in order, measured by time.

## D–H

- **[Data-only update](terms/updates.md).** Changes data or content without replacing the executable. Behavior can still change.
- **[Dedicated server](terms/client-server.md).** A game server with no local player.
- **[Dependency](concepts/build-graph.md).** Something else a task or output needs.
- **[Dependency discovery](terms/invalidation.md).** Identifying inputs a step uses, such as included headers.
- **[Depot](terms/p4-paths.md).** A named store of versioned files in P4.
- **[DevOps](scope.md).** Practices that connect software development and operations.
- **[Distribution](terms/distributions.md).** In statistics, which values occur and how often.
- **[DLL](terms/libraries.md).** Dynamic-link library. A separate library a Windows program can load.
- **[DNS](terms/network.md).** Domain Name System. Can look up IP addresses for a host name.
- **[Download size](terms/downloads.md).** Data transferred to a device. It can differ from the space needed to install the game.
- **[Early access](terms/release.md).** Making a game available to players while development continues toward a fuller release.
- **[Editor](terms/engine.md).** A tool for working on a game project.
- **[End-to-end test](terms/tests.md).** A check that follows a task from the initial action through to its result.
- **[Environment](game/internal-delivery.md#which-environment).** The setting for a task. A build worker, test service and playable level can all be called environments.
- **[Environment variable](terms/execution.md).** A named value available to a running program.
- **[Escape](terms/failure.md).** A defect that made it past a named checkpoint.
- **[Event](terms/signals.md).** Something that occurred, such as a completed installation.
- **[Exclusive open](terms/p4-types.md).** The P4 +l modifier allows only one user at a time to open a file for edit.
- **[Executable](terms/compilation.md).** A program in a form the intended system can start.
- **[Executor](terms/worker.md).** In Jenkins, a slot for running work on a node.
- **[Exit code](terms/execution.md).** A status a program returns when it exits. Check what the tool means by success.
- **[False negative](terms/failure.md).** A check misses a problem it was meant to catch.
- **[False positive](terms/failure.md).** A check reports a problem that isn’t there.
- **[File system](terms/files.md).** The way files and directories are organized and accessed.
- **[Flaky test](flaky.md).** A test with inconsistent results under apparently identical conditions. The cause may be in the game.
- **[Frame](terms/rendering.md).** One image in a sequence the game displays.
- **[Frame budget](terms/game-loop.md).** Time available per frame at a target frame rate.
- **[Game engine](terms/engine.md).** Software that provides systems a game uses, such as rendering and audio.
- **[Game loop](terms/game-loop.md).** Repeated processing of input, updates to the world and preparation of frames.
- **[Gate](terms/lint.md).** A check or decision that can stop work from moving to the next step.
- **[Generated code](terms/invalidation.md).** Code written by a program, often as part of a build.
- **[Golden path](principles/defaults.md).** A supported way to complete a common task.
- **[GPU](terms/rendering.md).** Graphics processing unit. A processor that can run shaders.
- **[Header](terms/compilation.md).** In C++, a file other source files can include to share declarations or definitions.
- **[Hermetic build](concepts/reproducibility.md).** A build isolated from inputs it didn’t declare.

## I–P

- **[I/O](terms/io.md).** Input/output. Moving data into or out of a program or device.
- **[Idempotent](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2).** Repeating the same request has the same intended effect as making it once. Responses and logs can differ. See [retries](role/retries.md).
- **[Importer](terms/assets.md).** A tool that converts source assets into data the engine can use.
- **[Inconclusive run](terms/failure.md).** A run that couldn’t establish whether the candidate passed or failed.
- **[Incremental build](game/incremental.md).** Reuse earlier work and rebuild what a change affects.
- **[Instrumentation](terms/signals.md).** Code or configuration that makes observations available.
- **[Integration test](terms/tests.md).** A test of how parts of a system work together.
- **[Interface](terms/interfaces.md).** The way parts of a system interact, including what each side can expect.
- **[Invalidation](terms/invalidation.md).** Deciding that a previous result can no longer be assumed usable.
- **[IOPS](terms/io.md).** Input/output operations per second. The data rate also depends on operation size.
- **[Job](terms/build.md).** A unit of work assigned to an automation system.
- **[Kernel](terms/virtualization.md).** The part of an operating system that manages resources for programs.
- **[Kit](game/playtests.md).** Here, a device used to develop or test a game on a target platform.
- **[Latency](game/network-tests.md).** Delay between specified points. Distinguish one-way delay from round-trip time.
- **[Library](terms/libraries.md).** Code or data packaged for other programs to use.
- **[Linker](terms/libraries.md).** A tool that connects references in compiled code to definitions.
- **[Linter](terms/lint.md).** A tool that checks files against rules and reports possible problems.
- **[LiveOps](terms/operations.md).** Work to keep a released game running and changing for players.
- **[Log](terms/signals.md).** A record of activity, often a series of timestamped entries.
- **[Mainline](concepts/ci.md).** The shared line of development where changes come together.
- **[Manifest](terms/serialization.md).** A list of what belongs to an output, often with file paths or identifiers.
- **[Material](terms/rendering.md).** A description of how a surface should appear, including the shader and its inputs.
- **[Mean](terms/distributions.md).** For an arithmetic mean, the sum of observations divided by their count.
- **[Median](role/math.md).** The middle value after sorting. For an even count, this guide averages the middle pair.
- **[Metadata](terms/assets.md).** Information about an asset or how to process it.
- **[Metric](terms/signals.md).** A measurement such as completed builds per hour.
- **[Mipmap](terms/rendering.md).** A set of progressively smaller versions of a texture.
- **[Mock](terms/test-evidence.md).** A substitute that checks expected interactions in a test.
- **[Object file](terms/compilation.md).** Compiled output that can still need linking before it can run.
- **[Offline-capable](terms/connectivity.md).** The stated activity can work without a network connection under the stated conditions.
- **[P4](terms/p4-paths.md).** Perforce’s version control system. Also the name of its command-line client.
- **[P4 stream](terms/p4-streams.md).** A line of development with rules for paths and the flow of changes.
- **[P4 sync](terms/p4-sync.md).** Updating the workspace to requested depot revisions and recording the synced state.
- **[P4V](terms/p4-shelves.md).** Perforce’s visual client for working with files and changelists.
- **[Package](game/packaging.md).** Files put together for distribution or installation.
- **[Packet](terms/network.md).** A unit of data carried by a network.
- **[Pass rate](game/test-reports.md#three-pass-rates-for-one-candidate).** The share that passed. Say whether you counted attempts, cases with results or all required cases.
- **[Patch](terms/downloads.md).** An update to an existing installation.
- **[Path](terms/files.md).** A location such as a folder or file name relative to a starting point or root.
- **[Percentile](terms/distributions.md).** A value describing a position within ordered observations. Check the calculation method.
- **[Performance](game/client-performance.md#which-performance-changed).** Name the activity being timed. Drawing a frame and delivering a build require different measurements.
- **[Pinning](terms/toolchains.md).** Selecting a specific version of a dependency instead of letting it change freely.
- **[Pipeline](terms/rendering.md#which-pipeline).** A sequence of operations, such as converting assets, delivering a game or drawing a frame.
- **[Platform](terms/platforms.md).** The hardware and software environment a program runs on.
- **[Playtest](playtest.md).** A session where people play a game to learn something about it.
- **[Polling](terms/automation.md).** Checking periodically for new information.
- **[Port](terms/network.md).** A number used with an address and transport protocol to identify a network endpoint.
- **[Precision](concepts/precision.md).** Of all the things flagged, the fraction correctly flagged.
- **[Preparedness paradox](concepts/preparedness.md).** Successful preparation can make the original warning look exaggerated.
- **[Process](terms/execution.md).** A running instance of a program.
- **[Production engineering](role/index.md).** Building, running and improving the systems people use to make, test and deliver games.
- **[Provenance](concepts/provenance.md).** A record of where something came from and how it was made.
- **[Provisioning](terms/toolchains.md).** Making the tools and resources needed for a task available where it runs.

## Q–S

- **[Queue time](concepts/queueing.md).** Time spent waiting to start work.
- **[Race condition](terms/interfaces.md).** A problem where correctness depends on how overlapping operations happen to be ordered.
- **[RAM](terms/resources.md).** Random-access memory. Holds instructions and data in use.
- **[Recall](concepts/precision.md).** Of all the real problems in scope, the fraction found.
- **[Regression test](terms/tests.md).** A check that previously working behavior still works.
- **[Release](terms/release.md#which-release).** A build configuration, a version intended for distribution or the event that makes it available.
- **[Release train](game/release-trains.md).** Recurring opportunity to ship a group of changes.
- **[Rendering](terms/rendering.md).** Producing an image from a scene.
- **[Reproducible build](concepts/reproducibility.md).** Others can recreate the specified outputs byte for byte from the same sources, environment and instructions.
- **[Retry](flaky.md).** Another attempt at the same task. Preserve the first result even if the next one passes.
- **[Revision](terms/revisions.md).** A recorded state of a file or set of files.
- **[Runner](terms/worker.md).** A system that picks up and runs automation jobs. Exact usage varies by tool.
- **[Runtime](terms/engine.md).** The time a program runs, or software it needs to run.
- **[Sampling](terms/signals.md).** Choosing which observations to collect or retain.
- **[Scene](terms/engine.md).** A description of objects and their relationships, from a reusable door to a whole level.
- **[Scheduler](terms/automation.md).** Software that chooses when and where eligible work runs.
- **[SDK](terms/platforms.md#sdk-and-toolchain).** Software development kit. Tools, libraries or other resources for developing for a platform or service.
- **[Serialization](terms/serialization.md).** Representing data in a form that can be stored or sent.
- **[Server](terms/client-server.md).** A program that provides a service to clients. Also used for the machine running it.
- **[Shader](terms/rendering.md).** A program that can run on the GPU to help produce an image.
- **[Shelf](terms/p4-shelves.md).** A server-side copy of pending work in P4, distinct from both current local edits and submitted revisions.
- **[Skipped](sources/test-reports.md#when-success-includes-a-skip).** A job or case was left out. Check which tool applied the label and whether the work was required.
- **[SLI](concepts/slo.md).** Service level indicator. A measure of the service delivered, such as the share of builds ready on time.
- **[SLO](concepts/slo.md).** Service level objective. A target for an indicator over a stated period.
- **[Smoke test](terms/tests.md).** A quick initial check for problems that would make further testing unproductive.
- **[Source code](terms/compilation.md).** Instructions written in a programming language.
- **[SRE](role/operations.md).** Site reliability engineering. Applying software engineering to running reliable services.
- **[Stakeholder](practice/stakeholders.md).** Someone with an interest in the outcome, whether or not they can approve a change.
- **[State](terms/interfaces.md).** Information retained by a system, such as which version is recommended.
- **[Static analysis](concepts/static.md).** Checking code or data without running the program being checked.
- **[Streaming](terms/game-loop.md).** In level streaming, loading and unloading parts of the world during play.

## T–Z

- **[Target](concepts/build-graph.md).** Something the build system can make. In “target hardware,” the device the game must run on.
- **[Task–technology fit](practice/tool-fit.md).** How well a tool supports the work someone needs to do.
- **[Test case](terms/tests.md).** A check of a particular behavior under stated conditions.
- **[Test double](terms/test-evidence.md).** A substitute for a real component in a test.
- **[Test fixture](terms/tests.md).** Setup that puts the system in the state a test needs.
- **[Test oracle](terms/test-evidence.md).** A way to decide whether observed behavior is correct.
- **[Test suite](terms/tests.md).** A collection of test cases.
- **[Texture](terms/rendering.md).** Data a shader can look up, such as an image of a painted sign.
- **[Thread](terms/execution.md).** A sequence of execution within a process.
- **[Throughput](concepts/little.md).** Work completed per unit of time.
- **[Tick](terms/game-loop.md).** One simulation update. It needn’t correspond to a displayed frame.
- **[Timeout](terms/network.md).** A limit on how long to wait. Reaching it doesn’t establish that the requested operation failed.
- **[Toil](concepts/toil.md).** Repetitive operational work that leaves little lasting improvement.
- **[Toolchain](terms/platforms.md).** The tools used together to produce an output, such as a compiler and linker.
- **[Trace](concepts/traces.md).** A record of the steps involved in handling one request.
- **[Trigger](terms/automation.md).** An association between an event and an action.
- **[Typemap](terms/p4-types.md).** P4 defaults for assigning file types to newly added files based on their paths.
- **[Unit test](terms/tests.md).** A check of a small piece of behavior in isolation.
- **[Validation](concepts/verification.md#which-question-did-the-test-answer "An engine’s Data Validation command may only check explicit asset rules.").** Checking whether the result meets the intended need.
- **[Variance](terms/distributions.md).** A measure of spread based on squared distances from the mean.
- **[Vendoring](terms/toolchains.md).** Keeping a copy of a dependency with the project.
- **[Verification](concepts/verification.md).** Checking whether specified requirements were met.
- **[Version](terms/revisions.md#which-version).** Say whether the identifier belongs to source, an installed package or active content.
- **[Vertical slice](terms/phase.md).** A small section of a game built to show how the pieces work together at the intended quality.
- **[Virtual machine](terms/virtualization.md).** A computer with virtual hardware that runs its own operating system kernel.
- **[Webhook](terms/automation.md).** An HTTP request sent to a configured receiver when an event occurs.
- **[Worker](terms/worker.md).** An environment or process that carries out work.
- **[Working directory](terms/execution.md).** The starting folder for relative file paths.
- **[Workload](terms/workload.md).** The amount and mix of work a system handles.
- **[Workspace](terms/worker.md).** The files or mappings used for a task. Some tools use the word for editor settings instead.
- **[XY problem](concepts/xy-problem.md).** Asking for help with an attempted solution without explaining the original problem.
