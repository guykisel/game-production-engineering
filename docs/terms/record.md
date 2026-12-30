---
tags: [Reference, Measurement, Operations]
defines: [record]
---

# Record

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/record.md)</span>

The device installed a package once. The collector received two records. Did someone install it twice?

A **record** is a stored description of something. A sender can deliver the same record twice. Two tools can also produce distinct records of one installation: the launcher reports completion and the game reports the installed version at startup. Neither count measures installs by itself.

## Which time did we record?

An offline device logs a crash at 10:00. A collector sees the entry at 10:15. [OpenTelemetry’s log data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) distinguishes the event timestamp from the time it was observed. Check the clocks before attributing all 15 minutes to transmission.

For a [playtest](../game/playtests.md), “record the failure” might mean a video of the missing animation. That shows what was visible. Pair it with the [session and package identifiers](signals.md#one-installation-several-observations) to locate the corresponding logs. Keep only the evidence needed and permitted for the investigation.
