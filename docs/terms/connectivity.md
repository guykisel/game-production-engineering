---
tags: [Reference, Operations, Playtesting]
defines: [offline-capable, online required, online features optional]
---

# Connectivity and multiplayer

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/connectivity.md)</span>

Describe a **mode on a platform**, not necessarily the whole game.

| Term | Meaning here |
| --- | --- |
| Offline-capable | A player can start and play the specified mode without a connection after setup. |
| Online features optional | The mode still works offline, but features such as leaderboards are unavailable. |
| Online required | The mode needs a connection. Say whether that’s at launch, periodically or throughout play. |

Mention installation, initial activation and account checks separately. A campaign might run disconnected after login but fail to start on an isolated test device.

**Single-player** and **multiplayer** describe who plays together. Local multiplayer can work offline. A single-player game can require a server. Peer hosting and dedicated servers describe where a network session runs.

For a [playtest](../game/playtests.md), state exactly what will be unavailable. Losing internet access and losing a matchmaking service are different tests.

## Related reading

- [Steamworks: multiplayer and hosting options](https://partner.steamgames.com/doc/features/multiplayer)
- [Operating model and LiveOps](operations.md)
