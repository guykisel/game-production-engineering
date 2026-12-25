---
tags: [Reference, Measurement, Capacity]
defines: [workload, game size, build size]
---

# Game size and production workload

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/workload.md)</span>

Source size, installed size and the amount of build work are different measures of scale.

[Compare workloads across game studios](../sources/studios.md#choosing-a-comparison) before estimating costs from headcount.

| Decision | Useful measures |
| --- | --- |
| Provision workspaces | Files and bytes needed for a clean sync, plus derived data |
| Speed up a cook | Affected assets per change, target variants, time per conversion |
| Size a worker pool | Jobs per peak hour, eligible workers, worker-minutes per job |
| Schedule installations | Package or patch bytes, devices, copies already present |
| Plan a release | Supported platform, region and version combinations that must be tested |

Suppose eight people submit four [cooks](../game/content-builds.md) an hour, each occupying a worker for 30 minutes. That’s two worker-hours of demand per hour. Two workers can just match the average. They have no spare capacity to catch up after a delay unless demand falls.

A team of eighty might share one nightly cook. [Headcount](size.md) alone puts the projects in the wrong order for this decision.

## Related reading

- [Queueing and utilization](../concepts/queueing.md)
- [Unreal Horde: build automation and worker pools](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-for-unreal-engine)
