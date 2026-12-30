---
tags: [Explainer, Measurement, Operations, Verification]
defines: [workflow observability, behavioral analysis]
---

# Observability of game production workflows

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/observability.md)</span>

A successful operation can still deliver the wrong [result](../terms/result.md "A successful processing step can still leave the designer looking at an old level."), arrive too late or require a workaround. **Observability** is the ability to tell what happened. Keep evidence from successful, failed and interrupted work so you can compare them.

Suppose a level designer selects **Preview on device**. The editor sends a request, a worker prepares the changed content and a device opens the level. The worker reports success before the device loads anything.

[Logs, events and metrics](../terms/signals.md)

## Different questions about the same preview

| Decision | Evidence to collect | What could mislead you? |
| --- | --- | --- |
| **Reliability:** Can the team depend on this path for a review? | Compare requests in the editor with confirmations that the device loaded the requested revision by the deadline. | Counting only jobs that started excludes requests lost before scheduling. |
| **Alerting:** Can someone intervene before the review? | Compare the time remaining with detection, response and recovery time. | An alert on failed jobs misses a job that [never started](alerting.md). |
| **Performance:** Where does the wait occur? | Time the queue, preparation, transfer and load. Measure request to first usable frame separately. | A fast failure can lower the average duration. Separate outcomes and inspect the slow end of the distribution. |
| **Optimization:** Would a faster cook help? | Check which operations overlap and which one finishes last. Verify the change on comparable previews. | Reducing work off the [critical path](../path.md) can save compute without shortening this wait. |
| **Behavior:** How do people use the preview? | Distinguish manual requests, automatic refreshes, cancellations and switches to another path. | A tool update can double event counts without changing what anyone chooses. |
| **Diagnosis:** Why did the wrong level open? | Compare the [input revision, package and loaded content](../trace.md). | A successful download doesn’t establish which copy the game opened. |

## Measuring reliability and performance together

In a synthetic trial, the editor records 100 eligible requests. The scheduler accepts 96. Workers report 94 successes. The device confirms the right revision within a minute for 82 requests and later for another seven. Five successful jobs have no device confirmation.

The workers reported success for **94 of 96 accepted requests**. The team can confirm a timely preview for **82 of 100 requests**. The five missing confirmations need investigation. They could reflect a broken reporting path, even if the preview worked. Report how many requests finished late or lack a verdict alongside the durations of completed previews.

## Testing an optimization

Suppose the device takes 40 seconds to start while a [cook](content-builds.md) runs for 30 seconds. Both start together. Transfer and loading take another ten seconds once both are ready.

The preview takes 50 seconds. Cutting the cook to 15 seconds still gives **50 seconds**. With a device already running, the same change reduces the wait from 40 to 25 seconds. Report how often each situation occurs before estimating the benefit. A shorter cook could also free the worker for someone else. Check [queue delays](../queue.md) separately.

## Behavioral analysis of development tools

After an editor update, manual preview requests fall by half. A new automatic refresh could have replaced those clicks. Designers might also have switched to a slower export path because preview shows [stale content](stale-content.md).

Check which versions actually ran, how many sessions had the feature available and which path produced a usable preview. Separate human actions from automatic retries. If the alternate path isn’t instrumented, ask a willing designer to [show a recent edit](../practice/investigate.md). An event sequence can reveal a switch without explaining the reason.

Use the least identifying data that answers the workflow question. Aggregate counts may be enough. A request ID can connect steps without a permanent personal identifier. Explain the purpose and limit access and retention. Click counts don’t measure an individual’s productivity.

## Check the integration against a real question

Take a known preview through the actual reporting path in an approved test environment. Compare the device result and a separate timer with what an investigator can retrieve. Check units, timestamps, target, revision and whether the request appears once. Repeat with a retry and a cancellation. Run two requests concurrently and check that neither inherits the other’s context.

Inspect both the outgoing record and the delivered data. A collector can rename a field, omit it or add labels that change [metric cost](telemetry-cardinality.md). Try to answer the original question from the stored data without consulting the person who added the instrumentation.

[A three-second import and a slow preview](../practice/tool-fit.md) · [Build farm measures](indicators.md) · [Profiling builds](profiling-builds.md) · [Failure events](failure-events.md) · [Tool adoption research](../sources/tools.md) · [Google SRE on monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)
