---
tags: [Worked example, Measurement, Operations]
---

# How to eliminate build failures

> [!WARNING]
> **Generated draft · needs rewrite**

Turn off the build farm.

No more failed builds. No more compute spent retrying them. What got worse, and **where would it show up on the dashboard?**

Suppose 100 eligible preflight requests arrive through a separate intake service in each of two hours. In the first hour, 80 pass correctly and 15 correctly reject bad changes. Five workers fail without an answer. All 95 answers arrive within ten minutes of their requests.

| Measure | Farm running | Farm off |
| --- | ---: | ---: |
| Eligible requests | 100 | 100 |
| Completed runs, including errors | 100 | 0 |
| Red runs | 20 | 0 |
| Red runs ÷ completed runs | 20% | Undefined |
| Timely correct answers ÷ requests | 95% | 0% |

The second hour has no runs to divide by. It still has people waiting. If intake shuts down with the farm, demand may be unknown too. Look for evidence upstream rather than filling the gap with zero.

The fifteen rejections count as useful feedback. None produced a playable build. For a session deadline, [measure readiness instead](game/operations.md).

[Measuring a build farm](game/indicators.md) · [What failed?](terms/failure.md) · [Cost cutting](cost-cutting.md)

**Source trail:** [What would change the investment decision?](sources/measurement.md)

<!-- AUTHOR NOTES: Thought experiment only. No outage claim. Count requests outside the service being evaluated and distinguish avoidable spend from commitments. -->
