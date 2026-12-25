---
tags: [Reference, Delivery, Content]
---

# Rebuilding and updating earlier releases

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/release.md)</span>

Recreating an old package and delivering an update to existing installations require different information about the earlier release.

A [clean build](../terms/clean.md) can be reproducible and still leave you unable to make the update your players need.

For game teams with multiple patches in progress, compare [Bungie and Infinity Ward](live-games.md#how-many-releases-are-in-progress).

## Internal delivery and public releases

[Martin Fowler](https://martinfowler.com/bliki/ContinuousDelivery.html) and [DORA](https://dora.dev/capabilities/continuous-delivery/) distinguish readiness to release from automatic deployment to production. [AWS’s delivery example](https://aws.amazon.com/devops/continuous-delivery/) includes automated deployment to nonproduction environments before a production decision. For [internal game builds](../game/internal-delivery.md), specify whether a passing change becomes available for installation or automatically replaces a running version.

- **Editor users:** [Epic’s UnrealGameSync reference](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-game-sync-reference-guide-for-unreal-engine) describes associating precompiled editor binaries with a changelist. Build status and the version a user synced are separate facts.
- **Testers:** [Steamworks branches](https://partner.steamgames.com/doc/store/application/branches) let a team make a test build available separately from the default branch. A branch can move. Keep the build identity for a reproduction.
- **Players:** compare Riot’s [League of Legends patch schedule](https://support.riotgames.com/en-us/league-of-legends/gameplay/patch-schedule-league-of-legends) with its [account of patch 9.13](https://www.leagueoflegends.com/en-us/news/dev/dev-life-of-a-patch/). The planned dates generally fall two weeks apart, with exceptions. The 2019 account explains why some balance decisions waited for live data while changes needing translated tooltips needed more lead time. Neither source gives the number of internal builds per patch.

## Work backward from an installed version

- [Unity Addressables 1.21: content update builds](https://docs.unity3d.com/Packages/com.unity.addressables@1.21/manual/content-update-builds-overview.html) tells teams to preserve `addressables_content_state.bin` for each published full build and platform when using that update path. A later build can overwrite the file. The manual also describes platforms where this workflow shouldn’t be used.
- [SteamPipe’s upload guide](https://partner.steamgames.com/doc/sdk/uploading) explains why the location of changed bytes inside pack files matters. Follow its examples of offsets, compression and reuse rather than estimating network traffic from the source edit alone.
- [Google Play Asset Delivery testing](https://developer.android.com/guide/playcore/asset-delivery/test) lists what local testing leaves out: packs come from storage, updates aren’t supported in that mode, and the wait-for-Wi-Fi path isn’t covered. Reinstalling the latest build won’t answer the upgrade question.

These are three separate delivery systems. The common question is what prior state has to survive on the build side or the player’s device.

A release review can check which baseline packages and update inputs would survive routine [CI](../concepts/ci.md) cache eviction. Testing the upgrade requires a device with the earlier version installed.

## In the guide

- [Getting an update onto a device](../game/player-delivery.md)
- [Patch size and asset layout](../patch-size.md)
- [Selecting content for an artifact](../game/selection.md)
- [Releases across platforms and regions](../game/releases.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
