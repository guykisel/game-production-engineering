---
tags: [Reference, Collaboration, Systems]
defines: [XY problem]
---

# The XY problem

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/concepts/xy-problem.md)</span>

The [XY problem](https://xyproblem.info/) is asking for help with an attempted solution (Y) without explaining the problem it’s meant to solve (X). It’s easy to do from either side of the conversation. The person answering can get just as invested in figuring out Y.

## Example: clearing a shared cache

A request to clear a shared cache might concern a known bad entry. It might also concern a console showing yesterday’s red sign after an artist changed it to blue. An old content pack or a shared staging directory can produce the same symptom.

A support request is easier to diagnose when it includes the expected result, the observed result and the evidence pointing to the proposed fix.

If the bad cache entry is already confirmed, targeted removal may be appropriate. Otherwise, [comparing the package with what ran](../game/stale-content.md) preserves evidence that a cache clear could remove.

## Related media

[DevOps Paradox episode 274](https://www.devopsparadox.com/episodes/what-is-the-xy-problem-274/) lists the XY problem as its topic. This is a listening reference based on the episode description. [Video on YouTube](https://www.youtube.com/watch?v=ZYoPdCxLqtk).

[Other ways to solve the wrong problem](traps.md) · [How to ask for help](../practice/talk.md)

[Profiling C++ builds](../game/profiling-builds.md) · [Worker capacity and playtest deadlines](../workers.md)
