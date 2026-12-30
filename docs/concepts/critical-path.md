---
tags: [Model, Builds]
defines: [critical path]
---

# Critical path

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/critical-path.md)</span>

The **[critical path](../terms/path.md "Here a path is a chain of connected tasks, not the location of a file.")** is the longest chain of tasks that have to run in order. If you speed up a task outside that chain, the finish time can stay the same. Several paths can tie. This assumes enough resources to run independent tasks together.

![Preparation takes four minutes. An eight-minute compile runs beside a fifteen-minute cook. The five-minute packaging step waits for both. Halving compilation leaves the total at 24 minutes.](../figures/path.svg)

[Check what happens if the tasks share a disk](../path.md).

## References

- [Wikipedia, Critical path method](https://en.wikipedia.org/wiki/Critical_path_method)
- [Bazel, Trace profiles](https://bazel.build/advanced/performance/json-trace-profile)

## Used in

[Game build farms](../game/build-farms.md) · [Critical path in a game build](../path.md) · [Worker capacity and playtest deadlines](../workers.md)

<!-- AUTHOR NOTES: Keep this a reference entry. Put the game-specific interpretation on the linked pages. -->
