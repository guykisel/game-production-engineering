---
tags: [Explainer, Operations, Collaboration]
---

# Incident response and first update

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/incident.md)</span>

Establish who is coordinating the response and whether the impact is spreading. Report confirmed symptoms even if the cause is unknown.

**Use your team’s incident process and escalation contacts now if they apply.** If there’s a risk to people, accounts, private data or player purchases, involve the appropriate responders through the designated channel. You don’t need to prove the cause before asking for help.

## If you’re the first person reporting it

Say what you can observe, who’s affected, what you don’t know and what you need. For example:

> 13:10 UTC. QA can’t install today’s console candidate on either test kit. The 14:00 session is at risk. We don’t know whether other teams are affected. Can release support take point? I’ll collect package IDs and update here at 13:25 UTC.

Use an approved channel. Don’t paste credentials, player data or unreviewed logs. If someone is already coordinating, give them the new evidence rather than starting another response.

If a job can [prepare a report](../principles/work.md#collect-once-use-where-needed), use its approved links and add who’s affected and what help you need. Don’t delay the first warning while waiting for a complete report.

## If you’re coordinating

1. **Make ownership visible.** Name who’s coordinating, who’s making changes and who’s updating affected people. In a small group one person may cover several roles. Ask for backup early.
2. **Limit harm.** Consider pausing a rollout or using a tested fallback within your authority. Check whether reverting is safe for saved state. Preserve evidence when you can do so without delaying urgent mitigation.
3. **Keep one timeline.** Record observations, actions, owners and results. Label guesses. Coordinate changes so you can tell which one helped. Give the next update when promised, even if the cause is still unknown.
4. **Verify with the affected person.** A green upload isn’t a successful install. Did QA launch the intended version? If a fallback saved the session, say which checks it couldn’t support.

If you need to step away, get an explicit acknowledgement from the next coordinator. Once impact is controlled, [check what remains and arrange follow-up](after.md).

[Google SRE: Managing Incidents](https://sre.google/sre-book/managing-incidents/) · [Incident response for internal services](../incidents.md)
