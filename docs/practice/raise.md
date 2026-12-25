---
tags: [Worked example, Collaboration, Operations, Measurement]
defines: [issue selling]
---

# Raising a recurring problem with leadership

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/raise.md)</span>

Start with a decision someone can still change. If the team has kept every playtest on schedule by fixing installs by hand, the next decision might be whether to promise the same start time to a second test group.

Researchers call the work of getting a concern onto management’s agenda **issue selling**. Getting time to examine a problem and getting approval for a particular solution are separate decisions.

## How to raise a problem before the planning meeting

Suppose a producer and a build engineer agree on the records: all ten morning sessions started on time. The producer expects the second group to fit. The engineer knows which mornings were close calls.

> We made all ten starts. On four mornings QA had to install by hand. Two of those times we skipped the check that old saves still load. Before we promise both groups a 9 a.m. start, can we try setting up both groups together on Thursday? That would move one compatibility check to Friday.

The counts are illustrative. Confirm with QA what they did and what the proposed trial would displace. If Friday is too late for the compatibility result, pick another trial or keep the existing schedule.

## Find out where the decision is stuck

| What you hear | What to check together |
| --- | --- |
| “I didn’t know anyone was doing that.” | Walk through [one successful morning](../hidden-work.md), including the work before the first ticket. |
| “That was just the upgrade last week.” | Compare mornings before and after the upgrade. If the fault has stopped, a permanent workaround might be unnecessary. |
| “We already have a bot that retries the install.” | Check whether it got the right build onto the kit and who handled the cases it couldn’t resolve. [Rehearse one exception](takeover.md). |
| “We agree, but I can’t move that check.” | Find [who owns the commitment](stakeholders.md). Bring them both options and the last useful decision time. |
| “We can live with a late start.” | Check whether QA can still cover the required tests. If so, agree on the later start and tell the people planning around it. |

The same proposal can stop for lack of evidence, lack of authority or a genuine difference in priorities. More charts won’t settle all three.

## How managers can respond

Ask what had to happen to keep the deadline and which part would be hard to repeat. Give the people doing the work a way to correct the account privately. A quiet meeting doesn’t establish agreement. People may think speaking up would make little difference or carry a personal cost.

Explain the decision, including what could change it. For example:

> Keep the second group at 10 for now. I’ll check with QA on Friday whether both groups got the right build and finished the save checks. If they did, we’ll try the earlier slot next week.

At the next review, check what actually happened. A trial that shows no need for extra automation can still answer the planning question.

For a release at immediate risk, follow the [incident and escalation route](../role/authority.md) rather than waiting for planning.

[Run this as a planning exercise](../sources/discipline.md#a-planning-exercise-for-a-studio) · [Plan a bounded investigation](../role/mandate.md) · [Report an immediate problem](talk.md) · [Research on speaking up and management response](../sources/people.md#how-concerns-reach-leadership)
