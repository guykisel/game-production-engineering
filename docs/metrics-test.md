---
tags: [Worked example, Measurement, Verification]
---

# Limits of dashboard metrics

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/metrics-test.md)</span>

A useful performance indicator should distinguish a better outcome from a change in what gets counted. A lower failure count can simply mean fewer checks ran.

| Indicator improves | One possible explanation | Check alongside it |
| --- | --- | --- |
| Fewer failed runs | Fewer requests reached a worker | Eligible demand and unanswered requests |
| Higher [pass rate](game/test-reports.md#three-pass-rates-for-one-candidate "Counting only the last attempt can hide a failure and a missing device.") | A useful test was removed | Defects found later |
| Shorter queue | People wait before admission | Request-to-answer time |
| More jobs finished | Each change now creates more jobs | Verified changes |
| Faster recovery | The same failure repeats | Recurrence and people interrupted |
| Lower cloud bill | Work moved to local machines | User effort and time to a usable result |

Try the reverse too. A new check might catch a real problem that used to reach QA. A [higher failure rate](failure-rate.md) could be the outcome you wanted.

[Goodhart’s law](concepts/goodharts-law.md) · [Goal, question, metric](concepts/measurement.md) · [The farm is off](shutdown.md)

<!-- AUTHOR NOTES: Pair each metric with a plausible blind spot, not a universal scorecard. Avoid implying deliberate gaming. -->
