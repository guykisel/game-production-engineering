---
tags: [Reference, Measurement]
defines: [Goal–Question–Metric, GQM]
---

# Goal, question, metric

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/measurement.md)</span>

The **Goal–Question–Metric** approach starts with a decision or purpose. Derive questions from that goal, then choose measurements that can answer them.

- **Goal:** Give level designers time to fix a broken reference before the next playtest.
- **Question:** How often do they receive a correct diagnosis while they can still act on it?
- **Metric:** Fraction of eligible requests with a verified diagnosis before the cutoff, among requests later confirmed to contain that defect.

That last condition takes work. If you only investigate reported failures, you won’t know how many defects passed unnoticed. Sample passing changes too.

[Overview of GQM](https://en.wikipedia.org/wiki/GQM) · [Measuring engineering productivity](https://abseil.io/resources/swe-book/html/ch07.html) · [Build farm indicators](../game/indicators.md)

<!-- AUTHOR NOTES: Use a public measurement plan, not an anecdotal target. Distinguish a goal from the proxy chosen for it. -->
