---
tags: [Reference, Systems, Collaboration]
defines: [interface, abstraction, module, coupling, cohesion, state, concurrency, race condition, eventual consistency]
---

# Interfaces, state and concurrent changes

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/interfaces.md)</span>

An **interface** describes how one part of a system interacts with another. An **abstraction** lets a caller use a capability without knowing every implementation detail. For example, a launcher can request a named playtest build without knowing which storage service holds it.

## Where to put a decision

A **module** groups related responsibilities. **Cohesion** describes how closely those responsibilities belong together. **Coupling** describes how much one part depends on another. If the editor, launcher and chat bot each parse folder names to identify the recommended build, all three depend on the naming scheme.

One module could own the rule for selecting a build and return a package identifier. Changing the folder layout then needn’t change three callers. The callers still need an agreement about what “recommended” means and what happens when no build qualifies.

## Two updates at once

**State** is information a system retains, such as which package is recommended. **Concurrency** means operations can overlap in time. A **race condition** occurs when correctness depends on how those operations happen to be ordered.

1. Verification starts on build 41, then on build 42.
2. Build 42 finishes first and becomes the recommendation.
3. Build 41 finishes later and overwrites the recommendation.

If the rule is “newest approved revision,” the last writer just selected the wrong build. Check and update the recommendation as one indivisible operation using the intended revision order. A deliberate rollback needs a separate, authorized decision. A [pinned playtest](../game/internal-delivery.md) may not want either update.

A reader can also see an older value when no writer made a mistake. Under **eventual consistency**, copies can temporarily disagree and converge after updates stop. Compare the authoritative record with what the launcher read before changing the selection rule.

[APIs and triggers](automation.md) · [Handoffs between systems](../arrows.md) · [Tool interfaces](../principles/interfaces.md)

## References

- [Parnas: On the Criteria To Be Used in Decomposing Systems into Modules (abstract consulted)](https://doi.org/10.1145/361598.361623)
- [DynamoDB: An example of eventual and strong read consistency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html)
