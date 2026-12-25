---
tags: [Reference, Verification, Content]
defines: [game loop, tick, simulation, frame time, frame budget, streaming, background loading]
---

# Game loops, frame time and streaming

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/game-loop.md)</span>

A **game loop** repeatedly processes input, updates the game world and prepares images for display. The **simulation** calculates changes to the world. One update is often called a **tick**. A [frame](rendering.md) is an image. A physics tick, a server update and a displayed frame needn’t happen at the same rate.

## Time for one frame

To deliver 60 frames per second at even intervals, a new frame is due every 1,000 ÷ 60 ≈ **16.7 milliseconds**. At 30 frames per second the interval is about **33.3 milliseconds**. That target interval is the **frame budget**. Record what a reported frame time measures: CPU work, GPU work or the interval between frames appearing on screen. Work can overlap.

A game rendering at 30 frames per second could still run physics at 60 ticks per second, averaging two physics steps per rendered frame. Godot distinguishes per-frame processing from fixed-rate physics processing. Counting rendered frames isn’t a reliable way to time a physics test.

## A pause at a doorway

**Streaming** loads and unloads parts of the world during play. **Background loading** lets other work proceed while a resource loads. Neither guarantees that the resource will be ready when the player reaches it.

Suppose loading starts 200 ms before the player reaches a door and takes 280 ms. If the game must wait for the entire room before opening the door, 80 ms of loading remains. That’s nearly five frame intervals at 60 frames per second. Whether the player sees a frozen frame or a closed door depends on what can still run while waiting.

Compare the first and second visit. The room might still be in memory. Record the route, movement speed, loading start and first usable frame on the [target hardware](../game/client-performance.md).

## References

- [Godot: Idle and physics processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html)
- [Godot: Background loading and blocking retrieval](https://docs.godotengine.org/en/stable/tutorials/io/background_loading.html)
- [Unreal Engine: Level streaming](https://dev.epicgames.com/documentation/en-us/unreal-engine/level-streaming-in-unreal-engine)
- [Unity 6: Profiler](https://docs.unity3d.com/6000.0/Documentation/Manual/Profiler.html)
