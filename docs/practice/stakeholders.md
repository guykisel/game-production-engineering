---
tags: [Explainer, Collaboration, Systems]
defines: [stakeholder, stakeholders]
---

# Who are my stakeholders?

> [!WARNING]
> **Generated draft · needs rewrite**

The person who filed the ticket might not be the person losing time. The person who owns the failing service might not be able to change the playtest schedule. Which decision do you need made?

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

[SEBoK: identifying stakeholders](https://sebokwiki.org/wiki/Stakeholder_Needs_Definition) · [Who uses the pipeline?](../game/customers.md) · [How to start the conversation](talk.md)
