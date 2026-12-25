---
tags: [Explainer, Systems, Operations]
---

# The development pipeline as an internal service

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/service-behind.md)</span>

Automating a nightly build answers “How do we make a build?” Once QA plans its mornings around that build, someone also needs to answer “Will the right version be ready tomorrow?”

**Operations** is the ongoing work of providing a service people rely on. That includes ordinary days when nothing breaks. Even a studio making an offline game may run build machines, store packages, manage access and keep test devices ready. This is separate from [LiveOps for players](terms/operations.md).

An internal launcher is a production service for the people who rely on it. Its updates can follow a different schedule from [the builds it delivers](game/internal-delivery.md).

## Operations after the nightly build is automated

Suppose the team promises QA an installable build by 9 a.m. each workday.

| What changes | Work the service now needs |
| --- | --- |
| Each night leaves another package in storage. | Decide which versions QA needs for comparisons, check available space and remove copies that are safe to delete. |
| A second test group joins. | Arrange access and check whether both groups can install before nine. |
| An update requires a new toolchain. | Try it on a replacement worker while the current one can still produce builds. |
| No package appears overnight. | [Detect the missed delivery](game/alerting.md), tell QA what’s available and check whether the fallback contains the fix under test. |
| Daily testing ends. | Find out who still needs old versions for patches or bug reports before retiring the nightly job. |

## Who does the work?

A small team might rotate a morning check. Another might buy a hosted service. The provider may replace a failed machine, but someone on the project still needs to know whether yesterday’s version is useful to QA.

A dedicated operations team and [overnight staffing](role/operations.md) are separate decisions. If a morning check leaves enough time to recover, waking someone at night may buy nothing. If recovery takes three hours, a check at 8:30 can’t protect a 9 a.m. start.

Ask who will notice a missed build, who can restore it and which planned work will move if recovery takes the morning. If nobody has time for those tasks, find out [who does them anyway](hidden-work.md) or agree on a smaller commitment.

## Changes in demand

Adding a platform can change those requirements. Two builds that meet their deadlines in isolation can miss a session when they compete for the same devices.

The team operating the service tracks missed sessions and plans for recovery. Changes in demand can require more devices or a different schedule.

[Readiness and retirement guidance](sources/capacity.md#operating-a-service-over-time) · [Pipeline operations](game/operations.md) · [Player-facing live services](terms/operations.md) · [Service objectives](concepts/slo.md) · [Handoffs between production systems](arrows.md)

<!-- AUTHOR NOTES: The analogy concerns recurring operational responsibility. Don’t imply that every pipeline needs a dedicated team or continuous staffing. -->
