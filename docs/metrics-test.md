---
tags: [Worked example, Measurement, Verification]
---

# Can the dashboard improve while the work gets worse?

> [!WARNING]
> **Generated draft · needs rewrite**

Before adopting a key performance indicator (KPI), try to improve it on paper while making the customer’s day worse. Then ask which observation would reveal the difference. Could the number improve by dropping slow requests or skipping a check that catches real defects?

| Indicator improves | One possible explanation | Check alongside it |
| --- | --- | --- |
| Fewer failed runs | Fewer requests reached a worker | Eligible demand and unanswered requests |
| Higher pass rate | A useful test was removed | Defects found later |
| Shorter queue | People wait before admission | Request-to-answer time |
| More jobs finished | Each change now creates more jobs | Verified changes |
| Faster recovery | The same failure repeats | Recurrence and people interrupted |
| Lower cloud bill | Work moved to local machines | User effort and time to a usable result |

Try the reverse too. A new check might catch a real problem that used to reach QA. A [higher failure rate](failure-rate.md) could be the outcome you wanted.

[Goodhart’s law](concepts/goodharts-law.md) · [Goal, question, metric](concepts/measurement.md) · [The farm is off](shutdown.md)

<!-- AUTHOR NOTES: Pair each metric with a plausible blind spot, not a universal scorecard. Avoid implying deliberate gaming. -->
