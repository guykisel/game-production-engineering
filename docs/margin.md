---
tags: [Worked example, Economics]
---

# Marginal returns on optimization

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/margin.md)</span>

The value of the next improvement depends on the delay or resource constraint that remains after earlier changes.

The first week of optimization removed a redundant cook. The next proposal saves a few seconds on a compile that already finishes before the cook. The first week’s payoff tells you very little about the second.

Compare the next week with the best other use of that week. Suppose the compile improvement only pays for itself if it also frees enough capacity to shorten other builds’ queues. That’s a specific claim you can check.

The two curves below represent different estimates of that benefit. Neither is a measurement.

![Two hypothetical estimates of marginal benefit decline at different rates. At the same current investment the narrow estimate is below the cost of the next week, while the wider estimate is above it. Neither is an observation.](figures/investment.svg)

## Background

[Game build farms](game/build-farms.md) · [Operating a game pipeline](game/operations.md) · [Marginal analysis](concepts/marginal.md)

## Related questions

- [Is C++ compilation worth optimizing?](game/profiling-builds.md)
- [What would make another week of engineering worthwhile?](value.md)
- [When should teams share the machinery?](sharing.md)
- [Which work actually controls the finish time?](path.md)

<!-- AUTHOR NOTES · Model · proposed, not copy
Can a worthwhile project have a poor next increment?

- Use the next feasible slice, not average historical gains. In a smooth diminishing model compare marginal benefit and marginal cost. With totals maximize their difference, not their crossing.
- An inflection point is a curvature change, not the economic optimum. Costs and benefits must share a horizon and units.
- Synthetic: A first week removes redundant work. The next removes only a few seconds from a step off the critical path. A week on diagnostics could dominate both.
- Push back: Setup thresholds and complementary tools can make later increments worthwhile together. Don't infer a single studio curve or write off a bundle based on its first day.
- Check: What observation would move one estimate across the line? Which alternative is displaced?

Source leads (verify before citing):
- OpenStax · Principles of Economics 3e §12.4: Marginal cost and benefit in environmental policy. Transfer the method only.
  https://openstax.org/books/principles-economics-3e/pages/12-4-the-benefits-and-costs-of-u-s-environmental-laws
- HM Treasury · The Green Book (2026): Sensitivity analysis and switching values, not studio-specific weights.
  https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026
-->
