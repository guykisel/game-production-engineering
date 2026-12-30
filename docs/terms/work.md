---
tags: [Reference, Capacity, Measurement]
defines: [work]
---

# Work

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/work.md)</span>

One lighting edit occupies four workers for ten minutes each. The artist spends two minutes submitting it, works on something else, then spends three minutes reviewing the result. How much work was that?

- **Human effort:** five minutes of attention on the two named activities. Count any separate investigation too.
- **Machine use:** 40 worker-minutes of occupancy. That doesn’t mean every processor was busy throughout.
- **Elapsed time:** if the workers start together after submission and review follows immediately, 15 minutes from submission starting to review ending.
- **Work in progress:** during processing, one edit or four running jobs, depending on the [boundary](https://guykisel.github.io/knowledge/boundary/) and unit you chose.

Run those jobs one after another and the last review can finish after 45 minutes instead. The worker-minutes needn’t change. To decide whether to add machines, find the [critical path](../concepts/critical-path.md). To decide what to automate, look at [repeated human effort](../principles/work.md).
