---
tags: [Worked example, Collaboration, Playtesting, Verification]
---

# When a failed build blocks your work

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/working/blocked.md)</span>

A failed build doesn’t tell you who needs to fix it. Keep the notification or link to the attempt. Look for the last thing the system actually checked before changing your work or trying again.

| Message | What you can conclude | Next action |
| --- | --- | --- |
| “Missing sound on the final line of dialogue” | A check expected sound there. | Confirm whether the line should be voiced in this language. If silence is intentional, ask about the rule. |
| “Couldn’t open the scene” | The check may never have examined the dialogue. | Report the scene and failed attempt. Don’t re-record the line on this evidence. |
| “[Skipped](../sources/test-reports.md#when-success-includes-a-skip "A skipped job may be displayed as successful without testing the game.")” or “waiting” | There’s no result from this check yet. | Ask whether it’s required for your review and when a result is expected. |
| “Passed” | The checks that ran accepted their inputs. | If you need to judge the mix, listen to the scene in the game. |

## Who do I ask?

Check the notification for an owner and your team’s status channel for an existing report. If there’s no clear owner, use the usual support route or ask whoever organized the work to connect you. If the issue is already being handled, add new impact or evidence to that report.

> Dialogue review is at 3 p.m. The last two lines are silent in French on kit B. English works. We can review the rest now, but need a decision on those lines by 2:30. Here’s the link to the attempt. Can someone confirm whether French audio was included?

Include what you can see. Don’t wait for access to internal logs. Use approved channels and keep private information out of the report. If the problem affects other teams or players, [follow the incident process](../practice/incident.md#if-youre-the-first-person-reporting-it).

## When to reschedule a playtest

Suppose the session starts at 2:00. Installing and checking the candidate takes 20 minutes. Participants need 30 minutes’ notice of a change. The build can arrive as late as 1:40, but **the decision about notifying people is due at 1:30**.

At 1:25, ask for the next reliable update and what’s left after the build finishes. If nobody can confirm readiness by the decision time, the organizer can move the session or [choose a question the fallback can answer](../playtest.md#before-the-session). Tell the group what changed. Don’t combine results from two versions as if everyone tried the same thing.

## Asking for a workflow improvement

Describe one recent attempt, what you had to do instead and what you’d like to be able to do. For example: “Every recording review starts with a call to find out which languages are ready. Could we see the available languages before booking the actors?” A useful trial is to let the next organizer book a review without that call and check whether the right recordings are present.

If a workaround is approved, record what it leaves untested and who will revisit it. A temporary fix that keeps a session on time can [hide a recurring cost](../hidden-work.md).

[Asking for help](../practice/talk.md) · [Investigating a missing file](../practice/build-failure.md) · [Raising a recurring problem](../practice/raise.md)
