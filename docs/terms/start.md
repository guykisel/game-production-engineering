---
tags: [Reference, Measurement, Builds]
defines: [start]
---

# Start

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/start.md)</span>

“The build started at nine” might describe the button press, the scheduler accepting a [request](request.md), the [worker](worker.md) picking it up or the first compiler process starting. The distinction changes what you’d try to speed up.

| Event | Example time |
| --- | --- |
| Artist presses Preview | 9:00 |
| Scheduler accepts the job | 9:02 |
| Worker starts setup | 9:07 |
| Compiler starts | 9:10 |
| Device shows the changed scene | 9:14 |

The artist waited 14 minutes. Ten passed before compilation began. Only five elapsed between admission and pickup. Calling all ten minutes “queue time” sends the farm operator looking for a delay that includes submission and setup.

Ask for [timestamps from the same attempt](signals.md), measured on compatible clocks. If the request never reached the scheduler, a chart that starts at admission leaves it out. See [measuring the path to a playtest](../game/assessment.md).
