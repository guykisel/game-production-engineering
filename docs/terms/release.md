---
tags: [Reference, Delivery, Operations]
defines: [early access, soft launch, alpha, beta, retirement]
---

# Release and support states

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/release.md)</span>

Record **who can play** and **what the team still supports** separately, by platform or region where necessary.

## Which release?

A team builds the **Release** configuration on Monday, selects a **release candidate** on Tuesday and opens a test region on Friday. What could a player download on Wednesday?

- [Visual Studio’s Release configuration](https://learn.microsoft.com/en-us/visualstudio/debugger/how-to-set-debug-and-release-configurations?view=vs-2022) selects build settings. Other tools use [different names](platforms.md#configuration-names-depend-on-the-build-system). Monday’s result says nothing about distribution.
- A [candidate](../game/releases.md) identifies what the team proposes to ship. Tuesday’s choice doesn’t tell you whether testers got early access.
- Friday’s event tells you when that region opened. Check the distribution channel and eligibility on Wednesday. A preloaded package can be downloadable before it’s playable.

## Availability

**Internal**, **limited access** and **publicly available** describe the audience. A **launch** is an event: say what opened, where and to whom. A soft launch might open one region. Steam Early Access lets people buy a playable game before full release.

**Alpha** and **beta** may name a development milestone or a test audience. “Feature complete” and “open to all players” answer different questions. State the criterion rather than inferring it from the label.

## Support

- **Active development:** new features or content are planned.
- **Maintenance:** the team still supports a defined scope of fixes or compatibility work.
- **Sunset:** the team is winding down a specified service or [version](version.md "Identify the supported client, content or service version before withdrawing it.").
- **Retired:** the named obligation has ended. Specify the date and what stopped.

Delisting ends new sales through a channel. A server shutdown ends a network service. Ending patches is another decision. A game could be delisted, still playable and still receiving fixes.

## Related reading

- [Steamworks: Early Access](https://partner.steamgames.com/doc/store/earlyaccess)
- [Steamworks: removing a product](https://partner.steamgames.com/doc/store/retire_app)
- [Production phases](phase.md) and [operating models](operations.md)
