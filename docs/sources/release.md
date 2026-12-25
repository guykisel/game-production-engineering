---
tags: [Reference, Delivery, Content]
---

# Rebuilding and updating earlier releases

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/release.md)</span>

Recreating an old package and delivering an update to existing installations require different information about the earlier release.

A [clean build](../terms/clean.md) can be reproducible and still leave you unable to make the update your players need.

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
