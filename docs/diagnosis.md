---
tags: [Worked example, Verification, Operations]
---

# Time to diagnose a failure

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/diagnosis.md)</span>

An earlier alert shortens the delay only if it helps someone identify the affected change, reproduce the failure or route it to the right team.

Compare two messages for the same hypothetical failure:

> Packaging failed. See log.
>
> The pause menu requires `ResumeIcon`. The handheld profile excludes its folder. No replacement is configured.

The second message gives someone a place to look and a decision to make. Should that asset ship, or should this target use a replacement?

Only say “no replacement” if the checker can actually see every applicable substitution. Otherwise name the rule it found and say what remains unresolved.

[Fail fast or report all errors](principles/feedback.md#fail-fast-or-report-all-errors) · [Diagnosing a missing package input](practice/build-failure.md) · [Recording failure events](game/failure-events.md)

[Test the message with its recipient](game/pipeline-usability.md) · [Count the time spent interpreting it](hidden-work.md)

## Background

[Game content builds and cooks](game/content-builds.md) · [Integrating game changes](game/integration.md) · [Static analysis](concepts/static.md)

## Related questions

- [Where does the feedback loop actually end?](loop.md)
- [What did the green retry prove?](flaky.md)
- [When is an internal failure an incident?](incidents.md)

<!-- AUTHOR NOTES · Practice · proposed, not copy
What would let the recipient take the next valid step?

- Include affected target, input revision, violated contract, relevant evidence and smallest meaningful recheck. Separate symptom grouping from attribution.
- A source-level diagnostic can outlast log format changes. Similar-looking symptoms can have different causes; keep an escape route to underlying evidence.
- Synthetic: A notification says package failed. The useful information is which consumer needs the missing asset, which target excluded it and who owns that decision.
- Push back: A precise-looking wrong owner can waste more time. Broad incidents should be coordinated once rather than assigned to every submitting team.
- Check: Compare time to a useful next action, misroutes and repeated escalations, not raw alert delivery. Can a non-specialist recover safely?
- Figure idea: Before/after diagnostic using invented names. Highlight the new decision, not the amount of text.

Source leads (verify before citing):
- Epic · Horde build health (UE 5.9): Fingerprints, spans and attribution; grouping remains an inference.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-health-for-unreal-engine
- Google SRE · Monitoring Distributed Systems (2016): Symptoms vs causes and the cost of alerts.
  https://sre.google/sre-book/monitoring-distributed-systems/
- Sadowski · Static Analysis (2020): Review advice vs gates, actionability and effective false positives.
  https://abseil.io/resources/swe-book/html/ch20.html
-->
