---
tags: [Explainer, Collaboration, Verification]
---

# Who uses the pipeline?

> [!WARNING]
> **Generated draft · needs rewrite**

Who’s missing from the list if you count only people who press the Build button? A designer may trigger a cook without ever opening CI. A tester can spend the morning waiting for it without submitting anything.

[Who else is affected if we change the pipeline?](../practice/stakeholders.md) · [How to explain the problem](../practice/talk.md)

A designer changes the warning before a bridge collapses. Several people need an answer about that same change.

| Person | Decision | Useful evidence |
| --- | --- | --- |
| Designer | Is there enough time to react? | A repeatable encounter |
| Technical artist | Is the effect affordable? | A frame capture on target hardware |
| Audio designer | Is the cue audible in combat? | Playback in the full mix |
| Localization tester | Does the warning fit? | A screenshot in the affected language |
| Gameplay engineer | Does the trigger fire once? | A test with the relevant state transition |
| Service engineer | Do older clients understand the event? | A mixed-version session |
| QA tester | Can someone else reproduce this? | Exact package, checkpoint and steps |
| Producer | Can the group run the session today? | Readiness of every required device |

The same green check can be a complete answer for one person and irrelevant to the next. Ask a user to demonstrate the next action they take after receiving a result.

[Playtest builds](playtests.md) · [Feedback loops](../loop.md) · [Roles](../terms/roles.md)

**Source trail:** [What makes two frames different enough to investigate?](../sources/visual.md)

<!-- AUTHOR NOTES: Describe a task and the evidence it needs, not assumptions about a discipline’s technical skill. -->
