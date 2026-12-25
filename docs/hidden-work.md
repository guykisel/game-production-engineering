---
tags: [Worked example, Economics, Measurement, Operations]
defines: [hidden costs, invisible work, operating burden]
---

# Hidden costs of a working pipeline

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/hidden-work.md)</span>

The build service records four minutes to reject a change. It stops measuring just as someone starts trying to understand the result.

Include this effort when [estimating how much the studio already invests](sources/investment.md#staffing-benchmarks).

## The missing half hour

In this example a designer gets a [correct but unhelpful error](game/pipeline-usability.md). The job history shows one rejection. Nobody files a ticket.

| Time | What happens after the notification |
| --- | --- |
| 9:04–9:12 | The designer searches the log for the source of a generated filename. |
| 9:12–9:24 | The designer waits for a reply and works on another scene. |
| 9:24–9:34 | A build engineer and the designer trace the file back to the affected object together. |

It took **30 elapsed minutes** to identify the next action. The designer spent 18 minutes investigating and the engineer spent ten. That’s **28 person-minutes of investigation**. Don’t add the 30 minutes to the 28. The original task waited during the twelve-minute gap, but the designer wasn’t idle.

Some investigation would be necessary even with an excellent message. To estimate avoidable effort, try a diagnostic that links to the original object. Compare similar cases through the next correct action, including any new work for the people who maintain that link.

A ticket records only the part of the investigation that reached support. [Compare a three-hour delay with a five-minute reply time](practice/before-support.md), including what disappears when the person finds the answer independently.

## Invisible work behind successful deliveries

Before the next playtest, someone checks the install directory, copies the missing files and restarts two devices. The session starts on time. Neither the failure count nor the session calendar tells you who made that possible.

Some costs leave little record even on the workstation. A designer may stop trying small variations because the preview takes too long. A tester may [drop a compatibility check](role/friction.md) to keep a session on schedule. Record the omitted check or the decision that changed. Don’t assign a monetary value to an experiment that never happened without evidence.

## Find the work without creating another reporting job

Pick a recent successful delivery and a rejection. With the participants’ agreement, [walk through each one](practice/investigate.md) from the original request. Ask what happened between recorded steps, who else got involved and what they would have done if nobody had been available.

Compare the account with the available records. For example, three installation attempts can identify a case to ask about. They don’t tell you whether someone intervened or the tool retried automatically. Include a routine case with no intervention. A sample chosen because it was painful can show a mechanism but not how common it is.

For a recurring decision, sample a defined set of requests over a stated period. Report the number examined, how many needed help and how many remain unknown. Separate person-time, delay, [machine time](cost-transfer.md) and work left undone. Collect only what’s needed to improve the workflow. Avoid tracking individuals or requiring a ticket for every favor.

## Changes in operating burden

Suppose two weeks each have 100 comparable requests and 98 on-time deliveries. In the first week, two requests each need ten minutes of manual recovery. In the second, twelve do. The on-time rate stays at 98%. Recovery effort rises from 20 minutes to two hours.

Check whether a one-off migration explains the increase. If it persists, identify what now depends on someone being available, which other work is displaced and the next deadline at risk. Repeated [operational toil](concepts/toil.md) and a one-time investigation that removes it are different uses of the same engineer’s time.

[Pipeline maintenance](service.md) · [Capability assessment](maturity.md) · [Evidence on invisible work](sources/tools.md#invisible-work)
