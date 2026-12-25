---
tags: [Explainer, Verification, Capacity]
---

# Testing without a display or GPU

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/headless.md)</span>

A test can check a game event without checking its appearance on screen. A **headless** process runs without an interactive display and may still render frames.

For example, a test of a “Press E” tutorial prompt can observe several different events.

| Observation | What it establishes |
| --- | --- |
| The tutorial requested the prompt | The trigger fired |
| The UI selected a string and binding | The expected data reached the UI logic |
| A captured frame contains the prompt | It was drawn in that frame, at that resolution |
| A first-time player used the prompt | That player could act on it in that session |

[Unity’s desktop headless mode](https://docs.unity3d.com/6000.0/Documentation/Manual/desktop-headless-mode.html) can run without initializing a graphics device. Rendering to an offscreen target is different: it still produces pixels. Software rendering can produce pixels without exercising a player’s GPU or driver.

In Godot, [running with `--headless` and exporting a dedicated server](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_dedicated_servers.html) are separate choices. A dedicated server export can strip textures and materials from selected resources. A visual test therefore needs both a rendering path and a build containing the visual assets.

A worker with rendering disabled can still test progression, save/load and networking if the relevant code runs. It can’t show that another panel covered the prompt. Route a visual check to a rendering-capable worker. If none is available, report **not run** rather than passing the check on the strength of the trigger alone.

[New Player Experience](new-player.md) · [Multiplayer tests](multiplayer-tests.md) · [Client performance](client-performance.md) · [Console labs](console-lab.md) · [Worker eligibility](build-farms.md)

**Source trail:** [Observations available to automated tests](../sources/tests.md) · [Visual differences between frames](../sources/visual.md)

<!-- AUTHOR NOTES: Check runtime capabilities and actual assertions. Do not infer hardware from a job label or assume all engines interpret headless the same way. -->
