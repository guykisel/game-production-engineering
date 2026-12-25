---
tags: [Worked example, Measurement, Builds]
---

# What math helps a build engineer?

> [!WARNING]
> **Generated draft · needs rewrite**

“The median build went from three minutes to seventeen.” Did a step get slower? Did more people start running the long build? Or did some of the short jobs disappear from the report?

Start with **statistics**. Before drawing conclusions about a build system, find out which operations generated the observations, which are missing and how much they vary.

## A fourteen-minute regression with no slower builds

Suppose each day has 100 builds. Every quick build takes three minutes and every full build takes seventeen.

| Day | Quick | Full | Median | Mean |
| --- | ---: | ---: | ---: | ---: |
| Monday | 51 | 49 | 3 min | 9.86 min |
| Tuesday | 50 | 50 | 10 min | 10 min |
| Wednesday | 49 | 51 | 17 min | 10.14 min |

Tuesday’s median averages the two middle observations. Nobody waited ten minutes. The median is valid without a normal distribution. It just doesn’t describe either group well. Plot the observations, then ask why the [mix changed](../mix.md). An unnecessary full rebuild is a real regression even if full builds are as fast as ever.

## Which question did the outlier answer?

Nine jobs take ten minutes each. One gets stuck for six hours. That job accounts for 360 of 450 elapsed job-minutes, or **80%**. If it held a worker throughout, that’s also 80% of the worker time in this sample.

Separate it when estimating routine duration. Keep it when investigating lost capacity. If it never finished, would your report even include it? Inspect the timeline before deciding whether a strange value represents a bad clock, an experiment, an outage or a failure you can prevent.

## What else is worth learning?

- **Graph theory.** Compilation takes 12 minutes and a cook takes 18, running independently in parallel. Packaging waits for both. Cutting compilation to six saves work but doesn’t start packaging earlier. Trace the [dependency graph](../concepts/build-graph.md) and the [critical path](../concepts/critical-path.md).
- **Probability.** How can individually reliable tests produce an unreliable [suite](../suite.md)? Which failures share a cause?
- **Queueing.** Why does a worker pool that handles the daily volume [fall behind after lunch](../capacity-ceiling.md)?
- **Economics.** How often must an improvement help to [pay back its cost](../value.md)?

[Check the data](../practice/evidence.md) · [Rank retry costs](retries.md) · [The discipline](index.md)
