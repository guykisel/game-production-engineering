---
tags: [Reference, Measurement]
---

# Goodhart’s law

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/goodharts-law.md)</span>

A measure that tracks something you care about can become less informative once people start optimizing for the measure itself.

Suppose a team is judged on the fraction of [CI](ci.md) jobs that pass. Moving unreliable checks out of the required suite can make that fraction go up. Did anyone fix the checks? Did more defects slip through? The pass rate alone can’t say.

Nobody has to act in bad faith. The target changed which jobs made it into the denominator.

[Goodhart’s law: history and formulations](https://en.wikipedia.org/wiki/Goodhart%27s_law) · [Test a KPI](../metrics-test.md) · [Turn off the farm](../shutdown.md)

<!-- AUTHOR NOTES: Paraphrase the principle. The familiar wording about targets is not a verbatim quotation of Goodhart’s original economic observation. -->
