---
tags: [Explainer, Builds, Operations, Verification]
---

# Development and testing of the build system

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/build-system-sdlc.md)</span>

Changes to build scripts and services need a way to test, release and revert them without disrupting the teams that depend on them.

A programmer changes a line of gameplay code and runs a test before submitting. A build engineer changes a line in the pipeline that runs that test. The build server only reads the pipeline definition from the shared branch.

Which programmer has the shorter feedback loop? Which one can stop everyone else from working?

The build system has its own **software development lifecycle (SDLC)**. A studio can invest heavily in testing and delivering the game while leaving the people changing the delivery system without a place to try a change.

## What has to happen before you know it works?

| Change | First useful check | What remains to test |
| --- | --- | --- |
| Select which targets to build | Feed a saved list of changes into the selection logic | Does the real trigger supply the same inputs? |
| Change a packaging step | Run it against a small known artifact | Does the full package install on target? |
| [Update a worker image](worker-images.md) | Start a disposable worker and run a representative job | Can the fleet upgrade without exhausting capacity? |
| Upgrade the build server | Rehearse startup with compatible configuration and test state | Can existing workers reconnect and queued jobs resume? |

A test environment needn’t start as a second copy of the entire farm. [Jenkins](https://www.jenkins.io/doc/book/pipeline/development/) offers a Declarative Pipeline [linter](../terms/lint.md) and a Replay feature that can try changes without a new commit. A replay can still run real steps. **Unsubmitted doesn’t mean isolated.**

## What gets priority?

Look at the last few changes to the build system itself. How long until the author could tell whether each worked? Which required a shared rollout just to find out? How long would recovery take if the scheduler stopped accepting jobs?

If every experiment waits for a full [cook](content-builds.md), a smaller test input may pay off. If the first experiment can disable everyone’s builds, a way to contain and reverse the change may matter more than speed.

[Developer tool releases](tool-releases.md) · [Enabling systems](../concepts/enabling-systems.md) · [Testability](../concepts/testability.md) · [When the rollback needs the broken pipeline](../rollback.md) · [Operating a game pipeline](operations.md)

**Source trail:** [Validation of build worker images](../sources/workers.md) · [Testing and adoption of development tools](../sources/tools.md)

<!-- AUTHOR NOTES: A comparison of hypothetical workflows, not a claim about relative investment across studios. Distinguish source submission, deployment, exposure and recovery. -->
