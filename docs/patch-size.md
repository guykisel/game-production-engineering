---
tags: [Worked example, Delivery, Content]
---

# How big is a one-megabyte change?

> [!WARNING]
> **Generated draft · needs rewrite**

Where did you measure that megabyte: in the source file, in the package or on the player’s connection? Check how much data shares the changed bundle and which prior version the updater is patching.

Imagine changing one megabyte of texture data. The updater replaces the entire 200 MB bundle containing it. A different layout would require a 5 MB download for the same edit.

| Updating devices | Whole bundle | Smaller transfer |
| ---: | ---: | ---: |
| 1 | 200 MB | 5 MB |
| 1,000 | 200 GB | 5 GB |
| 1,000,000 | 200 TB | 5 TB |

That’s **195 TB less traffic** at a million devices, assuming one transfer each, decimal units and no retries. For a player on a metered connection the relevant saving is 195 MB.

Don’t predict patch size from bundle size alone. [SteamPipe](https://partner.steamgames.com/doc/sdk/uploading) tries to reuse unchanged chunks. A small edit that shifts or recompresses much of a pack can behave differently from one that stays in place. Measure a real upgrade from a named previous version.

[Player delivery](game/player-delivery.md) · [Size terminology](terms/downloads.md) · [Which content belongs?](game/selection.md)

**Source trail:** [Which files from the last release still matter?](sources/release.md)

<!-- AUTHOR NOTES: Decimal units and one successful transfer per device. Compare player traffic separately from publisher egress and cost. -->
