---
tags: [Explainer, Measurement, Operations]
---

# Measuring a build farm

> [!WARNING]
> **Generated draft · needs rewrite**

Start with a decision. For preflight, it might be “Can I submit this change before the playtest cutoff?” A correct rejection can be as useful as a pass.

For a hypothetical **ten-minute feedback objective**, count eligible requests where the user asked for a check, before the scheduler accepts them. Group retries under the original request. Keep the clock running across retries.

| Question | Measure |
| --- | --- |
| Did work disappear? | Requested, admitted, superseded and still outstanding |
| Did an answer arrive? | Requests with a usable verdict within ten minutes ÷ eligible requests |
| Could it be trusted? | Audited false alarms and misses, with sample sizes and unknowns |
| What did it cost? | Compute per answered request, plus manual interventions |

Define exclusions before looking at the results. Audit correctness separately when ground truth arrives later. Segment by target and workflow. Don’t compare an experimental preflight with a release deployment as if they served the same purpose.

Choose a target by comparing the consequences of late or wrong answers with the cost of improving them. [Google SRE’s monitoring chapter](https://sre.google/sre-book/monitoring-distributed-systems/) includes incorrect responses among errors even when the request appears successful.

[Measuring commit to playtest](assessment.md) · [Failure terminology](../terms/failure.md) · [Goal–Question–Metric](../concepts/measurement.md) · [Turn off the farm](../shutdown.md) · [Testing a KPI](../metrics-test.md) · [Missing cache clients](../cache-coverage.md)

**Source trail:** [What would change the investment decision?](../sources/measurement.md)

<!-- AUTHOR NOTES: Hypothetical service target. Count demand independently, retain unknowns, and distinguish a delayed verdict from an incorrect one. -->
