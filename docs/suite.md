---
tags: [Worked example, Verification, Measurement]
---

# Suite size and intermittent failures

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/suite.md)</span>

A larger suite has more opportunities for an intermittent failure, even when each test keeps the same failure rate.

For example, every test has a 0.1% chance of failing spuriously on a good candidate. Each result is independent and one failure turns the whole run red.

The probability of a clean run is 0.999 multiplied by itself once per test. The chance of at least one false alarm is **1 − 0.999ⁿ** for *n* tests.

| Tests in the run | Chance of at least one false alarm |
| ---: | ---: |
| 1 | 0.1% |
| 10 | 1.0% |
| 100 | 9.5% |
| 500 | 39.4% |
| 1,000 | 63.2% |
| 5,000 | 99.3% |

Real tests share machines, fixtures and outages. If one failure takes down every test together, the independence calculation doesn’t apply. Look at which failures occur together before blaming the newest test.

[The green retry](flaky.md) · [False positives](concepts/precision.md) · [Meta: estimating test flakiness](https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/)

**Source trail:** [Observations available to automated tests](sources/tests.md)

<!-- AUTHOR NOTES: Model independent false alarms on a correct candidate, not the probability of product defects. Round to one decimal point. -->
