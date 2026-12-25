---
tags: [Reference, Collaboration, Systems]
---

# Conway’s law

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/conways-law.md)</span>

Mel Conway argued that the ways people communicate constrain the designs they can produce. Look for places where a boundary between teams has become a boundary in the tools.

Suppose one group owns the editor and another owns build scheduling. Their only agreed interface takes a revision and a target. The scheduler supports incremental previews, but the editor has no way to request one.

Before changing the scheduler, ask how the two groups decide what the editor can ask for. Adding a field might be easy. Keeping its meaning consistent across versions takes ongoing agreement.

An interface between teams can be useful. The observation doesn’t tell you to merge the teams or predict a design from an org chart.

[Conway: How Do Committees Invent?](https://www.melconway.com/Home/Committees_Paper.html) · [Fowler’s discussion](https://martinfowler.com/bliki/ConwaysLaw.html) · [Handoffs between production systems](../arrows.md)

[Related essays on complexity and coordination](../sources/judgment.md)

<!-- AUTHOR NOTES: Organizational observation, not a formula. Keep the hypothetical separate from the original examples. -->
