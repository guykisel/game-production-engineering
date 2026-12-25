---
tags: [Worked example, Capacity, Operations]
---

# Maintenance of production pipelines

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/service.md)</span>

A pipeline can take longer to deliver useful results even when its scripts remain unchanged. Input volume, tool versions and available capacity can change independently.

A build takes twelve minutes. Next month it still takes twelve minutes. The difference is that five teams now request one at the same time before a shared session.

With two eligible workers, equal job lengths and no setup, the last build finishes 36 minutes after submission. A benchmark of the build script will keep passing.

If the teams can stagger requests, the cheapest change may be to the schedule. If they all need the latest shared revision, earlier builds might defeat the purpose.

## Background

[Operating a game pipeline](game/operations.md) · [Game build farms](game/build-farms.md) · [Service level objectives](concepts/slo.md)

## Related questions

- [Who builds the build system?](game/build-system-sdlc.md)
- [Would another build worker save this playtest?](workers.md)
- [When is an internal failure an incident?](incidents.md)
- [Why does recovery keep displacing prevention?](toil.md)

<!-- AUTHOR NOTES · Bridge · proposed, not copy
Why can the same executable deliver worse service tomorrow?

- Benchmark under fixed inputs, then vary demand, target mix, user behavior and downstream dependencies. Define a service promise around a user outcome.
- Distinguish shipping a change, maintaining compatibility and operating it through demand swings. Name who can respond and who can improve the system.
- Synthetic: A 12-minute job is still 12 minutes. Five teams now submit at once before the same session. The runtime benchmark remains green.
- Push back: A low-use prototype may need only a documented fallback. An accountable owner is not the same as a dedicated department or 24-hour coverage.
- Check: Ask what deteriorates without a code change and who notices before the next scheduled use. Choose a service window that matters.
- Figure idea: Reuse the playtest comparison from the service side. Do not add a topology diagram.

Source leads (verify before citing):
- SRE Workbook · Implementing SLOs (2018): Using service objectives to prioritize work, not universal targets.
  https://sre.google/workbook/implementing-slos/
- SRE Workbook · Data Processing Pipelines (2018): End-to-end measurement; a data record is not a creative experiment.
  https://sre.google/workbook/data-processing/
-->
