---
tags: [Reference, Builds, Delivery]
defines: [build, builds, build run, job run, artifact, artifacts, package, packages, installed version, CI job, job, jobs]
---

# Build, build run and artifact

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/build.md)</span>

A build can mean a command, a job, a [stage](step.md "One stage can include several steps or whole jobs.") or its output. The distinction affects what a successful result establishes.

A successful [job](job.md "A job can complete successfully without producing a game.") may produce no installable package. For example, a cleanup job only removes files.

If someone asked you to install a build, [choose one for your device and task](../working/builds.md).

## What did “build” mean?

| Usage | What to check |
| --- | --- |
| “Click Build.” | **Command.** In [Visual Studio](https://learn.microsoft.com/en-us/visualstudio/ide/building-and-cleaning-projects-and-solutions-in-visual-studio?view=vs-2022), which project or solution and configuration did you select? |
| “Build 42 passed.” | **Job result.** [Jenkins](https://www.jenkins.io/doc/book/glossary/) calls the result of one job execution a build. Even a job that only cleans up old files gets one. |
| “The build took 20 minutes.” | **Elapsed time.** Just compilation, or the [whole pipeline](https://www.jenkins.io/doc/book/pipeline/) from syncing a revision through tests and deployment? |
| “The cook failed after Build.” | **Stage.** In [Unreal packaging](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project), Build compiles code. Cook is separate. |
| “Install last night’s build.” | **Output.** In [Steamworks](https://partner.steamgames.com/doc/store/application/builds), a build represents the uploaded contents of one or more depots at a point in time. |

[What the build system and toolchain do](platforms.md) · [How a command starts a process](execution.md)

## Which build was that?

Suppose the playtest chat says “Build 42 passed. Install 42. I still crash on my old build.” Before asking for another build, find out which of these records the speaker can point to.

| In this conversation | Ask for | What that settles |
| --- | --- | --- |
| The engineer says “42 passed.” | [Job link](failure.md "The result belongs to the checks that ran, possibly on just one target.") and target | Whether the editor, game or server was checked. A successful editor build can leave a broken game target. |
| The organizer says “Install 42.” | [Download entry](../working/builds.md#which-build-should-i-use "Use the version selected for this session, even if a newer one exists.") and device type | Which package the group intends to use. The launcher and job history can number things independently. |
| The tester says “I ran 42.” | [Version recorded at launch](../trace.md "Follow the launched package back to the particular attempt that made it.") and loaded content | What actually ran. A device can keep yesterday’s files after a failed update. |
| The player says “My old build crashes.” | Game version **and** character setup | Whether the player changed software or switched skills and equipment. Try the other setup on the same game version. |

The [Guild Wars 2 Wiki](https://wiki.guildwars2.com/wiki/Build) uses **build** for a character setup. A player might change builds without downloading anything. In a reproduction report, “client 42, crash only with the healing build” preserves both meanings.

## Which clock measured the build?

A developer waits 20 minutes from submission to playing. The job spends five minutes queued, compiles for three, prepares content and packages it in eight, then takes four to transfer and install. Assume nothing overlaps. “Three-minute build” and “twenty-minute build” can both describe this run. Halving compilation saves 90 seconds in either account. It halves one interval and cuts the other by only 7.5%.

Mark the start and finish before comparing [pipeline timings](../flow.md "A faster build step can leave the number of completed installs per hour unchanged."). If tasks overlap, check [which step controls the finish](../path.md) before subtracting time.

## Local, remote or CI?

Those labels overlap. A developer can start a build from an IDE and [run compilation remotely](https://bazel.build/remote/rbe). A [CI](../concepts/ci.md) job can run the same command entirely on one worker. Say where the request started and where the work ran if either matters.

## Building the tool that runs the build

Suppose a [Horde job](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine) fails while building Unreal Automation Tool (UAT) to run a [BuildGraph](https://dev.epicgames.com/documentation/en-us/unreal-engine/buildgraph-for-unreal-engine) step. The game compiler might never have started.

Even “UAT compilation failed” needs a subject. Did the worker fail to build UAT itself, or did UAT start and fail to [compile its automation scripts](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-automation-tool-overview-for-unreal-engine)? Those are different failures.

A [failed job](failure.md) might mean a broken worker or a successful check that rejected bad input.

## Comparing definitions

[Wikipedia’s software build overview](https://en.wikipedia.org/wiki/Software_build) starts with the process of turning source into artifacts. For a specific production question, follow the object your tool names: the [Jenkins job result](https://www.jenkins.io/doc/book/glossary/), the [Unreal packaging stage](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project) or the [Steam upload](https://partner.steamgames.com/doc/store/application/builds). None of those records alone identifies the character setup that triggered a crash.

## Usage in this guide

| When the distinction matters | Use |
| --- | --- |
| One execution of a CI job, even if it only runs a utility | Job run |
| One attempt to produce build outputs, successful or not | Build run |
| Compiling and linking code for a target | [Code build](../game/code-builds.md) |
| Preparing assets for a target | [Content build or cook](../game/content-builds.md) |
| A saved output, such as a binary, symbol file or archive | Artifact |
| The files assembled for distribution | [Package](../game/packaging.md) |
| The version actually present on a device | Installed version |

One run might produce several artifacts. A retry might produce a different package from the same source revision. For a [playtest](../game/playtests.md), “package 42 installed on all six devices” answers a question that “build passed” leaves open.
