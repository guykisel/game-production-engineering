---
tags: [Explainer, Systems, Collaboration, Playtesting]
---

# How a game team’s work comes together

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/coordination.md)</span>

The development environment lets people try their work together. A designer can play a programmer’s change with the latest animation and sound without asking each contributor to send a file, explain where to put it and confirm which version goes with it.

## The animation and the hit disagree

Suppose an animator shortens an attack. The animation plays correctly. A gameplay test confirms that the attack deals the intended damage. In the game, the player takes damage after the weapon has already swung past.

The animator moved the moment of contact. The combat code still applies damage at a fixed time. Both checks passed because neither compared the two events.

| Dependency | How the team might coordinate it | What still needs judgment |
| --- | --- | --- |
| Gameplay needs the contact time. | Mark contact in the animation and have a preview show when damage occurs. | Should contact and damage coincide? A deliberate delay may be part of the design. |
| The editor and game need compatible data. | Version the exported data and check that the runtime understands it. | Which older versions still need support? |
| Several people need to try the same change. | [Deliver a playable build](game/internal-delivery.md) with the change and a starting point near the attack. | Does the attack give players enough warning? |
| Two groups need the same test device. | Show reservations and notify the next group when the kit is ready. | Which session can move if the first runs late? |

The team could agree to review timing changes together before building an editor feature. If the same disagreement keeps recurring, put the agreed rule in the tool. Keep the preview useful for intentional exceptions.

## Individual and collective iteration

An animator might preview an edit in seconds while the combat designer waits until tomorrow’s build to try it. Measure both intervals. If an afternoon build exists but nobody can tell whether it includes the revised attack, another build may not help. A [link from the edit to the playable version](trace.md) might.

To locate the delay, pick one change. Find [who needed it next](practice/stakeholders.md), what they needed to combine it with and when they could first try that combination. Then check which part of the interaction the [integration tests](game/integration.md) actually exercised.

[Coordination theory and its limits](sources/judgment.md#coordination-between-specialists) · [Handoffs between systems](arrows.md) · [Time to useful feedback](loop.md)
