---
tags: [Worked example, Economics]
---

# Break-even analysis for engineering time

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/value.md)</span>

An improvement pays back its cost in engineering time once the useful work it saves covers implementation and upkeep.

Suppose a better diagnostic costs twelve engineer-hours to build and maintain this quarter. Each time it helps, somebody spends fifteen fewer minutes investigating.

**It takes 48 useful diagnoses to break even** on equally valued hours. At 24 you’re six hours behind. At 72 you’re six hours ahead.

Count investigations, not log messages. A thousand copies of one error might represent one person debugging one issue. And if an earlier answer rescues a scheduled session, the value of that session is missing from this calculation.

[Try different costs and savings](decision.md#try-the-numbers) before committing the time.

Compare annual costs with [minutes of useful time per person per day](sources/investment.md#the-next-investment).

## Background

[A paid QA shift without a working build](qa-shift.md) · [The return on cutting costs](cost-cutting.md)

[Operating a game pipeline](game/operations.md) · [Integrating game changes](game/integration.md) · [Marginal analysis](concepts/marginal.md)

## Related questions

- [When should we stop optimizing?](margin.md)
- [When is waiting actually expensive?](attention.md)
- [How do you follow a change across tools?](trace.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
Which assumption changes the next investment decision?

- Compare feasible alternatives over a stated horizon. Use comparable units for incremental benefit, upkeep and the best displaced work. Do not count the same staff cost twice.
- Use a switching value, not a guessed ROI. Distinguish avoidable time from time merely relocated. Some safeguards are obligations, not a financial bet.
- Synthetic: A diagnostic improvement costs 12 engineer-hours including quarterly upkeep. Each qualifying recovery saves 15 active minutes. Break-even: 48 independent recoveries that quarter; at 24 lose six hours, at 72 gain six.
- Push back: Equal-value hours, no later effects and no offsetting burden are assumptions. If one event blocks a deadline, time arithmetic alone may mislead.
- Check: Sample actual opportunities and likelihood of a useful earlier response. Would any credible value change the decision? If not, stop estimating.
- Figure idea: A three-row table. Reserve the curve for the marginal investment page.

Source leads (verify before citing):
- HM Treasury · The Green Book (2026): Sensitivity analysis and switching values, not studio-specific weights.
  https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026
- Jaspan · Measuring Engineering Productivity (2020): Triage: which decisions can change, and who can act?
  https://abseil.io/resources/swe-book/html/ch07.html
-->
