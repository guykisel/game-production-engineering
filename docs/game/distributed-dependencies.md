---
tags: [Explainer, Systems, Operations]
---

# Network dependencies in game development

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/distributed-dependencies.md)</span>

An offline game can depend on network services during development, testing and distribution.

A level designer submits a change. An hour later, QA is still playing yesterday’s version. The build dashboard shows no failures. In fact, it shows no new build.

[How an event becomes a build job](../terms/automation.md) · [What a network timeout means](../terms/network.md)

Before looking at the compiler, check whether anyone asked it to run.

## Two different dependency graphs

A [build graph](../concepts/build-graph.md) might tell you that the level needs a particular texture. It probably won’t tell you who delivers the event that starts the build, or which service gives a tester permission to download it.

Trace the change from the designer’s desk to the test device. At each handoff, ask what evidence the **receiving side** has.

| The sender says… | What to look for next |
| --- | --- |
| Version control accepted the change | Did CI receive an event for that revision? |
| CI queued a job | Did an eligible worker claim it? |
| The worker produced a package | Can the distribution service retrieve that exact artifact? |
| The release was published | Can the QA account see it on the right channel? |
| Installation succeeded | Which version actually launched? |

One missing event can leave the rest of the system idle and apparently healthy. [GitHub’s October 2018 incident report](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) describes pausing webhook delivery during recovery. A pipeline that relies on those notifications has a dependency outside the [build farm](build-farms.md).

## What happens when the dependency comes back?

Suppose ten changes arrived during the interruption. For a preview of the latest level, one build might be enough. For a check promised on every submission, nine results would still be missing. Compare the revisions that needed work with the ones that actually got it.

You can have this problem with everyone in the same building, making a single-player game.

[Distributed development](distributed.md) · [Tracing a change](../trace.md) · [Network requirements for offline builds and releases](offline-builds.md) · [Handoffs between production systems](../arrows.md)

<!-- AUTHOR NOTES: The level scenario is synthetic. The incident documents notification delivery, not a specific game pipeline. Distinguish event-driven triggering from periodic reconciliation. -->
