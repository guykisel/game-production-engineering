---
tags: [Worked example, Economics, Collaboration]
---

# Costs transferred between teams

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/cost-transfer.md)</span>

Faster packaging can move work to another team. The comparison needs to include that work as well as the time saved.

Suppose removing a step saves five machine-minutes per package. The step used to select the right content set. Now six testers each spend two minutes selecting it by hand.

- The farm records **five fewer machine-minutes**.
- The test group spends **twelve more person-minutes**.
- If everyone starts together, the manual step adds **two elapsed minutes**.

You can’t subtract the three numbers. They measure different things. If selection happens after packaging and the removed step was on the [critical path](concepts/critical-path.md), the session could even start three minutes earlier.

Maybe those three minutes save a playtest. Maybe manual selection produces a week of reports against the wrong version. Ask the people doing the extra step before declaring the change a win.

[Unit cost and cost transfer](concepts/unit-cost.md) · [Critical path](concepts/critical-path.md) · [The factory](factory.md)

<!-- AUTHOR NOTES: One candidate, six devices, no rework. Note when the change could be worth making. -->
