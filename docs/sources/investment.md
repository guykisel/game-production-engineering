---
tags: [Reference, Economics, Operations, Collaboration]
---

# Staffing and spending on development tools and infrastructure

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/investment.md)</span>

Separate three decisions: how much engineering capacity to dedicate to shared tools, how to divide that time and how much equipment or service capacity to buy. A percentage for one doesn’t answer the others.

[Compare studio accounts by team size, game design and production stage](studios.md)

## Staffing benchmarks

[DX’s Q1 2026 headcount study](https://getdx.com/blog/devprod-headcount-benchmarks-q1-2026/) examined 39 companies across industries. For organizations with fewer than 1,000 engineers, DX reports that most allocated **2–6% of engineering headcount** to centralized developer productivity teams, averaging **4.7%**. The article doesn’t give the size of that subgroup. The range describes common practice in the sample, not an optimum or a game industry estimate.

The study includes build and release engineering, internal developer tools, test frameworks and developer support. It excludes product QA, test labs, general cloud infrastructure and most site reliability engineering. A console lab and an editor team serving artists need explicit treatment in a studio comparison.

[Abi Noda’s broader DX report](https://getdx.com/uploads/allocation.pdf) (PDF pages 2–3 and 7) reports **19% mean, 18% median** below 1,000 developers. Its categories extend to frontend and backend platforms, infrastructure, reliability and data. Participants volunteered information. The two reports have different scopes and aren’t a time series or independent estimates of the same quantity. Don’t average them or infer that investment fell.

**Example:** a studio with 300 people, including 100 engineers, has four engineers dedicated to build and test tools. That’s 4% of engineering headcount, not 4% of the studio. If 20 other engineers each spend a tenth of their time on project tools, that adds two full-time equivalents of effort. It doesn’t add two people to the central team. Count work by technical artists and other contributors separately if it falls outside the engineering denominator.

[DX’s interviews with 20 companies](https://getdx.com/blog/developer-productivity-team-when-to-establish/) describe teams formed before 100 engineers and others formed after thousands. Retrospective opinions about timing omit organizations that never formed such a team. [Will Larson on benchmarking](https://lethain.com/benchmarking/) explains how to use a difference to prompt investigation rather than set a quota.

## What game studios actually counted

| Account | What was reported | What’s missing from the number |
| --- | --- | --- |
| [Santa Monica Studio, TestMonkey](https://gdcvault.com/play/1028866/Tools-Summit-TestMonkey-Automated-Testing), PDF pages 6, 23 and 28 | Ben Hines reports less than half an engineer working on this automated testing system for many years, with costs mainly in development kits and servers. Developers could run tests locally and Jenkins repeated them after submission. | The figure covers one system, not all build engineering, test authorship or the original development cost. The team also relaxed a blocking policy as it grew. |
| [Rare, Sea of Thieves](https://gdcvault.com/play/1026366/Automated-Testing-of-Gameplay-Features), PDF pages 52 and 75 | People making changes were responsible for accompanying tests. Rare reports 17 full-time testers at release compared with 50 on Kinect Sports Rivals. | Different games and processes. Subtracting the two counts doesn’t establish savings from automation. Include test development, upkeep and execution. |
| [Guerrilla, Horizon Zero Dawn](https://gdcvault.com/play/1024685/Creating-a-Tools-Pipeline-for), PDF pages 17 and 98 | A small tools team built reusable capabilities. The game technology group did almost all the work on the node graph debugger. | Counting only the tools team misses development by other groups. The slides don’t establish a staffing ratio. |
| [Supergiant Games, team profiles](https://www.supergiantgames.com/team/) | The engineering profile describing the studio’s proprietary engine and tools identifies a point when improving the technology warranted a specialist. | A hiring rationale, not a headcount threshold or a comparison with buying tools. |

## Dividing the time available

[Will Larson’s infrastructure planning example](https://lethain.com/infrastructure-planning/) allocates 40% to user requests, 30% to platform quality and 30% to major initiatives. Those are shares of one infrastructure group’s capacity, not of company headcount. Use the split to ask what happens to maintenance and longer projects when requests grow.

[Google SRE’s on-call guidance](https://sre.google/sre-book/being-on-call/) derives eight people for a single-site rotation with two responders continuously on call and at most a quarter of each person’s time on duty. It also aims to protect at least half of SRE time for engineering. Neither number is a minimum size for a studio tools team. First decide [when a failure requires a response](../role/operations.md).

## Equipment and service budgets

[Ubisoft’s Far Cry 5 asset build presentation](https://gdcvault.com/play/1025444/The-Asset-Build-System-of) (PDF page 74) reports a typical nightly build taking two hours on one machine. Its Far Cry 4 comparison lists three hours on 13 machines for a different amount of work. Machine counts alone don’t establish cost or how many workers another project needs.

Start with the demand for a specific service: jobs by target, billable time per attempt, retries, peak concurrency and deadlines. For metered workers, check the provider’s [billing units and rounding](https://docs.github.com/en/billing/reference/actions-runner-pricing). For owned machines include replacement, support, power and idle capacity. Compare both with avoiding work through [reuse](../game/cache-operations.md). Include storage, transfers, licenses and administration on both sides where applicable.

## The next investment

Suppose a shared tool would cost $180,000 a year including support. At $100 per useful person-hour, it needs to return 1,800 hours a year to break even on time alone. Across 150 regular users and 200 working days, that’s **3.6 useful minutes per user per day**. With 75 users, it’s 7.2 minutes. Shorter unattended jobs don’t automatically return working time. Recovered capacity isn’t a payroll reduction.

Compare the next hire, a shorter project by existing staff, a purchased service and keeping the current process. Which improves the next [playtest](../game/assessment.md), reduces support work or meets an obligation the others miss? Check the result after adoption, including what users now have to do themselves.

[Break-even analysis](../value.md) · [Planning a role](../role/hiring.md) · [Hidden work](../hidden-work.md)
