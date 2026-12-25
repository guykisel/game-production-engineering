---
tags: [Reference, Measurement]
---

# Distributed traces

> **AI-generated draft** · Human edits and rewrites welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/traces.md)

A trace records related operations as spans. A span describes an operation over time. Links can connect spans when work has several causes, such as a batch containing multiple requests.

## References

- [OpenTelemetry, Traces](https://opentelemetry.io/docs/concepts/signals/traces/)
- [Google SRE Workbook, Data Processing Pipelines](https://sre.google/workbook/data-processing/)

## Used in

[Profiling a game build](../game/profiling-builds.md) · [Playtest builds](../game/playtests.md) · [Operating a game pipeline](../game/operations.md) · [Time to useful feedback](../loop.md) · [Time to the first verified change](../onboarding.md) · [Tracing a change across production tools](../trace.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
