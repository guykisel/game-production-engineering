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

## Teaching managers about operational work

Start with a decision the group can make. A project lead may need to decide what can still fit before a milestone. A studio director may need to decide who can move a commitment when a shared service needs repairs.

### Cases to discuss

- **How much work can the team take on?** [Google SRE Workbook, Identifying and Recovering from Overload](https://sre.google/workbook/overload/), case study 2. A manager outside the on-call rotation and the people handling interruptions initially disagreed about workload. Pause before the team’s response. What would you want to see before accepting another project? This is a practitioner account, not a staffing formula.
- **Who can put reliability work ahead of a planned release?** [Google’s example error budget policy](https://sre.google/workbook/error-budget-policy/) uses a fictional multiplayer game service. Look at the exceptions and who resolves disagreements. For an internal build service, would a morning saved by two hours of manual installs count as a success?
- **Where should we invest in AI?** [DORA’s guide for software delivery teams](https://dora.dev/guides/how-to-innovate-with-generative-ai/) includes a section on leadership. Ask what the team expects to change for the user. Try [the pipeline timeline](../flow.md#try-different-stage-times) to distinguish earlier feedback from more completed work.

### A planning exercise for a studio

Start with [ten on-time playtests](../practice/raise.md). Ask whether a second group can start at the same time. Reveal the manual installs and skipped checks before inviting a second decision. If the proposed solution is automatic retries, give the group [the installer’s records](../practice/takeover.md) and ask when a person could still intervene. Then change one fact: suppose repeated requests can’t interrupt a completed install. Which risk disappeared? Which evidence is still missing?

### Facilitated exercises

[MIT Sloan’s Project Management Simulation](https://mitsloan.mit.edu/teaching-resources-library/project-management-simulation) lets participants choose a software project, adjust staffing and schedule pressure, and see how much rework surfaces later. [GamingWorks’ The Phoenix Project](https://www.gamingworks.nl/business-simulations/the-phoenix-project/) puts business and IT roles in the same exercise for three rounds, balancing project deadlines against service commitments. The provider lists one day and 8–12 participants. Descriptions reviewed, exercises not run. Check access and facilitation terms for workplace use.

### Did the lesson carry over?

Ask participants to predict an outcome before revealing it, explain any surprise, then revisit a real decision at the next planning meeting. Did the group identify an assumption it could check? For example, if people now budget for interruptions, compare the allowance with [actual support work](../role/operations.md), including work that never reached the central queue.

- [Sterman, Learning in and about complex systems](https://doi.org/10.1002/sdr.4260100214) (abstract) explains why making assumptions explicit, testing policies in simulations and improving group reasoning belong together.
- [Lacerenza et al., Leadership training design, delivery, and implementation](https://doi.org/10.1037/apl0000241) (meta-analysis, abstract, 335 independent samples) distinguishes participant reactions, learning, transfer to work and results. The authors report support for practice, feedback and sessions spaced over time.
- [Adobor and Daneshfar, Management simulations: determining their effectiveness](https://doi.org/10.1108/02621710610645135) (abstract, 49 teams) distinguishes individual learning from team performance in a business simulation. Winning a round doesn’t establish that someone can apply the lesson at work.

These studies don’t evaluate the two exercises above or establish their effectiveness with studio leaders.

## Practitioner reading

[Essays on complexity and engineering judgment](judgment.md) pairs arguments about complexity, reliability and invisible work with decisions a game team could face.
