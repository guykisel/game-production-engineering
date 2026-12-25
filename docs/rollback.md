---
tags: [Worked example, Operations, Builds]
---

# Recovery when the build service is unavailable

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/rollback.md)</span>

Recovery can fail if the procedure for reverting a change depends on the service that change has disabled.

For example, a build server may keep a rollback job on its own scheduler. If an update prevents the scheduler from starting, that job is unavailable.

[Limit the impact of a shared tool change](principles/change.md) before relying on a rollback.

## Follow the recovery path

| Proposed fix | What it assumes |
| --- | --- |
| Revert the commit | Something can still turn source into a working deployment |
| Redeploy the last good image | Someone can retrieve and deploy it without the failed scheduler |
| Start the previous version | It can still read the configuration and state the new version wrote |
| Resume the queue | Interrupted jobs won’t accidentally publish the same release twice |

A source revert can be exactly right for a bad job definition on a healthy server. It doesn’t undo a data migration or recover a service that can’t process the revert.

## If there’s no staging environment

Before the next upgrade, walk through recovery with the person who would have to do it. Assume the build UI is unavailable. Can they locate the known-good version, identify compatible state and use an independent, authorized deployment path?

That exercise can reveal a missing step. It doesn’t prove restoration works. Rehearse on an isolated replacement when possible. Include a small job that actually reaches a worker and returns a usable result. A login screen isn’t enough.

[Worker images](game/worker-images.md) · [The build system’s own lifecycle](game/build-system-sdlc.md) · [AWS: Ensuring rollback safety](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) · [Google SRE: Canarying releases](https://sre.google/workbook/canarying-releases/)

**Source trail:** [Validation of build worker images](sources/workers.md)

<!-- AUTHOR NOTES: Synthetic circular dependency. No claim that an independent deployment path is sufficient for recovery of mutable state. -->
