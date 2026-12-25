---
tags: [Worked example, Delivery, Collaboration, Operations]
---

# Release notes, known issues and player support

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/working/release-notes.md)</span>

Before saying a fix is live, check who can use it. A developer may have fixed the problem days before a player can obtain the update. [Availability and activation](../game/releases.md) can also differ by platform, region or account.

## A patch delayed on one platform

Suppose players can’t claim an event reward. The fix works on an internal build. PC players can now install it, and the team has confirmed a new claim succeeds there. Console review is still in progress. Nobody has verified whether earlier missed rewards will be restored.

| Question | Evidence to request |
| --- | --- |
| Can we remove the known issue? | Which affected groups have a confirmed resolution? Keep the unresolved cases visible. |
| Can player support recommend updating? | Which version is available through the player’s store, and does updating help their particular case? |
| Can we promise missing rewards will arrive? | Has the team checked what happened to earlier claims? A successful new claim doesn’t answer this. |
| Can community management give a date? | Has the release owner confirmed a date for that audience? If not, agree on when to give the next status update. |

An example for review by the person authorized to communicate the change:

> The PC update fixes a problem that prevented new reward claims. The console update is still under review. We’re checking what happened to earlier missed claims. We’ll share another update here at 16:00 UTC.

Only promise that update once someone has accepted responsibility for it. Include the date if the message could be read on another day.

## When reports continue after release

Ask which platform and game version the player used and whether the claim happened before or after the update. Use the approved support channel for account-specific investigation. Don’t ask for account details in a public thread or recommend a repeat claim until the team confirms it’s safe.

Generate the list of changes from the versions actually delivered where possible. Have the relevant teams verify player-visible behavior, exceptions and wording. A list of merged edits alone can include disabled features and work intended for a later release.

[Overlapping updates and account repair](../game/release-trains.md) · [Coordinating a response](../practice/incident.md) · [Marketing and press builds](builds.md#marketing-capture-demo-builds-and-press-builds)
