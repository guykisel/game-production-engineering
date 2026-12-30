---
tags: [Explainer, Verification, Capacity]
---

# Console test lab capacity

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/console-lab.md)</span>

A console reserved during compilation is unavailable for testing. Installation time and reservations left behind by cancelled jobs can also reduce capacity.

Suppose a release test has to run on a particular console kit. You can start a hundred more cloud workers and still be one console short.

There are three different jobs here:

- **Schedule the test.** A hosted [CI](../concepts/ci.md) service can queue a request and collect the result.
- **Drive the session.** A lab machine reserves the kit, installs the package, starts the game and retrieves logs.
- **Run the game.** The physical [target](../terms/device.md "Three kits can run three tests without covering three hardware models.") exercises the platform build on the hardware the test calls for.

The lab can be somewhere else. What matters is access to an eligible device and a supported way to control it. [Epic’s Gauntlet documentation](https://dev.epicgames.com/documentation/en-us/unreal-engine/running-gauntlet-tests-in-unreal-engine) describes the target-specific integration needed for console deployment. [GitHub’s self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners) illustrate the distinction between hosted scheduling and execution on your own machines.

## How many tests can the lab actually run?

For example, a lab has four kits. A multiplayer test needs two at once. One kit is awaiting recovery. The lab can run **one** such session, not two. If the test also needs two [unused accounts](new-player.md) and only one is available, it can run **zero**.

Count time from reservation until the next test can use the device. Installation, sign-in, log collection and recovery can occupy the kit even when the game isn’t running.

[Multiplayer tests](multiplayer-tests.md) · [Eligible workers](build-farms.md) · [Moving the bottleneck](../bottleneck.md)

**Source trail:** [Paying for the right kind of test](../sources/multiplayer.md) · [Test accounts and first-time player state](../sources/accounts.md)

<!-- AUTHOR NOTES: Example topology only. No universal claim about cloud offerings, device location or platform-specific access terms. -->
