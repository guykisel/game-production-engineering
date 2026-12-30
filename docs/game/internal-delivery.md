---
tags: [Worked example, Delivery, Playtesting, Operations]
---

# Continuous delivery to development and test environments

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/internal-delivery.md)</span>

A studio can automatically deploy each qualifying change to an internal test environment even if it plans to release the game to players only once. Name the destination and say what happens there. Publishing a build for QA to choose and installing it on every test kit are different policies.

## One change, several destinations

Suppose a designer lengthens the warning before a bridge collapses. The team wants to [playtest the new timing](playtests.md) at 2 p.m. The warning depends on client content and server timing, so both need to match.

| Time | What the pipeline does | What someone can verify |
| --- | --- | --- |
| 1:10 | [Continuous integration](../concepts/ci.md "Here the team checks the merged edit. The test device hasn’t received it yet.") checks the merged change. | The saved encounter passes the timing rule. Nobody has tried it on a device yet. |
| 1:20 | Deploys client [package](../terms/package.md#on-a-player-device "This is an installable output, not an editor dependency.") 42, content set B and server 17 to an isolated test environment. | An automated client joins server 17, loads B and triggers the warning. |
| 1:30 | Makes that combination available in the internal launcher. | QA can install it on demand without asking a programmer for a build. |
| 1:45 | The organizer selects that combination for the session. The launcher installs it on the reserved kits. | Launch and connection records confirm [what each kit ran](../trace.md). |
| 2:05 | Deploys the next qualifying change to the automated test environment. | The playtest continues with the selected versions on a separate server. |

If both groups use the same server, pinning the clients alone won’t protect the playtest. Reserve a compatible server or defer its update. A moving label such as `latest` can point to a different build by the time the second kit starts downloading.

The automated check established that the warning occurred. The playtest can establish whether people noticed it in time. Neither step authorizes a [player release](releases.md "A working playtest says nothing about storefront approval or who can download the game.").

## Which environment?

“Reset the environment” is risky advice during this session. Ask what someone wants to change and who else uses it.

- **Build environment:** the [worker image](worker-images.md), tools and settings used to make the package. Changing a [process environment variable](../terms/execution.md#one-export-two-different-results) can affect the next export without changing the running server.
- **Test environment:** the devices, accounts and services the session uses. Replacing the server could interrupt every participant. A [new account](new-player.md) might be enough to test a first visit.
- **Game environment:** the playable surroundings, such as the bridge, lighting and scenery. To restore the bridge after a collapse, the tester might only need to reload the encounter.

If the bridge stays broken after a reload, check whether the game restored a saved state before requesting a new server.

## What to update automatically

Choose a policy for each destination. A disposable test environment can take the next build as soon as the checks pass. A performance lab may need to finish a comparison first. A tester reproducing a crash may need yesterday’s build and its [debug symbols](crash-symbols.md).

Keep a record of the exact versions that passed together. When promoting a build, make those same artifacts available to the next group where possible. If a target requires repackaging or different configuration, identify what changed and repeat the affected checks.

For an internal tool, the development team may already be its production users. If an [editor update](tool-releases.md) prevents artists from opening the project, the studio has a [service incident](../service-behind.md) even if the game hasn’t launched.

## Internal delivery and public patch cadence

A game patched every two weeks might send dozens of builds to QA between updates. Use the frequency of the **step being automated** when estimating [how much time it could save](../value.md).

Suppose a studio prepares 24 public patches and 240 distinct internal test builds in a year. A ten-minute manual step performed once per public patch takes four hours a year. The same step performed once per internal build takes 40 hours. If the public patch reuses an internal result, don’t count that work twice.

Measure how long it takes from merging the change until the intended group can [try it](assessment.md). Track the time a group deliberately stays on an older build separately from the time it spends waiting for a requested one.

[Rare’s deployment pipeline team and Blizzard’s five-minute build pull](../sources/live-games.md#what-does-the-pipeline-team-own) · [Overlapping releases](release-trains.md)

[What CI and CD mean](../concepts/cd.md) · [Delivery, deployment and patch schedules](../sources/release.md#internal-delivery-and-public-releases) · [Choosing a build for a playtest](../playtest.md)
