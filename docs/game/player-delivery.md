---
tags: [Explainer, Content, Delivery]
---

# Getting an update onto a device

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/player-delivery.md)</span>

The time until a player can join a match includes any required download, installation and version checks.

[Google Play Asset Delivery](https://developer.android.com/guide/playcore/asset-delivery) distinguishes install-time, fast-follow and on-demand asset packs. A pack downloaded automatically after installation can still consume metered data. An on-demand pack can save bytes for people who never enter that mode, but block the first session for everyone who does.

Compare three journeys: a clean install, an upgrade from the previous release and a returning player several releases behind. Record network bytes including retries, peak disk use and time to the same playable state. On an older phone, include unpacking time and whether the device can run the result within its memory budget.

If the new installer looks faster, check whether it moved a download from the store to the lobby.

[Size terminology](../terms/downloads.md) · [One small edit](../patch-size.md) · [Content selection](selection.md)

**Source trail:** [Rebuilding and updating earlier releases](../sources/release.md)

<!-- AUTHOR NOTES: Use supported devices and network conditions, not invented demographics. A smaller initial install can move cost to launch. -->
