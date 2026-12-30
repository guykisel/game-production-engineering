---
tags: [Explainer, Operations]
---

# Operating a game pipeline

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/operations.md)</span>

Start with [what people depend on](../service-behind.md). “QA can install the right build by nine” gives the team something to check even on days when the scheduler reports no errors.

Check what the pipeline delivers, whether people can [use the result](pipeline-usability.md) and [how much work keeps it running](../hidden-work.md "Count operator attention separately from the hours a machine stays busy."). Compare that effort over time. A team can meet every deadline by spending progressively more of each week on recovery.

A pipeline has several users with different deadlines. An artist may need to preview one asset while the editor is open. A test group may need twenty machines ready at the start of a session. A [release](../terms/release.md) team may need to reproduce an older build.

For the test group, a possible measure is **scheduled sessions with the requested version installed on all required devices by start time, divided by eligible scheduled sessions**. Decide in advance how cancellations and late requests count.

That measure is useful even when different teams own the build, distribution and device setup. It tells them when to investigate together. Agree on who follows a missed session across all three steps. It won’t tell them which component failed.

See also: [operating the game itself](../terms/operations.md) and [describing the workload](../terms/workload.md).

[Assess the workflow](../maturity.md) · [From main to playtest](assessment.md) · [Live access and credentials](live-access.md)

[Planning for interruptions and small fixes](../role/operations.md)

## Foundations

[The build system’s own lifecycle](build-system-sdlc.md) · [Measuring a build farm](indicators.md) · [The live service behind the game](../service-behind.md)

[Service level objectives](../concepts/slo.md) · [Operational toil](../concepts/toil.md) · [Distributed traces](../concepts/traces.md)

## Further reading

- [Service objectives](https://sre.google/workbook/implementing-slos/)
- [Operational toil](https://sre.google/sre-book/eliminating-toil/)

## Worked examples

[Maintenance of production pipelines](../service.md) · [Incident response for internal services](../incidents.md) · [Recurring recovery work and prevention](../toil.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
