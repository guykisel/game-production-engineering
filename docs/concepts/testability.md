---
tags: [Reference, Verification, Systems]
defines: [testability, controllability, observability]
---

# Testability

> [!WARNING]
> **Generated draft · needs rewrite**

Before asking how to automate a test, try writing down what has to be true just before it starts. Can you make that happen twice?

Two useful parts of **testability** are **controllability** (can you put the system in the state you need?) and **observability** (can you tell what happened?).

| Test | What you need to control | What you need to observe |
| --- | --- | --- |
| [First login](../game/new-player.md) | An identity with no existing profile | A profile was created, not loaded |
| [Matchmaking](../game/matchmaking.md) | Ratings and the other players in the queue | Which players the rules considered eligible |
| [Late join](../game/multiplayer-tests.md) | A door already open before the client connects | The joining client sees the open door |

[Riot’s account of automated testing for League of Legends](https://www.riotgames.com/en/news/automated-testing-league-legends) gives a concrete example. Its Python tests could issue commands and query game state through interfaces exposed by both the client and the server. The game supplied part of the test infrastructure.

A test runner can launch the game a thousand times. It can’t guarantee a fresh account if the account service has no way to supply one.

When designing a feature, ask who can arrange the starting state, observe the outcome and prepare for another run after a crash. The missing capability might belong in the game, a service or a lab tool. Sometimes a small test of the underlying rule is enough.

[Do I have to rebuild the game to change the test?](../game/test-packaging.md) · [Software testability](https://en.wikipedia.org/wiki/Software_testability) · [Verification and validation](verification.md) · [Automated checks without a GPU](../game/headless.md)

**Source trail:** [A match, an allocation and a connection](../sources/matchmaking.md) · [How fresh is a fresh test account?](../sources/accounts.md)

<!-- AUTHOR NOTES: Controllability and observability are two dimensions, not an exhaustive definition. Examples describe capabilities, not permission to alter live state. -->
