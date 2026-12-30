---
tags: [Reference, Measurement, Operations]
defines: [event, log, metric, instrumentation, correlation ID, sampling]
---

# Logs, events and metrics

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/signals.md)</span>

An **event** is something that happened, such as a package installation finishing. A **log** is a [record](record.md "One installation can leave entries in several logs.") of activity. A **metric** is a measurement, such as the number of completed installations per hour. **Instrumentation** is the code or configuration that makes observations available.

## One installation, several observations

A launcher requests a package at 09:00. The device confirms installation at 09:03. The game opens at 09:08.

- A log entry could record the package, device type, time and installation result.
- A duration metric could record three minutes from request to installation. A metric ending at launch would record eight minutes.
- A [trace](../concepts/traces.md) could show the requests that connected the launcher, download service and installer. A **correlation ID** is a shared identifier used to find related records. An ID by itself doesn’t tell you which operation caused another.

These categories overlap. OpenTelemetry represents events as a kind of log record. A team can also derive metrics from logs. Keep individual request IDs out of [metric labels](../game/telemetry-cardinality.md) when they would create a new series per request.

## When nothing arrived

If someone says “the agent stopped,” check whether they mean the [telemetry collector](agent.md#telemetry-agent "The game can keep running while its reports stop arriving.") or the program it observes.

**Sampling** records or retains only some observations. If only a sample of launches is kept, a missing launch record doesn’t establish that a player never started the game. A disconnected device or a failed upload can look the same.

Check the whole route with a synthetic installation. Can you find the expected event at the destination, connect it to the right request and interpret its time and units? Compare with an independent list of expected attempts. A chart based only on completions can’t count launches that never finished.

[Failure events](../game/failure-events.md) · [Workflow observability](../game/observability.md) · [Distributions and percentiles](distributions.md)

## References

- [OpenTelemetry: Signals and event representation](https://opentelemetry.io/docs/concepts/signals/)
- [Prometheus: Histograms and summaries](https://prometheus.io/docs/practices/histograms/)
