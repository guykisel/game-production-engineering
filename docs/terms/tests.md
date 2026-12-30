---
tags: [Reference, Verification]
defines: [test case, test fixture, test suite, unit test, integration test, end-to-end test, regression test, smoke test]
---

# Test cases, suites and levels of testing

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/tests.md)</span>

A **test case** [checks](check.md "A single status in a review can summarize many individual cases.") a particular behavior under stated conditions. A **fixture** sets up the conditions, such as a saved game with one key. A **test suite** collects cases to run together.

A **unit test** isolates a small piece of behavior. An **[integration test](../game/integration.md#what-was-integrated "A test of two components doesn’t show that both edits reached the shared branch.")** checks how pieces work together. An **end-to-end test** follows a task through the systems it needs, from the initial action to the observable result. Say which systems were actually present. A simulated store can exercise checkout without confirming that a real purchase reaches the player.

## What did we run?

A designer says “one test.” The lab reports four [jobs](job.md). Both can be counting correctly. One case checks whether a player keeps a key after loading a save. The plan requires that check on two devices in two languages. If the lab schedules each combination separately, one case needs four jobs. A retry can add an attempt without adding [coverage](../concepts/coverage.md).

A [playtest](../game/playtests.md) could ask whether players understand what the key opens. Watching someone solve the puzzle gives different evidence from checking the inventory count.

## One rule at different levels

Suppose a locked door should consume a key exactly once. The team can check that rule at several levels:

| Scope | What the test does | What a pass leaves open |
| --- | --- | --- |
| Unit test | Give the function that calculates the new key count an initial count of one. Check that one successful use leaves zero. | Does opening the door call the function once? |
| Integration test | Connect the door to the inventory. Open it with two keys and then interact again. Check that one key remains. | Does the actual level use this door and inventory? |
| End-to-end test | Start the packaged game, collect two keys, open the door and save. Check the door and key count before and after reloading. | What happens on another platform or with an older save? |

For the last case, the expected result is one key left and an open door both before and after loading. An automated test that only checks whether the game stayed running wouldn’t detect the lost key.

[What decides whether the result is correct?](test-evidence.md)

## Purpose and cost

A **regression test** checks that behavior which worked before still works. Any row could serve that purpose. A **smoke test** is a quick initial check for problems serious enough to make further work unproductive. Epic’s automation framework specifically treats its Smoke designation as a speed promise.

Scope and cost are separate. A narrow calculation can be slow on a large input. A short path through a game can exercise several systems quickly. Record what a case covers and what it needs to run before [choosing when to run it](../game/test-selection.md).

[What makes a result observable](../concepts/testability.md) · [Maintaining coverage](../game/verification-maintenance.md) · [Integrating changes](../game/integration.md)

## References

- [Python unittest: Fixtures, cases and suites](https://docs.python.org/3/library/unittest.html)
- [Software Engineering at Google: Test size and scope](https://abseil.io/resources/swe-book/html/ch11.html)
- [Unreal Engine: Automation Test Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-test-framework-in-unreal-engine)
