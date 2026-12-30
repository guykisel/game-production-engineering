---
tags: [Explainer, Measurement, Builds, Playtesting]
---

# Measuring the path from main to playtest

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/assessment.md)</span>

Measure from a [change](../terms/change.md "This clock starts when the change reaches the shared branch, not at the first local edit.") reaching the main branch to confirmation that the intended version is playable. The fastest observed time describes only one change.

Use the missed sessions to check whether [additional capacity](../sources/investment.md#equipment-and-service-budgets) would have helped.

Compare [different starting events](../terms/start.md "Admission, pickup and compilation can each give a different start time.") and separate [effort from elapsed time](../terms/work.md).

## What telemetry is available?

Pick one change that made a session and one that missed it. Try to reconstruct both from existing records:

**Landed on main → requested → queued → started → packaged → installed → reached the intended content.**

- A [CI](../concepts/ci.md) history can give you job and step times. It can’t show a request that never reached CI. Compare it with mainline history.
- Use revision, attempt, package and content identifiers to [follow the change](../trace.md). Keep waits between jobs. Check that clocks agree before subtracting timestamps from different machines.
- If you have [OpenTelemetry spans](../concepts/traces.md), check which boundaries the trace crosses. Missing device evidence is still missing if the build has a thousand spans. A facilitator recording the loaded version and time can close that gap. For repeated sessions, have the game report the loaded version and time automatically. Check one report against what appeared on the device before relying on it.

Can the person investigating yesterday’s delay still access the records? Do samples include failures and cancellations? Record an unknown instead of treating a missing interval as zero.

## How often is main built?

Read the schedule, then check what ran. For each target, record the trigger, actual starts and completions, longest gap while changes were arriving, and time from landing to the first usable verdict. How old is the last known good playable build right now? Include nights or weekends if people depend on them.

Suppose 40 changes landed today. A fast check ran on every change, six integrated editor builds completed, and the console package ran once. All three teams can truthfully give different answers about build frequency.

Check a content-only edit and a change that was superseded. Did the next batch include them? A passing batch tests the combined state. It doesn’t give each intermediate revision an independent verdict.

## How soon can someone play?

For an eligible change, start when it lands on main. Stop at the first verified opportunity to play the intended change on the named target. Record actual session start separately if scheduling matters. If the goal is a full multiplayer session, one ready device isn’t enough.

Suppose ten eligible changes landed last week. By the review cutoff, eight had reached the target in **6, 7, 8, 9, 11, 14, 25 and 40 minutes**. One had no qualifying build. One had a package but no launch record.

| Question | Answer for this example |
| --- | --- |
| What’s the fastest we’ve observed? | 6 minutes. That’s not a theoretical minimum or a guarantee. |
| What’s typical among confirmed arrivals? | Median 10 minutes, averaging the middle values 9 and 11. |
| How many are confirmed within 15 minutes? | 6 of all 10 eligible changes, not 6 of 8. |
| How bad can it get? | 40 minutes was the slowest confirmed arrival. Two changes still lack a confirmed arrival. |

For a lower bound, add up the unavoidable work along the [longest prerequisite chain](../path.md) using defensible minimum durations. Don’t add overlapping stages or assume the fastest stages from incompatible builds can happen together.

Separate warm code edits from full [cooks](content-builds.md) before comparing weeks. To choose what to improve, ask [whether a faster compile would change the outcome](profiling-builds.md).

[Maturity matrix](../maturity.md) · [Evidence and limits](../sources/maturity.md) · [Playtest build readiness](../playtest.md)

<!-- AUTHOR NOTES: Synthetic cohort, no claim that these timings are benchmarks. -->
