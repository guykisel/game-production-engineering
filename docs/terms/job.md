---
tags: [Reference, Builds, Operations]
defines: [job]
---

# Job

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/job.md)</span>

A **job** is work a system can schedule. “The job failed twice” could mean two executions of one definition, or two different jobs created by one request.

## In the build service

Suppose a designer asks for a preview on desktop and handheld. The service schedules one job per platform. The handheld job loses its [worker](worker.md) and runs again. That’s one [request](request.md), two planned jobs and three attempts. A monitor counting attempts sees one failure in three. The designer might still get both previews on time.

In [GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), a job can contain a sequence of [steps](step.md). In [Jenkins](https://www.jenkins.io/doc/book/glossary/), the result of executing a job is called a [build](build.md). Check whether the link you received opens a definition, one execution or the latest result.

## Inside the game

[Unity’s job system](https://docs.unity3d.com/6000.0/Documentation/Manual/job-system-overview.html) schedules work inside a running program. If the main thread waits for animation jobs every frame, inspect the [frame timeline](game-loop.md). Adding a machine to the build farm won’t shorten that wait.
