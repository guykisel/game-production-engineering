---
tags: [Reference, Verification, Systems]
defines: [testability, controllability, observability]
---

# Testability

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/testability.md)</span>

Testability depends on the ability to set up the conditions for a test and observe the result.

**Controllability** is the ability to create the required state. **Observability** is the ability to determine what happened.

| Test | What you need to control | What you need to observe |
| --- | --- | --- |
| [First login](../game/new-player.md) | An identity with no existing profile | A profile was created, not loaded |
| [Matchmaking](../game/matchmaking.md) | Ratings and the other players in the queue | Which players the rules considered eligible |
| [Late join](../game/multiplayer-tests.md) | A door already open before the client connects | The joining client sees the open door |

[Riot’s account of automated testing for League of Legends](https://www.riotgames.com/en/news/automated-testing-league-legends) gives a concrete example. Its Python tests could issue commands and query game state through interfaces exposed by both the client and the server. The game supplied part of the test infrastructure.

A test runner can launch the game a thousand times. It can’t guarantee a fresh account if the account service has no way to supply one.

When designing a feature, ask who can arrange the starting state, observe the outcome and prepare for another run after a crash. The missing capability might belong in the game, a service or a lab tool. Sometimes a small test of the underlying rule is enough.

[Embedded and external game tests](../game/test-packaging.md) · [Software testability](https://en.wikipedia.org/wiki/Software_testability) · [Verification and validation](verification.md) · [Automated checks without a GPU](../game/headless.md)

**Source trail:** [A match, an allocation and a connection](../sources/matchmaking.md) · [Test accounts and first-time player state](../sources/accounts.md)

<!-- AUTHOR NOTES: Controllability and observability are two dimensions, not an exhaustive definition. Examples describe capabilities, not permission to alter live state. -->
