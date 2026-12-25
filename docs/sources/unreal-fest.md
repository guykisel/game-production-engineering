---
tags: [Reference, Builds, Verification, Delivery]
---

# Unreal Fest talks on game production engineering

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/unreal-fest.md)</span>

Start with the question you’re investigating. The links go to recordings on the Unreal Engine and Unreal Engine Japan YouTube channels. The viewing notes use the session descriptions, not a review of the full recordings. The SEGA figures below come from the linked slides.

## Which checks should run before submission?

[SEGA and Epic Games Japan on Horde and Unreal Build Accelerator](https://www.youtube.com/watch?v=himSTnmq4YA) (Tokyo 2026, Japanese) · [Slides](https://www.docswell.com/s/EpicGamesJapan/KQ2VM7-UE_UFT2026_Horde_UBA)

On slides 27–29, Epic describes keeping preflight short and leaving broader coverage to CI. SEGA reports about **1,280 runs in nine months** and 224 potential errors caught (17.5% using the rounded run count). The rollout covered one stream, one platform and the Test configuration. About four in ten programmers used it. Available machines and acceptable wait time limited the scope.

Those 224 detections aren’t necessarily 224 distinct broken submissions prevented. The same error might recur, or the author might otherwise have caught it locally. To estimate the benefit, look for subsequent fixes and changes in failures on the shared branch. Include people who didn’t use preflight.

Compare the [Horde build automation tutorial](https://dev.epicgames.com/documentation/en-us/unreal-engine/horde-build-automation-tutorial-for-unreal-engine). Its example presubmit job compiles the editor against a shelved change. That answers a narrower question than whether a packaged game will run on a device.

## Where does the build time go?

| Question | Sessions to compare |
| --- | --- |
| What does the developer wait for? | [Improving Developer Iteration in Unreal Engine 5](https://www.youtube.com/watch?v=_gpJeeqIbjo) (2022) and [Setting up an Unreal Engine Studio the Epic Way](https://www.youtube.com/watch?v=102O0FOEzNY) (2024). Follow a change from editing to trying it. |
| What does Horde do beyond compiling code? | [A technical primer](https://www.youtube.com/watch?v=sZIOVNQfKxI) (Stockholm 2025) and [How Epic Games Uses Horde to Make Builds Better](https://www.youtube.com/watch?v=eHWPZ5K4ESI) (Orlando 2025). Separate build orchestration, remote execution, automated tests and device management. |
| Would more machines help? | [Operating at Epic Scale](https://www.youtube.com/watch?v=ZUlwqNbYWBQ) (2024) and [A Deep Dive into Unreal Build Accelerator](https://www.youtube.com/watch?v=mchB8z5r6ro) (Chicago 2026). Compare with the advice to measure how much time compilation accounts for on slide 19 of the Tokyo deck. |
| What can a smaller team reuse? | [S1T2’s Horde on a Budget](https://www.youtube.com/watch?v=a7V3JKs1a5s) (Bali 2025). The description places the server on AWS and build agents on local hardware. Compare who maintains each part, not just the cost of compute. |
| When can a cook safely skip work? | [Incremental Cooking in UE 5.7](https://www.youtube.com/watch?v=6L4Mz4FtMuY) (Chicago 2026). The description flags missed dependencies in legacy iterative cooking. [Check the resulting content](../game/incremental.md#checking-for-stale-output) before comparing times. |

## How does Riot support several games and releases?

- [Riot’s Multi-Game Unreal-Based Development Ecosystem](https://www.youtube.com/watch?v=9xxwQVdwcTQ) (2024): what belongs to shared infrastructure and what varies by game?
- [Implementing a Quality Cloud CI System Using Horde](https://www.youtube.com/watch?v=uL-zTweiJ6s) (Gold Coast 2024): what work does migrating an existing CI system involve?
- [Using Unreal Automation at Riot Games](https://www.youtube.com/watch?v=3ftOkc-cA7U) (Gold Coast 2024): follow an automation test through Unreal Automation Tool, Unreal Build Tool and BuildGraph.
- [Game Feature Plugins for Live Service Games](https://www.youtube.com/watch?v=exgDW9ktjYw) (Chicago 2026): how can one branch contain seasonal work intended for different releases? Compare [overlapping updates](../game/release-trains.md) with the number of branches required to support them.

## Which failures does automation expose?

- [Rare, Automated Testing at Scale in Sea of Thieves](https://www.youtube.com/watch?v=KmaGxprTUfI) (Europe 2019): compare Jessica Baker’s perspective on writing tests with [Rare’s deployment pipeline team](live-games.md#what-does-the-pipeline-team-own). These are accounts from the same project.
- [CI/CD Infrastructure for Efficient Mobile Game Development](https://www.youtube.com/watch?v=2zkrhspvPls) (2020): distinguish validating assets, exercising levels and delivering patches.
- [Embark Studios, Maintaining Build Stability](https://www.youtube.com/watch?v=N-cWMP5sdAg) (2022): what should warn a developer and what should prevent the rest of the team from adopting a change?
- [A Tech Artist’s Guide to Automated Performance Testing](https://www.youtube.com/watch?v=IamXWkYibZk) (Stockholm 2025): what must stay constant to compare two captures?

[Selecting tests](../game/test-selection.md) · [Scheduling shared workers](../game/farm-scheduling.md) · [Checks before a build](../preflight.md)
