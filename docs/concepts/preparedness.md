---
tags: [Reference, Operations, Collaboration]
defines: [preparedness paradox]
---

# The preparedness paradox

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/preparedness.md)</span>

**Good preparation can make the original warning look exaggerated.** A quiet release alone can’t tell you whether your fix helped, the trigger never occurred or you overestimated the risk.

Suppose only one machine can produce a patch. You arrange a spare. The original machine keeps working. Was the spare worth it?

## Show what changed

Rehearse on a safe test setup without the original worker. Can a second person build the patch, check the files and install it on a test device? How long does that take? Compare it with the time you have to recover. A spare that can compile but can’t produce an installable package leaves a gap.

Report **“We demonstrated a second way to produce a patch”** if that’s what you showed. You haven’t shown how often the first machine will fail or how many outages you prevented. If replacing the original on demand meets the same deadline at lower cost, reconsider keeping a spare.

## Where the idea comes from

[Wikipedia’s overview](https://en.wikipedia.org/wiki/Preparedness_paradox) names the paradox. In an [interview with Harvard’s Social Impact Review](https://www.sir.advancedleadership.harvard.edu/articles/preparing-for-crisis-and-learning-to-fail-safer-in-complicated-world), Juliette Kayyem uses Y2K to explain why people can discount preparation after a quiet outcome. The patch example is hypothetical.

[Decision authority and emergency access](../role/authority.md) · [Rehearse a handoff](../practice/cover.md) · [Recovery when CI is down](../rollback.md)
