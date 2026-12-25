---
tags: [Reference, Collaboration, Operations]
---

# Reading the job behind the title

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/discipline.md)</span>

A job ad tells you what an employer chose to ask for. It can’t tell you what interrupted the person doing the job last Tuesday. Use these examples to ask better questions about [the role](../role/index.md).

[Compare build, CI, DevOps, tools and release work across companies](jobs.md)

## Six titles containing “build”

These [Riot Games listings](https://www.riotgames.com/en/work-with-us#search=build) show how one employer divides the work. They aren’t independent evidence of industry practice.

- **Build Platforms:** the [senior](https://www.riotgames.com/en/j/8434994) and [staff](https://www.riotgames.com/en/j/8011859) descriptions both include investigating [bottlenecks](../concepts/constraints.md) across developer workflows, multi-month initiatives and a support rotation. Compare independent technical decisions with setting direction for a team.
- **Automation and Build Systems:** both [senior](https://www.riotgames.com/en/j/8293711) and [staff](https://www.riotgames.com/en/j/7959470) mention distributed automation and troubleshooting live service issues on call. Don’t infer the hours or assume a support rotation elsewhere has identical duties.
- **[Build Services](https://www.riotgames.com/en/j/8163299):** look for game and art workflows, monitoring, test automation and version management alongside build work.
- **[Technical Producer, Build & Release](https://www.riotgames.com/en/j/8115072):** prioritization, rollout, handoff and learning from operations appear in a production role. Who does that work on your team?

Compare [GitLab’s SRE role](https://handbook.gitlab.com/job-description-library/engineering/infrastructure/site-reliability-engineer/) with [Google’s release engineering chapter](https://sre.google/sre-book/release-engineering/). The former describes emergency response and regular on-call duties. The latter describes release engineers working alongside SREs and product engineers. Neither establishes a required org chart for a game studio.

[Write a job description](../role/hiring.md) · [Plan for operational work](../role/operations.md)

## What can interrupt the plan?

- Google SRE distinguishes [pages and tickets](https://sre.google/sre-book/dealing-with-interrupts/) and describes [operational overload](https://sre.google/workbook/overload/). Its [50% goal](https://sre.google/sre-book/eliminating-toil/) is a local policy, not a formula for how many engineers a studio needs.
- The [Google Testing Blog](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) describes reruns, quarantine and delayed detection. [AWS](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) explains why retrying can amplify load or duplicate effects. A [retry report](../role/retries.md) needs to distinguish service recovery from test validity.
- [Microsoft’s emergency access guidance](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access) describes monitoring, testing and reviewing emergency access in Entra. Check the actual procedure for your environment before deciding [when to act](../role/authority.md).

## Practitioner reading

[Essays on complexity and engineering judgment](judgment.md) pairs arguments about complexity, reliability and invisible work with decisions a game team could face.
