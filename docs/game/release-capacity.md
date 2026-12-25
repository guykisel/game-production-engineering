---
tags: [Worked example, Capacity, Delivery, Economics]
---

# Release engineering capacity planning

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/release-capacity.md)</span>

Count the attempts that need a particular person, device or service **before the cutoff**. A team can have enough capacity for the week and still miss every Tuesday release.

## A two-hour verification window

Suppose three platform packages need 45 minutes each on the same kind of test kit. Allow for one repeat. Two compatible kits are available from 10 a.m. to noon.

- Demand: four runs × 45 minutes = **180 kit-minutes**.
- Supply: two kits × 120 minutes = **240 kit-minutes**.
- If all packages are ready at 10, two run first. At 10:45 the third and a repeat of a first-round run can start. Both finish at 11:30.

If the **third** package needs the repeat, the earliest finish is 12:15. The spare kit can’t repeat a test before the first result exists. This already assumes no time to investigate or rebuild.

Try the riskiest package first, start verification earlier, or secure a third compatible kit so all three initial runs can start together. Check whether earlier packages remain valid after later changes. If the only person authorized to accept the results is busy until noon, none of those changes solves the approval delay.

## Forecast the work that repeats

List [overlapping releases](release-trains.md), targets that actually need separate builds, expected attempts and work shared across targets. Include failed uploads, emergency changes and time to keep the release process working. Separate elapsed time, equipment occupancy and hands-on work.

Suppose automating a manual step takes 80 hours and costs 16 hours a year to maintain. It saves two person-hours per qualifying release. At 24 releases a year the net time recovered is 32 hours a year, so the initial work breaks even after **2½ years**. At eight releases a year the maintenance consumes all the time recovered. A required safety check or an otherwise impossible deadline may justify the work for another reason.

Compare that estimate with eliminating the step or reusing an existing result. Revisit it when the release schedule, support period or target mix changes. Use [internal delivery frequency](internal-delivery.md) for steps that run before every playtest.

[Scheduling a shared farm](farm-scheduling.md) · [Investment and opportunity cost](../value.md) · [Planning for overlapping responsibilities](../role/operations.md)
