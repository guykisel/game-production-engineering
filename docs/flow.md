---
tags: [Worked example, Capacity, Measurement]
---

# Build latency and throughput

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/flow.md)</span>

A change can reduce the time each [build](terms/build.md#which-clock-measured-the-build "Follow one change through installation. The build step alone has a shorter clock.") spends in the system without increasing the number of builds completed per hour.

## Pipeline timeline for three changes

Three changes are ready. Each needs a [build](terms/build.md#what-did-build-mean "Here build is just the first stage. Testing and installation are timed separately."), a test and an install, in that order. A build worker, a test machine and a separate installation station can each handle one change at a time. They start as soon as the next change is ready. Nothing fails.

With two minutes per step, the first change takes **six minutes**. The second finishes at minute eight and the third at minute ten. At minute five, all three stations are busy on different changes.

## Try different stage times

Each letter represents one minute. Read across to follow a change or down to see what’s happening at the same time.

```text
Minute  1234567890  (0 = minute 10)
     A  BBTTII
     B    BBTTII
     C      BBTTII

B = Build   T = Test   I = Install
```

Cut just the build from two minutes to one. The first result arrives a minute sooner, but the next two still finish two minutes apart. They now spend time waiting for the test machine. With a continuous supply of changes, the pipeline can still finish **30 per hour** once it’s running.

Cut all three steps to one minute each and the first result arrives after three minutes. Another finishes every minute. That’s **60 per hour** once the stations are busy. A short run starting empty also has to allow time for the first result.

This [timing diagram](sources/capacity.md#diagrams-for-pipeline-throughput) assumes each station has its own resources. If testing and installation need the same device, they can’t overlap this way. Check the [actual handoffs](arrows.md) before using the numbers to plan a session.

## When submissions limit throughput

A farm finishes four changes an hour. Each change spends an hour and a half in the system on average. In steady state that puts six changes in flight on average.

Now suppose a faster compile cuts the average time to one hour, but the team still submits four changes an hour and all four pass. [Throughput](concepts/little.md) stays flat. Average work in flight falls to four.

The average time to a result fell without an increase in throughput. Counts need a consistent unit: splitting a build into twenty jobs can raise the reported jobs per hour without changing the number of verified changes.

## Background

[Pipeline throughput diagrams](delivery.md#pipeline-throughput-in-one-hour) · [Moving the bottleneck](bottleneck.md)

[Game build farms](game/build-farms.md) · [Integrating game changes](game/integration.md) · [Little’s law](concepts/little.md)

## Related questions

- [Why can a build queue grow before the farm is full?](queue.md)
- [When does batching make failures harder to own?](batch.md)
- [Did the pipeline improve, or did the workload change?](mix.md)

<!-- AUTHOR NOTES · Model · proposed, not copy
Which quantity improved: a job, a response time, or verified work per day?

- Use consistent units and system boundaries. Latency concerns one outcome; throughput counts completions per time; utilization concerns occupied capacity.
- In stable flow, mean work in progress = effective arrival rate × mean time inside. A relationship, not a prescription to keep every worker busy.
- Synthetic: Four verified changes per hour averaging 1.5 hours inside a stable system implies six changes in flight on average. Twenty jobs can belong to one change.
- Push back: An accumulating backlog, abandoned edits or mismatched start/end populations break the shortcut. Counting retries as new features changes the unit.
- Check: Reconcile admitted, completed, dropped and outstanding candidates. Can the same graph be drawn in jobs and in changes?
- Figure idea: Two counters beside one clock; small table preferable to an equation-only page.

Source leads (verify before citing):
- Larson & Odoni · Urban Operations Research §4.4: Little’s law and consistent system boundaries.
  https://web.mit.edu/urban_or_book/www/book/chapter4/4.4.html
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
-->
