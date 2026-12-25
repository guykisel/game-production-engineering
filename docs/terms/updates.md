---
tags: [Reference, Content, Delivery]
defines: [data-only]
---

# Code, content and data-only updates

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/updates.md)</span>

“Data-only” might mean no new client executable, no installation through a store, or no change to game behavior. Those are three different claims.

A balance table can change combat. A script shipped in a content archive may execute on the client. A server rule can change the outcome of a match without sending new files to any player.

Describe the change in four parts:

- **Payload:** values, assets, scripts or compiled code.
- **Consumer:** client, server or both, including the versions that understand it.
- **Delivery:** client package, downloadable content, configuration service or server rollout.
- **Effect:** what changes, for whom and when.

The file extension doesn’t establish what a platform permits. [Apple’s review guidelines](https://developer.apple.com/app-store/review/guidelines/#software-requirements) address downloaded code in §2.5.2. [Firebase Remote Config](https://firebase.google.com/docs/remote-config) describes changing behavior without publishing a new app version. Check the applicable rules for the actual change.

[Content selection](../game/selection.md) · [Playing together across versions](../crossplay.md)

<!-- AUTHOR NOTES: Platform rules change. Verify current terms for the actual channel before making any policy claim. -->
