---
tags: [Worked example, Content, Collaboration, Delivery]
---

# Planning a feature across teams

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/working/planning.md)</span>

Before committing to a date, follow one small piece of the feature from the person creating it to the person who needs to try it. Ask what each person needs, when they need it and what happens if it changes.

## Localization and recording a new line

Suppose a writer adds a choice to a conversation. The new line plays during a short camera movement. The feature is due in three languages. A working English scene answers only part of the planning question.

| Handoff | What to agree on before the full script is ready |
| --- | --- |
| Writing to translation | Give the translator the line’s identity, speaker, context and length constraint. Decide how a later edit will reach them. |
| Translation to recording | Confirm which wording is approved and which lines need new takes. Can the studio book another session if a line changes? |
| Audio to animation | Try a longer recording. Can the shot hold, or must someone shorten the line or change the camera movement? |
| Integration to localization QA | Supply a build, language setting and way to reach the choice. Check subtitles and voice together, including whether an older recording still plays. |
| QA to user research | Agree on the [version to keep for the study](../game/internal-delivery.md). Keep instructions for reaching the scene separate from clues that could influence participants. |

## A late script edit

On Thursday the writer changes who the player is addressing. The English recording still fits. In another language the wording now needs to change. Ask which translations and recordings were based on the old line before treating it as a text-only fix.

If the next recording slot is after the [release cutoff](../game/release-trains.md), compare keeping the previous complete scene, moving the change to the next update and changing the schedule. The person approving scope needs to know which versions remain coherent and what each option delays.

## What to ask the tools team for

Start with the missing capability: “When a line changes, can we tell which translations, recordings and reviews need another look?” Try it on one branching conversation. If reviewers repeatedly compare spreadsheets by hand, use the existing line and revision identifiers to flag outdated reviews automatically. Leave the decision about whether to record again with the people who can judge the line.

[How separate changes interact](../coordination.md) · [Partner access](../game/partners.md) · [What to fund](investment.md)
