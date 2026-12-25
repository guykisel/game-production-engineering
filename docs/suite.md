---
tags: [Worked example, Verification, Measurement]
---

# Why did the suite get flakier if no test changed?

> [!WARNING]
> **Generated draft · needs rewrite**

Did any individual test get less reliable, or are there more chances for one to go wrong? Compare the number of checks per run and look for shared failures, such as several tests losing the same backend.

Imagine every test has a 0.1% chance of failing spuriously on a good candidate. Each result is independent and one failure turns the whole run red.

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

**Source trail:** [What does the test see?](sources/tests.md)

<!-- AUTHOR NOTES: Model independent false alarms on a correct candidate, not the probability of product defects. Round to one decimal point. -->
