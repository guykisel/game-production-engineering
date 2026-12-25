---
tags: [Explainer, Verification, Builds]
---

# Embedded and external game tests

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/test-packaging.md)</span>

Changing an embedded test may require a new game build. An external test can change independently within the limits of the controls and observations the game exposes.

A late-join test may check a door on the [server](../terms/client-server.md) instead of the joining client. To test the original package, the corrected check needs access to the client’s state without replacing that package.

| Where the logic lives | What’s convenient | What a change can cost |
| --- | --- | --- |
| Compiled into the test build | The test travels with the code it exercises and can inspect internal state | Recompile and redistribute the affected binaries |
| In a test level or Blueprint | Put actors, setup and checks next to the scene they exercise | Open the editor to iterate, then cook and distribute changed content for a packaged run |
| In an external runner | Revise the scenario or assertion without replacing the game | Work within the controls and observations the game already exposes |

If yesterday’s client already reported the door state, an external assertion could use that report. If only the server reported it, rewriting the runner won’t produce the missing observation.

[Riot describes an external Python harness](https://www.riotgames.com/en/news/automated-testing-league-legends) that used interfaces built into the client and server. The team separated workspace setup from the test so the same test could run locally and on the farm.

## How will someone review the change?

[Unreal functional tests](https://dev.epicgames.com/documentation/en-us/unreal-engine/functional-testing-in-unreal-engine) can use a Functional Test Actor and Blueprint logic. You can version the asset. An ordinary text diff of the binary asset won’t show a reviewer that the assertion still reads the server’s door.

Unreal’s [Diff Against Depot](https://dev.epicgames.com/documentation/en-us/unreal-engine/source-control-in-unreal-engine) gives reviewers an editor-based comparison. Try reviewing a change and reconciling two edits to the same graph with the tools the team actually uses. Those are different tasks.

One compromise: keep the observation in the game and the expected result in a separately versioned test. Record both revisions in the test report. Keep an embedded test when running it directly from a single build matters more.

[Unreal automation test plugins](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine) · [Gauntlet](https://dev.epicgames.com/documentation/en-us/unreal-engine/gauntlet-automation-framework-in-unreal-engine) · [Testability](../concepts/testability.md) · [Multiplayer tests](multiplayer-tests.md)

**Source trail:** [Observations available to automated tests](../sources/tests.md) · [Paying for the right kind of test](../sources/multiplayer.md)

<!-- AUTHOR NOTES: These are placement choices, not engine requirements. An editor run, an updated content package and a full game rebuild are distinct costs. No claim that test code belongs in player builds. -->
