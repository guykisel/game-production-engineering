---
tags: [Worked example, Verification, Operations]
---

# Maintaining automated tests as a game changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/verification-maintenance.md)</span>

A test can keep passing after it stops exercising the behavior named in its report. Check what the test reached, what it observed and what result would make it fail.

## The returning player test starts a new game

Suppose a nightly test loads an [old save](../terms/serialization.md), starts a match and checks that the character can move. A new recovery feature starts a fresh profile when a save can’t be read. The test still passes.

1. **Confirm the starting state.** Keep a synthetic save created by the older released version. A save made by the current editor doesn’t exercise the same upgrade.
2. **Check the outcome.** Verify that the expected character, checkpoint and earned item survived. Record whether the game migrated the save or took the recovery path.
3. **Check the test.** In isolation, supply a copy known to trigger recovery. The migration test should reject that result even if the game remains playable. Test recovery separately.
4. **Check that it ran.** Compare the expected versions and devices with completed cases. A missing test after a rename shouldn’t silently improve the [pass rate](test-reports.md#three-pass-rates-for-one-candidate "A missing case can drop out of the denominator and make every reported result look good.").

If the supported upgrade path changes, update the expectation with the team responsible for save compatibility. Keep the old case while a supported player can still arrive in that state.

[Tracing a missing result from the test plan to the report viewer](test-reports.md)

## The items survive but change owners

Suppose Jo saves with a sword and Kit saves with a shield. After loading, each player still has one item and the party still has one sword and one shield. Would the test notice if Jo now had the shield?

Check the owner of each item against the original save. Challenge the check with two copies of the loaded state. Reorder the player list in one and exchange the items in the other. If list order has no meaning, only the exchange should fail. Match players by their saved identities rather than their positions in the list.

## Closing the details panel selects the wrong item

Suppose a controller test opens the first item in a backpack, cancels and finds the same item highlighted. A menu that always returns to the first slot passes.

Start from the second item. Cancel, wait until the backpack accepts input again and reopen the details panel without moving the selection. Check whose details appear. This catches a highlight that returns to the right place while the next button press goes elsewhere.

Test consuming the last copy of the item separately. The original item is gone. Agree on the intended destination, such as the next remaining item, and include the case where the bag becomes empty.

## Revisit the suite after an escape

For a [defect that escaped](../terms/failure.md), replay the old checks against a known affected build when feasible. Did the test exist? Was it [selected](test-selection.md)? Did it run on the right device? Did it reach the affected state? Would its result have stopped the release in time?

A missed selection calls for a different repair from an assertion that accepts the wrong result. If each feature works separately, reproduce the sequence a player followed before adding more individual feature checks.

[War Dragons and VALORANT examples](../sources/live-games.md#what-slips-past-the-tests) · [Validating a check before it blocks changes](../validation.md) · [Testing a new player’s experience](new-player.md)
