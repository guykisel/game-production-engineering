---
tags: [Worked example, Playtesting]
---

# Playtest build readiness

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/playtest.md)</span>

A session can run on time without testing the intended change. Readiness depends on the installed version and whether the session reaches the relevant part of the game.

For example, a playtest starts on time. Everyone gets through the bridge encounter. Nobody mentions the new warning cue.

Before shortening the cue, check the installed version. If the group played yesterday’s build, you’ve learned something about yesterday’s encounter. You still don’t know whether the change helped.

Record two outcomes separately: **the session ran** and **the group encountered the intended change**. Falling back to a known good build can save the first while giving up the second.

[When to notify participants if the build is late](working/blocked.md#when-to-reschedule-a-playtest)

## Before the session

1. **What decision will we make?** For example, should we move the warning cue earlier?
2. **Can we confirm the change is present?** Have someone outside the test group reach the encounter on the installed candidate. If it’s missing, [check the content that actually loaded](game/stale-content.md).
3. **What can the fallback tell us?** Yesterday’s build might let us measure how often people missed the old cue. It can’t show whether the new cue helped.

If the group switches to the old build, change the question in the session notes too. That way nobody reads “seven out of eight missed it” as a result for the new cue.

## Background

[Playtest builds](game/playtests.md) · [Packaging and installing a game](game/packaging.md) · [Service level objectives](concepts/slo.md)

## Related questions

- [Where does the feedback loop actually end?](loop.md)
- [What keeps a working pipeline working?](service.md)
- [Would another build worker save this playtest?](workers.md)

<!-- AUTHOR NOTES · Outcome · proposed, not copy
What did the team need in its hands by the deadline?

- Specify revision, target, readiness time and the question the session is meant to answer. Keep availability distinct from meaningful learning.
- A job can be green while its output is unusable. A good session can disprove the design. Neither is well captured by counting passes.
- Synthetic: A revised encounter misses 2:00. The group plays an older version. Attendance and build success look normal; nobody tested the revised cue.
- Push back: An earlier version may be the intended control. Ask whether the experiment changed before counting a miss.
- Check: Compare planned vs actually used versions, note deliberate substitutions and cancellations, then ask what decision the session enabled.
- Figure idea: One line of evidence: intended experiment → selected revision → session outcome. No dashboard mock-up.

Source leads (verify before citing):
- SRE Workbook · Data Processing Pipelines (2018): End-to-end measurement; a data record is not a creative experiment.
  https://sre.google/workbook/data-processing/
- SRE Workbook · Implementing SLOs (2018): Using service objectives to prioritize work, not universal targets.
  https://sre.google/workbook/implementing-slos/
- Forsgren et al. · SPACE (2021): Multiple dimensions of developer productivity, not a single score.
  https://www.microsoft.com/en-us/research/publication/the-space-of-developer-productivity-theres-more-to-it-than-you-think/
-->
