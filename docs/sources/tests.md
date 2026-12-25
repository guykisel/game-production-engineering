---
tags: [Reference, Verification, Playtesting]
---

# What does the test see?

> [!WARNING]
> **Generated draft · needs rewrite**

Would a test still pass if the button were hidden behind another panel or the controller binding were missing? Should it call the button’s handler, simulate input, inspect a rendered frame or do all three?

## Follow one studio over time

The Factorio team’s [early build-server plan](https://factorio.com/blog/post/fff-62) leads to a later [running suite](https://factorio.com/blog/post/fff-186). After GUI problems, [the team described running tests with the graphics interface](https://factorio.com/blog/post/fff-288). [Friday Facts 366](https://factorio.com/blog/post/fff-366) explains how clicks exercise input processing and how the team arranged related tests to help diagnose failures. Read the GUI and test dependency sections together.

That’s one evolving account, not four independent studios. The linked [forum discussion](https://forums.factorio.com/viewtopic.php?f=38&t=98893) raises a useful objection: shuffled order can expose a test that silently relies on state left by another test.

**Two different dependencies:** knowing that a prerequisite test failed helps you interpret the next failure. Requiring the first test to leave a particular save file on disk makes the second harder to run alone.

## Compare other ways of observing the game

- [Riot’s Build Verification System](https://www.riotgames.com/en/news/automated-testing-league-legends) queries the client and server. Look for the change from fixed sleeps to waiting for a condition.
- [The Division’s client bots](https://gdcvault.com/play/1026069/Automated-Testing-Using-AI-Controlled) (GDC 2019, abstract) exercise missions through player input.
- [Rare’s shader testing talk](https://gdcvault.com/play/1034202/Automated-Testing-of-Shader) (GDC 2024, abstract) distinguishes screenshot comparisons from shader unit tests.

For each, ask what could still be wrong with the frame the player sees after the test passes.

## In the guide

- [What can we test without a GPU?](../game/headless.md)
- [Do I have to rebuild the game to change the test?](../game/test-packaging.md)
- [The door opened. For which player?](../game/multiplayer-tests.md)
- [Why did the suite get flakier if no test changed?](../suite.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
