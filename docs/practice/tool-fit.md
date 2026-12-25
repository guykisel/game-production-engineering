---
tags: [Worked example, Measurement, Economics, Collaboration]
defines: [task–technology fit]
---

# Evaluating an internal tool with telemetry and user feedback

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/tool-fit.md)</span>

**Task–technology fit** is how well a tool supports a particular task.

Use [telemetry](../game/failure-events.md) to find out what the tool did. Ask its users what they were trying to do and whether they got there. A mandatory tool can have high usage even when it fits the task poorly.

## Three seconds per import

Suppose a dashboard reports a median import time of three seconds. Artists say that checking a texture takes several minutes. Before buying faster machines, ask an artist to show a recent edit, with their agreement.

| What you observe | What to investigate next |
| --- | --- |
| The artist runs the importer repeatedly with different settings. | Can the project supply a [suitable default](../principles/defaults.md)? Can the artist see which settings were used? |
| The import succeeds once, but the preview shows yesterday’s texture. | Compare the imported output with the [asset the preview actually loaded](../game/stale-content.md). |
| The artist waits for the editor to respond after the import finishes. | Measure from the edit until the preview accepts input. The importer’s timer ends too early. |
| The delay affects only the first import on a new branch. | Separate first use from repeat use. Check cache availability before changing the importer. |

One artist’s experience can identify a missing step. It can’t establish how common it is. Include occasional users, people who stopped trying and people who had no difficulty. Use voluntary observation and aggregate records rather than ranking individuals.

## Decide whether to expand a trial

Suppose the team tries a new default. Compare similar asset types and branches. For each intended preview, check whether the artist saw the right texture, how many imports it took and how long it took to judge the result. Ask whether it became easier to tell which settings were active.

If imports per task fall because the first attempt is now correct, lower usage is good news. If they fall because artists stopped checking the target variant, the same dashboard change warrants investigation. Check the output before expanding the trial.

Include the people who will [maintain the tool](../game/build-system-sdlc.md). A default that needs hand editing on every branch may transfer work to the release team. Check whether an existing project setting would achieve the same result.

[Research on task–technology fit and developer experience](../sources/tools.md#matching-tools-to-tasks) · [Workflow observability](../game/observability.md) · [Pipeline usability](../game/pipeline-usability.md) · [Work before a support ticket](before-support.md)
