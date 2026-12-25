---
tags: [Explainer, Systems, Operations]
---

# The development pipeline as an internal service

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/service-behind.md)</span>

An offline game can depend on a build service during development. A test group may need a new version installed by a set time each night.

Adding a platform can change those requirements. Two builds that meet their deadlines in isolation can miss a session when they compete for the same devices.

The team operating the service tracks missed sessions and plans for recovery. Changes in demand can require more devices or a different schedule.

[Pipeline operations](game/operations.md) · [Player-facing live services](terms/operations.md) · [Service objectives](concepts/slo.md) · [Handoffs between production systems](arrows.md)

<!-- AUTHOR NOTES: The analogy concerns recurring operational responsibility. Don’t imply that every pipeline needs a dedicated team or continuous staffing. -->
