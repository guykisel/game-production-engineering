---
tags: [Explainer, Operations, Collaboration]
---

# Handoff before planned leave

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/cover.md)</span>

Confirm that the person covering the work has the necessary access, approval route and alerts. A runbook alone cannot provide them.

**Try a shift where the backup leads and you’re available but quiet.** Pick a normal task and a failure you can safely rehearse. Can your colleague find the current candidate, tell whether it reached QA and decide when to escalate using their own authorized access?

If you have to explain a step, improve the instructions. If you have to press a button for them, check the access or approval path. Don’t share credentials or remove a required second approval to make the rehearsal pass.

If a bot normally handles the work, [rehearse an incomplete handoff](takeover.md). Can the person covering tell which actions the bot might still take?

## A handoff you can copy

For recurring handoffs, fill in the schedule, current alerts and release links from the systems that maintain them. Show when the information was retrieved. Ask the people involved to confirm coverage and decide what can wait. A schedule entry alone doesn’t establish that someone accepted the shift.

```text
Coverage starts / ends (time zone):
Primary, backup and escalation contact who accepted:
Scheduled changes and decisions that cannot wait:
What can wait until I return:
How to recognize normal operation and where to find the runbook:
Known problems, safe fallback and when to stop:
Access and alert routing checked by:
What to record for my return:
```

Keep the completed note in the team’s approved private system. Have the person taking over summarize what they’ll do if the first build fails. Check the rest of their workload too. A name on a calendar doesn’t create spare time.

If there’s nobody available, ask the person accountable for the schedule what work to defer or what cover they’ll arrange. That’s a staffing decision, not a requirement to spend your vacation watching chat.

[Google SRE Workbook: on-call](https://sre.google/workbook/on-call/) · [Incident coordination](incident.md) · [Live access](../game/live-access.md) · [Work pressure](pressure.md)
