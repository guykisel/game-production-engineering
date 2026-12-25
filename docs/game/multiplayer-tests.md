---
tags: [Explainer, Verification, Playtesting]
---

# The door opened. For which player?

> [!WARNING]
> **Generated draft · needs rewrite**

A player pulls a lever. The server marks a door open. The automated test passes. Another player walks straight into a closed door.

Did the change reach a client already in the room? Would someone joining later receive the current state if they missed the original event?

| Test setup | Evidence you can collect |
| --- | --- |
| Call the door logic directly | The right lever changes the door state |
| Run bots inside the server | The server handles many actors interacting with doors |
| Connect a separate game client | The client receives and applies the replicated state |
| Connect a second client after the lever was pulled | A late joiner gets the current state without witnessing the original event |
| Run a rendered client | The visible door moves and the player can walk through |

**Replication** is how state such as “door open” reaches other instances of the game. A bot that directly calls server logic might never use that path. And a test that starts two clients but only checks the server can still miss the bug.

A [client running without graphics](headless.md) can exercise real networking if it runs the relevant client code. A rendered client running in the cloud is still a client. What matters is which path ran and where you observed the result.

Keep the quick server test for the rule. For the late-join bug, join after the door opens and check from the newcomer’s side.

[Epic’s networking overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine) · [Gauntlet session automation](https://dev.epicgames.com/documentation/en-us/unreal-engine/gauntlet-automation-framework-in-unreal-engine) · [Where the test lives](test-packaging.md) · [Matchmaking](matchmaking.md) · [Network conditions](network-tests.md) · [Client performance](client-performance.md) · [Crossplay](../crossplay.md)

**Source trail:** [What does the test see?](../sources/tests.md) · [Paying for the right kind of test](../sources/multiplayer.md)

<!-- AUTHOR NOTES: The setup enables an observation; the test must actually assert it. Distinguish process roles from physical hosting and from headless rendering. -->
