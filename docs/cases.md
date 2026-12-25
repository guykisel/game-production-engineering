# Troubleshooting and worked examples

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/cases.md)</span>

The questions below link to individual examples and diagnostic procedures. These are hypothetical cases. The numbers illustrate a mechanism or a decision, not benchmarks for a studio.

## What can I check first?

| What you see | First check |
| --- | --- |
| My change is missing from the game | [Check whether the running version contains it.](working/builds.md#is-my-change-in-the-build) |
| A failed check points to my scene | [Did the check actually examine the scene?](working/blocked.md) |
| Players still report a fixed problem | [Compare availability and earlier player actions.](working/release-notes.md#when-reports-continue-after-release) |
| The console still shows yesterday’s art | [Compare the launched package and mounted content](game/stale-content.md) before clearing a cache. |
| A playtest is about to start on a fallback build | [Can this version answer today’s question?](playtest.md#before-the-session) |
| The C++ build looks slow | [Would a faster compile get anyone an answer sooner?](game/profiling-builds.md) Compare step timings and overlap. |
| A job is waiting while machines sit idle | [Which workers can actually run it?](game/build-farms.md) |
| The hit rate rose but builds got slower | [Check whether all the workers still query the cache](cache-coverage.md). |
| A cache hit takes longer than rebuilding | [Compare transfer and unpacking time with local work](slow-hit.md). |
| Packaging failed with a missing file | [Check which output the job requested](practice/build-failure.md) before rebuilding it. |
| The build failed but Sentry has no event | [Check which tool started and what it could report](game/failure-events.md#a-failed-job-with-no-event). |
| A test passes on retry | [What changed between attempts?](flaky.md) Keep the first failure. |
| A fresh install skips the tutorial | [Check the account and saved profile](game/new-player.md), not just the device. |
| Two players see different things | [Check what the second client observed](game/multiplayer-tests.md), not just server state. |
| The QA shift has started but nobody can play | [Check what testing can still go ahead](qa-shift.md) while waiting for the candidate. |

## Playtests and feedback

- [What counts as a successful playtest build?](playtest.md)
- [Where does the feedback loop actually end?](loop.md)
- [Can a faster build leave throughput unchanged?](flow.md)
- [Why can a build queue grow before the farm is full?](queue.md)
- [When does batching make failures harder to own?](batch.md)

## From edit to playable artifact

- [What has to happen before a change is playable?](artifact.md)
- [When is a worker actually ready?](workspace.md)
- [Which work actually controls the finish time?](path.md)
- [Would another build worker save this playtest?](workers.md)
- [When is it safe to reuse an artifact?](cache.md)
- [The cache hit rate went up. Why did builds get slower?](cache-coverage.md)
- [When a cache hit costs more than a miss](slow-hit.md)
- [When can someone new make their first verified change?](onboarding.md)

## Trust and operations

- [What keeps a working pipeline working?](service.md)
- [The tool merged cleanly. Why is the animation a hundred times too small?](tool-merge.md)
- [The rollback job needs the build server that just broke](rollback.md)
- [What did the green retry prove?](flaky.md)
- [What can an agent infer from the failure records?](agent-triage.md)
- [How much time went into a failure that never became a ticket?](hidden-work.md)
- [When does a failure become actionable?](diagnosis.md)
- [Should a bot revert the suspected change?](game/backout.md)
- [When is an internal failure an incident?](incidents.md)
- [What changes between a prototype and a dependable release?](release.md)
- [Why does recovery keep displacing prevention?](toil.md)

## Measurement and investment

- [How do you follow a change across tools?](trace.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [When is waiting actually expensive?](attention.md)
- [What would make another week of engineering worthwhile?](value.md)
- [When should we stop optimizing?](margin.md)
- [When should teams share the machinery?](sharing.md)

## Verification and agents

- [But the build will catch that](build-will-catch-it.md)
- [What can we know before the build?](preflight.md)
- [Can this icon ship on the target?](rule.md)
- [Who checks the validator?](validation.md)
- [AI wrote the fix. How does it know it worked?](agent-feedback.md)
- [When should an agent’s advice become a rule?](automation.md)
- [Do more edits turn into more playable changes?](delivery.md)

## Flow and distributed work

- [Why is the build so slow after lunch?](capacity-ceiling.md)
- [We’re Just Moving the Bottleneck](bottleneck.md)
- [When do a hundred new workers become useful?](elastic.md)
- [Why did a five-minute fix take a day?](handoff.md)

## Measuring failures

- [Failure rates when no builds run](shutdown.md)
- [Did the build get worse when failures went up?](failure-rate.md)
- [Why did the suite get flakier if no test changed?](suite.md)
- [Can the dashboard improve while the work gets worse?](metrics-test.md)

## Cost transfers

- [What’s the return on cutting the build farm budget?](cost-cutting.md)
- [Who paid for the faster package?](cost-transfer.md)
- [The QA shift started. Where’s the build?](qa-shift.md)

## Reaching the player

- [Enough test kits, but a missed deadline](game/release-capacity.md)
- [When to leave a worker idle](game/farm-scheduling.md)
- [Two passes but no result for the handheld retry](game/test-reports.md)
- [The returning player test starts a new game](game/verification-maintenance.md)
- [Choosing tests for a changed icon](game/test-selection.md)
- [A fix that might miss the release train](game/release-trains.md)
- [Can friends still play together on patch day?](crossplay.md)
- [Is a staged rollout an A/B test?](rollout.md)
- [How big is a one-megabyte change?](patch-size.md)

## Production systems and responsibilities

- [The game studio as a factory](factory.md)
- [An import takes three seconds. Why does the preview take minutes?](practice/tool-fit.md)
- [Handoffs between production systems](arrows.md)
- [The development pipeline as an internal service](service-behind.md)

<!-- AUTHOR NOTES: Optional paths for readers who already know the underlying systems. -->
