---
tags: [Reference, Playtesting, Verification]
defines: [game client, game server, client, server, dedicated server, listen server, replication]
---

# Game clients, servers and replication

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/client-server.md)</span>

A **client** requests or uses a service. A **server** provides it. In a networked game these words often refer to programs, not the machines they run on. One computer can run a server and two test clients as three separate [processes](execution.md).

## One door, two players

In a game where the server has the final say, a client can ask to open a door. The server checks whether the player has a key and changes the door’s state. **Replication** is how the game communicates relevant state to other participants. Each client still has to display the result.

If the server says “open” and a player sees a closed door, ask what the client received before investigating the animation. A player joining later may need the current state even though they weren’t present for the original action.

## Two ways to host the match

- A **listen server** also hosts a local player. The host can see a change without waiting for a message to travel to a separate machine.
- A **dedicated server** runs the match without a local player. The players connect through separate clients. Dedicated here doesn’t require a whole physical machine per match.

Testing only as the host can miss a problem that affects remote players. Test a second client and a late joiner. A [matchmaking service](../game/matchmaking.md) may have brought everyone together without running the match itself.

[Multiplayer checks](../game/multiplayer-tests.md) · [Network conditions](../game/network-tests.md) · [Offline and online modes](connectivity.md)

## References

- [Unreal Engine: Networking overview, client-server example and network modes](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine)
