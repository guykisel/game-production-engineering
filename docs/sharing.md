---
tags: [Worked example, Economics]
---

# Shared and project-specific production tools

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sharing.md)</span>

Teams can share implementation and maintenance costs without sharing every rule, configuration or release decision.

For example, each team in a [multi-title studio](terms/studio.md) needs a small tool to verify package contents. Separate versions cost two days per team. A shared one costs five days for the first team and half a day for each additional team.

| Teams | Separate tools | Shared tool |
| --- | ---: | ---: |
| 1 | 2 days | 5 days |
| 3 | 6 days | 6 days |
| 5 | 10 days | 7 days |

At five teams, three days of extra coordination would use up the savings. One option is to share the package reader and let each team decide which contents are required.

## Background

[Operating a game pipeline](game/operations.md) · [Integrating game changes](game/integration.md) · [Economies of scale](concepts/scale.md) · [Team Topologies](concepts/team-topologies.md)

## Related questions

- [What changes between a prototype and a dependable release?](release.md)
- [Why does recovery keep displacing prevention?](toil.md)
- [When should we stop optimizing?](margin.md)

<!-- AUTHOR NOTES · Decision · proposed, not copy
Does the team paying for reuse receive enough of its benefit?

- Separate a common interface, shared operation, local implementations and mandatory approval. Compare recurring ownership, upgrades and exceptions as well as creation.
- If benefits accrue elsewhere, local decisions can be rational yet costly together. Preserve a path to change the shared component.
- Synthetic: Independent fixes cost 2 days per team. Shared costs 5 for the first team plus 0.5 per additional adopter. Tie at 3; at 5 teams save 3 days before ongoing costs.
- Push back: One-off use or dissimilar needs can favor local ownership. Central queues and common failures can erase savings. A reusable example may suffice.
- Check: Would the next toolchain upgrade require one fix or five? Count support and wait for the last team to migrate.
- Figure idea: Table for 1, 3 and 5 teams; separate who pays from total effort.

Source leads (verify before citing):
- OpenStax · Principles of Economics 3e §7.5: Long-run average cost, scale and diseconomies.
  https://openstax.org/books/principles-economics-3e/pages/7-5-costs-in-the-long-run
- Coase · Nobel lecture (1991): Costs of coordination; an analogy for internal team boundaries.
  https://www.nobelprize.org/prizes/economic-sciences/1991/coase/lecture/
- Hodgson · How platform teams get stuff done (2023): Collaboration and adoption strategies depend on product maturity.
  https://martinfowler.com/articles/platform-teams-stuff-done.html
- Gu · Multi-title production pipeline (GDC 2025, abstract): Standard conventions and data exchange across titles, not comparative ROI.
  https://gdcvault.com/play/1035373/Streamlining-Game-Development-Building-a
- DORA · Platform engineering (2026): Productivity and delivery outcomes can diverge; not a causal staffing study.
  https://dora.dev/capabilities/platform-engineering/
-->
