---
tags: [Reference, Economics, Operations, Systems]
---

# Tools and infrastructure investment across game studios

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/studios.md)</span>

The same studio can need different tools for a sequel, a new prototype and a game receiving regular updates. Compare the work a tool has to support before comparing [staffing ratios](investment.md). The accounts below describe particular projects and decisions. They don’t establish a typical budget by genre or studio size.

## Small teams and reusable tools

**One developer, four months on a localization tool.** In [Localizing Papers, Please](https://dukope.tumblr.com/post/83177288060/localizing-papers-please-papers-please-was), Lucas Pope describes postponing localization until after release. Translators needed to fit text into precisely laid out documents. After considering image editing and commercial tools, he built a browser-based editor that showed the result in place. He reports four months of work to reach that point. That’s elapsed time reported by the developer, not a price for localizing a game or a count of everyone involved in translation.

**A small studio with established pipelines.** The [Butterscotch Shenanigans team page](https://www.bscotch.net/about) lists nine people, including a cofounder responsible for productivity engineering who also builds web technology. The studio’s [How Many Dudes timeline](https://blog.bscotch.net/post/indie-game-dev-timeline-for-how-many-dudes/) describes connecting a new game to existing deployment, localization, changelog and QA processes as full-time development began. A one-year project drew on 14 years of studio experience. The roster doesn’t tell us the cofounder’s time allocation or how many people worked on that game throughout the year.

**A time budget for a particular change.** [Coldblood’s GDC presentation](https://gdcvault.com/play/1035501/Making-Delightful-Tools-for-Sustainable) targets teams of fewer than eight. The speaker reports 15 days of work on a serialization change, including prototyping and edge cases. A separate example budgets a week to study dialogue systems, another to try alternatives and two to implement a language, with refinement continuing afterward (PDF pages 3, 20 and 84). The intended audience size isn’t a measured project headcount.

**A studio that grew.** [Wube’s team page](https://factorio.com/game/about) describes growth from three people to 31 in-house professionals plus outside contributors. The roles combine tools with rendering and operations with game services. For Factorio, compare the [2014 build server proposal](https://factorio.com/blog/post/fff-62), [cross-platform difficulties the following week](https://factorio.com/blog/post/fff-63) and [2017 account of continuous test execution](https://factorio.com/blog/post/fff-186). The later roster can’t tell us how many people maintained the server in 2014.

## New games and live games at the same company

In [Supercell’s 2022 retrospective](https://supercell.com/en/news/best-days/), the CEO describes applying the same small-team policy to new and live games as a mistake. The response included larger live teams, better tools and stronger outsourcing pipelines. Those changes happened together. The account doesn’t isolate the return from any one of them.

[Supercell’s 2026 account of Titan](https://supercell.com/en/news/game-engine-called-titan/) describes game teams getting approval to grow from about 20 people to 50 or 70. Tools designed around teams of 20 had to serve teams approaching 100. Urgent work repeatedly displaced planned improvements. An editor and tools lead describes the **shared engine team** growing from about 20 when he joined to nearly twice that. This isn’t the size of the editor team or the entire central technology group. Dividing it by one game’s headcount would charge that game for work shared across the portfolio.

A [Supercell device farm job description](https://supercell.com/en/careers/senior-automation-engineer-device-farms/b9c005e5-63ae-4a68-94c6-db2ba6e08a9e/) describes taking a prototype into service for multiple games. It distinguishes a working prototype from planned performance, audio and synchronized device tests. This is hiring intent, not evidence that those capabilities were delivered. Test labs are also outside the narrow developer productivity benchmark.

## What changed between games

**Mission design changed the cost of automated testing.** Ubisoft’s [The Division presentation](https://gdcvault.com/play/1026382/Automated-Testing-Using-AI-Controlled) reports five hours for nightly Manhattan mission checks and seven for weekend Underground checks. In The Division 2, less explicit objectives gave automated players fewer clues. Level designers helped embed guidance invisible to players. The speakers report about an hour of initial setup per mission plus maintenance (PDF pages 29–34). Execution time, authoring effort and the work of reviewing results are separate costs. Page 57 identifies report review as remaining work.

**Content dependencies changed where builds ran.** [Bungie’s Destiny 2 asset pipeline](https://gdcvault.com/play/1025430/Tools-Tutorial-Day-Bungie-s) describes 9.1 million tasks in the original game’s Earth example. Even a small change could require examining a large graph. The sequel’s pipeline let someone process the edited asset locally and download other packages from the build farm (PDF pages 15–18, 23–24 and 30–37). That’s a reason to invest in the boundary between local and shared work. More workers alone wouldn’t change the dependencies.

## Costs that grow across projects

**Branch coordination.** [Activision’s MergeBot presentation](https://gdcvault.com/play/1034772/MergeBot-Activision-s-Merge-and) reports 112 active configurations out of 279, more than 30 configuration changes and more than 400 successful merges per week (PDF pages 16 and 24). For this service, compare integrations, conflicts needing people and configuration changes. The successful merge count alone doesn’t measure work saved.

**Specialist maintenance.** [Insomniac’s web tools postmortem](https://gdcvault.com/play/1024465/Insomniac-s-Web-Tools-A) describes six games shipped, rising maintenance costs and the loss of two JavaScript specialists. The team moved toward a C++ client with Qt. The speaker questioned whether they would have chosen the original approach had they known the costs (PDF pages 205, 209–211 and 234). Reuse across several games didn’t remove the cost of maintaining expertise.

## Outsourced art and internal work

- [Forza Motorsport, GDC 2006 slides (PowerPoint)](https://media.gdcvault.com/gdc06/slides/S2681i2.ppt). The team describes two people in content coordination and three in QA, and late specification changes affecting every car. The staffing counts don’t tell us how much work outsourcing added or saved.
- [Volition, GDC 2008 slides (PowerPoint)](https://media.gdcvault.com/gdc08/slides/S6460i1.ppt). The partner used AlienBrain. Volition describes a small program that simulated checkout and file information for tools expecting a different system. Satisfying those tools didn’t establish equivalent source control behavior.
- [Chris Mielke on Gears of War 3, GDC Europe 2013 (PDF)](https://media.gdcvault.com/gdceurope2013/Presentations/824416ChrisMielke.pdf). The presentation recommends prompt feedback within 24 hours and planning for revisions. That’s a target, not a measured turnaround time.

[Estimate the review load for a partner delivery](../game/partners.md#what-stays-in-the-studio-after-outsourcing).

## Choosing a comparison

| Investment decision | Compare projects with similar… | Ask for… |
| --- | --- | --- |
| A localization editor | Layout constraints and frequency of text changes | Time from a translation edit to checking it in context |
| A shared build service | Asset dependencies, targets and local reuse | Time to try an edit, farm demand and delays during peak use |
| A device lab | Hardware coverage and simultaneous device requirements | Waits for eligible devices and effort keeping them usable |
| Automated gameplay tests | Mission structure, update frequency and expected lifetime | Setup per mission, runs per change, maintenance and review time |
| A central tools team | Supported projects, active branches and lifecycle stages | Shared work, work embedded in projects and time lost to interruptions |

Use the same period and [team boundary](../terms/size.md) on both sides. Separate the cost of creating a capability from the cost of adding the next game and operating it. Check [production workload](../terms/workload.md) alongside headcount. A project that inherits a working pipeline can look inexpensive even when the studio spends heavily to maintain it.
