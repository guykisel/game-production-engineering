---
tags: [Worked example, Playtesting, Measurement]
---

# Tracing a change across production tools

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/trace.md)</span>

A batch can contain several edits and one edit can affect several packages. A trace links a specific change to the version someone actually ran.

Two edits go into one build. The build produces two packages. One package fails a check and gets rebuilt. A device launches one of the three outputs.

A [build number](terms/build.md#which-build-was-that "A single run can make several packages. Record which one reached the device.") alone can’t tell you what the group played. Keep enough information to follow the chain backwards:

**Launch → package → target and attempt → input revision → included edits.**

Try answering one question from existing records before adding more events. Can you tell whether the device ran the retry? If that link is missing, report the version as unknown.

[Checking your change without access to build records](working/builds.md#is-my-change-in-the-build)

## Background

[Integrating game changes](game/integration.md) · [Playtest builds](game/playtests.md) · [Distributed traces](concepts/traces.md)

## Related questions

- [Where does the feedback loop actually end?](loop.md)
- [Did the pipeline improve, or did the workload change?](mix.md)
- [What would make another week of engineering worthwhile?](value.md)

<!-- AUTHOR NOTES · Practice · proposed, not copy
What is the smallest trace that can distinguish two competing explanations?

- Keep work intent, snapshot, run, attempt, target, artifact and use distinct. Record join keys, desired outcome, terminal reason and times. Batches and fan-out need links beyond a parent ID.
- Mark missing joins as unknown. Validate ordering, sampling and overhead. Collect minimal workflow events, not raw content or an individual productivity trail.
- Synthetic: Two edits enter one run, two targets fan out, one retries, one reaches the device. A run ID alone cannot tell which version the group saw.
- Push back: A volunteer walkthrough or existing artifact manifest may answer the question without new instrumentation. Avoid treating absence of a local event as zero duration.
- Check: Which join changes the decision? What coverage and clock accuracy does it need? Can the data be discarded after that decision?
- Figure idea: Draw only the join that changes the answer. Show the unmatched event rather than silently removing it.

Source leads (verify before citing):
- OpenTelemetry · Traces (2026): Trace structure and span links; not a mandate for a particular backend.
  https://opentelemetry.io/docs/concepts/signals/traces/
- SRE Workbook · Data Processing Pipelines (2018): End-to-end measurement; a data record is not a creative experiment.
  https://sre.google/workbook/data-processing/
- Jaspan · Measuring Engineering Productivity (2020): Triage: which decisions can change, and who can act?
  https://abseil.io/resources/swe-book/html/ch07.html
-->
