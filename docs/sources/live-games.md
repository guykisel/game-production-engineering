---
tags: [Reference, Delivery, Operations, Verification]
---

# How live game teams build, test and release updates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/live-games.md)</span>

Start with the decision you need to make. The studio talks below describe specific periods, often years before the current version of a game. Page numbers refer to the downloadable PDF, including notes pages. Entries marked **abstract** are reading leads, not verified accounts of the full talk.

## How many releases are in progress?

**Bungie, Destiny 2.** Read these together:

- [Justin Truman, From Box Products to Live Service](https://gdcvault.com/play/1027599/From-Box-Products-to-Live) (2022, pp. 62–69) uses a train station to explain why a studio needs a repeatable way to finish one release while preparing the next. He describes five or six releases in different stages of development.
- [Shawna Williams, Live Service Release Planning](https://gdcvault.com/play/1034336/Live-Service-Release-Planning-Maintaining) (2024, pp. 5–15) describes six to eight major content releases in development at once in the period illustrated. Annual expansions, seasonal updates, scheduled maintenance patches and emergencies have different preparation schedules. The medium release template allowed about two days of buffer, reportedly used about three quarters of the time. These overlapping accounts don’t establish a growth rate or a universal buffer.
- For **staffing**, read Williams pp. 19–26 and 37. Rotating release marshals led triage and content decisions. Release management handled publication through platform pipelines. The talk also identifies repetitive work such as uploading store assets as an automation opportunity.

**Infinity Ward, Call of Duty: Infinite Warfare.** [Paul Haile, Shipping Call of Duty](https://gdcvault.com/play/1025380/Tools-Tutorial-Day-Shipping-Call) (2018, pp. 4–10, 15–18) distinguishes internal code releases at least three times a week from title updates. Look for the move from manually maintained lists of patch assets to checksums and manifests, and the diagram of four title updates in different stages. A code release count is not a public patch count.

[Work through a missed cutoff](../game/release-trains.md) · [Compare Riot’s patch schedule with its design deadlines](release.md#internal-delivery-and-public-releases)

## What does the pipeline team own?

**Rare, Sea of Thieves.** [Jafar Soltani, Adopting Continuous Delivery](https://gdcvault.com/play/1025318/Adopting-Continuous) (2018) reports over 150 releases to technical alpha audiences (p. 4). Pages 14–22 describe working on a shared main branch, controlling unfinished features and forming a deployment pipeline team responsible for infrastructure, workflow and test frameworks. Pages 30–37 cover a farm of 150 physical PCs, choosing tests, caching, unstable tests and time for improvements. The two counts describe different things. Neither sizes another studio’s farm. Compare [who writes the tests](investment.md#what-game-studios-actually-counted).

**Blizzard, Overwatch.** [David Clyde, The Data Building Pipeline of Overwatch](https://gdcvault.com/play/1024444/The-Data-Building-Pipeline-of) (2017, pp. 3, 32–41) separates a full data build from getting a developer onto a current build. Distributing work to 30 workers reduced the reported 12-hour build to four hours. The roughly five-minute pull depended on fetching less, reusing compiled results and building local changes. It wasn’t a five-minute full rebuild.

**Ubisoft, Rainbow Six Siege and Ubisoft Connect.** [Martin Lavoie on shared online services](https://gdcvault.com/play/1027000/Online-Game-Technology-Summit-From) (2021, pp. 33–35, 38–41) describes versioned service notifications, deployment tooling and a platform used across more than 200 games. That’s a portfolio count, not 200 simultaneous releases. Ask which deployment work a game team still owns.

## What slips past the tests?

**Riot, VALORANT.** [Aaron Cheney’s server performance investigation](https://playvalorant.com/en-us/news/dev/how-we-got-to-the-best-performing-valorant-servers-since-launch/) traces a report from a 22-client playtest into live data grouped by connected client count. Typical ten-player matches were a poor guide to the affected cases. The esports rollout waited until after a tournament stage. Compare the separate [2021 public beta plan](https://playvalorant.com/en-us/news/announcements/valorant-test-environment-starts-july-9/): which match configurations did each environment actually exercise?

**Pocket Gems, War Dragons.** [Nicholas Joebgen on persona-based testing](https://gdcvault.com/play/1027010/Better-Live-Game-Releases-with) (2021, pp. 5–14, 35–40) describes separate feature tests passing while players encountered problems in combined activities. Testers then followed player goals across features. The team retained the old pass quarterly and reported a 30% drop in player-reported bugs stemming from client releases. This before-and-after account doesn’t isolate the effect of the test method.

**EA.** Follow Jonas Gillberg from [Battlefield V test bots](https://gdcvault.com/play/1026308/AI-for-Testing-The-Development) (2019, pp. 3–4, 40–46) to [AI for Testing at EA](https://gdcvault.com/play/1028718/AI-Summit-AI-for-Testing) (2023, pp. 57–70). Compare the map and mode coverage problem with the later work on a bot interface and a ten-kit farm example. The follow-up is from the same speaker, not independent validation. Bots exercising a map don’t establish whether people enjoy playing it.

## How soon can operations tell something is wrong?

**Respawn, Apex Legends.** In [What Makes Apex Tick](https://www.ea.com/games/apex-legends/apex-legends/news/servers-netcode-developer-deep-dive) (2021), find “Boosting Our Response Time With Performance Metrics.” The team describes investigating individual matches, then weekly reporting and real-time alerts. A useful report for finding a trend could still arrive too late to respond to a failing server.

**ArenaNet, Guild Wars 2.** [Live Game Outage Analysis](https://www.guildwars2.com/en/news/inside-arenanet-live-game-outage-analysis/) describes a database upgrade rehearsed in development and staging, an interruption of just over 20 hours in Europe in 2020 and additional monitoring of database queues. Compare the earlier [Guild Wars microservices talk](https://gdcvault.com/play/1024442/-Guild-Wars-Microservices-and) (2017, pp. 31–35) on monitoring both games. A large volume of measurements doesn’t establish that a particular failure will be visible.

## Mobile games and online worlds

- **NCSOFT, Lineage.** [Inseok Oh and Jinhyung Ahn, Lineage Clone Wars](https://gdcvault.com/play/1027645/AI-Summit-Multi-Agent-Reinforcement) (2022, PDF pp. 28–30) report 110 environment updates in 20 days and describe generating code to keep a training simulator in step with the game. These were neither 110 player patches nor 110 test runs. When a new skill ships, which other systems must learn to represent it?
- **Niantic, Pokémon GO.** [Google’s account of the launch](https://cloud.google.com/blog/products/gcp/bringing-pokemon-go-to-life-on-google-cloud) uses database traffic as a proxy for demand. It reports 50 times the original target against a planning case of roughly five times that target. This is a provider’s description of a particular launch, not a recommended capacity multiplier or a count of players.
- **miHoYo, Genshin Impact.** [Creating Time-Limited Open Worlds for Summer Events](https://gdcvault.com/play/1034374/-Genshin-Impact-Creating-Time) (**abstract**). Which content must stop being available at the end of the event, and what progress must remain?

## GDC and other conference recordings

These YouTube links were checked against the conference channels’ descriptions. Where a slide deck is available, use its page numbers to find the relevant case. Another recording of the same project isn’t independent evidence.

| Question | Recording and related material |
| --- | --- |
| How does a studio prepare several releases at once? | [Bungie, From Box Products to Live Service](https://www.youtube.com/watch?v=ZLbvMWEAoyY) (GDC 2022). See [Truman’s slides and Williams’s later account](#how-many-releases-are-in-progress). |
| How did Rare adopt continuous delivery? | Jafar Soltani at [GDC](https://www.youtube.com/watch?v=cKfz2nEgaX8) and [PIPELINE](https://www.youtube.com/watch?v=8hXRvvFDztg) in 2018. Compare the [deployment pipeline slides](#what-does-the-pipeline-team-own) with [Robert Masella on gameplay testing](https://www.youtube.com/watch?v=X673tOi8pU8) ([slides](https://gdcvault.com/play/1026366/Automated-Testing-of-Gameplay-Features), GDC 2019). |
| Which parts of a multiplayer game can automation check? | [NetEase on Justice](https://www.youtube.com/watch?v=ohuNWkFjd7E) (GDC 2020) covers quest regressions and class balance. Compare the meaning of a failure in each case with [Activision on Call of Duty testing and profiling](https://www.youtube.com/watch?v=8d0wzyiikXM) ([slides](https://gdcvault.com/play/1025324/Automated-Testing-and-Profiling-for), GDC 2018). |
| What did a small team choose to automate? | [Seth Coster on DevOps at Butterscotch Shenanigans](https://www.youtube.com/watch?v=t9HRzE7_2Xc) (GDC 2020). Compare [the studio’s later account of reusing tools](studios.md). |
| What can tool builders learn from earlier games? | [David Lightbown’s interviews with game tool creators](https://www.youtube.com/watch?v=Zp4tJQJKIPs) (GDC Showcase 2021). Compare his [worked example of repeated dialogs](tools.md#matching-tools-to-tasks). |
| How do you deploy while people are playing? | [Scopely’s continuous deployment pipeline](https://www.youtube.com/watch?v=-SIZXfaYbiE) (AWS re:Invent 2014). Use the older infrastructure example to identify which parts can change without replacing the installed client. |

For recordings about build farms, preflight checks and sharing tools across games, see [Unreal Fest](unreal-fest.md).

## More talks to investigate

- [Epic, How Fortnite Designers Made Their Own Tools](https://gdcvault.com/play/1029377/Tools-Summit-How-Fortnite-Designers) (**abstract**). What did putting quest tools in designers’ hands change about the wait for new content?
- [Bungie, Pipeline Support for Feature Branches in Destiny](https://gdcvault.com/play/1025992/Pipeline-Support-for-Feature-Branches) (**abstract**). Which build and cache costs increased with concurrent branches?
- [Blizzard, Playtesting Overwatch](https://gdcvault.com/play/1025012/Tools-Tutorial-Day-Playtesting-Overwatch) (**abstract**). What did it take to get 12 developers into the same match?
- [Respawn, De-Coupling Studies to Embed User Research on a Live Game](https://gdcvault.com/play/1034534/UX-Summit-De-Coupling-Studies) (**abstract**). How do researchers return findings before independently scheduled features close?

[How an old test can pass for the wrong reason](../game/verification-maintenance.md)

[Compare studio size and investment](studios.md) · [Internal delivery](../game/internal-delivery.md) · [Setting alert deadlines](../game/alerting.md)
