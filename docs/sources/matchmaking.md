---
tags: [Reference, Verification, Systems]
---

# Matchmaking, allocation and connection

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/sources/matchmaking.md)</span>

Selecting players, assigning a server and connecting clients are separate operations. Each can succeed while the next fails.

## Trace the handoffs

1. In the [Open Match architecture guide](https://open-match.dev/site/docs/guides/matchmaker/), the Director fetches matches, requests a game server and assigns connection information to tickets. This is the architecture in that guide, not a requirement for every matchmaker.
2. Compare the [solo duel match function](https://github.com/googleforgames/open-match/blob/d781be1a3ce1b6b7fce495345b23256089f55de9/examples/functions/golang/soloduel/mmf/matchfunction.go) with [its tests](https://github.com/googleforgames/open-match/blob/d781be1a3ce1b6b7fce495345b23256089f55de9/examples/functions/golang/soloduel/mmf/matchfunction_test.go). One case puts the same ticket in two pools and expects no match. Another checks that each match contains two tickets. Neither assertion observes two clients connecting.
3. For a different layer, read [Agones’ Unity SDK test](https://github.com/Agones-dev/agones/blob/9fca6c863287944ebeb8acd714592b415c528a72/sdks/unity/Tests/Runtime/PlayMode/AgonesSdkComplianceTests.cs). A spy checks the outgoing readiness request. A successful assertion doesn’t mean a cluster actually has a ready server.
4. [Agones local development](https://agones.dev/site/docs/guides/client-sdks/local/) documents a useful limit: a local SDK server can accept a transition from Shutdown to Ready that an actual deployment doesn’t allow.

## A separate question after the connection

Compare Glenn Fiedler’s [deterministic lockstep](https://gafferongames.com/post/deterministic_lockstep/) and [snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/) using the same simulation. In the latter, buffering updates trades added delay for smoother motion. A connection test won’t tell you whether that trade worked.

**Missing evidence:** Which test records the assigned server, the server each client actually joined and the game state each saw? The two projects above illustrate separate checks, not one integrated deployment.

## In the guide

- [Matchmaking and session placement tests](../game/matchmaking.md)
- [Testability](../concepts/testability.md)
- [Testing latency, jitter and packet loss](../game/network-tests.md)
- [Multiplayer compatibility during updates](../crossplay.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
