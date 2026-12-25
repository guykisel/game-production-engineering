---
tags: [Worked example, Capacity, Playtesting]
---

# Worker capacity and playtest deadlines

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/workers.md)</span>

An extra [worker](terms/worker.md) can reduce queue time. It does not reduce the time a job spends running. In this example, two builds enter the queue at 1:40 for a 2:00 playtest. Each would normally take 30 minutes including the wait.

- **A** waits 18 minutes and runs for 12. Starting immediately gets it there at 1:52.
- **B** waits two minutes and runs for 28. Starting immediately gets it there at 2:08.

Only A can make it by starting sooner. Even A has just eight minutes left for distribution and installation. If that usually takes ten, the group needs another plan.

![Illustration. Both changes are ready to submit at 1:40 for a 2 pm playtest. A waits 18 minutes, then runs for 12. B waits 2 minutes, then runs for 28. Without waiting A would finish at 1:52; B would still finish at 2:08.](figures/playtest.svg)

## Background

[Game build farms](game/build-farms.md) · [Playtest builds](game/playtests.md) · [Critical path](concepts/critical-path.md)

## Related questions

- [When is a worker actually ready?](workspace.md)
- [Which work actually controls the finish time?](path.md)
- [What would make another week of engineering worthwhile?](value.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
Can eliminating queueing alone recover the deadline?

- Between 1:40 and 2:00 there are 20 minutes. Bound the best case by removing only the wait a ready worker could eliminate.
- Distinguish starting sooner from parallelizing execution. This example assumes build output is immediately usable.
- Synthetic: A waits 18 then runs 12; B waits 2 then runs 28. Both arrive at 2:10. No queue yields 1:52 and 2:08. A needs at least ten minutes recovered.
- Push back: Capacity cannot remove a prerequisite wait. B may still benefit from splitting work; additional workers may improve fleet throughput.
- Check: Classify eligible waiting, preparation, required chain, delivery and install. Was a prepared compatible worker actually the missing resource?

Source leads (verify before citing):
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
- Bazel · JSON trace profile: Inspect slow actions and critical paths. Tool example, not an engine recommendation.
  https://bazel.build/advanced/performance/json-trace-profile
- Larson & Odoni · Urban Operations Research §4.6.1: Single-server model and steady state, not a production forecast.
  https://web.mit.edu/urban_or_book/www/book/chapter4/4.6.1.html
-->
