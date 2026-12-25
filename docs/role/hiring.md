---
tags: [Explainer, Collaboration, Operations]
---

# Writing a build engineer job description

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/role/hiring.md)</span>

Define which systems the engineer will maintain, what decisions they can make and when they will be on call. Build performance, worker availability and package delivery can fall under the same job title.

Compare recent requests with planned improvements. Identify which tasks belong to the role, which are shared and which require a handoff. Repeated transfers between teams can indicate unclear responsibilities.

[Compare build, CI, DevOps, tools and release jobs across employers](../sources/jobs.md). Try describing the user and the decision before choosing the title.

[Staffing benchmarks and examples from game studios](../sources/investment.md)

## Decide which work matters most

| Work you want done | Evidence to ask about |
| --- | --- |
| Reduce local iteration time | A change to a dependency graph, cook or cache. How did they verify the result was still correct? |
| Operate a shared build service | An incident, the fallback they chose and what they changed afterward. |
| Get the right build onto devices | A release they followed through packaging, distribution, installation and verification. |
| Coordinate changes across projects | A disagreement over priorities. Who could decide and how did the rollout affect other teams? |

If you need all four, describe who else is on the team. Tell candidates where you need independent judgment on day one and where they’ll have help.

## Example posting: Software Engineer, Build and Test Infrastructure

> You’ll help gameplay engineers and QA get a change from source control onto test devices in time for daily multiplayer sessions. You’ll own the CI jobs and test reporting. Our platform team runs the workers, and QA decides what the session needs to verify.
>
> You’ll write and maintain automation, investigate failed or misleading results and work with the owners of the game and services to resolve recurring problems. You can change job configuration through review. Changes to shared capacity go through the platform team.
>
> You’ll share weekday support with three other engineers, one week in four, 09:00–17:00 UTC. A separate team handles overnight alerts. Support weeks carry less planned project work. Outside the rotation you’ll have time for both small fixes and larger changes.
>
> We’re looking for someone who can write and debug software, trace a failure across machines and explain what the evidence supports to someone waiting on a build. Experience with multiplayer testing helps. We’ll teach you our engine and distribution tools.

The schedule and division of work are invented. Replace them with actual coverage, after-hours expectations, escalation options and authority. If nobody covers nights, say so. If you need a lead, name a decision they’ll make that other engineers won’t.

## An interview question

Give the candidate [the launch crash report](index.md) without the explanation. What would they ask QA? What evidence would they keep? What could they tell the group in five minutes? What would they change next week?

Listen for how they separate evidence from guesses. Give them the same facts you’d give a colleague. They shouldn’t have to guess your studio’s vocabulary.

[Compare public role descriptions](../sources/discipline.md) · [Budget for interruptions](operations.md) · [Overlapping responsibilities](../terms/roles.md)
