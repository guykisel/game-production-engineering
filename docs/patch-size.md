---
tags: [Worked example, Delivery, Content]
---

# Patch size and asset layout

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/patch-size.md)</span>

The size of a source edit can differ substantially from the amount a player downloads. The updater may replace a whole bundle to deliver one changed file.

In this example, one megabyte of texture data changes. The updater replaces the entire 200 MB bundle containing it. A different layout would require a 5 MB download for the same edit.

| Updating devices | Whole bundle | Smaller transfer |
| ---: | ---: | ---: |
| 1 | 200 MB | 5 MB |
| 1,000 | 200 GB | 5 GB |
| 1,000,000 | 200 TB | 5 TB |

That’s **195 TB less traffic** at a million devices, assuming one transfer each, decimal units and no retries. For a player on a metered connection the relevant saving is 195 MB.

Don’t predict [patch size](terms/downloads.md) from bundle size alone. [SteamPipe](https://partner.steamgames.com/doc/sdk/uploading) tries to reuse unchanged chunks. A small edit that shifts or recompresses much of a pack can behave differently from one that stays in place. Measure a real upgrade from a named previous version.

[Player delivery](game/player-delivery.md) · [Size terminology](terms/downloads.md) · [Selecting content for an artifact](game/selection.md)

**Source trail:** [Rebuilding and updating earlier releases](sources/release.md)

<!-- AUTHOR NOTES: Decimal units and one successful transfer per device. Compare player traffic separately from publisher egress and cost. -->
