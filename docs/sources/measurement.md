---
tags: [Reference, Economics, Measurement]
---

# Evidence for engineering investments

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/measurement.md)</span>

Costs and benefits can move between people and budgets. A lower infrastructure bill alone does not establish a net saving.

## Start with the switching point

HM Treasury’s [Green Book](https://www.gov.uk/government/publications/the-green-book-appraisal-and-evaluation-in-central-government/the-green-book-2026), under sensitivity analysis, asks how far an assumption would have to move before the preferred option changes. Borrow that question, not the public-sector valuation rules. In [the farm budget example](../cost-cutting.md), the uncertain quantity is displaced productive time, not raw queue time.

[FinOps unit economics](https://www.finops.org/framework/capabilities/unit-economics/) offers several denominators. Cost per machine-hour and cost per completed player-ready package can move in opposite directions. Neither tells you whether the next worker is worth buying.

## What can the dashboard actually see?

- [Implementing SLOs](https://sre.google/workbook/implementing-slos/) distinguishes an indicator’s specification from its implementation. “The tester can start” and “the archive uploaded” are different events.
- [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) discusses low-traffic services. A missed weekly playtest can matter even if there aren’t enough events for a useful short-window percentage.
- [DORA’s metric definitions](https://dora.dev/guides/dora-metrics/) tie change failure to deployments requiring intervention. A [preflight](../preflight.md) rejecting broken content is a different population.
- [The SPACE framework](https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/) argues against reducing developer productivity to one number. Ask whose work improved and who picked up another manual step.

**Unresolved:** What actually happens during a missed external QA window? The booked-shift example assumes a contract and fallback options. None of these sources establishes standard payment terms or how often a vendor can reassign staff.

## In the guide

- [Build farm savings and developer time](../cost-cutting.md)
- [Failure rates when no builds run](../shutdown.md)
- [Measuring a build farm](../game/indicators.md)
- [Delayed builds and QA schedules](../qa-shift.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
