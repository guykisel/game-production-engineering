---
tags: [Explainer, Verification, Measurement]
---

# Cloud GPU tests and player hardware

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/game/client-performance.md)</span>

Cloud tests can show performance changes between revisions on the same setup. Estimates for player hardware require evidence from representative devices.

If the [worker doesn’t render frames](headless.md), it can’t answer a [frame-rate question](../terms/game-loop.md). Suppose we give it a [GPU](../terms/rendering.md).

A nightly test flies the camera through a crowded town. On a particular cloud instance, the same route used to take 12 ms per frame. Tonight it takes 16 ms. Is that worth investigating? Yes. Does it tell you whether the game holds 60 frames per second on a minimum-spec laptop? No.

An [AWS G5 instance](https://aws.amazon.com/ec2/instance-types/g5/) uses an NVIDIA A10G GPU. A player’s laptop might have integrated graphics, shared memory and a cooling system that reduces clock speeds after several minutes. The same scene can be limited by different resources.

| Question | Useful setup |
| --- | --- |
| Did this change slow down the town scene here? | Repeat the route on a consistent image and instance type. Record normal variation, driver, resolution, graphics settings and cache state. |
| Will the laptop meet the [target](../terms/platforms.md#which-target "Here the target is a sustained frame rate on a specified laptop, not a program to compile.")? | Run the packaged client on that hardware, long enough to observe sustained performance. Inspect slow frames as well as averages. |
| Which machines should we test next? | Start with supported configurations and evidence about the actual audience. A [storefront survey](https://store.steampowered.com/hwsurvey/) covers a different population. |

A cloud test can miss a regression that only appears under a tight memory budget. A laptop test can miss a problem at higher settings. Name the hardware and scenario in the result instead of reporting “performance passed.”

## Which performance changed?

Suppose the nightly report arrives ten minutes later. The camera still takes the same route through town. Check three clocks before turning down the graphics settings:

- **Player:** compare [time per frame](../terms/game-loop.md) along the route. A few slow frames can be noticeable even when the whole run takes about as long.
- **Test operator:** separate waiting for a [worker](build-farms.md), installing the game, running the route and uploading the recording. A larger recording can delay the report without affecting a single frame.
- **Developer:** measure from submitting the scene edit to getting a result someone can act on. A faster test can still miss the [feedback deadline](../principles/feedback.md) if it starts too late.

For a report that says “the pipeline slowed down,” identify [which pipeline](../terms/rendering.md#which-pipeline) before choosing a profiler.

[Epic’s performance profiling guide](https://dev.epicgames.com/documentation/en-us/unreal-engine/introduction-to-performance-profiling-and-configuration-in-unreal-engine) · [Multiplayer automation](multiplayer-tests.md) · [Player device budgets](player-delivery.md)

**Source trail:** [Paying for the right kind of test](../sources/multiplayer.md) · [Visual differences between frames](../sources/visual.md)

<!-- AUTHOR NOTES: Synthetic timings. Repeated cloud measurements are not guaranteed stable or representative. The relevant distinction is tested configuration versus intended claim. -->
