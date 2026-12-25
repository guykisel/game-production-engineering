---
tags: [Worked example, Builds]
---

# Critical path in a game build

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/path.md)</span>

Shortening [compilation](game/code-builds.md) may leave packaging time unchanged when packaging also waits for a longer content [cook](game/content-builds.md).

Suppose preparation takes four minutes. Code then compiles in eight while content cooks in fifteen. Packaging needs both and takes another five.

Halve compile time and the package still finishes at minute 24. The compile already finished seven minutes before the cook. You’ve freed four minutes of worker time, which might help a different build.

There’s one assumption worth checking: does the compile compete with the cook for the same disk? If so, shortening one can change the duration of the other.

![Prepare for 4 minutes. Compile for 8 and cook for 15 in parallel. Package for 5. Total: 24 minutes.](figures/path.svg)

## Background

[Amdahl’s law](concepts/amdahls-law.md) · [Bottlenecks and constraints](concepts/constraints.md)

[Game code builds](game/code-builds.md) · [Game content builds and cooks](game/content-builds.md) · [Critical path](concepts/critical-path.md)

## Related questions

- [Should we spend a week speeding up C++ builds?](game/profiling-builds.md)
- [Would another build worker save this playtest?](workers.md)
- [When is it safe to reuse an artifact?](cache.md)
- [Can a faster build leave throughput unchanged?](flow.md)

<!-- AUTHOR NOTES · Model · proposed, not copy
Is the most expensive step the first one to accelerate?

- For a fixed dependency graph with enough capacity, the longest mandatory chain bounds completion. Resource contention can stretch actual elapsed time.
- Compute both elapsed time and aggregate work. Parallel tasks consume capacity even if they have slack.
- Synthetic: After 4 minutes preparing inputs, compile takes 8 and content takes 15 in parallel, then package takes 5. Earliest finish 24. Halving compile saves four worker-minutes and zero elapsed minutes.
- Push back: If tasks compete for storage, shortening one can help another. Once the longest chain changes, recompute rather than adding predicted savings.
- Check: Check timestamps, blocking edges and resource waits. Which downstream start would move if this step disappeared?

Source leads (verify before citing):
- Bazel · JSON trace profile: Inspect slow actions and critical paths. Tool example, not an engine recommendation.
  https://bazel.build/advanced/performance/json-trace-profile
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
-->
