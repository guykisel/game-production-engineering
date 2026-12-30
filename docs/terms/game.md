---
tags: [Reference, Systems, Delivery]
defines: [game]
---

# Game

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/game.md)</span>

“The game works offline.” Could a player start a new campaign without a network connection? Could a developer make tomorrow’s build? Those are different promises.

| What someone means by “the game” | Try this |
| --- | --- |
| The [project](engine.md) | Open it from a fresh workspace. Check which tools and dependencies it needs to retrieve. |
| The installed [client](client-server.md) | Launch the intended package without a connection and try the named activity. |
| A match or session | Check who hosts the simulation and what happens when that host leaves. |
| The ongoing [player experience](operations.md) | Check whether progression, seasonal events and rewards remain available. |

An offline campaign can ship from a studio that needs network access to [make a build](../game/offline-builds.md). An online game can have local tools that work during an outage. Describe [connectivity](connectivity.md) for a particular actor and action, including whether this is the first launch or a return visit.
