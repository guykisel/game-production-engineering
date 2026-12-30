---
tags: [Reference, Verification, Capacity]
defines: [device]
---

# Device

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/device.md)</span>

“Tested on three devices” might describe three physical units of one model, three supported models or three virtual instances. Those counts answer different questions.

## What was connected?

[Android Debug Bridge](https://developer.android.com/tools/adb) can communicate with physical devices and emulators. A connected destination gives you somewhere to send a command. It doesn’t establish that the game launched or that its graphics performance represents a player’s phone.

In a [console lab](../game/console-lab.md), a controller machine can install a game on a development kit. The controller’s logs may say the command succeeded. Check which kit actually ran the package. If the issue involves input, identify the input device and player slot too.

## What can you conclude?

Three identical kits can let three sessions run at once. They don’t give you [coverage](../concepts/coverage.md) of three hardware models. A single representative phone can expose a heat-related slowdown but cannot establish its frequency across the audience. Match the device list to the decision: [capacity](../game/release-capacity.md), compatibility or [performance](../game/client-performance.md).
