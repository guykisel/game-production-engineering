---
tags: [Worked example, Operations, Verification, AI]
defines: [automation handoff]
---

# Taking over when automation fails

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/takeover.md)</span>

Before relying on someone to take over, check whether they can tell what the automation has already done. “Install failed” and “the installer stopped receiving updates” call for different decisions.

## The bot stopped hearing from a test device

Suppose a bot usually installs the morning build. When a device stops responding, the bot tries again. A producer wants to know whether both test groups can now start at nine without someone standing by.

Give the person covering installs this **synthetic incident**. Use saved records or a test environment, not a live release.

| Time | Record |
| --- | --- |
| 8:33 | QA requests package 217 for kit B. |
| 8:35 | The device accepts installation request 81. |
| 8:40 | The bot times out waiting for confirmation. |
| 8:41 | The bot schedules a retry for 8:45. Its summary still shows package 216, last checked at 8:30. |

Ask what’s installed, what could still happen without intervention and who can stop the next attempt. Give the responder the same access and instructions they would normally have.

**The current version is unknown.** The last observation predates the request. Check request 81 and the device’s current package. Before starting another install, find out whether the original can still complete and whether the service [treats a repeat as the same request](../role/retries.md).

Now reveal one more record: at 8:42 the device confirms package 217 is running. Can the responder prevent an unnecessary reinstall, or verify that the scheduled retry will do nothing? If the confirmation belongs to kit A instead, the question about B remains open.

## Is there time to intervene?

The bot allowed five minutes between timeout and retry. If its [alert](../game/alerting.md) reaches the responder at 8:43, only **two minutes** remain. If checking the device and pausing the bot takes four minutes, even an immediate response is too late. In this example the problem is the timing of the automatic action. Another reminder to check alerts won’t fix it.

## What the handoff needs to show

- **Current state:** requested package, last confirmed package, device and observation time.
- **Pending actions:** work still running, scheduled retries and what happens if the bot resumes.
- **Control:** who can pause further attempts, how to check that the pause took effect and how to return control afterward.
- **Deadline:** when to switch to a fallback or [warn the organizer](../game/alerting.md).

A person might know the recovery procedure but lack current information. Another might see the right evidence but lack permission to act. A third might have both and never have practiced the procedure. Those gaps need different fixes.

## What to automate next

Collecting records, interpreting them, choosing a response and carrying it out can be automated separately. An [investigation assistant](../agent-triage.md) might be good at gathering the right records but mistake a stale observation for the current version. Give the reviewer the underlying evidence before asking them to approve a retry.

Compare routine mornings and exceptions separately. How often did both groups start with the requested version? When the bot lost contact, could the person [covering the shift](cover.md) establish what happened before the next action? If nobody can intervene in time, consider making the bot wait for confirmation when the outcome is uncertain. Check the cost of that delay too.

[Facilitator notes](../sources/discipline.md#a-planning-exercise-for-a-studio) · [Bring the result to planning](raise.md) · [Automated backouts](../game/backout.md) · [Research on automation and human oversight](../sources/agents.md#when-people-have-to-take-over)
