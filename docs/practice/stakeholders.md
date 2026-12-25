---
tags: [Explainer, Collaboration, Systems]
defines: [stakeholder, stakeholders]
---

# Identifying stakeholders

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/practice/stakeholders.md)</span>

Stakeholders include people affected by a decision, not only the people who request, approve or implement it. The owner of a failing service may have no authority over the playtest schedule.

Suppose QA needs a console build by 2 p.m. You’re considering giving playtest jobs priority. Follow a job that would move up **and one that would move down**.

| Find someone who… | Ask them… |
| --- | --- |
| Needs the result | What can’t you do without it? When does it stop being useful? |
| Can show what happened | Could we trace the last late package together? |
| Can change the system | Which part of that wait would a priority change remove? |
| Would lose capacity | Which release check would start later? |
| Can accept the trade-off | Who can decide between these deadlines? |
| Will support the change | How will you notice and reverse a bad priority rule? |

Look past the people in the meeting. A test partner in another time zone, the person carrying the pager and players waiting for a crash fix may all be affected. One person can fill several roles. A stakeholder is someone with an interest in the outcome, not necessarily an approver.

If you don’t know who owns the decision, start with the person who can reproduce the impact and the team supporting the affected step. Ask **“Who would we need to involve before changing this?”** You don’t need a complete org chart to report a problem.

For an active outage, use the [incident route](incident.md) rather than waiting to finish this exercise.

[What does the next person need to try the change?](../coordination.md)

[SEBoK: identifying stakeholders](https://sebokwiki.org/wiki/Stakeholder_Needs_Definition) · [Users of the production pipeline](../game/customers.md) · [How to start the conversation](talk.md)
