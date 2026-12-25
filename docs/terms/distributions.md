---
tags: [Reference, Measurement]
defines: [distribution, mean, median, percentile, p95, variance, standard deviation]
---

# Distributions, averages and percentiles

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/distributions.md)</span>

A **distribution** describes which values occur and how often. An average compresses that information into one number. To choose a number, start with the decision: estimating total worker time, describing a typical wait and promising a deadline are different tasks.

## Twenty build requests

Suppose 18 requests took two minutes each, one took ten minutes and one took 54. All 20 finished.

| Summary | Calculation | Result |
| --- | --- | --- |
| Arithmetic mean | Add all durations and divide by 20. | 5 minutes |
| Median | Average the 10th and 11th values in sorted order. | 2 minutes |
| 95th percentile (p95), nearest-rank convention | Take the value at position 19, counting from one. | 10 minutes |
| Maximum | Take the last value. | 54 minutes |

A **percentile** describes a position in the sorted observations. For nearest rank, multiply the fraction by the count and round up. Software can instead interpolate between positions. With so few observations, check the method and the individual slow runs before comparing dashboards.

**Variance** measures spread using squared distances from the mean. **Standard deviation** is its square root, in the original units. Twenty runs taking exactly five minutes would have the same mean and zero variance. They would make very different promises possible.

## A deadline is often easier to count

For a deadline of ten minutes **or less**, 19 of 20 finished on time. For **under** ten minutes, only 18 did. If two additional requests never started, a report based on completed runs still says 19 of 20. If both missed the deadline and were eligible, the service delivered on time for 19 of 22 requests.

Report the time window, request count, exclusions and [mix of work](../mix.md). A p95 from 20 requests is a description of those requests, not a guarantee for the next one. Don’t average team percentiles to obtain the combined percentile. Combine observations or compatible histograms.

[Build farm measurements](../game/indicators.md) · [Checking a table of results](../practice/evidence.md)

## References

- [NIST: Percentile calculation methods](https://www.itl.nist.gov/div898/handbook/prc/section2/prc262.htm)
- [NIST: Measures of scale](https://www.itl.nist.gov/div898/handbook/eda/section3/eda356.htm)
- [Prometheus: Aggregation across observations](https://prometheus.io/docs/practices/histograms/)
