---
tags: [Explainer, Measurement, Operations, Economics]
defines: [cardinality, telemetry cardinality, high cardinality]
---

# Telemetry cardinality and cost

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/telemetry-cardinality.md)</span>

Keep the identity of a particular build available for investigation without making every build a separate metric series. **Cardinality** counts distinct values, or distinct combinations of values, in a specified population and time window.

## One metric, two ways to count

Suppose a farm records a count of completed tasks. Each of 500 runs in an hour executes four stages on three platforms, once per combination. Each task has one of two results: pass or fail. Ignore other labels for this example.

| Labels on the counter | Distinct series observed in the hour |
| --- | --- |
| Stage, platform, result | At most 4 × 3 × 2 = 24. Fewer if some combinations never occur. |
| Stage, platform, result, unique run ID | 500 × 4 × 3 = 6,000. Each run has just one result per stage and platform. |

Both versions observe the same 6,000 tasks. Multiplying by two again in the second row would count results that didn’t happen. If the run ID changes every hour, the set of series also keeps changing. Hashing the IDs doesn’t reduce the number of distinct values if they remain unique.

## Where to keep the context

- To compare failure rates, use a small set of stage, platform and result values. Count successful attempts as well as failures.
- To investigate one failure, link the run record to the [event or trace](failure-events.md). Keep the artifact ID, exact revision and requested path where a responder can retrieve them with appropriate access.
- If the path matters for reporting, consider a stable category such as `missing_bundle` on the metric. Keep the actual path in the diagnostic record only if permitted. Test that someone starting with a run ID can still find it.

The cost depends on the destination. [Prometheus](https://prometheus.io/docs/practices/naming/) creates a series for each distinct metric name and label combination. [Datadog’s custom metric accounting](https://docs.datadoghq.com/account_management/billing/custom_metrics/) also depends on the metric type. With [Metrics without Limits](https://docs.datadoghq.com/metrics/metrics-without-limits/), check ingested and indexed volumes separately. Removing a tag from the index doesn’t remove it from the data sent. The table above isn’t a bill estimate.

[Sentry error tags](https://docs.sentry.io/platforms/python/enriching-events/tags/) are searchable. [Custom context](https://docs.sentry.io/platforms/python/enriching-events/context/) is visible on an individual event. Neither distinction tells you how a metrics backend counts series. Event size, indexing and retention can still matter.

## Check a change before rollout

Compare the old and proposed labels on the same representative tasks. Include retries, temporary workers and a busy release window. Count actual combinations after the collector adds host or container labels. Check the backend’s usage report and try the investigations the fields were meant to support.

Look for lost detail as well as cost. The [OpenTelemetry metrics SDK specification](https://opentelemetry.io/docs/specs/otel/metrics/sdk/) describes an overflow aggregation marked `otel.metric.overflow=true`. When that mechanism applies, the overall count can survive while the breakdown by platform disappears. Check the installed SDK and exporter before relying on it.

[Workflow observability](observability.md) · [Build farm measurements](indicators.md) · [Instrumentation research](../sources/failures.md#brown-builds-and-game-engines)
