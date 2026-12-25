---
tags: [Explainer, Builds, Measurement, Operations]
defines: [failure event, telemetry, error grouping]
---

# Failure events across build tools

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/failure-events.md)</span>

Record the failed operation where the tool knows what it requested and what it received. Keep the scheduler’s result separately. A process that never started can’t report its own failure.

**Telemetry** is data a system emits about its operation. A structured event gives names to individual observations so a person or program can find them without scanning a whole log.

For tools that can stop partway through a check, [report completion separately from findings](../principles/interfaces.md).

## Record what the consumer saw

Suppose the package job for a handheld build can’t retrieve a level bundle. This invented event describes the lookup. It makes no claim about the cook.

```json
{
  "run": "R7",
  "attempt": 2,
  "task": "package-handheld",
  "operation": "fetch-bundle",
  "requested_object": "H16",
  "result": "not_found",
  "evidence": "lookup-42"
}
```

`lookup-42` identifies the storage response in an access-controlled record. Check the service’s meaning of `not_found`. Some services conceal objects the caller can’t read. Keep the underlying diagnostic available for questions the event doesn’t answer.

[GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/variables) keeps `GITHUB_RUN_ID` on a rerun and increments `GITHUB_RUN_ATTEMPT`. Include the repository and the job or matrix variant. If the tool retries inside the job, give those attempts their own identifiers too.

A [distributed trace](../concepts/traces.md) connects operations across tools. Preserve the artifact ID as well. A package job may retrieve an object produced yesterday, outside today’s trace.

## Check what the build tool already records

[Bazel’s Build Event Protocol](https://bazel.build/remote/bep) records relationships between events, including announced work that later aborts. If the stream ends with an expected result missing, check whether the record is complete before interpreting the build.

For MSBuild, the [binary logger](https://learn.microsoft.com/en-us/visualstudio/msbuild/obtaining-build-logs-with-msbuild?view=visualstudio) can record a detailed build for inspection in a structured viewer. The logger itself can add overhead. Keep the original in controlled storage and send a reference to the relevant task rather than copying the whole build into an error report.

## Finding related errors in Sentry

For a Python build tool, these fields answer different questions:

| Question | Sentry mechanism | Example |
| --- | --- | --- |
| Which error events should I filter for? | Searchable [tags](https://docs.sentry.io/platforms/python/enriching-events/tags/) | Stage `package`, platform `handheld` |
| What did this particular attempt request? | [Custom context](https://docs.sentry.io/platforms/python/enriching-events/context/) on the event | Run `R7`, attempt `2`, object `H16` |
| Which events appear together as an issue? | A [fingerprint](https://docs.sentry.io/concepts/data-management/event-grouping/), normally computed by Sentry | Similar failures at the bundle lookup |

Custom context is viewable on the event but isn’t a search index. If people need to start from a run ID, provide a direct event link from the run record or choose a searchable field deliberately. Check how your software development kit (SDK) handles spans and logs separately.

Inspect existing groups before [overriding fingerprints](https://docs.sentry.io/platforms/python/usage/sdk-fingerprinting/). Adding the run ID can split every occurrence into a separate issue. Grouping only by the final packaging exception can merge unrelated failures. Compare examples on both sides of a proposed grouping rule.

Before turning event fields into metric labels, [estimate the number of distinct combinations](telemetry-cardinality.md). A run ID that helps locate a single failure can create thousands of short-lived series.

## A failed job with no event

Start with failed attempts recorded by the scheduler. For each, look for a matching report after allowing for delivery delay. Count attempts with at least one report, not total events. One attempt can emit dozens.

Suppose 12 attempts failed. Nine produced 36 error events between them. That’s **9 of 12 failed attempts with a report**, or 75%. Of the other three, two never started the tool. One started and then lost its worker before returning a verdict. Record those cases separately from tool errors.

Check collection rules, sampling, [shutdown and draining](https://docs.sentry.io/platforms/python/configuration/draining/) and delivery errors before treating silence as success. A normal shutdown can give a background sender time to finish. A hard stop may not.

## Check the outgoing data

Use a synthetic failure and inspect what reaches a local test transport before enabling collection. An allowlist for custom fields doesn’t control everything the SDK adds. Check attached source lines, local variables, paths and breadcrumbs. Keep credentials, private content and raw command lines out of diagnostic reports.

[Observing successful and interrupted work](observability.md) · [Missing symbols in a native crash report](crash-symbols.md) · [Python SDK example and sources](../sources/failures.md) · [Distinguishing causes](../practice/build-failure.md) · [Reading events with an agent](../agent-triage.md)
