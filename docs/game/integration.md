---
tags: [Explainer, Verification]
---

# Integrating game changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/integration.md)</span>

A level change can break a game without changing a line of code. A designer might rename a spawn point that a mission script still expects to find.

Different [levels of testing](../terms/tests.md#one-rule-at-different-levels "A script alone can pass even if the level it reads no longer contains the spawn point.") get different evidence:

| Check | What a pass establishes in this example |
| --- | --- |
| Compile the script | The compiler accepts the lookup code. |
| Inspect the saved level | A spawn point with that name exists in the saved data. |
| Run the mission on target | The tested path reaches the spawn point in that build. |

A cheap check before submission can catch the rename. A later run on the integrated version can catch changes that only fail together.

[Multiplayer tests](multiplayer-tests.md) · [Testing client performance](client-performance.md)

[A tool update that merges cleanly and breaks an animation](../tool-merge.md)

[When the animation and the hit disagree](../coordination.md) · [How the integrated change reaches QA and playtesters](internal-delivery.md)

## What was integrated?

Suppose the designer fixes the level on a branch and a programmer updates the script on another. A tester combines both changes locally and runs the mission successfully. That’s evidence about the combination. It leaves open whether either change reached the shared game.

- **Integrating changes:** follow the [merge](../terms/revisions.md#git-commits) or submission into the shared revision. [Continuous integration](../concepts/ci.md) describes how regularly the team brings work together and checks it.
- **Integrating a component:** a team might wire a new mission system into the game. Ask which real data it can read and which events it can send.
- **Integration testing:** name the pieces exercised together. A script tested with a [stand-in](../terms/test-evidence.md) for the level can miss a renamed spawn point in the actual level.

If the shared build still fails, first compare the level and script revisions it used with the tester’s working combination.

## Foundations

[Continuous integration](../concepts/ci.md) · [Continuous delivery and deployment](../concepts/cd.md) · [Static analysis](../concepts/static.md)

## Further reading

- [Pre-submit and post-submit checks](https://abseil.io/resources/swe-book/html/ch23.html)
- [Unreal Data Validation](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine)
- [Automation tests](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine)

## Worked examples

[Test selection](test-selection.md) · [Maintaining the test suite](verification-maintenance.md)

[Interpreting a passing retry](../flaky.md) · [Validation of automated checks](../validation.md) · [Verification of agent-generated changes](../agent-feedback.md)

<!-- AUTHOR NOTES: Check the engine-specific claims against the linked manuals. Keep the example hypothetical and the general definition separate from engine terminology. -->
