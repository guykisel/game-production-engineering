---
tags: [Explainer, Operations, Measurement, Playtesting]
defines: [proactive alerting, synthetic check, synthetic monitoring]
---

# Proactive alerting for game production systems

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/alerting.md)</span>

Work backwards from the last moment someone can still prevent a disruption. If QA needs an installed build at ten, an alert at ten about a missing package tells them what they already know.

## Detect a missed delivery before the session

Suppose a playtest starts at 10:00. Installing and checking the fallback takes 25 minutes. Allow ten minutes for someone to acknowledge the alert and decide whether that fallback can [answer the playtest question](../playtest.md). The warning needs to reach the responder by **9:25**. If detection and notification can take five minutes, check readiness by **9:20**. These are example allowances, not a guarantee.

The trigger is a scheduled session with no confirmed usable candidate at the checkpoint. Get the schedule independently of the build job. If the scheduler never creates the job, there may be no failure event to alert on. Account for sessions that moved or were cancelled.

> **9:20 · Handheld playtest at 10:00.** No device has confirmed the requested harbor revision. The latest package finished at 9:12. Check the installation queue and loaded version. Decide by 9:35 whether to switch to the verified fallback. It lacks the new audio cue.

Send that to the person able to make or obtain the decision. Include links to the session, evidence and recovery procedure. If the cue is essential, say the fallback can’t cover that objective. A partial session may still be useful.

## Synthetic monitoring during quiet periods

A **synthetic check** performs a representative task on a schedule. For example, use a test account to retrieve a small package, verify its identity and open a known scene on a designated device. Measure how long that takes. Keep probe traffic separate from real demand.

A check that only contacts the web server won’t detect an expired entitlement or a broken installer. A check that always uses a cached package can miss a distribution outage. Vary the tested path deliberately. A single working device doesn’t establish that every region and platform is ready.

| Observation | What to check before escalating |
| --- | --- |
| No builds have completed | Is work expected? Compare the schedule, outstanding requests and age of the last usable result. |
| Builds pass but the preview is slowing down | Check the [end-to-end wait](observability.md) and whether a deadline is threatened. |
| Several jobs report the same outage | Coordinate one [incident](../incidents.md) and list affected workflows. Preserve individual records for diagnosis. |
| The probe stopped reporting | Check its last expected heartbeat from outside the monitored path. A silent probe leaves service health unknown. |

Interrupt someone when a timely action matters. Route a gradual increase in storage use to planned work if there’s ample time to respond. A service that runs overnight and [overnight support](../role/operations.md) are separate commitments.

## Test the alert from trigger to recovery

In an approved test route, simulate a missed checkpoint and a missing probe. Confirm the recipient, delivery delay, access to evidence, acknowledgment, escalation and recovery notice. If the build scheduler is down, can the monitor still run and can the responder open the instructions?

For each disruption, record when the problem became detectable, when the responder learned of it, when users were affected and when the first report arrived. An alert before the first report may still be late. Track missed incidents and false alarms too. When a user discovers a problem first, find out which part of their workflow the checks didn’t exercise. Keep reporting easy.

[Examples from Apex Legends and Guild Wars 2](../sources/live-games.md#how-soon-can-operations-tell-something-is-wrong)

[Prometheus on alerting and monitoring the monitors](https://prometheus.io/docs/practices/alerting/) · [Google SRE Workbook on alert quality and low traffic](https://sre.google/workbook/alerting-on-slos/) · [Incident response](../practice/incident.md)
