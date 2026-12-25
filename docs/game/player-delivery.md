---
tags: [Explainer, Content, Delivery]
---

# Getting an update onto a device

> [!WARNING]
> **Generated draft · needs rewrite**

A player accepts an invitation to a match. How much data must they download and how much space must they free before they can join?

[Google Play Asset Delivery](https://developer.android.com/guide/playcore/asset-delivery) distinguishes install-time, fast-follow and on-demand asset packs. A pack downloaded automatically after installation can still consume metered data. An on-demand pack can save bytes for people who never enter that mode, but block the first session for everyone who does.

Compare three journeys: a clean install, an upgrade from the previous release and a returning player several releases behind. Record network bytes including retries, peak disk use and time to the same playable state. On an older phone, include unpacking time and whether the device can run the result within its memory budget.

If the new installer looks faster, check whether it moved a download from the store to the lobby.

[Size terminology](../terms/downloads.md) · [One small edit](../patch-size.md) · [Content selection](selection.md)

**Source trail:** [Which files from the last release still matter?](../sources/release.md)

<!-- AUTHOR NOTES: Use supported devices and network conditions, not invented demographics. A smaller initial install can move cost to launch. -->
