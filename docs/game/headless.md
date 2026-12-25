---
tags: [Explainer, Verification, Capacity]
---

# What can we test without a GPU?

> [!WARNING]
> **Generated draft · needs rewrite**

Are we checking that the game asked for a prompt, or that the player could see it? The wrong input binding can produce the wrong text. A layout problem can hide the right text. Those failures need different observations.

Suppose the build worker has no GPU available to the job. The tutorial says “Press E” and the test reports that the prompt was displayed. What did it actually observe?

| Observation | What it establishes |
| --- | --- |
| The tutorial requested the prompt | The trigger fired |
| The UI selected a string and binding | The expected data reached the UI logic |
| A captured frame contains the prompt | It was drawn in that frame, at that resolution |
| A first-time player used the prompt | That player could act on it in that session |

A **headless** run may have no interactive window. Be more specific about rendering. [Unity’s desktop headless mode](https://docs.unity3d.com/6000.0/Documentation/Manual/desktop-headless-mode.html) can run without initializing a graphics device. Rendering to an offscreen target is different: it still produces pixels. Software rendering can produce pixels without exercising a player’s GPU or driver.

A worker with rendering disabled can still test progression, save/load and networking if the relevant code runs. It can’t show that another panel covered the prompt. Route a visual check to a rendering-capable worker. If none is available, report **not run** rather than passing the check on the strength of the trigger alone.

[New Player Experience](new-player.md) · [Multiplayer tests](multiplayer-tests.md) · [Client performance](client-performance.md) · [Console labs](console-lab.md) · [Worker eligibility](build-farms.md)

**Source trail:** [What does the test see?](../sources/tests.md) · [What makes two frames different enough to investigate?](../sources/visual.md)

<!-- AUTHOR NOTES: Check runtime capabilities and actual assertions. Do not infer hardware from a job label or assume all engines interpret headless the same way. -->
