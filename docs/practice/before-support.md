---
tags: [Worked example, Measurement, Collaboration, Operations]
defines: [pre-ticket delay, selection bias]
---

# Troubleshooting before a support ticket

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/before-support.md)</span>

A support ticket can start hours after the problem did. If someone eventually figures it out alone, the only record may be a successful build.

## Five minutes to respond, three hours to get unstuck

Suppose a designer previews a new bridge at 9:00 and sees yesterday’s version. They check the scene, ask a colleague to try it, rebuild the content and reinstall the package. At 11:40 they open a ticket. Support replies at 11:45. At noon the designer confirms the device was mounting an older override and verifies the new bridge without it.

- **Five minutes** from ticket creation to first reply.
- **Twenty minutes** from ticket creation to verified recovery.
- **Three hours** from first observed trouble to a usable preview, including **two hours and forty minutes before the ticket**.

Those clocks describe the same case. None tells us how many minutes either person spent [actively investigating](../hidden-work.md). The colleague’s time doesn’t appear in the support queue at all.

Now suppose the designer spots the override at 11:39 and fixes it independently. The ticket disappears from the example. Almost all the delay remains.

“Solved without a ticket” doesn’t mean “solved alone.” A [teammate, tools engineer and project build engineer](../role/informal-support.md) might all have helped before anyone contacted a central service owner.

## The same ticket count can hide opposite outcomes

Imagine two sets of 100 preview tasks. In each set, five reach support. A separate walkthrough establishes what happened on the others. These numbers are illustrative.

| Outcome | Set A | Set B |
| --- | ---: | ---: |
| Worked on the first try | 90 | 55 |
| Solved without a ticket in under ten minutes | 5 | 10 |
| Solved without a ticket after at least an hour | 0 | 25 |
| Gave up or skipped the preview | 0 | 5 |
| Reached support | 5 | 5 |

In B, at least 25 task-hours elapsed in the long self-service cases alone. They might overlap. Don’t report that as 25 hours of lost labor. A survey sent when tickets close would miss every one of those cases.

This is **selection bias** if the team uses ticketed cases to estimate everyone’s experience. The chance of appearing in the records depends partly on whether someone asks for help. Even the direction of the error can vary: difficult cases may escalate more often, or people may abandon them.

## Find cases that never reach support

Start with recent work rather than recent complaints. For example, select scheduled level reviews for a week and ask which intended previews actually happened. A list of completed jobs would miss people who never got as far as submitting one.

Ask willing participants to walk through a recent task, including an ordinary success. Useful prompts include:

- What was the first sign that the result wasn’t what you expected?
- What did you try next? Which step gave you new information?
- Did anyone else help? Did you find a workaround, confirm a fix or move on without the result?
- What would have let you skip the first few attempts?

Approximate ranges are fine. Keep unknowns separate. A sequence of repeated builds can help someone recall the episode, but it could also be normal iteration. Don’t infer frustration from retries or read private conversations to reconstruct the gap.

## Make the next attempt easier

If the device can report the mounted override, show it beside the expected version. Add a way to ask for help from the result, with a preview of the evidence it will share. Someone who lacks access to the next check can escalate immediately. They shouldn’t have to exhaust every workaround first.

After the change, sample the same kind of work again. Did more people see the right bridge on the first try? Did fewer spend an hour troubleshooting or skip the preview? Earlier requests for help could increase ticket counts while reducing the delay.

[How to check whether a tool fits the work](tool-fit.md) · [Reporting a problem](talk.md) · [Checking stale content](../game/stale-content.md) · [What ticket clocks measure](../sources/tools.md#ticket-clocks)
