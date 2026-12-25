---
tags: [Reference, Delivery, Content]
defines: [download size, installed size, patch size, patch download, peak additional space]
---

# Download, install and patch sizes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/downloads.md)</span>

Download size measures [transferred data](io.md). Installation can require more free space than the final installed size.

[Archive size, compression and file checks](archives.md)

| Measurement | Boundary |
| --- | --- |
| Initial download | Network bytes needed for acquisition |
| Patch download | Bytes transferred from a named prior version to a named target |
| Installed size | Space occupied on disk after installation |
| Peak additional space | Most free space needed above the starting footprint during the update |
| Download to first play | Total network bytes through reaching a specified playable state |
| Runtime memory | RAM needed while running a particular scenario |

A small download can require a large file to be rewritten. A deferred download can move the wait to the first match. Report whether retries, optional packs and cached files are included.

[SteamPipe pack files](https://partner.steamgames.com/doc/sdk/uploading) · [Google Play Asset Delivery](https://developer.android.com/guide/playcore/asset-delivery) · [A one-megabyte change](../patch-size.md)

<!-- AUTHOR NOTES: Keep cold install, upgrade and first session separate. Show the starting version whenever citing a patch size. -->
