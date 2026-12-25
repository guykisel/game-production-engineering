---
tags: [Reference, Verification, Capacity, Playtesting]
---

# Paying for the right kind of test

> [!WARNING]
> **Generated draft · needs rewrite**

A test that opens a door on the server says little about a second player’s view. What would it cost to add that observation?

## Read the test, then read the cost

In [Robert Masella’s Sea of Thieves slides and notes](https://gdcvault.com/play/1026366/Automated-Testing-of-Gameplay-Features) (GDC 2019), use the PDF page numbers, not the smaller slide numbers:

- **44–49:** One client turns a ship’s wheel. The test transfers control through the server to a second client to verify the angle. Look at where the Blueprint waits for both clients to be ready.
- **60–66:** Loading assets and establishing connections made map-based tests expensive. The team introduced actor tests that kept Unreal concepts without paying for a whole map every time.
- **67:** Three skeleton attack checks share a setup. Compare the time saved with the diagnosis you’d get if an early failure prevented the other checks from running.

Compare [Google’s test sizes](https://testing.googleblog.com/2010/12/test-sizes.html), which describe resources tests can use, with [hermetic servers](https://testing.googleblog.com/2012/10/hermetic-servers.html), which bring dependencies into the test environment. A local server can still exercise the wrong client path. A higher-level test can still be repeatable.

## What if the test machine fails?

[Ben Hines’ TestMonkey deck](https://gdcvault.com/play/1028866/Tools-Summit-TestMonkey-Automated-Testing) (GDC 2023), PDF pages 22–24, covers claiming failures, relaxing a submission gate and checking kits before assigning them. One shared controller problem could make the whole pool look unhealthy. If ten kits all fail the same check at once, which *eleventh* machine would you investigate?

[An adaptation of the Sea of Thieves approach to Minecraft](https://gdcvault.com/play/1027345/Lessons-Learned-in-Adapting-the) (GDC 2021, abstract) is a lead for studying transfer between projects. It isn’t an independent measurement of the original team’s results.

## In the guide

- [The door opened. For which player?](../game/multiplayer-tests.md)
- [Do I have to rebuild the game to change the test?](../game/test-packaging.md)
- [The pipeline is in the cloud. Where’s the console?](../game/console-lab.md)
- [What can a cloud GPU tell us about player performance?](../game/client-performance.md)
- [All source trails](index.md)

<!-- AUTHOR NOTES: Keep observations separate from the questions they suggest. Update source locators when changing editions. -->
