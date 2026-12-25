---
tags: [Worked example, Workspaces, Capacity]
---

# Worker readiness and setup time

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/workspace.md)</span>

A worker that starts later can finish earlier if it already has the required files and tools.

A [fresh worker](terms/clean.md) can take a job immediately. It needs 16 minutes to prepare the workspace and 12 to run the job. A compatible worker with the inputs already present will be free in six minutes.

With no overlap, **starting now finishes in 28 minutes; waiting finishes in 18**.

The second estimate depends on those inputs still being usable. If the new job changes the toolchain and invalidates them, the advantage may disappear. Compare time to result before rewarding a scheduler for short queues.

## Background

[Game workspaces and derived data](game/workspaces.md) · [Game build farms](game/build-farms.md) · [Build caches](concepts/cache.md)

## Related questions

- [Would another build worker save this playtest?](workers.md)
- [When is it safe to reuse an artifact?](cache.md)
- [When can someone new make their first verified change?](onboarding.md)

<!-- AUTHOR NOTES · Domain · proposed, not copy
Why might an idle machine not shorten the queue?

- Distinguish provisioned, eligible, synchronized and ready. Platform support, tools, source state, storage and warmed inputs all matter.
- A clean workspace reduces contamination risk. Reusing one can skip substantial transfer. Specify the required state rather than treating either as inherently correct.
- Synthetic: A fresh worker needs 16 minutes to prepare; a compatible warm worker becomes free in 6. Both execute in 12. If exclusive, waiting for the latter finishes 10 minutes earlier.
- Push back: Reusing stale state risks correctness. Extra workers may help later jobs even if they do not rescue this one. First-time local setup is a different population.
- Check: Separate cold starts from warm runs; record preparation, source sync and remaining work, including unsuccessful first setup attempts.
- Figure idea: Compare assignment-to-ready with ready-to-result, same unit and start time.

Source leads (verify before citing):
- Epic · Horde build automation (UE 5.9): Graphs, pools, workspaces and artifact transfers; describes capabilities, not results.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine
- Epic · Automation Test Framework (UE 5.9): Test design guidance on ordering, parallelism and cleanup.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine
- Bazel · Remote caching: Action inputs, outputs and environment; sharing limitations.
  https://bazel.build/remote/caching
-->
